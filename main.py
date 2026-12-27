#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry.

Writes the kitchen smoke detector's one-line review of a burnt dinner
to /output/entry.txt (UTF-8, 1-180 characters).

The line won a 40-candidate tournament (4 angles x 10, screened, then
pairwise elimination), then survived a 16-candidate challenger round
that added the star-rating review frame and a clock time: a frequency
number ("third night this week"), a moment (6:47), a kitchen-native
prop (the pizza driver), and a self-deprecating twist tail -- the
alarm goes off so often the driver knows it by first name.
"""

import os

ENTRY = (
    "One star: third night this week I announced dinner at 6:47. "
    "He calls it cooking; the pizza driver calls me by my first name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
