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
    lines = []
    for beat in range(1, seconds + 1):
        sleep(1.0)
        lines.append(f"beat {beat}")
    return lines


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
    if argv is None:
        argv = sys.argv[1:]
    try:
        seconds = int(argv[0]) if argv else -1
    except ValueError:
        seconds = -1
    if seconds < 0:
        print("usage: python3 -m spike.heartbeat <seconds>", file=sys.stderr)
        return 2
    for line in heartbeat(seconds):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
