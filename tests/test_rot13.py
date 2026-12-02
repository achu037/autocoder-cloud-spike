"""Tests for spike.rot13 (CAP-14, C-02)."""

import contextlib
import io
import unittest

from spike import rot13


class Rot13Tests(unittest.TestCase):
    def test_rotates_letters(self):
        self.assertEqual(rot13.rot13("Hello"), "Uryyb")

    def test_round_trips(self):
        self.assertEqual(rot13.rot13(rot13.rot13("Hello, World!")), "Hello, World!")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rot13.main(["Hello"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "Uryyb\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rot13.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.rot13 <text>\n")


if __name__ == "__main__":
    unittest.main()
