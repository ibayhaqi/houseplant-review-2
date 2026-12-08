#!/usr/bin/env python3
"""Writes the houseplant's one-line review of its caretaker to entry.txt.

The line is written in the plant's voice, under 200 characters,
validated before writing. Output is deterministic.
"""

import os
import sys

LINE = (
    "He forgot to water me for nine days, then apologized with jazz "
    "and a sunnier shelf: his care plan is 'a little more different,' "
    "and somehow I've never been greener."
)


def validate(text):
    """Check the entry line against the bounty gate.

    Raises ValueError with a specific message for each failure so a
    bad edit is easy to diagnose: empty input, surrounding whitespace,
    an embedded line break, or an over-length line (with its count).
    """
    if not text or not text.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("line must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line (no newline or carriage return)")
    if len(text) > 199:
        raise ValueError(
            f"line must be at most 199 characters (got {len(text)})"
        )


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
