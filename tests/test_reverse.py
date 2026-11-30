"""Tests for spike.reverse (CAP-3, C-02)."""

import contextlib
import io
import unittest

from spike import reverse


class ReverseTests(unittest.TestCase):
    def test_reverses_characters(self):
        self.assertEqual(reverse.reverse_text("abc"), "cba")

    def test_empty_text_reverses_to_empty(self):
        self.assertEqual(reverse.reverse_text(""), "")

    def test_main_prints_reversed_text_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = reverse.main(["abc"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "cba\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = reverse.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.reverse <text>\n")

    def test_main_annotations_are_not_evaluated_at_import(self):
        # PEP 604 `list[str] | None` raises TypeError when evaluated on Python 3.9;
        # deferred (string) annotations let the module import there too.
        self.assertEqual(reverse.main.__annotations__["argv"], "list[str] | None")


if __name__ == "__main__":
    unittest.main()
