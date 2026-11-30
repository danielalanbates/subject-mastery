# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""The narration driver's audio check (tts.py run + asr_check.py), with a stand-in engine and
listener: no speech model, no speech recognition and no ffmpeg are needed."""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import asr_check
import tts

HERE = Path(__file__).resolve().parent
BASE_SEED = 500
VOICE = dict(id="nova", engine="fake", model="nova-1", status="active", name="Nova", normaliser=2,
             settings={"speed": 1.0}, runtime={"seed": BASE_SEED}, check={"asr": "fake", "attempts": 3})
LONG = ("Scarcity means that wants are larger than the resources that can satisfy them, so every choice "
        "gives up something else that also had value to the person who chose.")


class FakeListener:
    """Hears every take back perfectly, except where `mishear(model, text, seed)` returns other words."""
    mishear = staticmethod(lambda model, text, seed: None)
    heard = []   # (model, text, seed) of every take checked, in order
    jobs_by_wav = {}

    def __init__(self, model, threads=4):
        self.model = model
        self.queue = []

    def submit(self, wav, spans):
        note = wav + ".job.json"
        if os.path.exists(note):
            with open(note) as f:
                FakeListener.jobs_by_wav[wav] = json.load(f)
            os.remove(note)
        self.queue.append(FakeListener.jobs_by_wav[wav])

    def collect(self):
        job = self.queue.pop(0)
        text = job["segments"][0][0]
        FakeListener.heard.append((self.model, text, job["seed"]))
        other = FakeListener.mishear(self.model, text, job["seed"])
        return [text if other is None else other]

    def close(self):
        pass


def dropped(text):
    return " ".join(text.split()[:2])   # the voice stopped after two words


class AudioCheckTests(unittest.TestCase):
    def setUp(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        self.root = Path(tempfile.mkdtemp(dir=scratch))
        self.addCleanup(shutil.rmtree, self.root, True)
        content = self.root / "content/example"
        lessons = ["l01-alpha", "l02-beta", "l03-gamma"]
        for lid in lessons:   # the spoken text names the page in words (alpha, beta, gamma), not by its id
            name = lid.split("-")[1]
            md = content / "lessons/m01-start" / (lid + ".md")
            md.parent.mkdir(parents=True, exist_ok=True)
            md.write_text(f"# {name.capitalize()} page\n\n{LONG}\n\nA second paragraph about {name} follows here.\n")
        (content / "subject.json").write_text(json.dumps(dict(id="example", title="Example", modules=[
            dict(id="m01-start", title="Start", lessons=[dict(id=x, title=x) for x in lessons])])))
        self.voice = json.loads(json.dumps(VOICE))
        self.write_registry()
        FakeListener.heard = []
        FakeListener.jobs_by_wav = {}
        FakeListener.mishear = staticmethod(lambda model, text, seed: None)
        fake_engine = {"python": lambda: sys.executable, "worker": os.path.join("tests", "fake_worker.py"),
                       "argv": lambda cfg: [], "needs": lambda cfg: []}

        def fake_encode(wav, mp3, title, album, enc=None):
            shutil.copyfile(wav, mp3)

        for p in (patch.object(tts, "CONTENT", str(self.root / "content")),
                  patch.object(tts, "AUDIO_ROOT", str(self.root / "audio")),
                  patch.object(tts, "TMP", str(self.root / "tmp")), patch.object(tts, "LOGS", str(self.root / "logs")),
                  patch.object(tts, "VOICES_FILE", str(self.root / "voices.json")),
                  patch.object(tts, "SUBJECTS", {"example": {}}), patch.dict(tts.ENGINES, {"fake": fake_engine}),
                  patch.object(tts, "Listener", FakeListener), patch.object(tts, "encode", fake_encode),
                  patch.object(tts, "duration", lambda path: 300.0), patch.object(tts, "MIN_FREE_GB", 0.0)):
            p.start()
            self.addCleanup(p.stop)

    def write_registry(self):
        (self.root / "voices.json").write_text(json.dumps({"version": 1, "voices": [self.voice]}))

    def render(self, **kw):
        args = argparse.Namespace(subjects=[], modules=None, only=None, force=False, voice="nova", limit=0,
                                  retry_failed=False)
        vars(args).update(kw)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            tts.run(args)
        return out.getvalue()

    def side(self, lid, suffix=".json"):
        p = self.root / "audio/nova/example/m01-start" / (lid + suffix)
        return json.loads(p.read_text()) if p.exists() else None

    def seeds(self, fragment, model="fake"):
        return [seed for m, text, seed in FakeListener.heard if m == model and fragment in text]

    def test_a_page_heard_back_correctly_is_published_with_its_check_recorded(self):
        log = self.render()
        self.assertIn("rendered 3, 0 segment retake(s), 0 page(s) failed", log)
        for lid in ("l01-alpha", "l02-beta", "l03-gamma"):
            sc = self.side(lid)
            self.assertEqual((sc["voice"], sc["voiceId"], sc["seed"]), ("fake:nova-1", "nova", BASE_SEED))
            self.assertEqual(sc["check"], {"asr": "fake", "wer": 0.0, "retakes": 0, "blemishes": 0})
            self.assertTrue((self.root / "audio/nova/example/m01-start" / (lid + ".mp3")).exists())
        self.assertEqual(len(FakeListener.heard), 9, "every segment of every page is heard back once")
        self.assertEqual(os.listdir(self.root / "tmp"), [], "no WAV is left behind")
        self.assertIn("0 of 0 lesson(s)", self.render(), "current recordings are not rendered again")

    def test_the_page_is_the_segments_in_order_with_the_scripts_pauses(self):
        self.render(only=["example/m01-start/l01-alpha"])
        import wave
        with wave.open(str(self.root / "audio/nova/example/m01-start/l01-alpha.mp3"), "rb") as w:   # fake_encode copies the WAV
            seconds = w.getnframes() / w.getframerate()
        # three segments of 0.5 s (fake engine) plus the title, paragraph and end pauses
        self.assertAlmostEqual(seconds, 3 * 0.5 + tts.PAUSE_TITLE + tts.PAUSE_PARA + tts.PAUSE_END, places=2)

    def test_only_the_segment_with_dropped_words_is_taken_again_with_a_new_seed(self):
        FakeListener.mishear = staticmethod(
            lambda model, text, seed: dropped(text) if "about beta" in text and seed == BASE_SEED + 2 else None)
        log = self.render()
        self.assertIn("rendered 3, 1 segment retake(s), 0 page(s) failed", log)
        self.assertEqual(self.seeds("about beta"), [BASE_SEED + 2, BASE_SEED + 2 + 100003])
        self.assertEqual(self.side("l02-beta")["check"], {"asr": "fake", "wer": 0.0, "retakes": 1, "blemishes": 0})
        self.assertEqual(self.side("l01-alpha")["check"]["retakes"], 0)
        self.assertEqual(len(FakeListener.heard), 10, "nine segments plus one retake, not a whole page again")

    def test_a_page_that_never_passes_is_not_published_and_is_skipped_until_asked_or_its_text_changes(self):
        FakeListener.mishear = staticmethod(lambda model, text, seed: dropped(text) if "about gamma" in text else None)
        log = self.render()
        self.assertIn("FAILED example/m01-start/l03-gamma: not published (5 script words in a row were not heard, "
                      "segment 3 of 3)", log)
        self.assertIn("rendered 2, 2 segment retake(s), 1 page(s) failed", log)
        self.assertIsNone(self.side("l03-gamma"), "no sidecar, so build.py never publishes it")
        self.assertFalse((self.root / "audio/nova/example/m01-start/l03-gamma.mp3").exists())
        note = self.side("l03-gamma", ".failed.json")
        self.assertEqual((note["attempts"], note["voice"], note["segment"]), (3, "fake:nova-1", 2))
        self.assertEqual(note["heard"], "A second")
        self.assertEqual(os.listdir(self.root / "tmp"), [])

        FakeListener.heard = []
        log = self.render()
        self.assertIn("1 page(s) failed the audio check earlier and are skipped", log)
        self.assertEqual(FakeListener.heard, [], "a known failure is not rendered again by default")

        FakeListener.mishear = staticmethod(
            lambda model, text, seed: dropped(text) if "about gamma" in text and seed < BASE_SEED + 2 + 100003 * 4 else None)
        self.render(retry_failed=True)
        self.assertEqual(self.seeds("about gamma"), [BASE_SEED + 2 + 100003 * 3, BASE_SEED + 2 + 100003 * 4],
                         "a retry continues with unused seeds")
        self.assertEqual(self.side("l03-gamma")["check"]["retakes"], 1)
        self.assertIsNone(self.side("l03-gamma", ".failed.json"), "the failure note goes once the page passes")

    def test_a_failed_page_is_tried_again_by_itself_after_its_text_changes(self):
        state = {"fixed": False}
        FakeListener.mishear = staticmethod(
            lambda model, text, seed: dropped(text) if "about alpha" in text and not state["fixed"] else None)
        self.render()
        self.assertIsNotNone(self.side("l01-alpha", ".failed.json"))
        md = self.root / "content/example/lessons/m01-start/l01-alpha.md"
        md.write_text(md.read_text().replace("A second paragraph", "A rewritten second paragraph"))
        state["fixed"] = True
        log = self.render()
        self.assertIn("1 of 1 lesson(s) to render", log)
        self.assertEqual(self.side("l01-alpha")["check"]["retakes"], 0)

    def test_a_blemish_is_taken_again_but_never_holds_the_page_back(self):
        FakeListener.mishear = staticmethod(lambda model, text, seed: text + " ends" if text.startswith("Beta page") else None)
        log = self.render()
        self.assertIn("rendered 3, 2 segment retake(s), 0 page(s) failed", log)
        self.assertIn("1 blemish(es) kept", log)
        check = self.side("l02-beta")["check"]
        self.assertEqual((check["retakes"], check["blemishes"]), (2, 1))
        self.assertEqual(len(self.seeds("Beta page.")), 3, "the title was tried three times")

    def test_a_larger_model_gives_a_second_opinion_before_a_page_is_held_back(self):
        self.voice["check"]["second"] = "bigger"
        self.write_registry()
        FakeListener.mishear = staticmethod(
            lambda model, text, seed: dropped(text) if "about beta" in text and model == "fake" else None)
        log = self.render()
        self.assertIn("passed on a second listen (bigger)", log)
        self.assertIn("rendered 3, 2 segment retake(s), 0 page(s) failed", log)
        self.assertEqual(len(self.seeds("about beta", "bigger")), 1)
        self.assertIsNotNone(self.side("l02-beta"))
        self.assertEqual(os.listdir(self.root / "tmp"), [])


class JudgeTests(unittest.TestCase):
    def test_spelling_differences_between_script_and_transcript_are_not_errors(self):
        script = ("In the nineteenth century, about 66 percent of N A D H was known, and Saint Paul wrote in 1453 "
                  "that God’s law holds for twenty-five thousand people.")
        heard = ("In the 19th century about sixty-six percent of NADH was known and St. Paul wrote in fourteen "
                 "fifty-three that God's law holds for 25,000 people")
        a = asr_check.align(script, heard)
        self.assertEqual(a["errors"], 0, a["diffs"])

    def test_mishearings_of_rare_words_are_not_blemishes(self):
        j = asr_check.judge_segment
        for script, heard in (("The Keynesian Perspective.", "the Kinesian perspective."),
                              ("Oligopoly and Game Theory.", "Oliga Poly and Game Theory."),
                              ("Protectionism and Tariffs.", "Protectionism and Terrace."),
                              ("Firms raise revenue by increasing prices only when demand is inelastic.",
                               "Firms raise revenue by increasing prices only when demand is an elastic."),
                              ("Opportunity Cost.", "Opportunity Coast")):
            self.assertEqual(j(script, heard)["verdict"], "ok", (script, heard))

    def test_numbers_money_and_decades_match_however_the_listener_writes_them(self):
        for script, heard in (("The product of our island economy is three million dollars.", "The product of our island economy is $3 million."),
                              ("It has grown more slowly since the nineteen seventies.", "It has grown more slowly since the 1970s."),
                              ("About four point four billion years and twenty-five percent.", "About 4.4 billion years and 25%."),
                              ("In ten sixty-six and the sixteenth century.", "In 1066 and the 16th century.")):
            a = asr_check.align(script, heard)
            self.assertEqual((a["errors"], a["cut"], a["tail"]), (0, 0, 0), (script, a["diffs"]))
        # as Whisper really wrote it: one stray "dollars" mid-sentence, and the ending still lines up
        v = asr_check.judge_segment("Debt rises from one trillion dollars to one trillion fifty billion dollars.",
                                    "Debt rises from $1 trillion to $1 trillion $50 billion.")
        self.assertEqual((v["verdict"], v["errors"]), ("ok", 1))

    def test_spelled_acronyms_match_however_they_end(self):
        for script, heard in (("a molecule called D N A.", "a molecule called DNA."),
                              ("D N A and R N A carry it, says the C I A in the U S A today.", "DNA and RNA carry it, says the CIA in the USA today."),
                              ("A T P is a molecule and I am a person.", "ATP is a molecule and I am a person.")):
            a = asr_check.align(script, heard)
            self.assertEqual((a["errors"], a["cut"]), (0, 0), (script, a["diffs"]))
        self.assertEqual(asr_check.judge_segment("the structure of D N A.", "the structure of DNA.")["verdict"], "ok")

    def test_a_skip_a_repeat_and_a_garble_each_fail_the_page(self):
        seg = [(LONG, 0.5)]
        self.assertEqual(asr_check.judge(seg, [LONG])["status"], "ok")
        skip = asr_check.judge(seg, [" ".join(LONG.split()[:10])])
        self.assertEqual(skip["status"], "fail")
        self.assertIn("script words in a row were not heard", skip["issues"][0]["why"])
        repeat = asr_check.judge(seg, [LONG + " " + " ".join(LONG.split()[-8:])])
        self.assertEqual(repeat["status"], "fail")
        self.assertIn("extra words in a row were heard", repeat["issues"][0]["why"])
        words = LONG.split()
        garbled = " ".join(w if i % 3 else "banana" for i, w in enumerate(words))
        self.assertEqual(asr_check.judge(seg, [garbled])["status"], "fail")
        one_slip = asr_check.judge(seg, [LONG.replace("value", "volume")])
        self.assertEqual(one_slip["status"], "ok", "a single misheard word does not fail a page")
        self.assertGreater(one_slip["wer"], 0)
        page = [(LONG, 0.5), ("Key ideas.", 0.6)]
        self.assertEqual(asr_check.judge(page, [LONG, "Key ID is."])["status"], "ok", "a misheard two-word heading is not a skip")
        silent = asr_check.judge(page, [LONG, ""])
        self.assertEqual((silent["status"], silent["issues"][0]["why"]), ("fail", "nothing was heard for this segment"))

    def test_the_best_attempt_scores_lowest(self):
        seg = [(LONG, 0.5)]
        good = asr_check.judge(seg, [LONG.replace("value", "volume")])
        bad = asr_check.judge(seg, [" ".join(LONG.split()[:10])])
        self.assertLess(asr_check.score(good), asr_check.score(bad))

    def test_blemishes_ask_for_another_take_without_failing(self):
        j = asr_check.judge_segment
        self.assertEqual(j("Key ideas.", "Key ideas")["verdict"], "ok")
        self.assertEqual(j("Key ideas.", "Key ideas ends.")["why"], "an extra sound was heard after the last word")
        self.assertEqual(j("Key ideas.", "Key ID is in")["verdict"], "retry")
        self.assertEqual(j("Every choice has a cost today.", "Every choice has a cost")["why"], "the last word was not heard")
        self.assertEqual(j("Opportunity Cost.", "Opportunity Lost Again")["verdict"], "retry")
        self.assertEqual(j("Scarcity and Choice.", "Banana and voice")["why"], "a short heading was not heard clearly")
        self.assertEqual(j(LONG, LONG.replace("larger than the", "larger"))["why"], "2 script words in a row were not heard")
        self.assertEqual(j(LONG, LONG.replace("larger", "really much larger"))["verdict"], "retry")
        self.assertEqual(j(LONG, LONG.replace("value", "volume"))["verdict"], "ok", "one misheard word mid-sentence is not a blemish")
        takes = [j(LONG, dropped(LONG)), j(LONG, LONG + " ends"), j(LONG, LONG)]
        self.assertEqual([t["verdict"] for t in sorted(takes, key=asr_check.rank)], ["ok", "retry", "fail"])
        page = asr_check.judge([(LONG, 0.5), ("Key ideas.", 0.6)], [LONG, "Key ideas ends"])
        self.assertEqual((page["status"], page["blemishes"]), ("ok", 1))


class NormaliserTests(unittest.TestCase):
    def test_profile_one_is_frozen_because_johns_recordings_hash_its_output(self):
        golden = {
            "In 1453 the city fell; by the 1990s, 25% of NADH (and FADH2) was known.":
                "In fourteen fifty-three the city fell; by the nineteen nineties, 25 percent of N A D H, and F A D H 2, was known.",
            "Henry VIII met Dr. Smith on June 28, 1914 — e.g. at St. Paul's.":
                "Henry the Eighth met Doctor Smith on June twenty-eighth, nineteen fourteen, for example, at Saint Paul's.",
            "John 3:16-18 and World War II; Let X be 5,800.":
                "John 3, verses 16 to 18 and World War Two; Let the Tenth be 5,800.",
        }
        for text, spoken in golden.items():
            self.assertEqual(tts.normalise(text), spoken)
            self.assertEqual(tts.normalise(text, 1), spoken)

    def test_profile_two_spells_every_number_so_no_engine_has_to_guess(self):
        cases = {
            "Known as G1 and G2, then G3P.": "Known as G one and G two, then G three P.",
            "The famous p53 protein and the COVID-19 pandemic.": "The famous p fifty-three protein and the COVID nineteen pandemic.",
            "In the 16th century and the 761st Battalion.": "In the sixteenth century and the seven hundred sixty-first Battalion.",
            "By the late 370s and the early 700s.": "By the late three seventies and the early seven hundreds.",
            "Exactly 1.258934 meters; about 4.4 billion years.": "Exactly one point two five eight nine three four meters; about four point four billion years.",
            "It costs $20 or $3.50, or $1.5 million.": "It costs twenty dollars or three dollars and fifty cents, or one point five million dollars.",
            "A gigawatt is 1,000,000,000 watts.": "A gigawatt is one billion watts.",
            "Schism of 1054; Nicaea in 325; since March 2020.": "Schism of ten fifty-four; Nicaea in three hundred twenty-five; since March twenty twenty.",
            "In 1453 and the 1990s, 25% of NADH (and FADH2).": "In fourteen fifty-three and the nineteen nineties, twenty-five percent of N A D H, and F A D H two.",
            "John 3:16-18 says; ages 10-15.": "John three, verses sixteen to eighteen says; ages ten to fifteen.",
            "The 100th time, the 1000th, a 5,280 foot mile.": "The one hundredth time, the one thousandth, a five thousand two hundred eighty foot mile.",
            "Energy from the Sun. It is hot.": "Energy from the Sun. It is hot.",
        }
        for text, spoken in cases.items():
            self.assertEqual(tts.normalise(text, 2), spoken)
            self.assertNotRegex(tts.normalise(text, 2), r"\d")

    def test_profile_two_reads_a_lone_v_or_x_as_a_numeral_only_after_a_name_or_a_numbered_thing(self):
        self.assertEqual(tts.normalise("Let X be a variable; Malcolm X spoke; Cygnus X is a source.", 2),
                         "Let X be a variable; Malcolm X spoke; Cygnus X is a source.")
        self.assertEqual(tts.normalise("Pius X and Charles V; Chapter X; Henry VIII; Menelik II; World War II.", 2),
                         "Pius the Tenth and Charles the Fifth; Chapter Ten; Henry the Eighth; Menelik the Second; World War Two.")

    def test_number_words(self):
        self.assertEqual([tts.cardinal(n) for n in (0, 7, 21, 100, 470, 1000, 5800, 10000, 200000, 1250000, 3260000000)],
                         ["zero", "seven", "twenty-one", "one hundred", "four hundred seventy", "one thousand",
                          "five thousand eight hundred", "ten thousand", "two hundred thousand",
                          "one million two hundred fifty thousand", "three billion two hundred sixty million"])
        self.assertEqual([tts.ordinal_words(n) for n in (1, 2, 3, 12, 20, 21, 100, 101, 761, 1000)],
                         ["first", "second", "third", "twelfth", "twentieth", "twenty-first", "one hundredth",
                          "one hundred first", "seven hundred sixty-first", "one thousandth"])


if __name__ == "__main__":
    unittest.main()
