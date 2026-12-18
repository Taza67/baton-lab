"""Checks the minimal lab test suite runs in CI."""

import unittest
# Inline review probe.


class TestSmoke(unittest.TestCase):
    """Checks the lab has a passing baseline test."""

    def test_smoke(self):
        """Checks the baseline arithmetic assertion."""
        self.assertEqual(1 + 1, 2)


if __name__ == "__main__":
    unittest.main()
