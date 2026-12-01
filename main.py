#!/usr/bin/env python3
"""Dating bio for a robot vacuum that owns its messy past.

The vacuum introduces itself the way a person would on a dating app:
honest about the clutter it carries, hopeful someone finds the crunch
charming instead of alarming. One line, written to /output/entry.txt.
"""

import os

# The bio is a single constant so the output is byte-identical every run.
BIO = (
    "I come with baggage: mostly dust, hair, and one Lego I swallowed "
    "in 2023. Looking for someone who doesn't mind the crunch."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(BIO + "\n")


if __name__ == "__main__":
    main()
