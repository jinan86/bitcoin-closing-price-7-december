#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry §436.

Writes one exact BTC/USDT daily-close call for 7 December 2026 plus one
sentence of concrete reasoning to /output/entry.txt.

Grounding (checked 6 Dec 2026 ~03:47 WIB / 5 Dec 20:47 UTC, Binance):
- Spot BTC/USDT: $43,181.
- 5 Dec daily candle (UTC, in progress): open $45,503, high $45,900,
  low $40,843, last $43,186 — a flush to $40,843, then a reclaim of $42,000.
- 4 Dec daily close: $45,500 (open $52,853, low $41,501).
- 3 Dec daily close: $52,858.

Call: $44,318 — above spot, below the $45,500 prior close turned
resistance. The $40,843 flush low holds as support, the bounce off it
reclaims $42,000, and the relief rally stalls just under $45,500.

Stdlib only, no network, deterministic: the entry text is a constant.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes 7 December at $44,318, holding above the $40,843 "
    "flush low, with the relief bounce stalling just below the $45,500 "
    "prior close turned resistance."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
