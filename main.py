#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes one vivid line promoting Indonesia to /output/entry.txt.
No dependencies, Python 3 standard library only.
"""
import os
import sys

LINE = (
    "At dawn on Mount Bromo the sun pours gold over a sea of clouds, "
    "then you ride down to satay smoke, sweet tea, and a country that "
    "feels like the best morning of your life."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry must be 1-280 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
