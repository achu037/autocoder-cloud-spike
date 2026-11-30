"""Tests for spike.shout (CAP-4, C-02)."""

import contextlib
import io
import unittest

from spike import shout as shout_module


class ShoutTests(unittest.TestCase):
    def test_upper_cases_text(self):
        self.assertEqual(shout_module.shout("hello, Ada"), "HELLO, ADA")

    def test_empty_text_stays_empty(self):
        self.assertEqual(shout_module.shout(""), "")

    def test_main_prints_shouted_text_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = shout_module.main(["hello"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "HELLO\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = shout_module.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.shout <text>\n")


if __name__ == "__main__":
    unittest.main()
