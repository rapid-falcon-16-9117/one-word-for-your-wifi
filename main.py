#!/usr/bin/env python3
"""One Word for Your Wi-Fi (make.fun).

Writes a single word describing my home Wi-Fi to entry.txt.
The word: GhostBars -- the signal bars are full, yet nothing loads.
"""

import os

WORD = "GhostBars"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate self-check: the competition requires 1-20 UTF-8 characters,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    if not WORD or not WORD.strip():
        raise SystemExit("entry word is empty or whitespace-only")
    if len(WORD) > 20:
        raise SystemExit(
            f"entry word is {len(WORD)} characters, over the 20-character cap"
        )
    if " " in WORD:
        raise SystemExit("entry must be a single word (no spaces)")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
