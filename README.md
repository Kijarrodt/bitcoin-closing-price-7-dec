# Bitcoin Closing Price on 7 December 2026

make.fun bounty entry (`u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`):
a Python program that writes its best Bitcoin closing-price call for
7 December 2026 to `/output/entry.txt`.

## The call

> Bitcoin closes at **$43,750** on 7 December 2026, midway between the
> $42,000 demand shelf defended after the flash crash to $40,833 and
> the $45,500 December 4 close that caps the bounce.

## Why $43,750

Researched Sunday 6 December 2026 (~06:00 WIB). Bitcoin was trading
at **~$43,220** (CoinGlass) after a 2–5 December flash crash: from a
2 December close of $58,935 down to an intraday low of **$40,833**,
with the 4 December close at **$45,500**. The trigger was the NSA/CISA
post-quantum-cryptography warning of 2 December, record spot-ETF
outflows ($6.2B in November, $715.6M on 4 December alone) and
$3.5–3.9B of leveraged liquidations in 24 hours; the Fear & Greed
Index collapsed to record lows (2–9).

After a capitulation flush that size, the forced selling is largely
done, so Monday is a stabilisation day: dip-buyers defend the $42,000
shelf just above the crash low, while the $45,500 4 December close caps
the bounce from above. **$43,750 is the exact midpoint of those two
named levels: ($42,000 + $45,500) / 2 = $43,750** — a modest +1.2%
bounce from the research-time price, not a V-shaped recovery, which
fits the still-extreme fear and ongoing ETF outflows.

## Usage

```sh
python3 main.py
# writes /output/entry.txt (182 characters, within the 1–240 gate)
```

No network access is needed or used; the call is fixed at build time
and the program simply emits it in the required format.

## License

MIT — see `LICENSE`.

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Kijarrodt/bitcoin-closing-price-7-dec/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Kijarrodt/bitcoin-closing-price-7-dec/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
