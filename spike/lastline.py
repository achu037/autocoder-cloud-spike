"""CAP-25: print the last line of a file from the command line (C-02)."""

from __future__ import annotations  # `list[str] | None` must import below Python 3.10

import sys


def last_line(text: str) -> str:  # C-02
    """Return the last line of `text`, as `str.splitlines` divides it.

    "" when there are no lines; a trailing line break adds none:
    "one\\ntwo\\n" gives "two". Pure; accepts any string and cannot fail.
    """
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:  # C-02
    """Print the last line of the file named by the one argument; return the exit code.

    `argv` of None means `sys.argv[1:]`. With a file path, prints
    `last_line` of the file's UTF-8 text and a newline to stdout, returns 0.
    With no argument, prints the usage line to stderr and returns 2; when the
    file cannot be read, prints the OSError's message to stderr and returns 1.
    Nothing propagates.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
