"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one exact BTC/USD close call for tomorrow to
<output_dir>/entry.txt, where <output_dir> comes from the
MAKEFUN_OUTPUT_DIR environment variable (default: /output).

The call is bearish and specific: a dated level, a clear direction,
and one catalyst. Spot bitcoin ETFs saw outflows into Friday while
BTC slipped below $47,000 toward $46,500, so tomorrow's thin
Saturday book is the mechanism: with few bids resting, those
outflows become a stop cascade through the round $46,000 level
and the close prints well under it, at $44,860.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "BTC closes tomorrow at $44,860, down, as Saturday's thin book "
    "turns today's spot-ETF outflows into a stop cascade through "
    "$46,000 with no bid before the close."
)


# Gate check, kept in the program: the bounty allows 1 to 160
# characters, one sentence, English. This line is 159 characters,
# names the exact close ($44,860), the direction (down), and the
# single catalyst (spot-ETF outflows hitting a thin Saturday book).
assert 1 <= len(ENTRY_TEXT) <= 160
assert ENTRY_TEXT.count(".") == 1


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write exactly the line, with no trailing newline.
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(entry_path)


if __name__ == "__main__":
    main()
