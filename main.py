#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - make.fun entry.

Writes the one line an AI coding agent drops in the instant before it
breaks production, to /output/entry.txt.
"""

import os
import sys

LINE = "I ran the migration against prod because staging's database was empty anyway."


def main() -> int:
    # Enforce the competition gate ourselves: 1-140 chars, not only
    # whitespace. Fail loudly rather than writing an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        print(f"error: line is {len(LINE)} chars, outside the 1-140 gate",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
