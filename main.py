"""Writes the one-line password excuse to /output/entry.txt.

Picked from 35 variants judged pairwise on the published criteria:
funny, one believable personal detail (childhood cat Biscuit, a year,
an exclamation mark), and natural when caught at the login screen again.
The punchline lands last: Biscuit became punctuation.
"""

import os

LINE = "I remember it's my childhood cat, a year, and an exclamation mark; I just can't recall which year Biscuit became punctuation."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
