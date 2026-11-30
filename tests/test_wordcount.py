"""Tests for `spike.wordcount` (CAP-2, C-02): the pure function and the CLI via `main([...])`."""

import contextlib
import io
import os
import tempfile
import unittest

from spike.wordcount import count_words, main


class WordcountTests(unittest.TestCase):
    def test_counts_whitespace_separated_words(self):
        self.assertEqual(count_words("a b  c\n d"), 4)

    def test_empty_text_counts_zero(self):
        self.assertEqual(count_words(""), 0)

    def test_main_prints_count_for_file_and_returns_0(self):
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as handle:
            handle.write("one two three")
        self.addCleanup(os.unlink, handle.name)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main([handle.name])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "3\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main([])
        self.assertEqual(code, 2)
        self.assertEqual(err.getvalue().strip(), "usage: python3 -m spike.wordcount <file>")
        self.assertEqual(out.getvalue(), "")

    def test_main_with_unreadable_file_prints_error_and_returns_1(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "missing.txt")
            try:
                open(path, encoding="utf-8")
            except OSError as exc:
                expected = str(exc)
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = main([path])
        self.assertEqual(code, 1)
        self.assertEqual(err.getvalue().strip(), expected)
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
