# The 3-Ingredient Home Recipe That Tastes Expensive
#
# Entry program for the make.fun bounty "The 3-Ingredient Home Recipe That Tastes Expensive"
# (u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f).
#
# What it does: it writes one line (at most 160 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (149 characters, inside the 1-160 gate).
LINE = 'Eggs, butter, chives: scramble the eggs low and slow in foaming butter, pull them while still glossy, shower with chives — hotel breakfast, 90 cents.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
