"""Test the versions of the rule I tried and dropped, and print the tables.

Uses the same inputs as backtest.py. One-month numbers only use IPOs whose
first month of trading ended at least ~3 months ago (cutoff minus 31 days).

Usage:
    python rejected_rules.py --cutoff 2026-09-24
"""

import argparse
from datetime import date, timedelta

import pandas as pd

from backtest import summarise, table


def hold_from_open(df):
    """% move from the listing-day open to the close one month later."""
    return ((1 + df["close_1m_pct"] / 100) / (1 + df["listing_open_pct"] / 100) - 1) * 100


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ipos", default="../data/ipos.csv")
    parser.add_argument("--prices", default="out/prices.csv")
    parser.add_argument("--cutoff", default=None)
    args = parser.parse_args()

    cutoff = pd.Timestamp(args.cutoff or date.today() - timedelta(days=90))
    cutoff_1m = cutoff - pd.Timedelta(days=31)

    df = pd.read_csv(args.ipos, parse_dates=["listed"]).merge(pd.read_csv(args.prices), on="name")
    df = df[df["listed"] <= cutoff].dropna(subset=["final_gmp_pct", "listing_open_pct"])
    gmp, qib = df["final_gmp_pct"], df["qib_ex_anchor"]

    print(f"# Rejected rules, IPOs listed up to {cutoff.date()}\n")

    print("## 1. Does the QIB test matter?\n")
    print(table([
        ("GMP ≥15%, no QIB test", summarise(df[gmp >= 15])),
        ("GMP ≥15% and QIB ≥10x (the rule)", summarise(df[(gmp >= 15) & (qib >= 10)])),
        ("GMP ≥15% and QIB ≥20x", summarise(df[(gmp >= 15) & (qib >= 20)])),
    ]))
    removed = df[(gmp >= 15) & (qib < 10)].sort_values("listed")
    print(f"\nGMP passed but QIB under 10x ({len(removed)} IPOs):\n")
    cols = ["name", "listed", "final_gmp_pct", "qib_ex_anchor", "listing_open_pct"]
    print(removed[cols].assign(listed=removed["listed"].dt.date).to_markdown(index=False))

    print("\n## 2. A lower GMP bar\n")
    print(table([
        ("GMP ≥15% and QIB ≥10x (the rule)", summarise(df[(gmp >= 15) & (qib >= 10)])),
        ("GMP ≥10% and QIB ≥10x", summarise(df[(gmp >= 10) & (qib >= 10)])),
        ("Only the extra IPOs: GMP 10–15%, QIB ≥10x", summarise(df[(gmp >= 10) & (gmp < 15) & (qib >= 10)])),
    ]))

    print(f"\n## 3. Strong QIB but low GMP (one-month numbers: IPOs listed up to {cutoff_1m.date()})\n")
    hi = df[(qib >= 8) & (gmp < 10)]
    lo = df[(qib < 8) & (gmp < 10)]
    print(table([
        ("QIB ≥8x, GMP under 10%: listing open", summarise(hi)),
        ("QIB <8x, GMP under 10%: listing open", summarise(lo)),
    ]))
    m = df[df["listed"] <= cutoff_1m].copy()
    m["hold"] = hold_from_open(m)
    mhi = m[(m["qib_ex_anchor"] >= 8) & (m["final_gmp_pct"] < 10)]
    mlo = m[(m["qib_ex_anchor"] < 8) & (m["final_gmp_pct"] < 10)]
    print()
    print(table([
        ("QIB ≥8x, GMP under 10%: issue price to 1 month", summarise(mhi, "close_1m_pct")),
        ("QIB ≥8x, GMP under 10%: listing open to 1 month", summarise(mhi, "hold")),
        ("QIB <8x, GMP under 10%: issue price to 1 month", summarise(mlo, "close_1m_pct")),
    ]))

    print(f"\n## 4. Holding the rule's picks for a month (IPOs listed up to {cutoff_1m.date()})\n")
    p = m[(m["final_gmp_pct"] >= 15) & (m["qib_ex_anchor"] >= 10)]
    print(table([
        ("Sell at the listing open", summarise(p, "listing_open_pct")),
        ("Hold: issue price to 1 month", summarise(p, "close_1m_pct")),
        ("Extra move from the open to 1 month", summarise(p, "hold")),
    ]))


if __name__ == "__main__":
    main()
