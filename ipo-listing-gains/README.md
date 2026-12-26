# IPO listing gains: a rule-based study


**The question:** using only what's public on the last day of bidding, can a simple rule tell apart the Indian mainboard IPOs that tend to open well on listing day from the ones that don't?

**The rule I tested:** on the closing day,

1. the grey market premium (GMP) is at least 15% of the upper price band, and
2. QIB subscription, leaving out the anchor portion, is at least 10x.

I measure each IPO by its listing-day open price against its issue price. The backtest uses each IPO's final GMP before listing, which can differ from the closing-day figure; [Method](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/method) has the details.

## The parts

<ul class="parts">
  <li><a href="https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/method"><span>Method: the rule, the data and where it can go wrong</span> <span class="go">Read</span></a></li>
  <li><a href="https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/backtest/"><span>Backtest code: rebuild the results yourself</span> <span class="go">Read</span></a></li>
  <li><a href="https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/results"><span>Results: how the rule did by year and by GMP band</span> <span class="go">Read</span></a></li>
  <li><a href="https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/rejected-rules"><span>Rejected rules: what I tested and dropped</span> <span class="go">Read</span></a></li>
  <li><a href="https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/how-the-agent-works"><span>How the agent works: running the checklist on a schedule</span> <span class="go">Read</span></a></li>
  <li><a href="https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/checker"><span>Rule checker: look up any past IPO</span> <span class="go">Open</span></a></li>
</ul>

Every result uses IPOs that listed at least 3 months earlier, up to 24 September 2026.
