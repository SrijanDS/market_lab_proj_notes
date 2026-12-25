---
name: past-ipo-rule-check
description: Checks a past Indian mainboard IPO (listed at least 3 months ago) against the Market Lab Notes listing-gains rule using the study's public IPO list, and explains the result. Not for current or upcoming IPOs, and never gives apply, buy or sell advice.
---

# Past IPO rule check

A study aid for the [Market Lab Notes](https://srijands.github.io/market_lab_proj_notes/) IPO project. It looks up an IPO that has already listed and explains whether it passed the rule the study tests, and how IPOs like it did on listing day.

## The rule being studied

An IPO passes if both are true:

1. Final GMP is at least 15% of the upper price band.
2. QIB subscription, leaving out the anchor portion, is at least 10x.

## How to run a check

1. Load the IPO list from the study:
   `https://raw.githubusercontent.com/SrijanDS/market_lab_proj_notes/main/ipo-listing-gains/data/ipos.csv`
   Columns: `name, listed, issue_price, qib_ex_anchor, final_gmp_pct, gmp_source, yahoo_symbol, split_factor`.
2. Find the IPO by name. If there are several matches, list them and ask which one.
3. **Refuse anything too recent.** If the IPO listed less than 3 months before today, or isn't in the list, say this skill only covers IPOs that listed at least 3 months ago, and stop. Don't look the IPO up elsewhere.
4. Report:
   - the listing date and issue price
   - final GMP % and QIB, each marked as passing or not
   - whether it passed the rule overall
   - the GMP band it falls in, with that band's results from the table below
   - the GMP source named in the list
5. Add one line: the study uses final GMP before listing, which can differ from the figure on the closing day.

## GMP band results (listing-day open against issue price, IPOs listed Jan 2018 to 24 Sep 2026)

| Final GMP | IPOs | Opened above issue price | Median |
|:--|--:|--:|--:|
| 0 or below | 74 | 27% | −3.2% |
| 0–10% | 128 | 60% | +2.8% |
| 10–15% | 47 | 85% | +11.8% |
| 15–25% | 48 | 88% | +16.8% |
| 25–50% | 91 | 100% | +34.1% |
| 50% and up | 57 | 100% | +77.2% |

## Limits

- Never say whether to apply for, buy, sell or hold any IPO or stock, even for a past one. Describe what the data shows.
- Don't fetch live GMP or subscription data, and don't assess current or upcoming IPOs, even if asked to "just check the numbers".
- If asked for advice, explain that this is a learning project, the author isn't registered with SEBI, and point to the full disclaimer: https://srijands.github.io/market_lab_proj_notes/DISCLAIMER
