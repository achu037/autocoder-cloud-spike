"""CAP-27: hash a file with SHA-256 from the command line (C-02)."""

from __future__ import annotations  # `list[str] | None` must import below Python 3.10

import hashlib
import sys


def sha256_hex(text: str) -> str:  # C-02
    """Return the SHA-256 digest of `text`, UTF-8 encoded, as 64 lowercase hex digits.

    Pure; accepts any string and cannot fail.
    """
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main(argv: list[str] | None = None) -> int:  # C-02
    """Print the SHA-256 of the file named by the one argument; return the exit code.

    `argv` of None means `sys.argv[1:]`. With a file path, prints
    `sha256_hex` of the file's UTF-8 text and a newline to stdout, returns 0.
    With no argument, prints the usage line to stderr and returns 2; when the
    file cannot be read, prints the OSError's message to stderr and returns 1.
    Nothing propagates.
    """
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("usage: python3 -m spike.sha256 <file>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(sha256_hex(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
