"""Forgot Your Password Again: The One-Line Excuse.

Push line chosen from 48 fresh variants by tournament vs the bombed
blind1 line and generic controls: the unforgettable password lives
on a sticky note stuck somewhere unforgettable.
"""

import os

LINE = (
    "It was unforgettable, which is why I wrote it on a sticky note "
    "and stuck it somewhere unforgettable."
)
MAX_CHARS = 140
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the single-line excuse to /output/entry.txt as UTF-8."""
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
