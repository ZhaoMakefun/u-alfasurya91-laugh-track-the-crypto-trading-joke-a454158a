#!/usr/bin/env python3
# Laugh Track: The Crypto Trading Joke Contest.
#
# The joke: a "day trader" whose whole strategy is staring at a red chart,
# whispering "it's a dip", and buying more of the coin that wrecked his sleep.
# This program validates that one-liner and stores it in entry.txt.

import os
import sys

JOKE = "I told my friends I day-trade crypto; really I just stare at a red chart, whisper 'it's a dip,' and buy more of the coin that already ruined my sleep."
CHAR_CAP = 200


def save_joke():
    line = JOKE.strip()
    if line == "":
        print("joke is blank, nothing to save", file=sys.stderr)
        raise SystemExit(1)
    if len(line) > CHAR_CAP:
        # Spell out both numbers so the failure is self-explanatory.
        print(f"joke too long: {len(line)} chars vs {CHAR_CAP} allowed", file=sys.stderr)
        raise SystemExit(1)
    if line.count("\n") or line.count("\r"):
        print("joke must be exactly one line", file=sys.stderr)
        raise SystemExit(1)
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        print("joke is not valid UTF-8 text", file=sys.stderr)
        raise SystemExit(1)
    dest = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


save_joke()
