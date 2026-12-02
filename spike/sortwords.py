"""spike.sortwords — print the words of a string in sorted order (CAP-15)."""

from __future__ import annotations

import sys


def sort_words(text: str) -> str:
    """Return the whitespace-separated words of `text`, sorted, joined by one space.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    return " ".join(sorted(text.split()))


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `sort_words`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `sort_words(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.sortwords <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.sortwords <text>", file=sys.stderr)
        return 2
    print(sort_words(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
