"""spike.lastword — print the last word of a string (CAP-32)."""

from __future__ import annotations

import sys


def last_word(text: str) -> str:
    """Return the last whitespace-separated word of `text`, or `""` if it has none.

    Pure and total: any string is accepted, nothing is raised.
    """
    words = text.split()
    return words[-1] if words else ""


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `last_word`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `last_word(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.lastword <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.lastword <text>", file=sys.stderr)
        return 2
    print(last_word(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
