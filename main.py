#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard -- make.fun entry.

A placard for the office mug that has survived every meeting, every
reorg, every round of layoffs: it has seen things, it says nothing,
and that is the whole management philosophy.

One line is the whole placard: anything longer would not fit on the mug, or in the meeting.

Writes the placard line to entry.txt in the output directory, taken
from MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import sys


def placard():
    return "This mug has seen things -- it says nothing. Be like this mug."


def main(argv):
    text = placard()
    # This bounty gates entry.txt at 1-180 characters.
    if not 1 <= len(text) <= 180:
        print("placard must be 1-180 characters, got %d" % len(text),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
