# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Regression gate for the ten-minute audio page contract. No TTS required."""
import contextlib
import io
import json
import os
import shutil
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build


class PageDurationTests(unittest.TestCase):
    def test_recordings_over_ten_minutes_or_with_bad_duration_stop_publication(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            content = Path(folder)
            subject = dict(id="example", title="Example", tagline="A subject.",
                           category="Science", description="An original learning path.", color="#123456")
            (content / "catalog.json").write_text(json.dumps(dict(version=1, subjects=[dict(subject, status="available")])))
            lesson = content / "example/lessons/m01-foundations/l01-introduction.md"
            lesson.parent.mkdir(parents=True)
            lesson.write_text("# Introduction\n\n" + "concept " * 600)
            subject["modules"] = [dict(id="m01-foundations", title="Foundations", summary="Start here.",
                                       lessons=[dict(id="l01-introduction", title="Introduction", summary="An introduction.")])]
            (content / "example/subject.json").write_text(json.dumps(subject))
            for duration in (601, 600.1, 0, -1, "300", float("nan"), float("inf")):
                with self.subTest(duration=duration), patch.object(build, "CONTENT", str(content)), \
                     patch.object(build, "audio_info", return_value=(True, {"durationSec": duration, "voice": "piper:en_US-john-medium"})), \
                     contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as result:
                        build.build(check_only=True)
                    self.assertEqual(result.exception.code, 2)
            with patch.object(build, "CONTENT", str(content)), \
                 patch.object(build, "audio_info", return_value=(True, {"durationSec": 600, "voice": "piper:en_US-john-medium"})), \
                 contextlib.redirect_stdout(io.StringIO()):
                build.build(check_only=True)



class SearchIndexTests(unittest.TestCase):
    """data/search.json (CONTRACT v3): available subjects only, path order, no lesson text, deterministic."""

    def test_search_index_lists_available_subjects_topics_and_written_lessons_in_path_order(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            root = Path(folder)
            content = root / "content"
            subject = dict(id="example", title="Example", tagline="A subject.", category="Science",
                           description="An original learning path.", color="#123456")
            planned = dict(id="later", title="Later", tagline="Not yet.", category="Science", status="planned")
            (content / "example").mkdir(parents=True)
            (content / "catalog.json").write_text(json.dumps(dict(version=1, subjects=[dict(subject, status="available"), planned])))
            written = {"m01-foundations/l01-introduction": "Introduction",
                       "m01-foundations/m01-details/l01-depth": "Depth & Détail",
                       "m02-more/l01-final": "Final"}
            for rel, title in written.items():
                md = content / "example/lessons" / (rel + ".md")
                md.parent.mkdir(parents=True, exist_ok=True)
                md.write_text(f"# {title}\n\n" + "concept " * 600)
            subject["modules"] = [
                dict(id="m01-foundations", title="Foundations", summary="Start here.",
                     lessons=[dict(id="l01-introduction", title="Introduction", summary="An introduction."),
                              dict(id="l02-unwritten", title="Unwritten", summary="Not written yet.")],
                     modules=[dict(id="m01-details", title="Details", summary="Going deeper.",
                                   lessons=[dict(id="l01-depth", title="Depth & Détail", summary="<b>Bold</b> claims.")])]),
                dict(id="m02-more", title="More", lessons=[dict(id="l01-final", title="Final")]),
            ]
            (content / "example/subject.json").write_text(json.dumps(subject))
            dist = root / "dist"
            outputs = []
            for _ in range(2):
                with patch.object(build, "CONTENT", str(content)), patch.object(build, "DIST", str(dist)), \
                     patch.object(build.tts, "AUDIO_ROOT", str(root / "no-audio")), contextlib.redirect_stdout(io.StringIO()):
                    build.build(with_web=False)
                outputs.append((dist / "data/search.json").read_bytes())
            self.assertEqual(outputs[0], outputs[1], "same content must give the same bytes")
            index = json.loads(outputs[0])
            self.assertEqual(index["version"], 1)
            crumbs = ["Example", "Foundations"]
            self.assertEqual(index["entries"], [
                {"key": "example", "kind": "subject", "title": "Example", "summary": "A subject.", "breadcrumb": []},
                {"key": "example/m01-foundations", "kind": "topic", "title": "Foundations", "summary": "Start here.",
                 "breadcrumb": ["Example"]},
                {"key": "example/m01-foundations/l01-introduction", "kind": "lesson", "title": "Introduction",
                 "summary": "An introduction.", "breadcrumb": crumbs, "minutes": 4},
                {"key": "example/m01-foundations/m01-details", "kind": "topic", "title": "Details",
                 "summary": "Going deeper.", "breadcrumb": crumbs},
                {"key": "example/m01-foundations/m01-details/l01-depth", "kind": "lesson", "title": "Depth & Détail",
                 "summary": "<b>Bold</b> claims.", "breadcrumb": crumbs + ["Details"], "minutes": 4},
                {"key": "example/m02-more", "kind": "topic", "title": "More", "summary": "", "breadcrumb": ["Example"]},
                {"key": "example/m02-more/l01-final", "kind": "lesson", "title": "Final", "summary": "",
                 "breadcrumb": ["Example", "More"], "minutes": 4},
            ])
            raw = outputs[0].decode("utf-8")
            self.assertNotIn("concept", raw, "no lesson body text in the index")
            self.assertNotIn("later", raw, "planned subjects stay out")
            self.assertIn("Détail", raw, "UTF-8, not \\u escapes")


class NarrationTests(unittest.TestCase):
    """CONTRACT v4: several narration voices per page, a default by registry order, candidates never published."""

    VOICES = {"version": 1, "voices": [
        dict(id="nova", engine="testengine", model="nova-1", status="active", name="Nova", gender="female",
             accent="US English", credit="A test voice", licence="Apache-2.0", settings={"speed": 1.0}, normaliser=2),
        dict(id="john", engine="piper", model="en_US-john-medium", status="legacy", name="John", sitePrefix="audio/",
             hash="v1", normaliser=1, settings={"lengthScale": 1.15}),
        dict(id="draft", engine="testengine", model="draft-9", status="candidate", name="Draft"),
    ]}

    def _site(self, root):
        content = root / "content"
        subject = dict(id="example", title="Example", tagline="A subject.", category="Science",
                       description="An original learning path.", color="#123456")
        (content / "example").mkdir(parents=True)
        (content / "catalog.json").write_text(json.dumps(dict(version=1, subjects=[dict(subject, status="available")])))
        lessons = ["l01-one", "l02-two", "l03-three", "l04-four"]
        for lid in lessons:
            md = content / "example/lessons/m01-start" / (lid + ".md")
            md.parent.mkdir(parents=True, exist_ok=True)
            md.write_text(f"# {lid}\n\n" + "concept " * 600)
        subject["modules"] = [dict(id="m01-start", title="Start", summary="Start here.",
                                   lessons=[dict(id=x, title=x, summary="") for x in lessons])]
        (content / "example/subject.json").write_text(json.dumps(subject))
        (root / "voices.json").write_text(json.dumps(self.VOICES))
        return content

    def _record(self, root, voice, key, seconds, stale=False):
        cfg = next(v for v in self.VOICES["voices"] if v["id"] == voice)
        md = (root / "content/example/lessons" / key.split("/", 1)[1]).with_suffix(".md").read_text()
        sha = build.tts.text_hash(cfg, build.tts.speech_segments(md, cfg.get("normaliser", 1)))
        mp3 = root / "audio" / voice / (key + ".mp3")
        mp3.parent.mkdir(parents=True, exist_ok=True)
        mp3.write_bytes(f"{voice}:{key}".encode())
        mp3.with_suffix(".json").write_text(json.dumps(dict(
            key=key, durationSec=seconds, voice=build.tts.voice_tag(cfg), textSha256="0" * 64 if stale else sha)))

    def _build(self, root, **kw):
        with patch.object(build, "CONTENT", str(root / "content")), patch.object(build, "DIST", str(root / "dist")), \
             patch.object(build.tts, "AUDIO_ROOT", str(root / "audio")), \
             patch.object(build.tts, "VOICES_FILE", str(root / "voices.json")), \
             contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            build.build(with_web=False, **kw)

    def test_each_page_lists_its_current_recordings_and_defaults_to_the_first_voice_in_registry_order(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            root = Path(folder)
            self._site(root)
            k = "example/m01-start/"
            self._record(root, "nova", k + "l01-one", 300.4)
            self._record(root, "john", k + "l01-one", 421)
            self._record(root, "draft", k + "l01-one", 100)        # candidate: never published
            self._record(root, "nova", k + "l02-two", 200)
            self._record(root, "john", k + "l02-two", 400, stale=True)   # text changed since John read it
            self._record(root, "john", k + "l03-three", 359.6)
            self._build(root)
            dist = root / "dist"
            lesson = lambda lid: json.loads((dist / "data/lessons" / (k + lid + ".json")).read_text())
            one, two, three, four = (lesson(x) for x in ("l01-one", "l02-two", "l03-three", "l04-four"))
            self.assertEqual(one["narrations"], [
                {"id": "nova", "voice": "testengine:nova-1", "audio": f"audio/v/nova/{k}l01-one.mp3", "durationSec": 300},
                {"id": "john", "voice": "piper:en_US-john-medium", "audio": f"audio/{k}l01-one.mp3", "durationSec": 421}])
            self.assertEqual((one["audio"], one["durationSec"], one["voice"], one["minutes"]),
                             (f"audio/v/nova/{k}l01-one.mp3", 300, "testengine:nova-1", 5))
            self.assertEqual([n["id"] for n in two["narrations"]], ["nova"], "a stale recording is not published")
            self.assertEqual((three["audio"], three["voice"], three["durationSec"]),
                             (f"audio/{k}l03-three.mp3", "piper:en_US-john-medium", 360),
                             "a page the first voice has not read yet falls back to the next voice")
            self.assertEqual((four["audio"], four["voice"], four["narrations"]), (None, None, []))
            self.assertEqual((dist / f"audio/v/nova/{k}l01-one.mp3").read_bytes(), f"nova:{k}l01-one".encode())
            self.assertEqual((dist / f"audio/{k}l03-three.mp3").read_bytes(), f"john:{k}l03-three".encode())
            self.assertFalse((dist / "audio/v/draft").exists())
            self.assertFalse((dist / f"audio/{k}l02-two.mp3").exists(), "stale audio stays out of the dist")
            catalog = json.loads((dist / "data/catalog.json").read_text())
            self.assertEqual([(v["id"], v["voice"], v["recordings"]) for v in catalog["voices"]],
                             [("nova", "testengine:nova-1", 2), ("john", "piper:en_US-john-medium", 2)])
            self.assertEqual(catalog["voices"][0]["credit"], "A test voice")
            subject = json.loads((dist / "data/subjects/example.json").read_text())
            self.assertEqual([x["hasAudio"] for x in subject["modules"][0]["lessons"]], [True, True, True, False])

    def test_a_voice_with_a_coverage_floor_arrives_a_whole_subject_at_a_time(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            root = Path(folder)
            self._site(root)
            reg = json.loads(json.dumps(self.VOICES))
            reg["voices"][0]["minSubjectCoverage"] = 0.75      # Nova must have read 3 of the 4 pages
            (root / "voices.json").write_text(json.dumps(reg))
            k = "example/m01-start/"
            for lid in ("l01-one", "l02-two", "l03-three", "l04-four"):
                self._record(root, "john", k + lid, 400)
            self._record(root, "nova", k + "l01-one", 300)
            self._record(root, "nova", k + "l02-two", 300)
            self._build(root)
            dist = root / "dist"
            one = json.loads((dist / "data/lessons" / (k + "l01-one.json")).read_text())
            self.assertEqual([n["id"] for n in one["narrations"]], ["john"], "two of four pages: Nova is held back")
            catalog = json.loads((dist / "data/catalog.json").read_text())
            self.assertEqual([v["id"] for v in catalog["voices"]], ["john"])
            self.assertFalse((dist / "audio/v/nova").exists())
            self._record(root, "nova", k + "l03-three", 300)
            self._build(root)
            one = json.loads((dist / "data/lessons" / (k + "l01-one.json")).read_text())
            four = json.loads((dist / "data/lessons" / (k + "l04-four.json")).read_text())
            self.assertEqual([n["id"] for n in one["narrations"]], ["nova", "john"], "three of four: Nova is published")
            self.assertEqual([n["id"] for n in four["narrations"]], ["john"], "the page Nova has not read keeps John")
            catalog = json.loads((dist / "data/catalog.json").read_text())
            self.assertEqual([(v["id"], v["recordings"]) for v in catalog["voices"]], [("nova", 3), ("john", 4)])

    def test_the_ten_minute_rule_applies_to_every_voice(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            root = Path(folder)
            self._site(root)
            self._record(root, "nova", "example/m01-start/l01-one", 300)
            self._record(root, "john", "example/m01-start/l01-one", 601)   # second voice too long
            with self.assertRaises(SystemExit) as result:
                self._build(root, check_only=True)
            self.assertEqual(result.exception.code, 2)

    def test_johns_freshness_hash_is_the_pre_v4_formula_and_new_voices_hash_their_settings(self):
        import hashlib
        john, nova = self.VOICES["voices"][0 + 1], self.VOICES["voices"][0]
        segs = build.tts.speech_segments("# Title\n\nIn 1453 the city fell.\n")
        legacy = hashlib.sha256(json.dumps(["en_US-john-medium", 1.15, segs]).encode()).hexdigest()
        self.assertEqual(build.tts.text_hash(john, segs), legacy)
        faster = dict(nova, settings={"speed": 1.1})
        self.assertNotEqual(build.tts.text_hash(nova, segs), build.tts.text_hash(faster, segs))
        self.assertNotEqual(build.tts.text_hash(nova, segs), legacy)

    def test_live_data_preserves_unchanged_recordings_and_drops_edited_ones(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            root = Path(folder)
            self._site(root)
            k = "example/m01-start/"
            self._record(root, "nova", k + "l01-one", 300)
            self._record(root, "john", k + "l01-one", 420)
            self._record(root, "nova", k + "l02-two", 310)
            self._build(root)
            live_data = root / "live-data"
            shutil.copytree(root / "dist" / "data", live_data)
            # Clear local audio masters (simulating cloud/split-host build) and edit lesson 2
            shutil.rmtree(root / "audio")
            (root / "audio").mkdir()
            l2 = root / "content/example/lessons/m01-start/l02-two.md"
            l2.write_text(l2.read_text() + "\nExtra sentence makes live audio stale.\n", encoding="utf-8")
            self._record(root, "nova", k + "l03-three", 250)
            with patch.object(build, "CONTENT", str(root / "content")), \
                    patch.object(build, "DIST", str(root / "dist")), \
                    patch.object(build.tts, "AUDIO_ROOT", str(root / "audio")), \
                    patch.object(build.tts, "VOICES_FILE", str(root / "voices.json")):
                build.build(check_only=False, with_web=False, live_data=str(live_data))
            dist = root / "dist"
            one = json.loads((dist / "data/lessons" / (k + "l01-one.json")).read_text())
            two = json.loads((dist / "data/lessons" / (k + "l02-two.json")).read_text())
            three = json.loads((dist / "data/lessons" / (k + "l03-three.json")).read_text())
            self.assertEqual([n["id"] for n in one["narrations"]], ["nova", "john"], "unchanged lesson preserves live narrations")
            self.assertEqual(two["narrations"], [], "edited lesson drops stale live narration")
            self.assertEqual([n["id"] for n in three["narrations"]], ["nova"], "newly narrated local lesson is published")
            self.assertTrue((dist / f"audio/v/nova/{k}l03-three.mp3").exists())
            self.assertFalse((dist / f"audio/v/nova/{k}l01-one.mp3").exists(), "preserved external audio is not duplicated locally")

    def test_coverage_floor_is_per_level_so_upper_division_keeps_entry_level_voices(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            root = Path(folder)
            self._site(root)
            # Add an available upper-division level node with 2 lessons
            sp = root / "content/example/subject.json"
            subj = json.loads(sp.read_text())
            subj["modules"].append({
                "id": "m81-upper-division", "title": "Upper Division", "level": "advanced", "status": "available",
                "summary": "Advanced topics.",
                "modules": [{"id": "m01-adv", "title": "Advanced One", "summary": "Adv",
                             "lessons": [{"id": "l01-a", "title": "Adv A", "summary": "s"},
                                         {"id": "l02-b", "title": "Adv B", "summary": "s"}]}],
            })
            sp.write_text(json.dumps(subj))
            ud_dir = root / "content/example/lessons/m81-upper-division/m01-adv"
            ud_dir.mkdir(parents=True)
            body = (root / "content/example/lessons/m01-start/l01-one.md").read_text().split("\n", 1)[1]
            for lid, title in (("l01-a", "Adv A"), ("l02-b", "Adv B")):
                (ud_dir / f"{lid}.md").write_text(f"# {title}\n{body}")
            reg = json.loads(json.dumps(self.VOICES))
            reg["voices"][0]["minSubjectCoverage"] = 0.95
            reg["voices"][1]["status"] = "active"
            reg["voices"][1]["minSubjectCoverage"] = 0.95
            (root / "voices.json").write_text(json.dumps(reg))
            # Entry level has both nova and john; upper division has only nova
            for lid in ("l01-one", "l02-two", "l03-three", "l04-four"):
                self._record(root, "nova", f"example/m01-start/{lid}", 300)
                self._record(root, "john", f"example/m01-start/{lid}", 320)
            for lid in ("l01-a", "l02-b"):
                self._record(root, "nova", f"example/m81-upper-division/m01-adv/{lid}", 300)
            self._build(root)
            dist = root / "dist"
            intro = json.loads((dist / "data/lessons/example/m01-start/l01-one.json").read_text())
            adv = json.loads((dist / "data/lessons/example/m81-upper-division/m01-adv/l01-a.json").read_text())
            self.assertEqual([n["id"] for n in intro["narrations"]], ["nova", "john"],
                             "entry-level keeps both voices even when upper division has only nova")
            self.assertEqual([n["id"] for n in adv["narrations"]], ["nova"],
                             "upper-division publishes nova cleanly")

    def test_the_registry_refuses_duplicate_ids_tags_and_site_folders(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        a = dict(id="a", engine="e", model="m1", status="active", name="A")
        for bad in (dict(a), dict(a, id="b"), dict(a, id="b", model="m2", sitePrefix="audio/v/a/"),
                    dict(a, id="B", model="m2"), dict(a, id="b", model="m2", status="published"),
                    dict(a, id="b", model="m2", sitePrefix="/audio/x/")):
            with tempfile.TemporaryDirectory(dir=scratch) as folder, self.subTest(bad=bad):
                path = Path(folder) / "voices.json"
                path.write_text(json.dumps({"version": 1, "voices": [a, bad]}))
                with self.assertRaises(SystemExit):
                    build.tts.load_voices(str(path))


if __name__ == "__main__":
    unittest.main()
