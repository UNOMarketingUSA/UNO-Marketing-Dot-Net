---
title: How to Judge Performance Max Beyond Conversions
date: 2026-11-11
topic: paid-search
type: guide
draft: false
description: A practical way to review Performance Max on profit, conversion quality and incrementality instead of conversion volume alone.
answer: Conversion volume tells you the system found people who acted, not that they were profitable or incremental. Check tracking first, compare against order records, measure non-brand return against break-even, and test incrementality before scaling.
sources:
  - PPC Hero: How to Evaluate Performance Max Beyond Conversion Volume | https://ppchero.com/how-to-evaluate-performance-max-beyond-conversion-volume/
faq:
  - Why is conversion volume a poor Performance Max metric? | It does not show profit, whether the action mattered, or whether the order would have happened without the ad.
  - How do you test whether Performance Max is incremental? | PPC Hero lists Google Ads experiments, geo holdouts and brand exclusion tests as common approaches.
  - What is break-even ROAS? | It is 1 divided by your gross margin. At a 35% margin, the example in the article puts it at about 2.9.
---

A rising conversion count is the first thing most people check in Performance Max. According to PPC Hero's Fahad Khan, it is also the number most likely to mislead. Volume proves the system found people who took an action. It does not prove they were profitable, that the action mattered, or that the order needed the ad.

## Why does Performance Max overcount?

The article says the campaign optimizes toward whatever you tell it to count. Weak signals get found very efficiently. Four patterns cause most of the trouble:

- Soft primary conversions such as page views, add to carts and checkout starts
- Duplicate tags or static conversion values that inflate ROAS
- Branded searches and returning customers taking credit when no brand guidance exists
- Orders with heavy shipping, duty or return costs counting the same as high margin orders

## What does the profit math look like?

The author gives a hypothetical, flagged as not from a live account. A store spends $20,000 a month at a 6.0 ROAS, so $120,000 of value. Brand queries produce 60% of that value, $72,000, on roughly $4,000 of spend. Strip brand out and $48,000 of value comes from $16,000 of spend, a ROAS of 3.0.

At a 35% gross margin, break-even ROAS is 1 divided by 0.35, about 2.9. The non-brand portion barely covers its costs, while the headline number suggests a comfortable return. Budget decisions should use 3.0, not 6.0.

## Which metrics deserve more weight?

The article suggests reviewing in layers rather than leaning on one figure:

- Conversion value and ROAS, compared to break-even and checked for duplication
- Cost per profitable order, not only platform CPA
- Customer lifetime value, since a low CPA on one time low margin buyers can still lose money
- New customer share of revenue
- Qualified leads, for businesses that sell through quotes or calls

## How should you audit the data first?

Before judging results, review which actions are primary and which are secondary. Soft signals like add to cart should be reported but not optimized toward. Compare Google Ads transaction counts with order records to catch duplicate tags. Remember that platform conversions involve modeling and count Google's own interactions, and that delayed or imported conversions can change reports later. The article also points to Google's guidance on clear conversion categories and enhanced conversions.

Then reconcile against your order system and CRM. Match Google attributed transactions to valid orders, compare reported value to net revenue after refunds, split new from repeat buyers by campaign, and watch the gap between reported and verified numbers. A widening gap is a warning that optimization has drifted.

## How do you test incrementality?

Attribution decides who gets credit. Incrementality asks whether the result would have happened anyway. PPC Hero lists three approaches: Google Ads experiments, geo holdouts in matched regions where you compare total business results, and brand exclusion tests. In the last one, if revenue holds while spend falls, that spend was not incremental.

Read results as incremental orders, incremental cost and incremental ROAS. Agree on the window in advance and run it long enough that seasonality and sale periods do not distort it.

> UNO take: Most Performance Max disputes are really arguments about brand. Settle that with a brand exclusion test and a margin based target before anyone debates asset groups.

## When should you scale, hold or adjust?

Scale when verified margin holds as spend rises, tests show real lift and non-brand ROAS clears break-even with room to spare. Hold when results look good but data is thin or incrementality is untested. Adjust when brand dominates conversion value, specific markets fall below break-even, reported conversions diverge from orders, or tracking errors appear.

The author discloses working at Ubuy, a cross-border ecommerce company, and frames the piece around that kind of retailer, where shipping, currency and returns vary by market.

## What to do this week

1. Calculate break-even ROAS from your gross margin and compare it to non-brand ROAS, not blended ROAS.
2. Audit primary conversion actions and move soft signals such as add to cart to secondary.
3. Reconcile a month of Google Ads transactions against net orders after refunds.
4. Plan one incrementality test, either a brand exclusion or geo holdout, with the window agreed in advance.
