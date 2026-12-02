"""Tests for spike.snake (CAP-16, C-02)."""

import contextlib
import io
import unittest

from spike import snake


class SnakeTests(unittest.TestCase):
    def test_joins_with_underscores(self):
        self.assertEqual(snake.snake_case("Hello Big World"), "hello_big_world")

    def test_empty_text_is_empty(self):
        self.assertEqual(snake.snake_case(""), "")

    def test_main_prints_result_and_returns_0(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = snake.main(["Hello Big World"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "hello_big_world\n")
        self.assertEqual(err.getvalue(), "")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = snake.main([])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue(), "usage: python3 -m spike.snake <text>\n")


if __name__ == "__main__":
    unittest.main()
