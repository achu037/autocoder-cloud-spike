"""Tests for spike.initials (CAP-13, C-02)."""

import contextlib
import io
import unittest

from spike import initials


class InitialsTests(unittest.TestCase):
    def test_joins_initials(self):
        self.assertEqual(initials.initials("ada byron lovelace"), "ABL")

    def test_no_words_is_empty(self):
        self.assertEqual(initials.initials("   "), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = initials.main(["ada byron lovelace"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "ABL\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = initials.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.initials <text>\n")


if __name__ == "__main__":
    unittest.main()
