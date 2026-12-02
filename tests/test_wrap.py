"""Tests for spike.wrap (CAP-29, C-02)."""

import contextlib
import io
import unittest

from spike import wrap

SENTENCE = "the quick brown fox jumps over the lazy dog"
WRAPPED = "the quick brown fox\njumps over the lazy\ndog"


class WrapTests(unittest.TestCase):
    def test_wraps_at_twenty_columns(self):
        self.assertEqual(wrap.wrap(SENTENCE), WRAPPED)

    def test_empty_text_is_empty(self):
        self.assertEqual(wrap.wrap(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = wrap.main([SENTENCE])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), WRAPPED + "\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = wrap.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.wrap <text>\n")


if __name__ == "__main__":
    unittest.main()
