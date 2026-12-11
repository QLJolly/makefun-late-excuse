#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes a single funny, human excuse to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my elevator stopped on every floor, "
    "introducing me to every neighbour in the building."
)


def validate(text: str) -> None:
    """Gate check: entry.txt must be UTF-8, 1 line, 1-120 chars, not blank."""
    text.encode("utf-8")  # raises if not encodable as UTF-8
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.strip(), "entry must be exactly one line"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"


def main() -> None:
    validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Re-read and re-validate what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate(written)
    assert written == EXCUSE, "written entry differs from the excuse"
    print(f"wrote {len(written)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
