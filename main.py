#!/usr/bin/env python3
"""Funniest one-line excuse for being late: a cat, a kettle, a negotiation."""

import os

ENTRY = (
    "My neighbour's cat sat on my alarm, my kettle started whistling at her, "
    "and by the time we negotiated peace, the cat had clocked in for me."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
