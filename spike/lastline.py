"""CAP-25: print the last line of a file from the command line (C-02)."""

from __future__ import annotations  # `list[str] | None` must import below Python 3.10

import sys


def last_line(text: str) -> str:  # C-02
    """Return the last line of `text`, as `str.splitlines` divides it.

    "" when there are no lines; a trailing line break adds none:
    "one\\ntwo\\n" gives "two". Pure; accepts any string and cannot fail.
    """
    lines = text.splitlines()
    return lines[-1] if lines else ""


def main(argv: list[str] | None = None) -> int:  # C-02
    """Print the last line of the file named by the one argument; return the exit code.

    `argv` of None means `sys.argv[1:]`. With a file path, prints
    `last_line` of the file's UTF-8 text and a newline to stdout, returns 0.
    With no argument, prints the usage line to stderr and returns 2; when the
    file cannot be read, prints the OSError's message to stderr and returns 1.
    Nothing propagates.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.lastline <file>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(last_line(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
