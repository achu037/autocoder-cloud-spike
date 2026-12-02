"""spike.uniquechars — print how many distinct characters a string has (CAP-31)."""

from __future__ import annotations

import sys


def count_unique_chars(text: str) -> int:
    """Return the number of distinct characters (code points) in `text`.

    Pure and total: any string is accepted, `""` gives 0, nothing is raised.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `count_unique_chars`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `count_unique_chars(argv[0])` and a newline to
    stdout and returns 0. Without one, prints exactly
    `usage: python3 -m spike.uniquechars <text>` to stderr and returns 2.
    Raises nothing.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
