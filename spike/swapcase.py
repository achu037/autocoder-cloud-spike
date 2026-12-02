"""spike.swapcase — print a string with its letter case swapped (CAP-10)."""

from __future__ import annotations

import sys


def swap_case(text: str) -> str:
    """Return `text` with upper-case letters lowered and lower-case ones raised.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    return text.swapcase()


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `swap_case`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `swap_case(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.swapcase <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.swapcase <text>", file=sys.stderr)
        return 2
    print(swap_case(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
