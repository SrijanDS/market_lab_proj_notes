# Backtest code

This code rebuilds the IPO results on your own machine, so you don't have to take my numbers on trust. [View the code on GitHub](https://github.com/SrijanDS/market_lab_proj_notes/tree/main/ipo-listing-gains/backtest).

There are two steps.

**1. Fetch the prices.** `fetch_prices.py` goes through the IPO list and asks Yahoo Finance for each stock's first few weeks of trading. It saves the results to `out/prices.csv` on your machine. I don't commit price data to this repo, because Yahoo's terms don't allow it to be shared again.

**2. Run the rule.** `backtest.py` joins the IPO list with those prices, checks which IPOs pass the rule and prints the tables you'll see in the [results](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/results): overall, by year, by GMP band, and every pick that lost money.

## Running it

```bash
pip install -r requirements.txt
python fetch_prices.py      # takes a while; it pauses between requests
python backtest.py
```

You can change the rule and see what happens:

```bash
python backtest.py --gmp 20 --qib 5
python rejected_rules.py
```

To check that everything works without touching the internet, run it on the made-up sample in `tests/`:

```bash
python backtest.py --ipos tests/sample_ipos.csv --prices tests/sample_prices.csv
```

## Things worth knowing

- **Only old data.** By default, `backtest.py` drops any IPO that listed in the last 90 days. That's deliberate: this project only looks back, never at what's live.
- **Splits and bonuses.** Yahoo rewrites old prices after a stock split or bonus issue. The `split_factor` column in the IPO list undoes that, so the numbers match what people actually paid on listing day.
- **Missing prices.** Some IPOs aren't on Yahoo, or their history starts a day late. The script skips those and tells you which ones, rather than guessing.
- **The IPO list** is in `../data/ipos.csv`: 445 IPOs, listed up to 24 September 2026. It holds only public facts: dates, issue price, QIB subscription and final GMP, with the source of each GMP figure.
- **Rejected rules.** `rejected_rules.py` runs the versions of the rule I tested and dropped. One-month numbers only use IPOs whose first month ended at least 3 months ago.
