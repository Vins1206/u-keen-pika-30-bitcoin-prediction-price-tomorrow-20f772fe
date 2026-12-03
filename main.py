#!/usr/bin/env python3
"""Bitcoin Prediction: Price Tomorrow — writes one forecast to /output/entry.txt.

Stdlib only. No network, no input files: the forecast is a fixed text
authored at build time from the Dec 3 Binance US tape (open $59,460,
intraday low $50,855, last ~$52,364, down 12% on the day).
"""

import os

FORECAST = (
    "$55,200 at the Dec 6 close. Today's 12% flush to $50,855 cleared "
    "weak longs; a 50% retracement of the $8,600 drop from $59,460 lands "
    "at $55,150. Wrong if $50,855 breaks — then $48,000 opens, $2,900 lower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
