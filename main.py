#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast (<=140 chars).

Writes a single vivid, specific forecast line about how chaotic the
2027 economic crisis will be to /output/entry.txt.
"""

import os

FORECAST = (
    # 130 characters: dated scene, a price, a locked shelf, a spoken line.
    "June 2027: eggs $11 a dozen, milk behind locked glass, and a dad "
    "tells his kids, 'Cereal for dinner again \u2014 the card's maxed out.'"
)


def main() -> None:
    line = FORECAST.strip()
    assert 1 <= len(line) <= 140, f"forecast must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "forecast must be a single line"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
