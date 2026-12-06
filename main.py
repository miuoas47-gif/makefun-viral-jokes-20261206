#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- make.fun entry (program/v1).

Writes one fixed, deterministic one-line joke about AI to
$MAKEFUN_OUTPUT_DIR/entry.txt. Takes no arguments, exits 0, and uses
no clock, no randomness and no network, so every run produces the
exact same file. The joke is a single sentence, 1-280 characters.
"""

import os
import sys

# One self-aware line about AI assistants: they hallucinate with total
# confidence, then demand a citation for the joke you just told them.
JOKE = "I told my AI assistant a joke. It laughed, then asked me to cite my sources."

assert 1 <= len(JOKE) <= 280, "joke must be one line of 1-280 characters"
assert "\n" not in JOKE, "joke must be a single line"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(f"wrote {path} ({len(JOKE)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
