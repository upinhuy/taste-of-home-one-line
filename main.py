"""Taste of Home: One Line, One Trick.

Writes one home recipe line naming a dish and the single trick that
makes it taste like home, to /output/entry.txt.

The line: ayam goreng, brined overnight in coconut water, fried till
the skin crackles like paper -- and the sizzle, my grandmother says,
is her late husband announcing dinner.
"""

import os

LINE = (
    "Ayam goreng, brined overnight in coconut water, fried till the skin "
    "crackles like paper \u2014 my grandmother still claims the sizzle is "
    "her late husband saying dinner's ready."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
