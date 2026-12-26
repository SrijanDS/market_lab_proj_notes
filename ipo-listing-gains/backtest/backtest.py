"""Apply the listing-gains rule to historical IPOs and print the result tables.

Inputs:
  ../data/ipos.csv   the IPO list (public facts: dates, issue price, QIB, GMP)
  out/prices.csv     listing-day moves, made by fetch_prices.py

Usage:
    python backtest.py
    python backtest.py --gmp 15 --qib 10 --cutoff 2026-09-24
"""

import argparse
from datetime import date, timedelta

import pandas as pd

GMP_BANDS = [(-1000, 0.001, "GMP 0 or below"), (0.001, 10, "0–10%"),
             (10, 15, "10–15%"), (15, 25, "15–25%"),
             (25, 50, "25–50%"), (50, 10_000, "50% and up")]


def summarise(df, col="listing_open_pct"):
    """One row of stats for a set of IPOs."""
    r = df[col].dropna()
    if r.empty:
        return {"IPOs": 0, "Profitable": "–", "Average": "–", "Median": "–", "Worst": "–"}
    return {
        "IPOs": len(r),
        "Profitable": f"{(r > 0).mean():.0%}",
        "Average": f"{r.mean():+.1f}%",
        "Median": f"{r.median():+.1f}%",
        "Worst": f"{r.min():+.1f}%",
    }


def table(rows):
    """Render a list of (label, stats) pairs as a markdown table."""
    out = pd.DataFrame([{"Set": label, **stats} for label, stats in rows])
    return out.to_markdown(index=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ipos", default="../data/ipos.csv")
    parser.add_argument("--prices", default="out/prices.csv")
    parser.add_argument("--gmp", type=float, default=15.0, help="minimum GMP %% of upper band")
    parser.add_argument("--qib", type=float, default=10.0, help="minimum QIB subscription (x)")
    parser.add_argument("--cutoff", default=None,
                        help="latest listing date to include (default: 90 days ago)")
    args = parser.parse_args()

    # Only use IPOs that listed at least ~3 months ago.
    cutoff = pd.Timestamp(args.cutoff or date.today() - timedelta(days=90))

    ipos = pd.read_csv(args.ipos, parse_dates=["listed"])
    prices = pd.read_csv(args.prices)
    df = ipos.merge(prices, on="name", how="inner")
    df = df[df["listed"] <= cutoff].copy()
    df = df.dropna(subset=["final_gmp_pct", "listing_open_pct"])

    df["passes"] = (df["final_gmp_pct"] >= args.gmp) & (df["qib_ex_anchor"] >= args.qib)
    picks = df[df["passes"]]

    print(f"# Results: GMP ≥{args.gmp:g}% and QIB ≥{args.qib:g}x, "
          f"IPOs listed up to {cutoff.date()}\n")

    print("## Overall\n")
    print(table([
        ("All IPOs", summarise(df)),
        (f"GMP ≥{args.gmp:g}% only", summarise(df[df["final_gmp_pct"] >= args.gmp])),
        ("Passes the rule", summarise(picks)),
        ("Fails the rule", summarise(df[~df["passes"]])),
    ]))

    print("\n## By year (IPOs that pass the rule)\n")
    print(table([(str(y), summarise(g)) for y, g in picks.groupby(picks["listed"].dt.year)]))

    print("\n## By GMP band (all IPOs)\n")
    print(table([(label, summarise(df[(df["final_gmp_pct"] >= lo) & (df["final_gmp_pct"] < hi)]))
                 for lo, hi, label in GMP_BANDS]))

    losers = picks[picks["listing_open_pct"] <= 0].sort_values("listing_open_pct")
    print(f"\n## Picks that lost money or listed flat ({len(losers)})\n")
    cols = ["name", "listed", "final_gmp_pct", "qib_ex_anchor", "listing_open_pct"]
    print(losers[cols].assign(listed=losers["listed"].dt.date).to_markdown(index=False))


if __name__ == "__main__":
    main()
