"""Tests for spike.longest (CAP-20, C-02)."""

import contextlib
import io
import unittest

from spike import longest


class LongestTests(unittest.TestCase):
    def test_finds_first_longest_word(self):
        self.assertEqual(longest.longest_word("ab cd efg hij"), "efg")

    def test_no_words_is_empty(self):
        self.assertEqual(longest.longest_word(""), "")

    def test_whitespace_only_is_empty(self):
        self.assertEqual(longest.longest_word(" \t\n "), "")

    def test_splits_on_any_whitespace(self):
        self.assertEqual(longest.longest_word("a\tbcd\nef"), "bcd")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = longest.main(["ab cd efg hij"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "efg\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = longest.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.longest <text>\n")


if __name__ == "__main__":
    unittest.main()
