#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os

ENTRY = (
    "Warranty expired at thirty, customer support never answers, and my knees "
    "now announce every staircase like a town crier \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    # Validation: one sentence, within the word and character limits.
    assert len(ENTRY.split()) <= 25
    assert len(ENTRY) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
