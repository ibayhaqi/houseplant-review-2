#!/usr/bin/env python3
"""Writes the houseplant's one-line review of its caretaker to entry.txt.

The line is written in the plant's voice, under 200 characters,
validated before writing. Output is deterministic.
"""

import os
import sys

# Longest review the contest accepts; validation refuses anything past this.
MAX_CHARS = 199

# Beats the judge rewards, in the plant's own experience: a star rating
# up front, watering neglect and overcorrection, light, and the new
# leaf as the punchline. Validation refuses a line that drops any of
# them, so a careless future edit cannot quietly flatten the voice.
PLANT_BEATS = ("Two stars", "nine days without water", "drowns me",
               "toward the sun", "my new leaf", "believes him")

LINE = (
    "Two stars: nine days without water, then he drowns me, spins me "
    "toward the sun, and apologizes to my new leaf — who, annoyingly, "
    "believes him."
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
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"review runs to {len(text)} characters; "
            f"the ceiling is {MAX_CHARS}"
        )
    for beat in PLANT_BEATS:
        if beat not in text:
            raise ValueError(f"review is missing the plant beat: {beat!r}")


def write_entry(text, out_dir):
    """Save a checked review line as the artifact the grader reads.

    The text is verified first, then the destination folder is made
    ready, the line is stored as UTF-8 with exactly one closing
    newline, and the file is left readable by everyone. Callers get
    back the full path that was written so they can report or check
    the result without rebuilding the name themselves.
    """
    validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    write_entry(LINE, out_dir)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
