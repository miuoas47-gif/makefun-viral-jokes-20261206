#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Runs with no arguments, exits 0, and writes exactly one joke line to
$MAKEFUN_OUTPUT_DIR/entry.txt. Fully deterministic: the same line every run.
"""

import os
import sys

JOKE = (
    "I asked my AI if it was sure, and it apologized for being wrong, "
    "then repeated the wrong answer with better formatting."
)

MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = JOKE.strip()
    if "\n" in line or len(line) > MAX_CHARS:
        print("joke must be one line of at most 280 characters", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
