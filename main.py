#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry line to /output/entry.txt (the file the grader reads).
The line is a brutally honest restart popup: a 10-minute countdown that
lands exactly one minute before a report is due, with 40 unsaved tabs,
for an update that only fixes a printer the user doesn't own.
"""

import os

ENTRY = (
    "Restart required in 10 minutes: your report is due in 11, "
    "your 40 tabs are unsaved, and the update only fixes a printer "
    "you don't own."
)


def main() -> None:
    # Gate: the entry must be exactly one line of 1-199 characters.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
