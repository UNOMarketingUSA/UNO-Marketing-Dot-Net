---
title: Building a Marketing Mix Model With an AI Coding Agent
date: 2026-11-06
topic: measurement
type: guide
draft: false
description: A practical look at building a free, open-source marketing mix model with an AI coding agent, and how to use its results carefully.
answer: A marketing mix model can now be built with open-source tools and an AI coding agent for far less than agency quotes. Treat the output as directional, calibrate it with lift tests, and use it to adjust channel targets rather than to overrule your platform data.
sources:
  - PPC Hero: You Can Build an MMM for $100 | https://ppchero.com/you-can-build-an-mmm-for-100-dollars/
faq:
  - What is a marketing mix model? | It is a statistical model that looks at the pattern of spend and reach across channels and estimates their effect on sales, without needing cookies.
  - Which brands should try an MMM? | PPC Hero's author suggests DTC brands spending at least $3,000 a day across at least three channels for the last 12 months.
  - Which open-source MMM tools are available? | The article names Google Meridian, Meta Robyn and PyMC-Marketing, all free.
---

Marketing mix models used to belong to big budgets. PPC Hero's Eric Brinker wrote on November 5 that he was quoted anywhere from $15,000 to well over six figures to build one. His argument is that a coding agent now does most of the technical work, and he used a $100 per month plan to prove the point.

This is one author's method, not a standard. But the workflow is useful for any paid media buyer who has been told that some sales would have happened anyway.

## Who actually needs an MMM?

Brinker's rule of thumb is a DTC brand that has spent at least $3,000 per day across at least three channels for 12 months. He adds that your data may vary. Below that, there is likely not enough variety in spend for the model to learn from.

The attraction is that an MMM needs no cookies, looks past clicks to full funnel effects, and can point to channels worth turning up.

## What do you feed the model?

The article lists inputs, aiming for at least 12 months so a full seasonal cycle is covered:

- Weekly spend per channel, and per DMA where the platform supports it
- Weekly impressions or clicks per channel
- Orders or revenue by DMA by week, with GA4 suggested for the DMA breakout
- A promotional calendar, so paid channels do not get credit for sitewide discounts
- Google Trends data for your brand and competitor brands over five years
- Email and SMS volume by week
- Results from any lift tests, including dates, spend and iROAS
- A context document describing the customer journey and your channel thinking

Brinker names three free models: Google Meridian, his favorite for accepting lift test calibration and working at DMA level, Meta Robyn, and PyMC-Marketing. You give the agent a link to the codebase and ask it to explain itself plainly.

## How do you know the model is not wrong?

You do not know for sure. Brinker is direct about that. The agent runs the model several times and checks whether runs agree, whether turning a channel off drops its credit below zero, and whether the model predicts new data. Passing those checks reduces errors but does not make the model true.

His own example put Google low at 0.70x iROAS even after passing. His view is that directional accuracy may be enough unless you work in pharmaceuticals. To challenge a channel result, run a lift test on that channel.

Two other cautions. A low spend channel can look excellent because returns have not yet diminished, or because confidence is low. Read that as a reason to gather more data. And flat spend, such as a TV buy, can read poorly because it is hard to match against uneven sales.

## How do you turn results into targets?

Brinker offers a simple points rubric for changing a channel budget: one point each for having a lift test, high model confidence, a reasonable dollar change, and a wish to add spend variety to learn more.

He also suggests an incrementality factor. Divide a channel's modeled iROAS by its platform ROAS. His example is 0.70 divided by 5.25, about 0.13. Multiply a day's reported ROAS by that factor to estimate iROAS. If iROAS sits below your general goal, you may need a higher last-click ROAS target to compensate.

> UNO take: The $100 price tag is the least interesting part. The value is in forcing a clean promo calendar, a lift test plan and an honest conversation about which channel numbers are inflated.

His closing frame is a three-legged stool: the MMM, lift studies and click-based attribution. Drop any leg and the other two wobble.

## What to do this week

1. Check whether you meet the spend and channel variety threshold, and pull 12 months of weekly spend and revenue data.
2. Build a promotional calendar that marks only the periods of unusually high sales.
3. List the lift tests you have run, with dates, spend and iROAS, and pick one channel where a new test would settle a dispute.
4. Compare platform ROAS to any modeled iROAS you have and write down the incrementality factor per channel.
