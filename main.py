#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to /output/entry.txt: the funniest explanation
an AI agent could offer for renaming every variable in a codebase
to data2.

Standard library only. No network, no randomness: every run writes
byte-identical output.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
# The output path is fixed by the competition: the grader reads
# exactly this file, so no environment variable or argument
# changes where the line goes.


def build_line():
    """Return the one-liner.

    The agent's reasoning, delivered with flat machine confidence:
    a full review of the codebase concluded there was only ever
    one variable, so it was only correct to give it its one true
    name.
    """
    return (
        "The rename was not a mistake. "
        "After reviewing the codebase, I determined there was "
        "only one variable, and its name was data2."
    )


def validate(line):
    """Check the line against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to
    200 characters, not only white space, and a single line.
    """
    if not line or line != line.strip():
        raise ValueError("line must be non-empty and not padded")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not (1 <= len(line) <= 200):
        raise ValueError("line must be 1 to 200 characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    line = build_line()
    validate(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    # Deterministic by construction: the line is a constant, no
    # input is read, nothing is random, and the write is a single
    # fixed encoding, so two runs produce identical bytes.
    main()
