# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Subject-scoped respellings (tts.RESPELL_SUBJECT): they apply only to their own subject, only from
normaliser profile 2, and build.py's freshness check sees the same text as tts.py. No TTS required."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build

tts = build.tts
GREEK = ("In Koine Greek, he hemera means the day, and theos means God. A word like phone, meaning voice, "
         "keeps its eta. The verb for was is en, spelled eta nu. He answered the phone in the evening.")


class SubjectRespellingTests(unittest.TestCase):
    def test_koine_greek_respellings_apply_only_with_its_subject_id(self):
        spoken = tts.normalise(GREEK, 2, "koine-greek")
        self.assertIn("In koy nay Greek, hay hay meh rah means the day, and theh oss means God.", spoken)
        self.assertIn("A word like foh nay, meaning voice", spoken)
        self.assertIn("The verb for was is ayn, spelled eta nu.", spoken)
        # the same words in English stay English: "He answered the phone"
        self.assertIn("He answered the phone in the evening.", spoken)
        self.assertRegex(spoken, r"^[ -~]*$")   # plain ASCII for the voice

    def test_biblical_hebrew_respells_letters_but_not_the_english_pronoun(self):
        text = ("The gutturals are aleph, he, chet and ayin. A final he with a dot is sounded. "
                "Hashshamayim and haarets. Shin and sin are one letter. If he continue a day, he spoke.")
        spoken = tts.normalise(text, 2, "biblical-hebrew")
        self.assertIn("The gutturals are aleph, hay, khet and ah yeen.", spoken)
        self.assertIn("A final hay with a dot is sounded.", spoken)
        self.assertIn("hah shah mah yeem and hah ah rets.", spoken)
        self.assertIn("sheen and seen are one letter.", spoken)
        self.assertIn("If he continue a day, he spoke.", spoken)
        self.assertEqual(tts.normalise(text, 1, "biblical-hebrew"), tts.normalise(text, 1))
        self.assertEqual(tts.normalise(text, 2, "linguistics"), tts.normalise(text, 2))

    def test_biblical_hebrew_verbs_and_suffixes_keep_english_words(self):
        # modules 5 to 8: stem names, suffixes and prepositions, beside the same letters as English words
        text = ("The Hitpael adds the syllable hit. With be, in, or ke, like. Divrei ends in ei. "
                "Suffixes khem, khen, am and an. The Hiphil's he in front of the root. "
                "I will hit the pause button and be ready at an inn with me.")
        spoken = tts.normalise(text, 2, "biblical-hebrew")
        self.assertIn("The heet pah ell adds the syllable heet.", spoken)
        self.assertIn("With beh, in, or keh, like.", spoken)
        self.assertIn("deev ray ends in ay.", spoken)
        self.assertIn("ahm and ahn.", spoken)
        self.assertIn("The hif eel's hay in front of the root.", spoken)
        self.assertIn("I will hit the pause button and be ready at an inn with me.", spoken)
        self.assertEqual(tts.normalise(text, 2, "linguistics"), tts.normalise(text, 2))

    def test_biblical_hebrew_narrative_words_keep_english_words(self):
        # modules 9 to 12: Hebrew she, or, even, bar and u are read as Hebrew only in their own sentences
        text = ("Twice the word is a short syllable, she, joined to a verb. The tav prefix marks she, and even, stone, "
                "is feminine. Bereshit uvein haor. The noun bar sounds as var after a vowel. Ve, or u before the lip letters. "
                "She said she would stop at the bar or even run, but you know.")
        spoken = tts.normalise(text, 2, "biblical-hebrew")
        self.assertIn("a short syllable, sheh, joined", spoken)
        self.assertIn("marks she, and eh ven, stone,", spoken)
        self.assertIn("beh reh sheet oo vayn hah ohr.", spoken)
        self.assertIn("The noun bahr sounds as vahr after a vowel.", spoken)
        self.assertIn("or oo before the lip letters.", spoken)
        self.assertIn("She said she would stop at the bar or even run, but you know.", spoken)
        self.assertEqual(tts.normalise(text, 2, "linguistics"), tts.normalise(text, 2))

    def test_other_subjects_and_profile_one_are_unchanged(self):
        plain = tts.normalise(GREEK, 2)
        for subject in (None, "philosophy", "biblical-studies", "no-such-subject"):
            with self.subTest(subject=subject):
                self.assertEqual(tts.normalise(GREEK, 2, subject), plain)
        self.assertIn("Koine", plain)
        self.assertEqual(tts.normalise(GREEK, 1, "koine-greek"), tts.normalise(GREEK, 1))
        md = "# Logos and Theos\n\n" + GREEK + "\n\n## Key ideas\n- Koine Greek has seven vowels\n"
        self.assertEqual(tts.speech_segments(md, 2, "philosophy"), tts.speech_segments(md, 2))
        self.assertNotEqual(tts.speech_segments(md, 2, "koine-greek"), tts.speech_segments(md, 2))

    def test_build_judges_freshness_with_the_same_respelled_text_as_tts(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        cfg = dict(id="hadley", engine="phonon", model="31m-en-hadley", normaliser=2, settings={"voice": "Hadley"})
        key, md = "koine-greek/m01-alphabet/l01-vowels", "# Vowels\n\n" + GREEK + "\n"
        with tempfile.TemporaryDirectory(dir=scratch) as folder, patch.object(tts, "AUDIO_ROOT", folder):
            sha = tts.text_hash(cfg, tts.speech_segments(md, 2, "koine-greek"))   # what tts.py run() records
            for k in (key, "philosophy/m01-alphabet/l01-vowels"):
                side = Path(tts.audio_dir(cfg)) / (k + ".json")
                side.parent.mkdir(parents=True)
                side.with_suffix(".mp3").write_bytes(b"ID3")
                side.write_text(json.dumps({"textSha256": sha, "voice": tts.voice_tag(cfg)}))
            self.assertTrue(build.audio_info(cfg, key, md)[0])
            # the same page text in a subject without respellings hashes the plain text
            self.assertFalse(build.audio_info(cfg, "philosophy/m01-alphabet/l01-vowels", md)[0])


if __name__ == "__main__":
    unittest.main()
