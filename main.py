#!/usr/bin/env python3
"""Write the fridge-hostage-video one-liner entry to the output file."""

import os
import sys

ENTRY = "Every midnight you open me, stare at my guts like a hostage video, then leave me humming with a yogurt-shaped hole in my heart."


def validate(text):
    """Check the entry is one non-empty line within the 139-char limit."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 139:
        raise ValueError(f"entry length {len(text)} is outside 1-139 chars")
    return len(text)


def main():
    length = validate(ENTRY)
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"OK: wrote {length}-char entry (limit 139) to {output_path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
