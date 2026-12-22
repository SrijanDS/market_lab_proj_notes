# IPO listing gains: a rule-based study

> This is a study of old data. It doesn't recommend any IPO. See the [DISCLAIMER](../DISCLAIMER.md).

**The question:** using only what's public on the last day of bidding, can a simple rule tell apart the Indian mainboard IPOs that tend to open well on listing day from the ones that don't?

**The rule I tested:** on the closing day,

1. the grey market premium (GMP) is at least 15% of the upper price band, and
2. QIB subscription, leaving out the anchor portion, is at least 10x.

I measure each IPO by its listing-day open price against its issue price.

## What's here so far

| Page | What it covers | Status |
|---|---|---|
| [Method](method.md) | The rule, the definitions, where the data comes from and where it can go wrong | Done |
| [Backtest code](backtest/) | Two scripts that rebuild the results on your own machine | Done |
| Results | How the rule did by year and by GMP band, and every pick that lost money | Next |
| Rejected rules | Versions of the rule I tested and dropped, and why | Coming |

Every result uses IPOs that listed at least 3 months earlier, up to September 2026.
