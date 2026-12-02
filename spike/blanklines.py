"""CAP-23: count the blank lines in a file from the command line (C-02)."""

from __future__ import annotations  # `list[str] | None` must import below Python 3.10

import sys


def count_blank_lines(text: str) -> int:  # C-02
    """Return how many lines of `text.splitlines()` are empty or whitespace only.

    Pure; accepts any string and cannot fail.
    """
    return sum(1 for line in text.splitlines() if not line.strip())


def main(argv: list[str] | None = None) -> int:  # C-02
    """Print the blank-line count of the file named by the one argument; return the exit code.

    `argv` of None means `sys.argv[1:]`. With a file path, prints the count of
    the file's UTF-8 text and a newline to stdout, returns 0. With no argument,
    prints the usage line to stderr and returns 2; when the file cannot be
    read, prints the OSError's message to stderr and returns 1. Nothing propagates.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.blanklines <file>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(count_blank_lines(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
