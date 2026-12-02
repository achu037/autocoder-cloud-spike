"""Tests for spike.squeeze (CAP-30, C-02)."""

import contextlib
import io
import unittest

from spike import squeeze


class SqueezeTests(unittest.TestCase):
    def test_squeezes_whitespace(self):
        self.assertEqual(squeeze.squeeze_spaces("  a   b \n c "), "a b c")

    def test_empty_text_is_empty(self):
        self.assertEqual(squeeze.squeeze_spaces(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = squeeze.main(["  a   b \n c "])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "a b c\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = squeeze.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.squeeze <text>\n")

    def test_main_annotations_are_not_evaluated_at_import(self):
        self.assertEqual(squeeze.main.__annotations__["argv"], "list[str] | None")


if __name__ == "__main__":
    unittest.main()
