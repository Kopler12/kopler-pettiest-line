#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to /output/entry.txt.

Deterministic, no network, reads nothing outside this repository.
"""

import os

# The joke lands because the alarm flips the usual deal: instead of waking you up, it waits for you to convince it you're awake first, then punishes the delay by snoozing on its own — petty payback for the sleep it was meant to protect.

ENTRY_LINE = "My alarm snoozed itself because I hadn't unlocked my phone to prove I was awake."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY_LINE
    assert line.strip(), "entry line must not be blank"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"
    assert 1 <= len(line) <= 140, f"entry line must be 1-140 characters, got {len(line)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
