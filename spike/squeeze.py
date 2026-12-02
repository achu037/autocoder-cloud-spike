"""spike.squeeze — print a string with its whitespace squeezed (CAP-30)."""

from __future__ import annotations

import sys


def squeeze_spaces(text: str) -> str:
    """Return `text` with every run of whitespace collapsed to one space and the ends trimmed.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    return " ".join(text.split())


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `squeeze_spaces`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `squeeze_spaces(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.squeeze <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.squeeze <text>", file=sys.stderr)
        return 2
    print(squeeze_spaces(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
