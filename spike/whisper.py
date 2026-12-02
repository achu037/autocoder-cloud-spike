"""spike.whisper — print a string lower-cased (CAP-8)."""

from __future__ import annotations

import sys


def whisper(text: str) -> str:
    """Return `text` lower-cased.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    ...


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `whisper`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `whisper(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.whisper <text>` to stderr and returns 2.
    Raises nothing.
    """
    ...


if __name__ == "__main__":
    raise SystemExit(main())
