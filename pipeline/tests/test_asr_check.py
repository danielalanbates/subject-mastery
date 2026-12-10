# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Regression: the audio check's word normaliser must not crash on a zero ordinal ("0th")."""
import os
import sys
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import asr_check  # noqa: E402


class ZeroOrdinal(unittest.TestCase):
    def test_zero_ordinal_is_spoken_as_zeroth(self):
        self.assertEqual(asr_check.canon('the 0th power'), ['the', 'zeroth', 'power'])

    def test_other_ordinals_unchanged(self):
        self.assertEqual(asr_check.canon('1st and 3rd'), ['first', 'and', 'third'])


if __name__ == '__main__':
    unittest.main()
