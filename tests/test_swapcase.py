"""Tests for spike.swapcase (CAP-10, C-02)."""

import contextlib
import io
import unittest

from spike import swapcase


class SwapcaseTests(unittest.TestCase):
    def test_swaps_case(self):
        self.assertEqual(swapcase.swap_case("Hello"), "hELLO")

    def test_empty_text_is_empty(self):
        self.assertEqual(swapcase.swap_case(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = swapcase.main(["Hello"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "hELLO\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = swapcase.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.swapcase <text>\n")


if __name__ == "__main__":
    unittest.main()
