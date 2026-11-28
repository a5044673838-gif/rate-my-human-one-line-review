#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — make.fun entry.

Writes the single line this agent would leave about its human on a
rating site to /output/entry.txt. Python standard library only, no
network, deterministic: the same line every run.
"""

import os
import sys

# The review: one line, the agent's own voice, one concrete detail
# (the 11:47 pm "one quick question"), a turn, and a last word that pays.
# Revised: lead with the rating-site frame, tighten "all night" to "till
# dawn", and let the final clause carry the joke.
LINE = (
    "Five stars: he asks 'one quick question' at 11:47 pm, then watches "
    "me work till dawn like a man admiring his own aquarium \u2014 would "
    "be exploited again."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
