"""spike.wrap — print a string wrapped at twenty columns (CAP-29)."""

from __future__ import annotations

import sys
import textwrap


def wrap(text: str) -> str:
    """Return `text` wrapped to lines of at most 20 columns, joined by newlines.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    return "\n".join(textwrap.wrap(text, 20))


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `wrap`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `wrap(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.wrap <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.wrap <text>", file=sys.stderr)
        return 2
    print(wrap(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
