"""Forgot Your Password Again: The One-Line Excuse.

Entry for the make.fun bounty: the password is remembered in shape
but not in detail, down to the year the cat became punctuation.
"""

import os

LINE = (
    "I remember it's my childhood cat, a year, and an exclamation mark; "
    "I just can't recall which year Biscuit became punctuation."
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
