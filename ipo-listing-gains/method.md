# Method: the IPO listing-gains rule

> Educational study of historical data. Not a recommendation on any IPO. See the [DISCLAIMER](../DISCLAIMER.md).

## The question

Indian mainboard IPOs often open well above or below their issue price on listing day. Using only what is public on the **last day of bidding**, can a simple rule separate the IPOs that tend to list well from those that don't?

## The rule studied

An IPO **passes** the rule if, on the closing day of bidding, both are true:

1. **Grey market premium (GMP) ≥ 15%** of the upper price band.
   GMP % = GMP ÷ upper price band × 100.
2. **QIB subscription (excluding the anchor portion) ≥ 10x** by the close of bidding.

Otherwise it **fails**. The outcome measured is the **listing-day open price versus the issue price**. The study assumes the position is closed at that open and is not held afterwards.

## Definitions

- **Mainboard IPO:** an IPO listed on the main NSE/BSE boards. SME IPOs, InvITs and REITs are excluded.
- **Upper price band:** the top of the announced price range. Most retail bids are made at this "cut-off" price, so it is used as the issue price.
- **GMP:** the unofficial premium quoted for IPO shares before they list. It is not published by any exchange or regulator.
- **QIB (ex-anchor):** how many times the qualified institutional buyer portion was bid for, not counting shares already placed with anchor investors before the issue opened.
- **Listing gain:** (listing-day open − issue price) ÷ issue price.

## Why these two filters

- **GMP** is a rough, crowd-sourced guess at where the stock will open. The study tests whether a high threshold makes it a useful filter.
- **QIB demand** is the institutional side. It is official exchange data, so it acts as a cross-check on the unofficial GMP.

## Data sources

| Data | Source | Notes |
|---|---|---|
| IPO list, issue price, dates | Exchange and public IPO tracker pages | Closing dates cross-checked in two sources |
| GMP | Public historical GMP datasets and tracker pages | Final pre-listing GMP, not the closing-day figure (see below) |
| QIB subscription | Exchange subscription data via tracker pages | Ex-anchor figures |
| Listing-day open | Public price data, fetched by code | Not redistributed in this repo |

## Assumptions and known weaknesses

- **GMP timing:** the backtest uses each IPO's *final pre-listing* GMP, which can differ from the figure on the closing day.
- **GMP is unofficial:** different trackers often quote different figures, and some have stopped publishing GMP altogether.
- **Allotment isn't modelled:** popular IPOs are heavily oversubscribed, so most retail applicants get no shares. Results are per allotted lot, not per application.
- **Costs aren't modelled:** brokerage, taxes and the cost of locking up money during bidding are ignored.
- **QIB gaps:** for a few IPOs, QIB was looked up by hand; elsewhere it was inferred from total subscription.
- **Cut-off:** results only include IPOs that listed at least 3 months before publication.

## What comes next

- `results.md`: how the rule did, by year and by GMP band, including the cases that lost money.
- `rejected-rules.md`: variations that were tested and dropped.
