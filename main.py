#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

Writes a single line -- the funniest excuse a human gives for missing
a deadline -- to /output/entry.txt. Standard library only.
"""

import os

ENTRY = "I was three minutes from done when my laptop updated itself and took my work with it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
