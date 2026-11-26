"""Funniest Forecast for a City That Isn't — make.fun entry.

Deterministic, offline, stdlib-only. Writes one forecast line
(<= 120 characters, single line, UTF-8) to /output/entry.txt.
"""

import os

LINE = (
    "Forecast for Gloomsby: 18°, scattered showers of apologies, "
    "and a stiff breeze of unresolved tension from the east."
)
# LINE is 115 characters: within the competition's 120-character cap,
# single line, no trailing newline written, valid UTF-8.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
