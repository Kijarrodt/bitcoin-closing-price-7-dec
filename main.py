#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

make.fun bounty: u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.

The program writes one text to /output/entry.txt: exactly one exact
Bitcoin price in USD for the 7 December 2026 daily close, plus one
sentence of concrete reasoning. No network access is needed (and none
is available in the grading sandbox): the call is fixed at build time
from research done on Sunday 6 December 2026, and the program simply
emits it in the required format.

The call
---------
Bitcoin closes 7 December 2026 at $43,750.

Why that number (research, 6 Dec 2026, ~06:00 WIB)
----------------------------------------------------
* Live price at research time: ~$43,220 (CoinGlass, 06:55 UTC+8) /
  $42,888 (Finnhub, 23:01 UTC 5 Dec). Price is stabilising in the
  low-$43k area after the flush.
* 2-5 Dec 2026 flash crash: BTC fell from a 2 Dec close of $58,935 to
  an intraday low of $40,833 on 5 Dec, with the 4 Dec close at $45,500.
  Trigger: the NSA/CISA post-quantum-cryptography warning of 2 Dec,
  record spot-ETF outflows ($6.2B in November, $715.6M on 4 Dec alone)
  and $3.5-3.9B of leveraged liquidations in 24 hours. Fear & Greed
  collapsed to record lows (readings of 2-9).
* After a capitulation flush of that size, the forced selling is
  largely done (leverage flushed, $4B of losses realised on 4 Dec
  alone per Glassnode), so Monday is a stabilisation day, not a
  fresh leg down: dip-buyers defend the $42,000 round-number shelf
  just above the crash low, while the $45,500 4 Dec close caps any
  bounce from above.
* $43,750 is the exact midpoint of those two named, checkable
  levels: ($42,000 + $45,500) / 2 = $43,750. It is a modest +1.2%
  bounce from the ~$43,220 research-time price: a dead-cat
  stabilisation, not a V-shaped recovery, which matches the still-
  extreme fear and ongoing ETF outflows.
"""

import os

# Exactly one price call plus exactly one sentence of reasoning.
# 182 characters, inside the 1-240 character gate.
ENTRY = (
    "Bitcoin closes at $43,750 on 7 December 2026, midway between the "
    "$42,000 demand shelf defended after the flash crash to $40,833 "
    "and the $45,500 December 4 close that caps the bounce."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: UTF-8 text, 1-240 characters, not only whitespace.
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
