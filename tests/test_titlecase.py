"""Tests for spike.titlecase (CAP-9, C-02)."""

import contextlib
import io
import unittest

from spike import titlecase


class TitlecaseTests(unittest.TestCase):
    def test_title_cases_words(self):
        self.assertEqual(titlecase.title_case("hello big world"), "Hello Big World")

    def test_empty_text_is_empty(self):
        self.assertEqual(titlecase.title_case(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = titlecase.main(["hello big world"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "Hello Big World\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = titlecase.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.titlecase <text>\n")


if __name__ == "__main__":
    unittest.main()
