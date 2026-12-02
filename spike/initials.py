"""spike.initials — print the initials of a string (CAP-13)."""

from __future__ import annotations

import sys


def initials(text: str) -> str:
    """Return the upper-cased first character of each whitespace-separated word.

    Pure and total: any string is accepted, a string with no words gives `""`,
    nothing is raised.
    """
    ...


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `initials`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `initials(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.initials <text>` to stderr and returns 2.
    Raises nothing.
    """
    ...


if __name__ == "__main__":
    raise SystemExit(main())
