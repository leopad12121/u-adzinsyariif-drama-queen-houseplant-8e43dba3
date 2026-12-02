#!/usr/bin/env python3
"""Drama Queen Houseplant — one-line entry.

Writes a single dramatic line in the voice of a neglected houseplant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).
Python 3.13 stdlib only, deterministic, no network.
Gate: UTF-8 text, 1-140 characters, not only whitespace, single line.
"""

import os
import sys

LINE = "I am a fern, not a cactus, and 89 days without water on your bookshelf is not neglect, it is attempted murder."


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"gate fail: {len(text)} chars, must be 1-140")
    if text.strip() == "":
        raise SystemExit("gate fail: whitespace only")
    if "\n" in text:
        raise SystemExit("gate fail: not a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
