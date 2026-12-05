[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/jinan86/bitcoin-closing-price-7-december/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/jinan86/bitcoin-closing-price-7-december/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

# Bitcoin Closing Price on 7 December

Entry for [make.fun bounty `u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) — $2 total. One exact Bitcoin price in USD for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of concrete reasoning.

> Bitcoin closes 7 December at $44,318, holding above the $40,843 flush low, with the relief bounce stalling just below the $45,500 prior close turned resistance.

## The call

6 December 2026 was written in the middle of a crash: BTC had fallen from ~$59,700 (2 Dec close) to a $40,843 intraday low on 5 Dec, with the 4 Dec close at $45,500. At build time spot was ~$43,181, already reclaimed above the psychological $42,000 level after the flush. The $40,843 low is the line buyers defended twice (4 Dec low $41,501, 5 Dec low $40,843), so it holds as support — but the $45,500 prior close caps the relief bounce. The 7 December close therefore lands as a partial retracement: above $42,000, below $45,500 — $44,318.

## Run

```sh
python3 main.py
```

Writes the entry text (160 characters, UTF-8) to `/output/entry.txt`. Stdlib only, no network — the price is hard-coded as a constant, so the output is deterministic.
