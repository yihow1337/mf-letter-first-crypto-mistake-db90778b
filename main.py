#!/usr/bin/env python3
"""Write the competition artifact: one short letter to a friend.

The letter lives in entry.txt beside this file. It is copied, byte for
byte, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), so
every run writes the same bytes: no clock, no randomness, no network.
"""

import os
import sys

CAP = 700  # gate: UTF-8 text, 1 to CAP characters, not only white space
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def letter():
    """Return the letter, read as UTF-8 with newlines left untranslated."""
    with open(SOURCE, "r", encoding="utf-8", newline="") as fh:
        return fh.read()


def main():
    text = letter()
    n = len(text)
    if not text.strip() or n > CAP:
        print("gate would fail: %d characters" % n, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, n))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
