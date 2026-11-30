"""CAP-4: upper-case a string from the command line (C-02)."""

import sys


def shout(text: str) -> str:
    """Return `text` upper-cased; `shout("")` is `""`.

    Pure and total: any string is accepted, nothing is raised.
    """
    return text.upper()


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `shout`.

    `argv` is the argument list, `None` meaning `sys.argv[1:]`. With an
    argument, prints `shout(argv[0])` and a newline to stdout and returns 0.
    Without one, prints `usage: python3 -m spike.shout <text>` to stderr and
    returns 2. Nothing propagates.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.shout <text>", file=sys.stderr)
        return 2
    print(shout(argv[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
