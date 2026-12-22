# Roadmap

What gets published, and when. Every item follows the ground rules in the [README](README.md): no live calls, price data at least 3 months old, no personal results.

## Phase 1: IPO listing gains (first launch)

1. **Method note.** What the rule is (GMP ≥15% of the upper price band and QIB ex-anchor ≥10x on the closing day), why listing-day gains, and what each filter is meant to catch.
2. **Backtest write-up.** Mainboard IPOs from 2021 up to a cut-off at least 3 months back: results by year and by GMP band, losing cases and caveats (final vs closing-day GMP, missing data, allotment odds).
3. **Backtest code.** Scripts to rebuild the dataset from public sources and reproduce every table. Prices are fetched by the script, not stored in the repo.
4. **Negative results.** Rules that were tested and rejected, such as "high QIB but low GMP", and why.
5. **How the agent works.** How an AI agent runs the same checklist on a schedule (sources, fallbacks, cross-checks, timing), written as an engineering case study, with outputs described generically and no live verdicts.

## How this repo is updated

- **Weekly:** one write-up, in `notes/`, on a method, a dataset or a backtest (data at least 3 months old).
- **Quarterly:** an update to this roadmap: what was done, and what's planned next.

## Phase 2: Quant portfolio notes

Factor-style rules, rebalancing logic and backtests on old data.

## Phase 3: SME IPO notes

How SME IPOs differ (liquidity, lot sizes, data quality), tested on old data.
