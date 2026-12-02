#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single warning label for the box of a human being to
``<output-dir>/entry.txt``. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable when set, and defaults to
``/output``. The output is fully deterministic: the same single line is
written on every run, with no randomness, no time dependence and no
network or file input beyond this script.
"""

import os
import sys

LABEL = (
    "WARNING: Contents include one human who will ignore this label, "
    "the instructions, and all good advice."
)


def main() -> int:
    # Guard the gate before writing: 1-180 characters, one line, <= 25 words.
    words = LABEL.split()
    assert 1 <= len(LABEL) <= 180, "label out of gate character range"
    assert "\n" not in LABEL and len(words) <= 25, "label breaks the one-line rule"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LABEL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
