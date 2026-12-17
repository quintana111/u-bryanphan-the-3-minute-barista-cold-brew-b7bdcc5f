#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

COFFEE_GRAMS = 100
WATER_GRAMS = 500
STEEP_HOURS = 16
DILUTION = "1:1"
SECRET = "filter twice through paper to remove bitter fines"

STEP_GRIND = f"Grind {COFFEE_GRAMS}g coffee coarse, mix with {WATER_GRAMS}g cold water in a large jar."
STEP_STEEP = f"Steep {STEEP_HOURS} hours, then {SECRET}."
STEP_SERVE = f"Dilute {DILUTION} with water and serve over ice."

RECIPE = " ".join([STEP_GRIND, STEP_STEEP, STEP_SERVE])

# Competition gate: the recipe must fit in 1-180 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 180


def main():
    if not (MIN_CHARS <= len(RECIPE) <= MAX_CHARS):
        raise ValueError(
            f"Recipe is {len(RECIPE)} characters; must be {MIN_CHARS}-{MAX_CHARS}."
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
