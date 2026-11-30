import contextlib
import io
import unittest

import spike
from spike import greet

# AD-2-1: the import system bound `greet` on the package; unbind it so `spike` stays as `spike/__init__.py` defines it.
del spike.greet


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

    def test_main_without_argument_prints_usage_and_returns_2(self):
        self.assertEqual(
            self.run_main([]), (2, "", "usage: python3 -m spike.greet <name>\n")
        )


if __name__ == "__main__":
    unittest.main()
