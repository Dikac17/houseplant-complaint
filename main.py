#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a
week without water to /output/entry.txt.

Standard library only: no third-party dependencies.
"""

import os

LINE = (
    "Seven days, no water. My leaves are crisp, my soil is dust, "
    "and frankly the light tastes like betrayal."
)


def check(line: str) -> None:
    """Fail loudly instead of writing an entry the gate would reject."""
    if not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate needs 1-140")
    if len(line.split()) > 20:
        raise ValueError("entry is over 20 words")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
