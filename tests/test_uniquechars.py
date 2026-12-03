"""Tests for spike.uniquechars (CAP-31, C-02)."""

import contextlib
import io
import unittest

from spike import uniquechars


class UniquecharsTests(unittest.TestCase):
    def test_counts_distinct_characters(self):
        self.assertEqual(uniquechars.count_unique_chars("hello"), 4)

    def test_empty_text_counts_zero(self):
        self.assertEqual(uniquechars.count_unique_chars(""), 0)

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = uniquechars.main(["hello"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "4\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = uniquechars.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.uniquechars <text>\n")


if __name__ == "__main__":
    unittest.main()
