"""CAP-28: trim trailing whitespace from a file's lines from the command line (C-02)."""

from __future__ import annotations  # `list[str] | None` must import below Python 3.10

import sys


def trim_lines(text: str) -> str:  # C-02
    """Return each line of `text.splitlines()` without trailing whitespace, joined with "\\n".

    Pure; accepts any string and cannot fail.
    """
    return "\n".join(line.rstrip() for line in text.splitlines())


def main(argv: list[str] | None = None) -> int:  # C-02
    """Print the trimmed text of the file named by the one argument; return the exit code.

    `argv` of None means `sys.argv[1:]`. With a file path, prints
    `trim_lines` of the file's UTF-8 text and a newline to stdout, returns 0.
    With no argument, prints the usage line to stderr and returns 2; when the
    file cannot be read, prints the OSError's message to stderr and returns 1.
    Nothing propagates.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.trimlines <file>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(trim_lines(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
