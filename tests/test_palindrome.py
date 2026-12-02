"""Tests for spike.palindrome (CAP-12, C-02)."""

import contextlib
import io
import unittest

from spike import palindrome


class PalindromeTests(unittest.TestCase):
    def test_detects_palindrome(self):
        self.assertTrue(palindrome.is_palindrome("level"))

    def test_rejects_non_palindrome(self):
        self.assertFalse(palindrome.is_palindrome("Level"))

    def test_empty_text_is_a_palindrome(self):
        self.assertTrue(palindrome.is_palindrome(""))

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = palindrome.main(["level"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "yes\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_prints_no_for_non_palindrome(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = palindrome.main(["Level"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "no\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = palindrome.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.palindrome <text>\n")


if __name__ == "__main__":
    unittest.main()
