#!/usr/bin/env python3
"""One sharp line calling AI stocks over Bitcoin for the next twelve months, and why."""
import os

ENTRY = 'AI stocks will beat Bitcoin over the next year: earnings compound while Bitcoin must find a new buyer for the same story, and cash flow wins when money gets expensive.'
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
