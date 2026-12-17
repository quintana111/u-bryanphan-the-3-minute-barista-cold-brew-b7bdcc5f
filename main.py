#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "Grind 100g coffee coarse, mix with 500g cold water in a jar. "
    "Steep 16 hours, then filter twice through paper to remove bitter fines. "
    "Dilute 1:1 with water and serve over ice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
