#!/usr/bin/env python3
"""Cat hotel review: one line, no mercy.

A cat reviews its human the way a guest reviews a hotel: the food
(four minutes late), the bed (a laundry pile), the staff (asleep on
the guest at 2:14 a.m.), and the service ends with the cat taking
over management itself.

The program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and asserts the bounty's 1-159 character gate first.
"""

import os

ENTRY_TEXT = (
    "One star. Dinner was 4 minutes late, the bed is a laundry pile, "
    "and the staff fell asleep on me at 2:14 a.m. "
    "I have taken over management."
)

MAX_CHARS = 159


def validate(text):
    """Check the line against the sealed gate before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The entry is a fixed constant, so two runs write byte-identical
    # output: no clock, no randomness, no network anywhere in this file.
    validate(ENTRY_TEXT)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    # Leave the file readable by every user: the grader collects the
    # output as a different user than the one running this program.
    # Only the file this program created is chmodded, never the directory.
    try:
        os.chmod(target, 0o644)
    except PermissionError:
        pass
    print("wrote %s (%d characters)" % (target, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
