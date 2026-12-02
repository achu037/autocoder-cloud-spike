"""Tests for spike.vowels (CAP-11, C-02)."""

import contextlib
import io
import unittest

from spike import vowels


class VowelsTests(unittest.TestCase):
    def test_counts_vowels(self):
        self.assertEqual(vowels.count_vowels("Audio"), 4)

    def test_no_vowels_counts_zero(self):
        self.assertEqual(vowels.count_vowels("rhythm"), 0)

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = vowels.main(["Audio"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "4\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = vowels.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.vowels <text>\n")


if __name__ == "__main__":
    unittest.main()
