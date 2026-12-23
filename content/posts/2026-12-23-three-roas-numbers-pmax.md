---
title: "Three ROAS Numbers for One PMax Campaign: Which to Trust"
date: 2026-12-23
topic: measurement
type: guide
draft: false
description: "A PMax geo holdout showed Google Ads ROAS far above incremental ROAS. Here is how to use each number for the job it fits."
answer: "Platform ROAS, multi-touch attribution ROAS and incremental ROAS answer different questions. Use incremental ROAS to set budget, platform ROAS to steer bidding, and attribution ROAS as a gauge between tests, always compared against break-even."
sources:
  - Search Engine Journal: 1 PMax Campaign, 3 ROAS Numbers, How We Use Each One | https://www.searchenginejournal.com/1-pmax-campaign-3-roas-numbers-how-we-use-each-one/600917/
  - Search Engine Roundtable: Google Ads Bringing Negative Keyword Lists To PMax Pay-Per-Lead Goals | https://www.seroundtable.com/google-ads-pmax-pay-per-lead-goals-negative-keywords-42816.html
faq:
  - What is incremental ROAS? | It is the revenue that would not have come in without the ads, divided by what you spent on them. You cannot pull it from a report, so you usually measure it by turning ads off in a set of locations and watching what revenue goes missing.
  - Why does Google Ads ROAS read higher than other measures? | It reports the revenue Google takes credit for. A multi-touch attribution tool deduplicates orders across channels, and a holdout measures only what disappears when ads stop, so both can come in lower.
  - Should you act on a holdout that misses its confidence bar? | The advertiser in this case treated a 76% result against a 90% bar as directional. They checked for other explanations, then cut spend by about half instead of switching the channel off.
---

Most paid media buyers have seen it: the ad platform says a campaign is a winner, and the rest of the reporting stack disagrees. A recent case study in Search Engine Journal shows how one agency handled that gap for a mid-sized ecommerce client, and the method is worth borrowing.

## What did the three numbers say?

According to the write-up, Google Ads reported a ROAS of 2.6x for the client's Performance Max campaign. The client's multi-touch attribution tool put it at 1.4x to 1.6x. Break-even for the business was 2.22x. So one number said PMax was profitable and the other said it was losing money.

To settle it, the team ran a geographic holdout. They paused PMax in 26 U.S. states for 28 days and kept it running in 22 others. They picked the two groups because their sales had moved together in the months before, which let them predict what the paused states would have sold with no change. Sales in the paused states came in about 18% below that prediction, which works out to an incremental ROAS of about 1.17x.

## Can you act on a result that misses your own bar?

The test finished at 76% confidence against a 90% bar the team had set beforehand, so they called it directional. According to the author, that 76% is confidence that pausing PMax had an effect, not confidence in the exact 1.17x figure.

Before using it, they checked for other explanations. Google's bidding had pulled spend down in the running states for about a week, which shrinks the gap between groups, so they recalculated with that included. The number rose slightly and stayed well under break-even. They also estimated roughly a one in seven chance that PMax was at or above 2.22x, and the holdout agreed in direction with the attribution tool. That was enough to act, though not enough to be exact.

## How should each number be used?

The author's answer is that none of the three is wrong, because each measures something different.

- **Incremental ROAS (holdout):** sets the channel budget. It is the only one that tries to answer whether the business makes or loses money on the channel. It is a poor day to day tool because it only covers the weeks the test ran.
- **Platform ROAS (Google Ads):** steers the campaigns. It is what Smart Bidding works from and it moves daily. It should not decide profitability.
- **Multi-touch attribution ROAS:** a gauge of how the channel does within the whole media mix between tests, since a good tool counts an order once even if Google, Meta and email all claim it.

Here is the budget math the author gives. At $10,000 a month with 2.22x break-even, you need $22,200 in sales to cover the spend. Trusting 2.6x suggests $26,000 and a profitable channel. Trusting 1.17x suggests about $11,700 added, roughly $10,500 short of break-even.

## What did they change?

The client agreed to bring PMax back in every state at roughly half its previous spend. They did not shut it off, because the finding was likely real but not conclusive, and they had agreed on that response before the test.

They also changed the bidding target. The measured result was about 45% of what Google Ads reported, so breaking even on an incremental basis would require Google Ads to show close to 5x. The team raised PMax ROAS targets to about 350% instead, worried that a jump to 5x would choke off most volume on the strength of one test. The plan was to start there and move toward 4x if results held.

## How long does a holdout stay valid?

Not forever. The test ran in October, and the weeks after it were the run-up to Black Friday, a very different period for this client. So they kept PMax on with budget caps and watched it closely through the holidays. The author says seasonality can strongly affect holdout results. If the test season differs from the one you are budgeting for, or the account has changed a lot, treat the result as stale and lean on the attribution number compared against break-even until you can retest.

One related note for lead gen advertisers: Search Engine Roundtable reports that Google's Ads Liaison said PMax for pay-per-lead goals does not support negative keywords today, since it uses keywordless targeting for local intent queries. Google is exploring account level negative keyword lists, but nothing is confirmed. Do not plan around it yet.

> UNO take: The useful habit here is not the holdout itself but the pre-agreed rule. Deciding in advance what you will do at 76% confidence keeps a messy result from turning into an argument after the fact.

## What to do this week

1. Work out your break-even ROAS for your largest paid channel. Without it, none of the three numbers means much.
2. Put platform ROAS and a second source, such as an attribution tool, side by side for that channel and note the gap.
3. If the gap is wide on a channel that takes a large share of budget, plan a geographic holdout and write down your confidence bar and your budget response before it starts.
4. Keep steering bids with platform ROAS, but stop using it alone to decide whether the channel earns its budget.
