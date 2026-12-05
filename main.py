#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes a single one-line plan for turning $25 into more money within
7 days to /output/entry.txt: five $5 thrift-store jackets flipped on
Marketplace at $20 each, with a $12 fallback price for anything unsold,
so the week ends at a $60 target and a $36 floor.
Standard library only; no network, no secrets, no input files.
"""

import os

ENTRY = (
    "Day 1: spend $25 on five $5 thrift-store jackets, photo and list each "
    "on Marketplace at $20; sell three by day 7 for $60, drop unsold ones "
    "to $12 \u2014 target $60, floor $36."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
