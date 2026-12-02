"""Tests for spike.whisper (CAP-8, C-02)."""

import contextlib
import io
import unittest

from spike import whisper


class WhisperTests(unittest.TestCase):
    def test_lowers_text(self):
        self.assertEqual(whisper.whisper("Hello World"), "hello world")

    def test_empty_text_is_empty(self):
        self.assertEqual(whisper.whisper(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = whisper.main(["Hello World"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "hello world\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = whisper.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.whisper <text>\n")


if __name__ == "__main__":
    unittest.main()
