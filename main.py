#!/usr/bin/env python3
"""Write the funniest excuse for missing a meeting to entry.txt."""

import os
from pathlib import Path

ENTRY = 'Sorry, my calendar sent the invite, my brain RSVP\'d "maybe," and my body honored it.'


MAX_WORDS = 20
MAX_CHARS = 150


def validate_entry(text: str) -> str:
    """Return the entry unchanged after checking the competition limits."""
    assert text.strip(), "entry must not be blank"
    assert len(text) <= MAX_CHARS, "entry must be at most 150 characters"
    assert len(text.split()) <= MAX_WORDS, "entry must be at most 20 words"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    return text


def write_entry(text: str) -> Path:
    """Write the validated entry deterministically and return its path."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_bytes((validate_entry(text) + "\n").encode("utf-8"))
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
