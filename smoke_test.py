"""Run with python3 smoke_test.py. No external dependencies are required."""

import unittest


class SmokeTest(unittest.TestCase):
    def test_top_two(self):
        scores = {"a": 0.2, "b": 0.9, "c": 0.5}
        ranked = sorted(scores, key=scores.get, reverse=True)
        self.assertEqual(ranked[:2], ["b", "c"])


if __name__ == "__main__":
    unittest.main()
