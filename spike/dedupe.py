"""spike.dedupe — drop repeated words from a string (CAP-19)."""

from __future__ import annotations

import sys


def dedupe_words(text: str) -> str:
    """Return the words of `text` with every later exact repeat dropped.

    Words are the whitespace-separated pieces of `text`; first occurrences are
    kept in order and the result is space-joined. Pure and total: any string is
    accepted, `""` gives `""`, nothing is raised.
    """
    return " ".join(dict.fromkeys(text.split()))


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `dedupe_words`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `dedupe_words(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.dedupe <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.dedupe <text>", file=sys.stderr)
        return 2
    print(dedupe_words(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
