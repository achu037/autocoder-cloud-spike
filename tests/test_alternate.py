"""Tests for spike.alternate (CAP-21, C-02)."""

import contextlib
import io
import unittest

from spike import alternate


class AlternateTests(unittest.TestCase):
    def test_alternates_case(self):
        self.assertEqual(alternate.alternate_case("hello"), "hElLo")

    def test_empty_text_is_empty(self):
        self.assertEqual(alternate.alternate_case(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = alternate.main(["hello"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "hElLo\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = alternate.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.alternate <text>\n")


if __name__ == "__main__":
    unittest.main()
