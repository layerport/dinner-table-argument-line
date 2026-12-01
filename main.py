#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, unpopular food opinion to /output/entry.txt.

The line is a constant: a deterministic program means both grader runs
produce byte-identical output, with no network, no randomness, and no
reads outside this repository.
"""

import os
import sys

# The entry: salting before tasting is the most universal dinner-table
# habit worth arguing about -- everyone at the table has a cook, a
# shaker, and an opinion, and the punchline turns the complaint back
# on the complainer. Candidates considered and rejected: diagonal-cut
# sandwiches (too cute, no real argument), cereal-is-soup (reheated
# take), the last pizza slice (overused), ketchup on steak (cliche).
# This one is fresh, short (17 words, 94 chars), and lands out loud.
ENTRY = "If you salt your food before tasting it, you forfeit your right to complain about the cooking."

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    line = ENTRY.strip()

    # Gate checks, mirroring the competition gate.
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    words = line.split()
    if len(words) > MAX_WORDS:
        print(f"entry is {len(words)} words, over the {MAX_WORDS} limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
