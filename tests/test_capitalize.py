"""Tests for spike.capitalize (CAP-33, C-02)."""

import contextlib
import io
import unittest

from spike import capitalize


class CapitalizeTests(unittest.TestCase):
    def test_capitalizes_first_and_lowers_rest(self):
        self.assertEqual(capitalize.capitalize("hELLO wORLD"), "Hello world")

    def test_empty_text_stays_empty(self):
        self.assertEqual(capitalize.capitalize(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = capitalize.main(["hELLO wORLD"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "Hello world\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = capitalize.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.capitalize <text>\n")


if __name__ == "__main__":
    unittest.main()
