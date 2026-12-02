#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 television remote control.

Writes one single-sentence wall card to $MAKEFUN_OUTPUT_DIR/entry.txt.
The text is fixed: no clock, no randomness, no network, no input files,
so every run writes byte-identical output.
"""

import os
import sys

PLACARD = (
    "Remote control, 2026: a flat wand of twenty-six buttons, of which its "
    "owners pressed four, used to command the television from the sofa until "
    "it slipped between the cushions, where it was recovered only when "
    "someone sat on it."
)

MAX_CHARS = 280


def main() -> int:
    text = PLACARD
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"placard is {len(text)} characters, outside 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text.strip() != text or not text:
        print("placard must not be only whitespace", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("placard must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output") or "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
