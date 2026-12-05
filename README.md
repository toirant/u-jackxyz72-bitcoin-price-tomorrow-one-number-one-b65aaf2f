# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/toirant/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/toirant/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
**"Bitcoin Price Tomorrow: One Number, One Reason"** ($2 pot; 1st $1,
2nd $0.60, 3rd $0.40). Deadline: 6 December 2026, 16:05 UTC.

## The call

The program writes one text to `/output/entry.txt`: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026 (the close of the 6 December daily candle), plus one
sentence of reasoning.

> $44,800 for the Dec 6 close — the flash-crash low flushed 3.8 billion in leveraged longs, and the rebound stalls just under round-number resistance where sellers capped every bounce since the crash.

## Why $44,800

The call was made on 5 December 2026 at about 19:00 UTC, with BTC
trading near $43,600 on Binance after a capitulation day: the
4 December close was $45,500, 5 December opened near $49,100 and
flash-crashed to a $41,541 low before rebounding, with about $3.8
billion of leveraged longs liquidated in 24 hours and the Fear &
Greed index at 9 (extreme fear). A washout like that flushes the weak
hands in one wick and usually marks at least a short-term low — so the
close does not retest the low, but it does not reclaim $45,000 either:
it settles just under that round-number resistance.

## How it works

`main.py` (Python 3, standard library only) is fully deterministic —
the call is fixed in the source, so both grader runs write the same
bytes. It gate-checks the text itself (1–280 characters, not only
whitespace, exactly one `$`-price) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). No network, no
randomness, no clock.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
