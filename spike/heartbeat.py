"""CAP-7: beat once a second from the command line (C-02, D-005)."""

import sys
import time
from collections.abc import Callable


def heartbeat(seconds: int, sleep: Callable[[float], None] = time.sleep) -> list[str]:
    """Return `["beat 1", …, "beat <seconds>"]`, waiting one second before each beat.

    `sleep` is the clock: it is called with `1.0` once before each beat, and
    the default is the real `time.sleep`. A count of 0 or less is `[]`, and
    `sleep` is then never called. Pure given `sleep`; nothing is raised.
    """
    raise NotImplementedError


# C-02
def main(argv: list[str] | None = None) -> int:
    """The command-line face of `heartbeat`.

    `argv` is the argument list, `None` meaning `sys.argv[1:]`. With a first
    argument that is a non-negative integer, runs `heartbeat` on the real
    clock, then prints its lines to stdout, one per line, and returns 0.
    With no argument, or one that `int()` rejects or that is negative, prints
    `usage: python3 -m spike.heartbeat <seconds>` to stderr and returns 2.
    Nothing propagates.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
