"""Tests for spike.lastword (CAP-32, C-02)."""

import contextlib
import io
import unittest

from spike import lastword


class LastwordTests(unittest.TestCase):
    def test_returns_last_word(self):
        self.assertEqual(lastword.last_word("the quick brown fox"), "fox")

    def test_whitespace_only_returns_empty(self):
        self.assertEqual(lastword.last_word("   "), "")

    def test_empty_text_returns_empty(self):
        self.assertEqual(lastword.last_word(""), "")

    def test_trailing_whitespace_is_ignored(self):
        self.assertEqual(lastword.last_word("a b \n"), "b")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = lastword.main(["the quick brown fox"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "fox\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = lastword.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.lastword <text>\n")


if __name__ == "__main__":
    unittest.main()
