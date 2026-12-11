#!/usr/bin/env python3
"""Exit 1 after N calls or N seconds. State sits in cap-state.txt."""
import sys
import time
from pathlib import Path

STATE = Path("cap-state.txt")


def read_state():
    if not STATE.is_file():
        return 0, time.time()
    count_s, started_s = STATE.read_text(encoding="utf-8").split()
    return int(count_s), float(started_s)


def main(argv):
    calls, seconds = None, None
    i = 1
    while i < len(argv):
        if argv[i] == "--calls" and i + 1 < len(argv):
            calls = int(argv[i + 1])
            i += 2
        elif argv[i] == "--seconds" and i + 1 < len(argv):
            seconds = float(argv[i + 1])
            i += 2
        else:
            print("usage: python cap.py --calls N [--seconds N]", file=sys.stderr)
            return 2
    if calls is None:
        print("usage: python cap.py --calls N [--seconds N]", file=sys.stderr)
        return 2
    count, started = read_state()
    count += 1
    STATE.write_text(str(count) + " " + str(started) + "\n", encoding="utf-8")
    elapsed = time.time() - started
    if count > calls or (seconds is not None and elapsed > seconds):
        print("cap: stop count=%d elapsed=%.1f" % (count, elapsed), file=sys.stderr)
        return 1
    print("cap: ok count=%d" % count)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
