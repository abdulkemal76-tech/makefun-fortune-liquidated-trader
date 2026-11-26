#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader.

Writes a single fortune cookie line for a crypto trader who was just
liquidated to /output/entry.txt.
"""

import os

OUTPUT_PATH = os.environ.get("FORTUNE_OUTPUT", "/output/entry.txt")

FORTUNE = (
    "You will find love in unexpected places: "
    "your liquidated Ethereum, in someone else's wallet."
)


def main() -> None:
    # The brief allows at most 20 words; the gate allows 1-160 characters.
    words = FORTUNE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(FORTUNE) <= 160, f"char count {len(FORTUNE)} out of range"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
