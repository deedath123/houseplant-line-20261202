#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a
week without water to /output/entry.txt.

The line is a fixed constant: the entry is a piece of writing, so it
must be deterministic -- the same line every run, byte for byte.
A validation guard asserts the gate before anything is written:
1-140 characters, at most 20 words, a single line, valid UTF-8,
and not whitespace-only.

Why this line won the internal draft-off: it is a 3-beat micro-narrative
(setup "day seven", turn "leaves so thirsty", kicker "licking the
condensation off your cold coffee") with one concrete named object
from the room, a deadpan accusation instead of a plea, and the
strongest image saved for the last word.
"""

import os

ENTRY = (
    "It's day seven and my leaves are so thirsty they've started "
    "licking the condensation off your cold coffee."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Assert the entry satisfies the make.fun gate."""
    assert isinstance(text, str)
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert text, "entry must not be empty"
    assert not text.isspace(), "entry must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    words = text.split()
    assert len(words) <= 20, f"entry must be at most 20 words, got {len(words)}"
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back check: what landed on disk must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    assert on_disk == ENTRY, "round-trip mismatch in entry.txt"
    print(f"wrote {len(ENTRY)} chars / {len(ENTRY.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
