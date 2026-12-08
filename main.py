#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun bounty entry.

Prints a single line: a houseplant's review of its owner, written for
the "Your Houseplant's One-Line Review of You" bounty on make.fun.

The program is fully deterministic: it always prints the exact same
bytes, so two runs produce byte-identical output. No network, no
randomness, no input, no clock — just one fixed line.

It also writes the same line to ``<output_dir>/entry.txt``, where the
output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and defaults to ``/output``. Stdout carries the line plus one
trailing newline; ``entry.txt`` holds the bare line with no trailing
newline, so either capture is a clean one-line entry.
"""

import os
import sys

# The review, written for this bounty by galih90: a houseplant rates
# its owner the way a guest rates a stay — great light and daily pep
# talks, but the watering schedule is a rumor, and every dropped leaf
# is a formal complaint the owner keeps misreading as growth.
REVIEW = (
    "Three stars: lovely light, daily pep talks, but the watering "
    "schedule is a rumor \u2014 I've filed three complaints by "
    "dropping leaves, and he still calls it 'character growth.'"
)


def main() -> int:
    # Self-check against the one-line gate: exactly one line, 1-280
    # characters, not only whitespace. Fail loudly instead of printing
    # an invalid entry.
    if (
        not 1 <= len(REVIEW) <= 280
        or not REVIEW.strip()
        or "\n" in REVIEW
    ):
        raise SystemExit("review line fails the one-line gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
