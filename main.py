"""The 2027 Chaos Forecast Open — entry.

Writes one forecast line (max 140 chars) to /output/entry.txt.
The line paints a concrete 2027 scene: a market crash, $18 eggs,
and a cashier who takes chickens as payment — chaos you can picture.
"""

import os

FORECAST = (
    "June 2027: stocks crash 38% in a week, eggs hit $18 a dozen, "
    "and the cashier shrugs, 'Card's down again \u2014 cash, Venmo, or chickens?'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(FORECAST)
    print(f"({len(FORECAST)} chars)")


if __name__ == "__main__":
    main()
