"""Tests for spike.digits (CAP-18, C-02)."""

import contextlib
import io
import unittest

from spike import digits as digits_module


class DigitsTests(unittest.TestCase):
    def test_counts_digits(self):
        self.assertEqual(digits_module.count_digits("a1b22c333"), 6)

    def test_no_digits_counts_zero(self):
        self.assertEqual(digits_module.count_digits("abc"), 0)

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = digits_module.main(["a1b22c333"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "6\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = digits_module.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.digits <text>\n")


if __name__ == "__main__":
    unittest.main()
