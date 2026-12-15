# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Upper-division and master's level paths: tree walk, hiding planned levels, prompts and job order."""
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build
import tts
import write_lessons
from levels import ADVANCED, INTRO, drop_planned, leaf_groups


def lesson(n):
    return dict(id=f"l01-{n}", title=n.title(), summary=f"About {n}.")


def subject(status="planned"):
    node = dict(id="m81-upper-division", title="Upper Division", summary="Deeper.", level=ADVANCED,
                modules=[dict(id="m01-deeper", title="Deeper", summary="More.", lessons=[lesson("deeper")])])
    if status:
        node["status"] = status
    return dict(id="example", title="Example", tagline="A subject.", description="A path.", category="Science",
                color="#123456",
                modules=[dict(id="m01-basics", title="Basics", summary="Start.", lessons=[lesson("basics")]), node])


class LevelTreeTests(unittest.TestCase):
    def test_walk_reaches_nested_modules_in_order_and_carries_the_level(self):
        self.assertEqual([(p, level) for p, _m, level in leaf_groups(subject())],
                         [(["m01-basics"], INTRO), (["m81-upper-division", "m01-deeper"], ADVANCED)])

    def test_drop_planned_removes_only_planned_nodes(self):
        for status, kept in (("planned", 1), ("available", 2), (None, 2)):
            tree = subject(status)
            drop_planned(tree)
            self.assertEqual(len(tree["modules"]), kept, status)

    def test_writer_uses_level_audience_and_context_from_the_same_level(self):
        s = write_lessons.index_subject(subject())
        spec = dict(title="Example", guidance="None.")
        key, _les, path, level, fmt = write_lessons.lesson_context("example", spec, s, 1, 0)
        self.assertEqual(key, "example/m81-upper-division/m01-deeper/l01-deeper")
        self.assertTrue(path.endswith(os.path.join("lessons", "m81-upper-division", "m01-deeper", "l01-deeper.md")))
        self.assertEqual((level, fmt["mi"], fmt["mn"]), (ADVANCED, 1, 1))
        self.assertIn("upper-division", fmt["rules"])
        self.assertIn("Basics", fmt["rules"])  # told what was already studied
        self.assertTrue(fmt["prev"].startswith("(none"))
        self.assertEqual(write_lessons.lesson_context("example", spec, s, 0, 0)[4]["rules"],
                         write_lessons.COMMON_RULES)


class LevelBuildTests(unittest.TestCase):
    def built(self, status):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        folder = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        content, tree = root / "content", subject(status)
        (content / "example").mkdir(parents=True)
        (content / "catalog.json").write_text(json.dumps(dict(version=1, subjects=[
            dict(id="example", title="Example", tagline="A subject.", category="Science", status="available")])))
        (content / "example/subject.json").write_text(json.dumps(tree))
        for rel, title in (("m01-basics/l01-basics", "Basics"),
                           ("m81-upper-division/m01-deeper/l01-deeper", "Deeper")):
            md = content / "example/lessons" / (rel + ".md")
            md.parent.mkdir(parents=True, exist_ok=True)
            md.write_text(f"# {title}\n\n" + "concept " * 600)
        with patch.object(build, "CONTENT", str(content)), patch.object(build, "DIST", str(root / "dist")), \
             contextlib.redirect_stdout(io.StringIO()):
            build.build(with_web=False)
        with patch.object(tts, "CONTENT", str(content)):
            keys = [k for k, _md, _t in tts.lessons_in("example")]
        data = root / "dist/data"
        return (json.loads((data / "subjects/example.json").read_text()),
                json.loads((data / "catalog.json").read_text())["subjects"][0],
                json.loads((data / "search.json").read_text())["entries"], data, keys)

    def test_planned_level_is_left_out_of_the_site_but_still_narratable(self):
        subj, cat, search, data, keys = self.built("planned")
        self.assertEqual([m["id"] for m in subj["modules"]], ["m01-basics"])
        self.assertEqual((cat["lessonCount"], cat["moduleCount"]), (1, 1))
        self.assertFalse(any("upper-division" in e["key"] for e in search))
        self.assertFalse((data / "lessons/example/m81-upper-division").exists())
        self.assertEqual(len(keys), 2)

    def test_published_level_appears_nested_with_permanent_keys(self):
        subj, cat, search, data, _keys = self.built("available")
        self.assertEqual(cat["lessonCount"], 2)
        key = "example/m81-upper-division/m01-deeper/l01-deeper"
        self.assertIn(key, [e["key"] for e in search])
        self.assertTrue((data / "lessons" / (key + ".json")).exists())


if __name__ == "__main__":
    unittest.main()
