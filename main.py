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

# Gate check (revisi): verifikasi file yang baru ditulis memenuhi gate kompetisi.
import os as _os_gate
_gate_path = _os_gate.environ.get("VIBE_CHECK_OUTPUT", "/output/entry.txt")
with open(_gate_path, encoding="utf-8") as _gate_file:
    _gate_text = _gate_file.read()
assert 1 <= len(_gate_text) <= 199, "entry harus 1-199 karakter"
assert "\n" not in _gate_text, "entry harus satu baris tanpa newline"
assert _gate_text.strip(), "entry tidak boleh hanya spasi"
