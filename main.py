#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — one funny single-line remark from a
judgmental self-checkout machine (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 96 characters, no
trailing newline).
"""

import os

ENTRY = "You scanned the wine, the flowers, and the ring. I have seen the receipt. The receipt says 'no'."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
