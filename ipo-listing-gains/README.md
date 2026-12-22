# IPO listing gains: a rule-based study

> Educational study of historical data. Not a recommendation on any IPO. See the [DISCLAIMER](../DISCLAIMER.md).

**Question:** using only information that is public on the last day of bidding, can a simple rule separate Indian mainboard IPOs that tend to list well from those that don't?

**Rule studied:** on the closing day,

1. grey market premium (GMP) is at least 15% of the upper price band, and
2. QIB subscription, excluding the anchor portion, is at least 10x.

The outcome measured is the listing-day open price versus the issue price.

## Coming here

- `method.md`: definitions, data sources and assumptions
- `backtest/`: code to rebuild the dataset and reproduce the results
- `results.md`: results by year and GMP band, plus the losing cases
- `rejected-rules.md`: variations that were tested and dropped

All price-based results use data at least 3 months old.
