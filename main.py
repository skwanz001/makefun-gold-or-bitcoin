"""Gold or Bitcoin: One Line, One Year Out.

Writes the single entry line to /output/entry.txt.
Python 3.13 standard library only -- no third-party imports.
"""

import os
import sys

ENTRY = (
    "Bitcoin: fresh supply grows ~0.8% a year vs gold's ~1.6%, and "
    "ETFs keep absorbing it \u2014 volatility is the price, "
    "scarcity is the payoff."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv):
    # The sealed scorer only accepts 1-140 characters; fail loudly
    # here rather than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(
            "entry is %d characters, outside the 1-140 gate" % len(ENTRY)
        )
    out = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
