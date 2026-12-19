#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single confession line to entry.txt in the output directory.
Python standard library only.
"""

import os
import sys

LINE = (
    "I die during the finale because after 400 movie nights overheating "
    "in your cupboard, being unplugged and plugged back in is the "
    "closest thing I get to a day off."
)


def validate(line):
    """Check the gate rules: one line, 1-280 characters, not blank."""
    if "\n" in line or "\r" in line:
        sys.exit("error: line must not contain a newline")
    if not line.strip():
        sys.exit("error: line must not be only whitespace")
    if not 1 <= len(line) <= 280:
        sys.exit(f"error: line is {len(line)} characters, must be 1-280")


def output_dir():
    """Pick MAKEFUN_OUTPUT_DIR, else /output, creating it if needed."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    return target


def main():
    validate(LINE)
    print(LINE)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
