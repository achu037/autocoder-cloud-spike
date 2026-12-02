"""CAP-18: count the digits in a string from the command line (C-02)."""

import sys


def count_digits(text: str) -> int:
    """Return how many characters of `text` satisfy `str.isdigit()`.

    Pure and total: any string is accepted, nothing is raised.
    """
    return sum(1 for ch in text if ch.isdigit())


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `count_digits`.

    `argv` is the argument list, `None` meaning `sys.argv[1:]`. With an
    argument, prints `count_digits(argv[0])` and a newline to stdout and
    returns 0. Without one, prints `usage: python3 -m spike.digits <text>` to
    stderr and returns 2. Nothing propagates.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.digits <text>", file=sys.stderr)
        return 2
    print(count_digits(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
