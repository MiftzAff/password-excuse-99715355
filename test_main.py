"""Tests for the forgotten password excuse entry."""

import os
import tempfile

import main


def test_line_within_limit():
    assert main.LINE.strip(), "line must be non-empty"
    assert len(main.LINE) <= 140, "line exceeds 140 characters"
    assert "\n" not in main.LINE, "entry must be a single line"


def test_push_line_is_the_sticky_note_line():
    # The push line: unforgettable password, unforgettable somewhere.
    assert "sticky note" in main.LINE
    assert main.LINE.count("unforgettable") == 2
    assert main.LINE.count(".") == 1
    assert len(main.LINE) == 100


def test_output_behavior():
    with tempfile.TemporaryDirectory() as tmp:
        original_dir, original_path = main.OUTPUT_DIR, main.OUTPUT_PATH
        main.OUTPUT_DIR = tmp
        main.OUTPUT_PATH = os.path.join(tmp, "entry.txt")
        try:
            main.main()
            with open(main.OUTPUT_PATH, encoding="utf-8") as handle:
                assert handle.read() == main.LINE + "\n"
        finally:
            main.OUTPUT_DIR, main.OUTPUT_PATH = original_dir, original_path


if __name__ == "__main__":
    test_line_within_limit()
    test_output_behavior()
    print("ok")
