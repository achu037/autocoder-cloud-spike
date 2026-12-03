"""spike.capitalize — print a string capitalized (CAP-33)."""

from __future__ import annotations

import sys


def capitalize(text: str) -> str:
    """Return `text` with its first character upper-cased and the rest lower-cased.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `capitalize`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `capitalize(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.capitalize <text>` to stderr and returns 2.
    Raises nothing.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
