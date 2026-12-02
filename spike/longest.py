"""spike.longest — print the longest word of a string (CAP-20)."""

from __future__ import annotations

import sys


def longest_word(text: str) -> str:
    """Return the first whitespace-separated word of `text` of greatest length.

    Pure and total: any string is accepted; `""` is returned when `text` has
    no words. Nothing is raised.
    """
    return max(text.split(), key=len, default="")


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `longest_word`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `longest_word(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.longest <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.longest <text>", file=sys.stderr)
        return 2
    print(longest_word(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
