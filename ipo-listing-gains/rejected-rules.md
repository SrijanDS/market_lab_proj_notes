# Rejected rules: what I tested and dropped

Before settling on the rule, I tried a few versions of it. None of them beat the simple version, and one looked tempting but turned out to be close to a coin flip. All the numbers use the same 445 IPOs as the [results](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/results), listed up to 24 September 2026. The one-month numbers stop at IPOs listed by 24 August 2026.

## 1. A stricter QIB test (20x instead of 10x)

I started with QIB at 20x, then lowered it to 10x. It barely matters either way.

| Rule | Picks | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| GMP ≥15%, no QIB test | 196 | 97% | +44.4% | +35.8% | −10.1% |
| GMP ≥15% and QIB ≥10x (the rule) | 192 | 97% | +44.6% | +35.7% | −10.1% |
| GMP ≥15% and QIB ≥20x | 189 | 97% | +45.0% | +35.8% | −10.1% |

The QIB test removed only four IPOs in nine years, and all four made money:

| IPO | Listed | Final GMP | QIB | Listing open |
|:--|:--|--:|--:|--:|
| Antony Waste Handling Cell | 1 Jan 2021 | 55.6% | 9.7x | +38.4% |
| Nureca | 25 Feb 2021 | 28.8% | 3.1x | +53.8% |
| HP Adhesives | 27 Dec 2021 | 32.9% | 1.8x | +15.0% |
| Hariom Pipe Industries | 13 Apr 2022 | 16.3% | 1.9x | +43.8% |

So in this data the QIB test has never saved anyone from a loss. I kept it at 10x as a sanity check on the unofficial GMP figure, because QIB is official exchange data. A 20x bar would just drop a few more good IPOs.

## 2. A lower GMP bar (10% instead of 15%)

Lowering the bar to 10% adds 38 IPOs. They mostly make money, but not much.

| Rule | Picks | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| GMP ≥15% and QIB ≥10x (the rule) | 192 | 97% | +44.6% | +35.7% | −10.1% |
| GMP ≥10% and QIB ≥10x | 230 | 96% | +39.0% | +31.6% | −10.1% |
| Only the extra 38 (GMP 10–15%) | 38 | 89% | +11.1% | +11.8% | −6.3% |

An 11% typical gain is real, but GMP is a noisy, unofficial number. A figure of 12% on closing day can easily be 8% by listing day. I kept 15% to leave room for that.

## 3. Strong QIB demand but low GMP

This one looked worth testing. When institutions bid heavily (QIB 8x or more) but the grey market is quiet (GMP under 10%), does the stock rise anyway, either at listing or over the first month?

| Group | IPOs | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| QIB ≥8x, GMP under 10%: listing open | 90 | 58% | +2.7% | +2.5% | −15.3% |
| QIB <8x, GMP under 10%: listing open | 112 | 40% | −2.4% | 0.0% | −39.6% |

Strong QIB demand does help. It lifts the chance of a positive open from 40% to 58%. But the typical gain is under 3%, and the worst case is a 15% loss.

Holding for a month doesn't fix this. These one-month numbers only use IPOs listed up to 24 August 2026, so that every price used is at least three months old.

| Group | IPOs | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| QIB ≥8x, GMP under 10%: issue price to 1 month | 86 | 64% | +6.4% | +3.0% | −36.3% |
| QIB ≥8x, GMP under 10%: listing open to 1 month | 86 | 53% | +3.6% | +1.5% | −34.8% |
| QIB <8x, GMP under 10%: issue price to 1 month | 105 | 40% | −0.2% | −3.1% | −55.7% |

Buying at the listing open and holding for a month was positive only 53% of the time. QIB works more like a floor than a signal: it makes a bad outcome less likely, but it doesn't make a good one likely. I dropped it.

## 4. Holding the picks instead of selling at the open

The rule sells at the listing-day open. Would holding the picks for a month have done better?

Like the one-month numbers above, this only uses IPOs listed up to 24 August 2026. That's why there are 176 picks here, not the 192 on the [results](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/results) page, and why the worst case at the open is −5% rather than −10.1%.

| Approach | Picks | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| Sell at the listing open | 176 | 98% | +45.8% | +36.5% | −5.0% |
| Hold: issue price to 1 month | 176 | 89% | +46.3% | +38.1% | −21.1% |
| Extra move from the open to 1 month | 176 | 43% | +0.8% | −4.2% | −41.8% |

The average barely changes. But the share of picks that made money drops from 98% to 89%, and the worst case goes from −5% to −21%. After the open, the typical pick drifted down. Most of the gain shows up at the open, so the rule stops there.

## Run it yourself

```bash
cd ipo-listing-gains/backtest
python rejected_rules.py --cutoff 2026-09-24
```
