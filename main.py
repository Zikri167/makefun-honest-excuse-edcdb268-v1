"""Deterministic entry writer for The Honest Excuse.

The program holds one fixed line, sanity-checks it against the bounty
gates (a single line of 1-280 characters that survives a UTF-8 round
trip), then writes it to the output path with no trailing newline.
Nothing here reads the clock, the network, or any random source, so
every run produces byte-identical output.
"""

import os
from pathlib import Path

LINE = 'I told you Friday knowing Friday was a guess I invented to end the meeting, and the guess has now formally resigned.'


def validate(text: str) -> None:
    """Check the fixed line against every format gate before writing.

    Keeping the checks in their own helper makes the intent explicit:
    the line must be non-empty, free of padding at either end, within
    the 1-280 character budget, confined to a single line, and stable
    when encoded to UTF-8 bytes and decoded back.
    """
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(text) <= 280, "entry length must be within 1-280 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.encode("utf-8").decode("utf-8") == text, "entry must round-trip as UTF-8"


def main() -> None:
    text = LINE
    validate(text)

    # ENTRY_OUTPUT lets local checks redirect the file; the default
    # path is where the runner expects the entry to land.
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Raw bytes, deliberately without a trailing newline, so the file
    # contains exactly the one validated line and nothing else.
    destination.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
