"""spike.rot13 — print a string rot13'd (CAP-14)."""

from __future__ import annotations

import codecs
import sys


def rot13(text: str) -> str:
    """Return `text` with each ASCII letter rotated 13 places.

    Pure and total: any string is accepted, nothing is raised.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `rot13`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `rot13(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.rot13 <text>` to stderr and returns 2.
    Raises nothing.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
