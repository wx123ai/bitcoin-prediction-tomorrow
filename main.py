#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the 6 December 2026 close
to /output/entry.txt. Python standard library only, no network, no
randomness, no clock: the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

FORECAST = (
    "Bitcoin closes 6 December at $46,200. After the $41,541 "
    "capitulation low and $3.7B liquidated, forced selling is spent "
    "and BTC reclaimed $44,000; a relief bounce to $46,000\u2013$47,000 "
    "support is likeliest. Wrong below $41,500 \u2014 that breaks the "
    "low and opens $38,000."
)


def main() -> int:
    # Gate: UTF-8 text, 1-280 characters, not whitespace-only.
    if not 1 <= len(FORECAST) <= 280 or not FORECAST.strip():
        print("forecast must be 1-280 characters", file=sys.stderr)
        return 1
    # The forecast must name its target close and its invalidation level.
    if "$46,200" not in FORECAST or "$41,500" not in FORECAST:
        print("forecast must name its target close and invalidation level",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(FORECAST, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != FORECAST:
        print("output differs from forecast", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
