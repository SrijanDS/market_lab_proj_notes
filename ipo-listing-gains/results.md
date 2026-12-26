# Results: how the rule did

I ran the rule on 445 Indian mainboard IPOs that listed between January 2018 and 24 September 2026. 192 of them passed. Of those 192, 186 opened above their issue price on listing day, and the average gain at the open was 44.6%. The 253 that failed averaged 2.5%.

Each number below is the move from the issue price to the listing-day open, as if you had been allotted shares and sold them at the open. "Profitable" means the open was above the issue price. An IPO that opened exactly flat counts as not profitable.

## Overall

| Set | IPOs | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| All IPOs | 445 | 73% | +20.6% | +10.2% | −39.6% |
| GMP ≥15% only | 196 | 97% | +44.4% | +35.8% | −10.1% |
| Passes the rule | 192 | 97% | +44.6% | +35.7% | −10.1% |
| Fails the rule | 253 | 56% | +2.5% | +1.7% | −39.6% |

GMP does nearly all the work. Adding the QIB test changes the picture by four IPOs out of 196. The [rejected rules](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/rejected-rules) page looks at those four.

## By year

The rule held up in every year, though some years had only a handful of picks.

<figure class="board figure"><p class="board-title">Median listing-day open of the rule's picks, by year</p><div class="viz" data-chart='{"title":"Median listing-day open of picks by year","rows":[{"label":"2018 (3)","value":36.8,"tip":"3 picks, all opened higher"},{"label":"2019 (3)","value":24.3,"tip":"3 picks, all opened higher"},{"label":"2020 (6)","value":80.5,"tip":"6 picks, all opened higher"},{"label":"2021 (29)","value":51.5,"tip":"29 picks, 97% opened higher"},{"label":"2022 (7)","value":32.5,"tip":"7 picks, all opened higher"},{"label":"2023 (29)","value":40.7,"tip":"29 picks, all opened higher"},{"label":"2024 (52)","value":36.7,"tip":"52 picks, 96% opened higher"},{"label":"2025 (31)","value":26.6,"tip":"31 picks, 97% opened higher"},{"label":"2026 (32)","value":32.5,"tip":"32 picks to 24 Sep, 94% opened higher"}]}'></div><figcaption class="board-note">Number of picks in brackets. The table below has the full figures.</figcaption></figure>

| Year | Picks | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| 2018 | 3 | 100% | +36.2% | +36.8% | +2.7% |
| 2019 | 3 | 100% | +27.3% | +24.3% | +16.7% |
| 2020 | 6 | 100% | +75.4% | +80.5% | +23.4% |
| 2021 | 29 | 97% | +64.8% | +51.5% | −5.0% |
| 2022 | 7 | 100% | +31.2% | +32.5% | +10.6% |
| 2023 | 29 | 100% | +48.8% | +40.7% | +0.8% |
| 2024 | 52 | 96% | +48.4% | +36.7% | −1.5% |
| 2025 | 31 | 97% | +26.7% | +26.6% | 0.0% |
| 2026 (to Sep) | 32 | 94% | +33.0% | +32.5% | −10.1% |

Among the years with at least ten picks, 2025 was the weakest, with a median gain of about 27%. 2026 so far is about 33%, level with 2022 and below most other years.

## By GMP band

This is the clearest view of what GMP tells you. Every band up is better than the one below it.

<figure class="board figure"><p class="board-title">Median listing-day open, by final GMP</p><div class="viz" data-chart='{"title":"Median listing-day open by GMP band","rule":{"before":3,"label":"The rule starts here: GMP 15% or more"},"rows":[{"label":"0 or below","value":-3.2,"tip":"74 IPOs, 27% opened above issue price"},{"label":"0–10%","value":2.8,"tip":"128 IPOs, 60% opened above issue price"},{"label":"10–15%","value":11.8,"tip":"47 IPOs, 85% opened above issue price"},{"label":"15–25%","value":16.8,"tip":"48 IPOs, 88% opened above issue price"},{"label":"25–50%","value":34.1,"tip":"91 IPOs, all opened above issue price"},{"label":"50% and up","value":77.2,"tip":"57 IPOs, all opened above issue price"}]}'></div><figcaption class="board-note">All 445 IPOs, whether or not they passed the QIB test.</figcaption></figure>

| Final GMP | IPOs | Profitable | Average | Median | Worst |
|:--|--:|:--|:--|:--|:--|
| 0 or below | 74 | 27% | −5.6% | −3.2% | −39.6% |
| 0–10% | 128 | 60% | +3.0% | +2.8% | −15.3% |
| 10–15% | 47 | 85% | +10.8% | +11.8% | −8.8% |
| 15–25% | 48 | 88% | +17.1% | +16.8% | −10.1% |
| 25–50% | 91 | 100% | +34.0% | +34.1% | +0.8% |
| 50% and up | 57 | 100% | +84.0% | +77.2% | +13.5% |

The 15% line sits where the losses become rare, but in the 15–25% band about one IPO in eight still lost money or opened flat. Above 25%, no IPO in this data opened below its issue price.

## The picks that lost money or opened flat

Six of the 192 picks didn't make money at the open. The worst was a 10.1% loss.

| IPO | Listed | Final GMP | QIB | Listing open |
|:--|:--|--:|--:|--:|
| Skyways Air Services | 1 Sep 2026 | 23.2% | 139.7x | −10.1% |
| Windlas Biotech | 16 Aug 2021 | 17.4% | 24.1x | −5.0% |
| Deepak Builders & Engineers India | 28 Oct 2024 | 15.8% | 13.9x | −1.5% |
| Aadhar Housing Finance | 15 May 2024 | 15.2% | 76.4x | 0.0% |
| Indogulf Cropsciences | 3 Jul 2025 | 16.2% | 34.2x | 0.0% |
| Symbiotec Pharmalab | 1 Sep 2026 | 18.7% | 181.2x | 0.0% |

Five of the six had GMP under 20%. A big QIB number didn't protect any of them.

## What these numbers don't tell you

- **They use the final GMP before listing, not the figure on the closing day.** The rule is meant to run on the closing day. GMP often moves in the days between closing and listing, so a live check would see different numbers.
- **They assume you got shares.** Popular IPOs are heavily oversubscribed, and most retail applicants get nothing. A 97% hit rate per allotted lot is not a 97% hit rate per application.
- **They ignore costs.** Brokerage, taxes and the money blocked while you wait for allotment are left out.
- **Some years are thin.** 2018, 2019, 2020 and 2022 have fewer than ten picks each.

## The data

- **IPO list:** 445 mainboard IPOs in [data/ipos.csv](https://github.com/SrijanDS/market_lab_proj_notes/blob/main/ipo-listing-gains/data/ipos.csv), with each one's issue price, QIB subscription, final GMP and where the GMP came from. Most GMP figures from 2020 onward come from a public InvestorGain dataset, and the older ones from ipoguru, ipostation and upstox pages.
- **Left out:** IPOs with no GMP on record, five early IPOs whose GMP was only noted as "very high", and IPOs with no usable price history on Yahoo Finance. InvITs, REITs and SME IPOs aren't included.
- **Prices:** listing-day opens come from Yahoo Finance, adjusted back to rupees for later splits and bonuses. They aren't stored in this repo. The [backtest code](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/backtest/) fetches them for you.

To get these tables yourself:

```bash
cd ipo-listing-gains/backtest
python fetch_prices.py
python backtest.py --cutoff 2026-09-24
```
