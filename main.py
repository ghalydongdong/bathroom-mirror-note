#!/usr/bin/env python3
"""Bathroom-mirror note, one line (<=140 chars)."""
import os

ENTRY = (
    "You look great. The toothpaste on your chin is just proof "
    "you're going places. — Love, whoever used your towel."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
