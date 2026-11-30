"""CAP-6: count the characters in a file from the command line."""

import sys


def count_chars(text: str) -> int:
    """Return the number of characters (code points) in `text`.

    Pure; accepts any string and cannot fail. The empty string has 0
    characters, and a newline counts as one.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """Command-line face of `count_chars`: `python3 -m spike.charcount <file>`.

    `argv` is the argument list without the program name; None means
    `sys.argv[1:]`. With a file path, reads that file as UTF-8, prints its
    character count and a newline to stdout and returns 0. With no argument,
    prints the usage line to stderr and returns 2. When the file cannot be
    read, prints the `OSError`'s message to stderr and returns 1. Nothing
    propagates.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
