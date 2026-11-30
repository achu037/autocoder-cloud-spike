"""spike.reverse — print a string reversed (CAP-3)."""

import sys


def reverse_text(text: str) -> str:
    """Return `text` with its characters (code points) in reverse order.

    Pure and total: any string is accepted, `""` gives `""`, nothing is raised.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `reverse_text`.

    `argv` is the arguments after the module name; `None` means `sys.argv[1:]`.
    With an argument, prints `reverse_text(argv[0])` and a newline to stdout and
    returns 0. Without one, prints exactly
    `usage: python3 -m spike.reverse <text>` to stderr and returns 2.
    Raises nothing.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
