"""Fetch listing-day and early prices for each IPO in the input list.

Prices come from Yahoo Finance through the yfinance package. They are saved
to out/prices.csv on your own machine and are never committed to this repo.

Usage:
    python fetch_prices.py --ipos ../data/ipos.csv --out out/prices.csv
"""

import argparse
import time
from pathlib import Path

import pandas as pd

# Trading days after listing at which we record the close.
HORIZONS = {"1w": 5, "2w": 10, "1m": 21}


def returns_for(row, history):
    """Turn one IPO's daily prices into % moves against the issue price.

    `history` is a yfinance DataFrame indexed by date, starting on listing day.
    Yahoo adjusts old prices for later splits and bonuses, so we multiply by
    `split_factor` to get back to the rupee prices traded at the time.
    """
    if history.empty:
        return None
    issue = float(row["issue_price"])
    factor = float(row.get("split_factor") or 1.0)
    opens = history["Open"] * factor
    closes = history["Close"] * factor

    def pct(price):
        return round((price / issue - 1) * 100, 2)

    out = {
        "name": row["name"],
        "listing_open_pct": pct(opens.iloc[0]),
        "day1_close_pct": pct(closes.iloc[0]),
    }
    for label, n in HORIZONS.items():
        out[f"close_{label}_pct"] = pct(closes.iloc[n]) if len(closes) > n else None
    return out


def main():
    import yfinance as yf  # imported here so backtest.py works without it

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ipos", default="../data/ipos.csv")
    parser.add_argument("--out", default="out/prices.csv")
    parser.add_argument("--pause", type=float, default=1.0,
                        help="seconds to wait between requests, to be polite to Yahoo")
    args = parser.parse_args()

    ipos = pd.read_csv(args.ipos, parse_dates=["listed"])
    rows, missing = [], []

    for _, row in ipos.iterrows():
        symbol = row.get("yahoo_symbol")
        if not isinstance(symbol, str) or not symbol:
            missing.append((row["name"], "no symbol"))
            continue
        start = row["listed"]
        end = start + pd.Timedelta(days=45)  # comfortably covers 21 trading days
        history = yf.Ticker(symbol).history(start=start, end=end, auto_adjust=False)
        # Yahoo sometimes starts a series late. If the first bar isn't the
        # listing date, the open isn't the listing open, so skip it.
        if history.empty or history.index[0].date() != start.date():
            missing.append((row["name"], "no price on listing day"))
        else:
            rows.append(returns_for(row, history))
        time.sleep(args.pause)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(args.out, index=False)
    print(f"Saved prices for {len(rows)} IPOs to {args.out}")
    if missing:
        print(f"Skipped {len(missing)}:")
        for name, why in missing:
            print(f"  {name}: {why}")


if __name__ == "__main__":
    main()
