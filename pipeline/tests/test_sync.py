# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Content sync never overwrites a newer destination file with an older copy."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync_content
from sync_content import decide


class DecideTests(unittest.TestCase):
    def test_three_way_rules(self):
        self.assertEqual(decide("new", None, None, False), "copy")     # new file
        self.assertEqual(decide("new", "old", "old", False), "copy")   # only the source changed
        self.assertEqual(decide("old", "new", "old", False), "keep")   # only the destination changed
        self.assertEqual(decide("mine", "theirs", "old", False), "clash")
        self.assertEqual(decide("mine", "theirs", None, False), "clash")
        self.assertEqual(decide("mine", "theirs", None, True), "copy")  # first sync: source wins, as before


class ManifestTests(unittest.TestCase):
    def test_manifest_records_what_landed_when_the_source_changes_mid_push(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst, manifest = Path(tmp, "work"), Path(tmp, "repo"), Path(tmp, "manifest.json")
            src.mkdir()
            dst.mkdir()
            (src / "a.json").write_text("old")
            real_copy = sync_content.copy

            def writer_then_copy(s, d, rels, retries=5):
                (src / "a.json").write_text("newer")  # the writer saves between the hash and the copy
                return real_copy(s, d, rels, retries)

            with mock.patch.multiple(sync_content, WORK_CONTENT=str(src), REPO_CONTENT=str(dst),
                                     MANIFEST=str(manifest), copy=writer_then_copy), \
                    mock.patch.object(sys, "argv", ["sync_content.py", "push"]), mock.patch("builtins.print"):
                with self.assertRaises(SystemExit) as done:
                    sync_content.main()
                self.assertEqual(done.exception.code, 0)
                self.assertEqual(sync_content.load_manifest()["a.json"], sync_content._hash(str(dst / "a.json")))


if __name__ == "__main__":
    unittest.main()
