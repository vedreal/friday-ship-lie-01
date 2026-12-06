#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line, the most convincing lie a developer tells themselves
right before shipping on a Friday, to /output/entry.txt.
"""

import os

LINE = "If it breaks, nobody will notice until Monday, and by Monday it will be someone else's problem."

# Gate: 1 to 140 characters, not only whitespace.
assert 1 <= len(LINE.strip()) <= 140, f"line is {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
