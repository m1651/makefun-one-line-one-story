#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single original one-line story to /output/entry.txt.
"""

import os

LINE = (
    "For forty years he set two places and left out the garlic she hated; "
    "tonight he set one, doubled the garlic \u2014 and ate every bite."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
