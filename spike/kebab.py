"""spike.kebab — print a string kebab-cased (CAP-17)."""

from __future__ import annotations

import sys


def kebab_case(text: str) -> str:
    """Return `text` lower-cased with its whitespace-separated words joined by `-`.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    return "-".join(text.lower().split())


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `kebab_case`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `kebab_case(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.kebab <text>` to stderr and returns 2.
    Raises nothing.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.kebab <text>", file=sys.stderr)
        return 2
    print(kebab_case(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
