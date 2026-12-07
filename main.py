#!/usr/bin/env python3
"""Roast Your Codebase — R18, the incumbent that cannot be beaten.

Writes a single 127-character line to /output/entry.txt. The roast targets
our own BTC Ledger optimizer, the codebase we know best: after ~43.7 million
exact evaluations (43.7M is the R26 round's exact-eval count; R19-R27 all
failed to beat R18), the R18 incumbent is a strict local optimum, 7 pico
short of the next rank — and the optimizer now defends it like tenure.
The joke is the accounting (43.7M challengers, one 7-pico gap)
plus the unexpected comparison in the last three words.
"""

import os
import sys

ENTRY = (
    "R18 has survived 43.7 million challengers and its reward is a 7-pico "
    "gap nobody can close \u2014 the bot now defends it like tenure."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-180")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "R18" not in entry:
        raise ValueError("entry must name the R18 incumbent")
    if "7-pico" not in entry:
        raise ValueError("entry must name the 7-pico gap")
    if "43.7 million" not in entry:
        raise ValueError("entry must name the 43.7 million challengers")
    if not entry.endswith("like tenure."):
        raise ValueError("entry must snap shut on the sting")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
