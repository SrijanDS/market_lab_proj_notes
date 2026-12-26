# How the agent works

The rule is simple, but running it by hand is fiddly. GMP and subscription numbers live on different tracker sites, they update at odd times, and the deciding number (QIB demand) usually arrives in the last few hours of the last day of bidding. So I handed the checklist to an AI agent that runs on a schedule and sends a message only when there's something to check.

This page is about how that agent is built and what went wrong along the way. It doesn't include any live verdicts, and nothing here is a signal to apply for anything.

## The pieces

There are three parts, and none of them is clever on its own.

1. **A skill.** A private text file of instructions (not the one published on this site): the rule, where to find each number, what to do when a source is down, and how to lay out the answer. The agent reads it at the start of every run.
2. **Scheduled tasks.** Four short jobs that run on weekdays at fixed times, plus a look-ahead twice a week. Each one starts from scratch, with no memory of the last run, so each prompt has to say everything the job needs.
3. **A log.** One document where every check is written down: which IPO, which numbers, from which site, at what time, and what the rule said. Because the scheduled runs remember nothing, the log is the agent's memory.

The agent never places a bid or a trade. It reads public pages, applies the rule and sends a message. A person does the rest.

## A closing day, hour by hour

Most of the design comes from one fact: QIB bids pile up late. An IPO can show 1x QIB at midday and 50x by the close.

<ol class="timeline">
  <li><span class="t">11:50 AM</span><span class="d"><b>First check.</b> Find mainboard IPOs closing today and confirm the date in two sources. Work out GMP as a percentage of the upper price band. If GMP is under 15%, the rule fails and the check is done. If GMP passes but QIB is still low, mark it <i>pending</i> instead of failing it.</span></li>
  <li><span class="t">2:00 PM</span><span class="d"><b>QIB re-check.</b> Only for IPOs still pending. Fetch fresh QIB numbers and re-confirm GMP.</span></li>
  <li><span class="t">2:45 PM</span><span class="d"><b>Payment reminder.</b> For anyone acting on a result, a bid only counts once the UPI payment request is approved before the 5 PM cut-off. This job sends a short checklist so that step isn't forgotten.</span></li>
  <li><span class="t">Listing day, 10:00 AM</span><span class="d"><b>Listing check.</b> For IPOs that passed, a reminder that the rule sells at the listing-day open.</span></li>
</ol>

Twice a week, the look-ahead job checks the next eight days of closing dates, so nothing arrives as a surprise.

Every job stays silent when it has nothing to say. On most weekdays no mainboard IPO closes, and a daily "nothing today" message would teach me to ignore the alerts.

## Where the numbers come from

- **GMP:** grey market tracker sites. GMP is unofficial and different sites often disagree, so the agent cross-checks at least two and writes down which one it used.
- **Subscription (QIB, NII, retail):** exchange figures as shown on broker and tracker pages, always with the time they were taken.
- **Dates and price bands:** confirmed in two sources, because closing dates sometimes move.

When a source is down or stops publishing, the skill names the fallback. The answer always says which source each number came from and how old it is.

## What went wrong, and what changed

The rule hasn't changed much. The plumbing around it changed a lot, almost always because something broke.

- **Midday QIB was misleading.** Early on, the agent checked once at midday and failed IPOs whose QIB was still low. Some of them reached 20x or more by the close. Fix: a GMP pass with low QIB became *pending*, and a 2 PM re-check was added.
- **The payment step is easy to miss.** A bid doesn't count unless the UPI request is approved before 5 PM, and that step is easy to forget late in the day. Fix: the 2:45 PM checklist.
- **A main data source stopped publishing GMP.** One tracker first hid GMP on its IPO pages and later dropped its GMP table altogether. Fix: the skill now names fallbacks and requires a second source.
- **A scheduled run couldn't set up new scheduled tasks.** The first design had each run create the next day's task. That needs approval nobody is there to give. Fix: fixed recurring tasks that each decide for themselves whether there's anything to do.
- **Too many messages.** Early versions also reported on IPOs that had failed the rule. That was noise. Fix: failed IPOs are logged quietly and never announced.

## What I'd tell someone building one

- **Write the log first.** Scheduled agents forget everything between runs. A plain document they read and write is the simplest memory there is.
- **Put the time on every number.** "QIB 4x" means nothing without "at 1:13 PM".
- **Make silence the default.** An alert you get every day is an alert you stop reading.
- **Expect the sources to change.** Budget for a site going down, moving its tables or no longer publishing a number at all.
- **Keep the human in the loop for money.** The agent checks and reminds. A person bids and sells.

The rule itself, and how it did on old data, is in [Method](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/method) and [Results](https://srijands.github.io/market_lab_proj_notes/ipo-listing-gains/results).
