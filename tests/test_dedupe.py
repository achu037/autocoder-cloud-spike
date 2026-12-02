"""Tests for spike.dedupe (CAP-19, C-02)."""

import contextlib
import io
import unittest

from spike import dedupe


class DedupeTests(unittest.TestCase):
    def test_drops_repeats(self):
        self.assertEqual(dedupe.dedupe_words("a b a c b"), "a b c")

    def test_empty_text_is_empty(self):
        self.assertEqual(dedupe.dedupe_words(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = dedupe.main(["a b a c b"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "a b c\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = dedupe.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.dedupe <text>\n")

    def test_main_annotations_are_not_evaluated_at_import(self):
        self.assertEqual(dedupe.main.__annotations__["argv"], "list[str] | None")


if __name__ == "__main__":
    unittest.main()
