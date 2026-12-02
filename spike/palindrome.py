"""spike.palindrome — say whether a string is a palindrome (CAP-12)."""

from __future__ import annotations

import sys


def is_palindrome(text: str) -> bool:
    """Return True when `text` reads the same reversed, character for character.

    Exact code points: no case folding, no stripping. Pure and total: any
    string is accepted (`""` is a palindrome), nothing is raised.
    """
    return text == text[::-1]


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `is_palindrome`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `yes` or `no` for `is_palindrome(argv[0])` and a
    newline to stdout and returns 0. Without one, prints exactly
    `usage: python3 -m spike.palindrome <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.palindrome <text>", file=sys.stderr)
        return 2
    print("yes" if is_palindrome(argv[0]) else "no")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
