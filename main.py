#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one short BTC/USD forecast for 21:00 WIB, 5 December 2026,
to entry.txt: a single price plus the reasoning behind it,
at most 280 characters. Standard library only, no network.
"""

import os

# The house gate accepts 1 to 280 characters of UTF-8 text.
MAX_CHARS = 280

ENTRY = (
    "Bitcoin: $43,500 at 21:00 WIB. It crashed from $52,762 to $41,541 "
    "today, bounced, then failed to hold $45,000 \u2014 lower highs, $3.7B "
    "liquidations, Fear & Greed at 9. Sellers still set the tape, so a "
    "weak bounce stalls near $43,500. Risk: losing $41,500 opens "
    "$40,000 fast."
)


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
