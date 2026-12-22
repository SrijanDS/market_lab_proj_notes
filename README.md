# Market Lab Notes

> **Not investment advice.** I am not registered with SEBI as an investment adviser or research analyst. Everything here is a personal learning project about methods, code and historical data. Nothing here tells you to buy, sell, apply for or hold any security. Read the full [DISCLAIMER](DISCLAIMER.md) before using anything in this repo.

Notes from a side project: building simple, rule-based tools for Indian markets, testing them on historical data, and writing up what worked, what didn't and how the tooling was built.

The focus is the **method**: how a rule is defined, how it is backtested, where the data comes from, what the caveats are, and how an AI agent can run a repeatable checklist. It is not a tips service, and it never will be.

## Ground rules for this repo

- **No live calls.** No apply/skip, buy/sell or target posts on any current or upcoming IPO or stock.
- **Old data only.** Any analysis that uses market prices uses data that is **at least 3 months old**.
- **No personal results.** No claims about my own returns, trades, holdings or P&L.
- **No paid anything.** No paid groups, no Telegram/WhatsApp tips, no referral or affiliate links. If someone claims to sell "my" calls, it isn't me.
- **Show the caveats.** Every result comes with its data sources, assumptions and the ways it can be wrong.

## Projects

| Project | What it is | Status |
|---|---|---|
| [IPO listing gains](ipo-listing-gains/) | A two-filter rule (grey market premium and QIB subscription) for Indian mainboard IPOs, tested on listing-day outcomes since 2021 | First write-up in progress |
| Quant portfolio notes | Factor-style portfolio rules, tested on historical data | Planned |
| SME IPO notes | How SME IPOs differ from mainboard, tested on historical data | Planned |

## Repo layout

```
README.md            this page
DISCLAIMER.md        full disclaimer (applies to everything here)
ROADMAP.md           what gets published, and when
ipo-listing-gains/   method, backtest code and write-ups for the IPO project
notes/               dated build-log notes
docs/                longer explainers
```

## Data

Data comes from public sources, which are named in each write-up. Where a source's terms don't allow redistribution (for example, price data from Yahoo Finance), this repo publishes the **code to fetch it**, not the data itself.

## About

Built by Srijan as a learning project in data and AI tooling.

Code in this repo is shared under the [MIT License](LICENSE) unless a file says otherwise.
