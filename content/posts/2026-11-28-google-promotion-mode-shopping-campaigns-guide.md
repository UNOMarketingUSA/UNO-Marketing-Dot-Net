---
title: Promotion Mode Now Supports Standard Shopping Campaigns
date: 2026-11-28
topic: paid-search
type: tip
draft: false
description: Google's help page says Promotion Mode works with standard Shopping campaigns. Here are the rules, limits and setup steps for a short sale.
answer: Promotion Mode lets you schedule a lower Target ROAS and an optional extra daily budget for a 3 to 14 day sale in standard Shopping campaigns. It needs Target ROAS at the campaign level, and shared budgets and portfolio strategies are not supported.
sources:
  - Search Engine Journal: Google Says Promotion Mode Now Supports Shopping Campaigns | https://www.searchenginejournal.com/google-adds-shopping-campaigns-to-promotion-mode-eligibility/599279/
faq:
  - How long can a Promotion Mode sale run? | Between 3 and 14 days, according to Google's help page as reported by Search Engine Journal. You can end it early or move the end date if the whole promotion stays within 14 days.
  - Does Promotion Mode work with shared budgets? | No. Portfolio bid strategies and shared budgets are not currently supported, and Target ROAS bidding must be enabled at the campaign level.
  - Is Promotion Mode out of beta? | No. Google's page describes it as an open beta, and Search Engine Journal notes the rollout is incremental and may not be in every account yet.
---

Retailers running standard Shopping campaigns can now use Promotion Mode for short sales. Search Engine Journal reports that Google's updated help page lists Shopping alongside Search and Performance Max. Promotion Mode launched in a beta on June 15 for Search and Performance Max only, and it remains an open beta.

One caution on timing. Search Engine Journal notes the English page does not say when Shopping support was added, and as of Nov. 27 several translated versions of the page still list only Search and Performance Max. Check your own account before building a sale plan around it.

## How does Promotion Mode work in Shopping?

You schedule a sale of 3 to 14 days. During that window, the campaign's Target ROAS is lowered by a tolerance you choose, from 5% to 90%. Google's example is a 500% target with a 20% tolerance, which becomes 400%. You can also add an extra daily budget on top of your baseline, but only on an average daily budget, not a campaign total budget. For total budgets you raise the number yourself.

The point is to stop you doing this by hand. You can set the changes ahead of time and have them revert when the sale ends.

## What are the restrictions?

The list is long enough to check before a sale week:

- Target ROAS bidding must be on at the campaign level.
- Portfolio bid strategies and shared budgets are not supported.
- Campaigns that have previously run experiments cannot use it.
- Smart Bidding Exploration turns on automatically while Promotion Mode runs, and if you already had Exploration on, the tolerances combine. Google's example is 20% plus 20% making 40%.
- Google recommends avoiding CPC bid caps.

## What timing does Google ask for?

New campaigns should be created at least 48 hours before the promotion starts. Existing campaigns should run for at least one full conversion cycle on a daily budget before you switch Promotion Mode on. Once a promotion is live, the start date cannot change, and target or budget edits have to go through the Promotion Mode settings.

After it ends, Google suggests allowing one to two conversion cycles for Smart Bidding to adjust to the large swing in target and budget.

## How should you read the results?

Google says to account for the lowered target when you look at the bid strategy report. A sale period that shows lower ROAS than your baseline is partly by design, so judge it against the target you set and against the margin on discounted products, not against your normal figure. Active promotions appear in campaign settings, campaign tables, the Seasonality Adjustment menu and the bid strategy and budget reports.

## How does this affect Performance Max retailers?

Performance Max already supported Promotion Mode. Google's documentation says Smart Bidding Exploration applies to both Search and Shopping inventory in those campaigns, though a campaign that mostly serves on other networks may see less impact. Search Engine Journal also notes that translated versions of the page still describe exploration as Search only, so the documentation is not fully consistent across languages. If your Shopping and Performance Max campaigns split a catalog, decide which one carries the sale before you schedule anything, so two campaigns do not chase the same products with different targets.

> UNO take: This is useful mainly because it removes manual edits that people forget to reverse. Set a floor for how low ROAS can go on discounted items first, because a 5% to 90% tolerance range is a lot of room to give an algorithm.

## What to do this week

1. Check whether Promotion Mode appears in your Shopping campaigns, and note any using shared budgets, portfolio strategies or past experiments, since those are excluded.
2. For your next sale, calculate the lowest ROAS you can accept on discounted products and set the tolerance from that number.
3. Confirm the campaign has run a full conversion cycle on a daily budget, and remove any CPC bid caps before the start date.
4. Put a review on the calendar one to two conversion cycles after the sale to compare results to the lowered target.
