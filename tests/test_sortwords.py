"""Tests for spike.sortwords (CAP-15, C-02)."""

import contextlib
import io
import unittest

from spike import sortwords


class SortwordsTests(unittest.TestCase):
    def test_sorts_words(self):
        self.assertEqual(sortwords.sort_words("pear apple fig"), "apple fig pear")

    def test_empty_text_is_empty(self):
        self.assertEqual(sortwords.sort_words(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sortwords.main(["pear apple fig"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "apple fig pear\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sortwords.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.sortwords <text>\n")


if __name__ == "__main__":
    unittest.main()
