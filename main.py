#!/usr/bin/env python3
"""Write one funny snooze excuse to entry.txt (make.fun program/v1 entry)."""

import os

ENTRY_TEXT = (
    "My dream was mid-season-finale and the alarm spoiled the ending, "
    "so I hit snooze to demand the director's cut."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

REQUIRED_PHRASES = ("dream", "alarm", "snooze", "director's cut")


def validate(text: str) -> None:
    """Ensure the entry respects the competition rules."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1..120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    missing = [p for p in REQUIRED_PHRASES if p not in text]
    if missing:
        raise ValueError(f"entry is missing required phrases: {missing}")


def main() -> None:
    validate(ENTRY_TEXT)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
