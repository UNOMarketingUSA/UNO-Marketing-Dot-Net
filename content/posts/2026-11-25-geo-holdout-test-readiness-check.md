---
title: Will Your Geo Holdout Test Give a Usable Answer?
date: 2026-11-25
topic: measurement
type: guide
draft: false
description: PPC Hero's PMAX holdout case shows how to compare noise to effect before pausing a channel, and when to skip the test.
answer: Before you pause a channel, measure how far two matched regions drift on their own, then compare that to the smallest sales drop that would change your decision. If the effect is not larger than the noise, do not run the test yet.
sources:
  - PPC Hero: Will Your Geo Holdout Test Give You an Answer? How to Check Before You Run It | https://ppchero.com/will-your-geo-holdout-test-give-you-an-answer-how-to-check-before-you-run-it/
faq:
  - How long should a geo holdout test run? | In the PPC Hero example the test ran 28 days, enough for a couple of sales cycles for a high order value business and short enough to finish before the holiday peak.
  - When should you not run a geo holdout test? | PPC Hero lists too few regions, a channel that is a small share of revenue, a seasonal window and thin history.
---
A PPC Hero post from November 24, written by Craig Graham of Grayvault Consulting, walks through a Performance Max holdout test and, more usefully, the check to run before pausing anything. Everything below comes from that article and its one case.

The question was whether PMAX was profitable for an ecommerce client. Google Ads reported a ROAS of about 2.6x, while the attribution tool, Northbeam, showed 1.4x to 1.6x. Graham notes that Grayvault is a Northbeam partner.

## What makes a test worth running?

Three things, according to the article. Use revenue from your order system, not ad platform data. Here that was close to two years of data from BigCommerce. Find two groups of states that moved together across the 33 weeks before the test. And pick a channel large enough to be detected. PMAX was about $60K per month, one of the largest lines in the budget.

## Which rules should you set in advance?

The team chose a 28 day test, long enough for a couple of sales cycles on a high order value automotive parts business, and ending before the client's busiest two months. They agreed on 90% confidence as the bar, a day 14 early stop check, and a rule that if delivery in the control states moved more than 15% from baseline, they would document it and decide whether to continue.

The delivery rule mattered. In week three, Google's bidding pulled control state spend 18 to 24% below baseline for about a week. Because the rule existed, they logged it and reported results both raw and adjusted.

## Can four weeks answer your question?

You need two numbers. The noise is how far the two groups drift apart when nothing has changed. The effect is the smallest sales drop that would change your decision. The effect has to be larger.

To measure noise, the team built a prediction on 23 weeks of pre-test data and checked its error over the last 10 weeks, when nothing was paused. That gave a 90% noise band.

For the effect, break-even for this client was $2.22 in sales per ad dollar, while Google reported about $2.60. If PMAX paid for itself, the paused states should lose at least $2.22 per dollar saved. Across the 100 best matched state splits, four weeks could reliably detect an effect of about 2.1x. That could not separate 1.2x from 1.5x, and the team accepted that because the decision did not depend on it.

## When should the answer be no?

The article lists four cases. A brand that sells into too few regions cannot form two matching groups, and going down to DMAs or postal zones may help. A channel that is a small share of revenue produces a dip smaller than normal drift. A seasonal window such as Black Friday, a launch or uneven promo calendar breaks the match. And a few months of history is too thin, especially after a platform change or new product line.

## What did the test show?

The paused states sold about 18% less than predicted, which equals $1.17 in sales per dollar not spent, or $1.23 to $1.31 after adjusting for drift. The result sat inside the noise band at 76% confidence, below the 90% bar, so it was called probably real but not conclusive. The chance PMAX was at or above break-even was about one in seven. The client brought PMAX back at about half the budget with a higher ROAS target and planned a recheck before Black Friday.

> UNO take: The useful habit here is writing the stop rules and the decision before the test starts. A result that misses the confidence bar can still support a budget call if you agreed what to do in advance.

## What to do this week

1. Pull daily revenue by state or region from your order system and check you have at least six months.
2. Compare two candidate region groups on pre-period data and measure how far they drift when nothing changes.
3. Calculate your break-even sales per ad dollar, then ask whether that size of drop would clear the noise.
4. Document the confidence bar, stop rules, delivery tolerance and the action for each outcome, and get every stakeholder to sign off.
