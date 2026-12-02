"""Tests for spike.kebab (CAP-17, C-02)."""

import contextlib
import io
import unittest

from spike import kebab


class KebabTests(unittest.TestCase):
    def test_joins_with_hyphens(self):
        self.assertEqual(kebab.kebab_case("Hello Big World"), "hello-big-world")

    def test_empty_text_is_empty(self):
        self.assertEqual(kebab.kebab_case(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = kebab.main(["Hello Big World"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "hello-big-world\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = kebab.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.kebab <text>\n")


if __name__ == "__main__":
    unittest.main()
