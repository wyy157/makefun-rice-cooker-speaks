#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single entry line to output/entry.txt and prints it with its
character count. The gate requires 1-140 characters of UTF-8 text, not only
whitespace.
"""

import os

ENTRY = (
    "Nine years I've kept your rice warm, and you still use the cup I came "
    "with. I'm the only one in this kitchen who reads the instructions."
)


def main() -> None:
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
