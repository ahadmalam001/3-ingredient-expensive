#!/usr/bin/env python3
"""A three-ingredient home recipe that tastes expensive.

Eggs, butter, chives. That is the whole shopping list. The
trick is not more ingredients, it is heat discipline: low,
slow, and off the pan while the eggs still shine.
"""

import os
from pathlib import Path

# The recipe in one line, inside the 160-character cap.
RECIPE_LINE = (
    "Eggs, butter, chives: scramble the eggs low and slow in "
    "foaming butter, pull them while still glossy, shower with "
    "chives — hotel breakfast, 90 cents."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR
    redirects it for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # Salt is assumed, the way hotel kitchens assume it:
    # quietly, and before anyone asks.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Served immediately, like the eggs should be.
    target.write_text(RECIPE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
