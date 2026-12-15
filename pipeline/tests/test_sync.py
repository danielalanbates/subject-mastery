# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Content sync never overwrites a newer destination file with an older copy."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sync_content import decide


class DecideTests(unittest.TestCase):
    def test_three_way_rules(self):
        self.assertEqual(decide("new", None, None, False), "copy")     # new file
        self.assertEqual(decide("new", "old", "old", False), "copy")   # only the source changed
        self.assertEqual(decide("old", "new", "old", False), "keep")   # only the destination changed
        self.assertEqual(decide("mine", "theirs", "old", False), "clash")
        self.assertEqual(decide("mine", "theirs", None, False), "clash")
        self.assertEqual(decide("mine", "theirs", None, True), "copy")  # first sync: source wins, as before


if __name__ == "__main__":
    unittest.main()
