"""Tests for spike.longestline (CAP-26, C-02)."""

import contextlib
import io
import os
import tempfile
import unittest

from spike.longestline import longest_line, main


class LongestlineTests(unittest.TestCase):
    def test_finds_first_longest_line(self):
        self.assertEqual(longest_line("ab\nabcd\nxyzw\n"), "abcd")

    def test_empty_text_is_empty(self):
        self.assertEqual(longest_line(""), "")

    def _run(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_main_prints_result_for_file_and_returns_0(self):
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as handle:
            handle.write("ab\nabcd\nxyzw\n")
        self.addCleanup(os.unlink, handle.name)
        code, out, err = self._run([handle.name])
        self.assertEqual((code, out, err), (0, "abcd\n", ""))

    def test_main_without_argument_prints_usage_and_returns_2(self):
        code, out, err = self._run([])
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertEqual(err, "usage: python3 -m spike.longestline <file>\n")

    def test_main_with_unreadable_file_prints_error_and_returns_1(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "missing.txt")
            try:
                open(path, encoding="utf-8")
            except OSError as exc:
                expected = str(exc)
            code, out, err = self._run([path])
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertEqual(err, expected + "\n")


if __name__ == "__main__":
    unittest.main()
