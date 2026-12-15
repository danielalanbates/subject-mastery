# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""The pre-publish review applies only unique, verified, contract-safe edits."""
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
import expert_review
import llm


class ReviewTests(unittest.TestCase):
    def test_edits_must_be_unique_keep_the_title_and_not_break_the_contract(self):
        text = "# Title\n\nThe cat sat. The cat sat. The year was 1800.\n"
        edits = [dict(old="The cat sat.", new="The dog sat."),        # twice: ambiguous
                 dict(old="# Title", new="# Other"),                  # title is permanent
                 dict(old="The year was 1800.", new="x = y."),        # symbols break the contract
                 dict(old="1800", new="1801")]
        out, applied = expert_review.apply_edits(text, edits, "example")
        self.assertEqual([e["new"] for e in applied], ["1801"])
        self.assertIn("The year was 1801.", out)

    def test_only_verifier_accepted_edits_are_written_and_reviewed_lessons_are_skipped(self):
        scratch = Path(os.environ.get("SM_TEST_TMP", "~/Downloads/subject-mastery-build/tmp")).expanduser()
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            md = Path(folder) / "example/lessons/m01-a/l01-b.md"
            md.parent.mkdir(parents=True)
            md.write_text("# B\n\nWater boils at 90 degrees. The sky is blue.\n")
            module = dict(id="m01-a", title="A", lessons=[dict(id="l01-b", title="B")])
            checked = [dict(lesson="l01-b", claims=["boiling point", "sky colour"])]
            answers = [llm.Result('{"edits": []}', "gemini", "rubber-stamp"),   # no proof of reading: not accepted
                       llm.Result(json.dumps(dict(checked=checked, edits=[
                dict(lesson="l01-b", old="90 degrees", new="100 degrees", kind="numeric", why="Wrong."),
                dict(lesson="l01-b", old="is blue", new="is green", kind="factual", why="Wrong.")])),
                "agy", "claude-x"), llm.Result('{"accept": [0]}', "groq", "gpt-oss")]
            spec = dict(title="Example", guidance="None.")
            with patch.object(expert_review, "CONTENT", folder), patch.object(llm, "generate", side_effect=answers), \
                 contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(expert_review.review_module("example", spec, ["m01-a"], module, "intro", False),
                                 (1, 2, 1))
                self.assertEqual(expert_review.review_module("example", spec, ["m01-a"], module, "intro", False),
                                 (0, 0, 0))
            self.assertIn("100 degrees. The sky is blue.", md.read_text())
            record = json.loads((Path(folder) / "example/provenance.json").read_text())
            review = record["lessons"]["example/m01-a/l01-b"]["expert_review"]
            self.assertEqual((review["proposed"], review["applied"]), (2, 1))


if __name__ == "__main__":
    unittest.main()
