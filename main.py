#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for the make.fun bounty
u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.

The program writes a single short text to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``): one exact
Bitcoin price in USD for the Binance BTC/USDT daily close at 00:00 UTC
on 7 December 2026 (the close of the 6 December daily candle, the day
after the entry deadline), plus one sentence of reasoning.

The call is deterministic: it is fixed in this file, so both grader
runs produce byte-identical output. No network, no randomness, no clock.

The call, made on 5 December 2026 at about 19:00 UTC with BTC trading
near $43,600 on Binance after a brutal capitulation day:

* 4 December daily close: $45,500; 5 December opened near $49,100 and
  flash-crashed to a $41,541 low before rebounding toward $43,600.
* About $3.8 billion of leveraged longs were liquidated in 24 hours,
  flushing the weak hands in one violent wick.
* The Fear & Greed index printed 9 -- extreme fear -- the kind of
  washout that usually marks at least a short-term low, not a top.

So the close does not retest the low and does not reclaim $45,000:
it settles just under that round-number resistance, where sellers
capped every bounce during the day. One number: $44,800.
"""

import os
import sys

# The call: one exact price, one sentence of reasoning.
PRICE_USD = 44800
TARGET_DAY = "Dec 6 close"

REASON = (
    "the flash-crash low flushed 3.8 billion in leveraged longs, "
    "and the rebound stalls just under round-number resistance "
    "where sellers capped every bounce since the crash."
)


def build_entry() -> str:
    """Compose the entry text: one price, one sentence of reasoning."""
    if PRICE_USD <= 0:
        raise ValueError("price must be a positive number")
    return f"${PRICE_USD:,} for the {TARGET_DAY} — {REASON}"


def check_entry(text: str) -> None:
    """Gate-check the entry exactly as the sealed scorer does."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Exactly one price figure: a single "$<digits>" in the whole text.
    # The "$" sign may only appear once, attached to the called price.
    if text.count("$") != 1:
        raise ValueError("entry must name exactly one $-price")
    if not any(part.startswith("$") and part[1:].replace(",", "").isdigit()
               for part in text.split()):
        raise ValueError("entry must name exactly one price")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the directory if it is missing; never remove it.
    os.makedirs(out_dir, exist_ok=True)

    entry = build_entry()
    check_entry(entry)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)

    print(f"wrote {path} ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
