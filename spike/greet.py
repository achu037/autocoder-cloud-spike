"""CAP-1: greet someone by name, as a function and as `python3 -m spike.greet <name>`."""

import sys


def greet(name: str) -> str:
    """Return the greeting for `name`: exactly `Hello, <name>!`.

    Pure; accepts any string, so it cannot fail.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `greet`; returns the process exit code.

    `argv` is the argument list without the program name; `None` means
    `sys.argv[1:]`. With an argument, prints `greet(argv[0])` and a newline to
    stdout and returns 0. With none, prints exactly
    `usage: python3 -m spike.greet <name>` to stderr and returns 2. Nothing
    is raised.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
