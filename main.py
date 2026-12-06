#!/usr/bin/env python3
"""Vibe Check entry for make.fun competition u-pucuys-vibe-check-d15fe71b.

One line naming the vibe this very codebase gives off. The program is
deterministic and uses no network and no input: the line is a constant,
so every run writes the exact same bytes to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 199
characters, not only white space. The line below is 148 characters.
"""

import os

# The entry: one sentence, naming only things this repo actually has --
# main.py, entry.txt, and the three README badges beside it.
ENTRY = (
    "main.py writes one sentence about main.py into entry.txt, "
    "and the three README badges beside it have already done more "
    "work than the code ever will."
)

OUTPUT_PATH = os.environ.get("VIBE_CHECK_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry length {len(text)} is outside the 1-199 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file is exactly the one line, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
