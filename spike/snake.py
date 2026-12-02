"""spike.snake — print a string in snake_case (CAP-16)."""

from __future__ import annotations

import sys


def snake_case(text: str) -> str:
    """Return `text` lowercased, split on whitespace and joined with `_`.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    ...


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `snake_case`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `snake_case(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.snake <text>` to stderr and returns 2.
    Raises nothing.
    """
    ...


if __name__ == "__main__":
    raise SystemExit(main())
