import contextlib
import io
import unittest

from spike import greet


class GreetTests(unittest.TestCase):
    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = greet.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_greets_by_name(self):
        self.assertEqual(greet.greet("Ada"), "Hello, Ada!")

    def test_main_prints_greeting_and_returns_0(self):
        self.assertEqual(self.run_main(["Ada"]), (0, "Hello, Ada!\n", ""))

    def test_main_annotations_are_not_evaluated_at_import(self):
        # `list[str] | None` raises TypeError at import on Python 3.9 unless
        # annotations are postponed (PR #5 review of 1c6cea8).
        self.assertEqual(greet.main.__annotations__["argv"], "list[str] | None")

    def test_main_without_argument_prints_usage_and_returns_2(self):
        self.assertEqual(
            self.run_main([]), (2, "", "usage: python3 -m spike.greet <name>\n")
        )


if __name__ == "__main__":
    unittest.main()
