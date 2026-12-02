"""spike.alternate — alternate the case of a string (CAP-21)."""

from __future__ import annotations

import sys


def alternate_case(text: str) -> str:
    """Return `text` with even-index characters lower-cased and odd-index upper-cased.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    return "".join(c.upper() if i % 2 else c.lower() for i, c in enumerate(text))


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `alternate_case`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `alternate_case(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.alternate <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.alternate <text>", file=sys.stderr)
        return 2
    print(alternate_case(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
