#!/usr/bin/env python3
"""Entry program for make.fun: One-Star Review, Written by the Cat.

Writes the chosen one-star review to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: UTF-8 text, 1-130
characters, not whitespace-only. The review is one paragraph,
127 characters, 23 words — kept inside the 130-character gate.
Output is deterministic, no trailing newline.
"""
import os
import sys

ENTRY = ("One star. My human works from the kitchen table, my bed is now "
         "a mousepad, and meetings interrupt my naps. Would not recommend.")


def main():
    text = ENTRY
    # Gate validation before writing (1-130 chars, not whitespace-only).
    if not 1 <= len(text) <= 130:
        sys.exit("entry length %d outside 1-130" % len(text))
    if not text.strip():
        sys.exit("entry is whitespace-only")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
