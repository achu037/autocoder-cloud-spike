"""spike.initials — print the initials of a string (CAP-13)."""

from __future__ import annotations

import sys


def initials(text: str) -> str:
    """Return the upper-cased first character of each whitespace-separated word.

    Pure and total: any string is accepted, a string with no words gives `""`,
    nothing is raised.
    """
    return "".join(word[0] for word in text.split()).upper()


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `initials`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `initials(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.initials <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.initials <text>", file=sys.stderr)
        return 2
    print(initials(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
