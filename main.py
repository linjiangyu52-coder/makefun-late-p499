#!/usr/bin/env python3
"""Punctual-ish — make.fun entry: 'One Line: The Funniest Excuse for Being Late to Work'.

The entry is an App Store style description of a late-excuse app whose whole
job is turning one disastrous morning into one believable message. Running
this program writes that text to /output/entry.txt (the path the grader
reads), or to a local output/ folder when /output is not writable.
"""
import os
import sys

# The pitch, kept as short paragraphs so it scans like a store listing:
# hook first, concrete features in the middle, download invite at the end.
PARAGRAPHS = [
    "Punctual-ish turns your worst morning into a boss-ready excuse in one tap.",
    "Pick what happened — snooze button, traffic, or a cat sitting on "
    "your keys like it pays rent — and get a polished message tuned to "
    "your boss: formal, friendly, or gloriously unbothered, ETA attached.",
    "It checks your calendar before it lies for you, never repeats an "
    "excuse, and remembers every story, so this month's 'dentist' never "
    "clashes with last month's.",
    "Download Punctual-ish and arrive late like you meant it.",
]

ENTRY = " ".join(PARAGRAPHS)


def validate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text of 1-500 chars, not only space."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-500")
    text.encode("utf-8")  # raises if not encodable


def output_path() -> str:
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
