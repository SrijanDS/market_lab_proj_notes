# IPO listing gains: a rule-based study


**The question:** using only what's public on the last day of bidding, can a simple rule tell apart the Indian mainboard IPOs that tend to open well on listing day from the ones that don't?

**The rule I tested:** on the closing day,

1. the grey market premium (GMP) is at least 15% of the upper price band, and
2. QIB subscription, leaving out the anchor portion, is at least 10x.

I measure each IPO by its listing-day open price against its issue price.

## The parts

<ul class="parts">
  <li><a href="method"><span>Method: the rule, the data and where it can go wrong</span><span class="go">Read →</span></a></li>
  <li><a href="backtest/"><span>Backtest code: rebuild the results yourself</span><span class="go">Read →</span></a></li>
  <li><a href="results"><span>Results: how the rule did by year and by GMP band</span><span class="go">Read →</span></a></li>
  <li><a href="rejected-rules"><span>Rejected rules: what I tested and dropped</span><span class="go">Read →</span></a></li>
  <li><span class="later"><span>How the agent works: running the checklist on a schedule</span><span class="when">Next</span></span></li>
  <li><span class="later"><span>Rule checker: test past IPOs against the rule</span><span class="when">Coming</span></span></li>
</ul>

Every result uses IPOs that listed at least 3 months earlier, up to 24 September 2026.
