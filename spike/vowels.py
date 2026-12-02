"""spike.vowels — count the vowels in a string (CAP-11)."""

from __future__ import annotations

import sys


def count_vowels(text: str) -> int:
    """Return how many characters of `text` are in `aeiouAEIOU`.

    Pure and total: any string is accepted, `""` gives 0, nothing is raised.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `count_vowels`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `count_vowels(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.vowels <text>` to stderr and returns 2.
    Raises nothing.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
