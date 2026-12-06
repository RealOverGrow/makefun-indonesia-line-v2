#!/usr/bin/env python3
"""Indonesia in One Line — a make.fun bounty entry.

The program holds a single travel line and writes it to /output/entry.txt,
checking the sealed gate first: plain UTF-8 text, 1 to 280 characters,
one line only, never only white space. No dependencies, Python 3 only.
"""

import os
import sys

ENTRY = (
    "In a Jakarta warung at midnight, a plate of nasi goreng costs a dollar, "
    "tastes like smoke and chilli, and ruins every fried rice you'll ever "
    "eat after it."
)


def check_gate(text):
    """Return an error string if the line fails the gate, else None."""
    if not text or text != text.strip():
        return "entry must be non-empty text with no leading/trailing space"
    if not 1 <= len(text) <= 280:
        return "entry must be 1-280 characters, got %d" % len(text)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    """Validate the line, then write it to /output/entry.txt."""
    problem = check_gate(ENTRY)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("wrote %d characters to /output/entry.txt" % len(ENTRY))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
