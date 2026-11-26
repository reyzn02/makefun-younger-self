#!/usr/bin/env python3
"""One Line to Your Younger Self -- make.fun entry program (v1).

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. A single line, in English, addressed to
the writer's younger self.

v1 line: the round-1 tournament champion -- the ironed name-labels line.
It won the 12-candidate head-to-head tournament on the brief's criteria
(addressed to the younger self; specific lived detail; one breath; turn;
honest sting), but the beat-the-top check showed it loses to the strongest
visible field line ("That summer you think you're wasting is the last one
where everybody you love is still alive."), so v2 replaces it.

v2 line: the fresh-round champion -- the fridge-photo line. It beat the
round-1 champion's problem head-on: same mortality sting as the top field
line, but with a concrete object (the fridge photo, spinach in your teeth)
and a sharper turn ("the fridge outlives the family"), so it plausibly
beats the strongest visible lines where v1 lost.
"""
import os
import sys

ENTRY = (
    "Kid, the photo on the fridge where everyone's laughing is the last "
    "one with all of you in it \u2014 stand in the next one, even with "
    "spinach in your teeth, because the fridge outlives the family."
)


def main():
    line = ENTRY
    if not line or not line.strip():
        sys.exit("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if len(line) > 200:
        sys.exit("entry is %d characters, over the 200-character gate" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: the file is the entry.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
