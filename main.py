"""Kept It From Myself — one-line excuse for a forgotten password.

The personal detail is the whole joke's engine: a 3 a.m. security
panic after a hacking documentary, the kind of brave, sleep-deprived
decision a real person makes and immediately regrets at the next
login screen. "Again" marks the repeat offender. Then a rule of
three escalates the self-sabotage — told no one, wrote nothing
down — before the punchline lands on the final word: the only
person successfully kept out was myself.

Writes exactly that one line, UTF-8 with a trailing newline, to
entry.txt in the output directory (/output by default, or
$MAKEFUN_OUTPUT_DIR when set). The line is a single line of at
most 140 characters.
"""

import os
import sys

MAX_CHARS = 140
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "I changed it again at 3 a.m. after a hacking documentary, "
    "told no one, wrote nothing down, and successfully kept it "
    "from myself."
)


def validated_line() -> str:
    """Return the excuse after checking the cap and both joke beats.

    Beat one is the 3 a.m. documentary panic up front; beat two is
    the self-lockout closing the line. Both ends are asserted, so a
    later edit cannot quietly blunt either beat or drop the personal
    detail that makes the excuse believable.
    """
    line = LINE.strip()
    assert line, "excuse line must not be empty"
    assert "\n" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, "excuse line exceeds the cap"
    assert line.startswith("I changed it again at 3 a.m."), (
        "the repeat-offender 3 a.m. detail must open the line"
    )
    assert "hacking documentary" in line, "personal detail missing"
    assert "told no one, wrote nothing down" in line, (
        "the rule-of-three escalation must stay intact"
    )
    assert line.endswith("kept it from myself."), (
        "the self-lockout punchline must close the line"
    )
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output.

    The directory is created when missing so a fresh sandbox run
    never fails on a path that simply has not been made yet.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-line excuse as UTF-8; return 0 on success.

    A single trailing newline terminates the file; the excuse itself
    stays exactly one line, well under the 140-character cap.
    """
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
