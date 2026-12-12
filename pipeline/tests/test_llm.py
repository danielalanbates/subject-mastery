# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""The Antigravity provider: quota parsing, the quota floor, and the permission lock. No network, no real CLI."""
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm  # noqa: E402

USAGE = ("Gemini Models\tWeekly Limit Remaining\t0%\t2026-12-13T02:57:28Z\n"
         "Gemini Models\tFive Hour Limit Remaining\tdisabled\t\n"
         "Claude and GPT models\tWeekly Limit Remaining\t{week}%\t2026-12-19T03:18:01Z\n"
         "Claude and GPT models\tFive Hour Limit Remaining\t{five}%\t2026-12-12T08:18:01Z\n")


def run(week, five, calls):
    def fake(cmd, **kw):
        calls.append(cmd)
        out = USAGE.format(week=week, five=five) if cmd[1] == "usage" else "answer"
        return mock.Mock(returncode=0, stdout=out, stderr="")
    return fake


class Agy(unittest.TestCase):
    def call(self, week, five):
        calls = []
        llm._agy_quota = (0.0, False)
        with mock.patch.object(llm.subprocess, "run", run(week, five, calls)), \
                mock.patch.object(llm.os.path, "exists", return_value=True), \
                mock.patch.object(llm.os, "makedirs"), mock.patch.object(llm, "_log"):
            return llm._call_agy("m", "sys", "prompt", 100, 0.2, 5, False), calls

    def test_parse(self):
        self.assertEqual(llm.parse_agy_usage(USAGE.format(week=80, five=40)), {"Weekly": 80.0, "Five Hour": 40.0})
        self.assertEqual(llm.parse_agy_usage("nonsense"), {})

    def test_call_is_locked(self):
        (text, _), calls = self.call(100, 99)
        self.assertEqual(text, "answer")
        cmd = calls[-1]
        self.assertIn("--sandbox", cmd)
        self.assertNotIn("--dangerously-skip-permissions", cmd)
        lock = json.loads(cmd[cmd.index("--settings") + 1])
        self.assertEqual(lock["toolPermission"], "strict")
        self.assertEqual(lock["permissions"]["allow"], [])

    def test_floor(self):
        for week, five in ((49, 99), (100, 14)):
            with self.assertRaises(llm.LLMError) as e:
                self.call(week, five)
            self.assertEqual(llm._retry_seconds(e.exception)[0], "cooldown")


if __name__ == "__main__":
    unittest.main()
