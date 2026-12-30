---
title: "How to Test Google Ads' New Ad Group Automated Bidding Option"
date: 2026-12-30
topic: paid-search
type: guide
draft: false
description: "Advertisers are spotting an Automated bid option in ad group settings. Here is how to check it and test it without risking spend."
answer: "Search Engine Roundtable reports that Google Ads is rolling out an Automated bidding option at the ad group level, with the label \"Let Google optimize your bid based on real-time auction dynamics.\" Google has not published eligibility details, so confirm what you see in your own accounts and test it on one ad group before changing anything else."
sources:
  - Search Engine Roundtable: Google Ads Gains Automated Bidding At Ad Group Level | https://www.seroundtable.com/google-ads-automated-bidding-ad-group-level-42874.html
  - GrowthEngineer.ai: Google Ads reportedly rolls out automated bidding at ad group level | https://growthengineer.ai/news/google-ads-reportedly-rolls-out-automated-bidding-at-ad-group-level
  - Google Ads Help: Determine a bid strategy based on your goals | https://support.google.com/google-ads/answer/2472725
faq:
  - Where is the new automated bidding option? | According to Search Engine Roundtable, advertisers are seeing an option labeled Automated in ad group bidding settings. It is a rollout, so many accounts may not show it yet.
  - Which campaign types support it? | Google has not published that information. GrowthEngineer.ai notes there is no formal announcement covering campaign type, region or account eligibility, so check each account yourself.
  - Should I switch every ad group to Automated? | No. Treat it as a test on a single ad group with a clear baseline, because the reports so far describe only the interface label, not how it behaves.
---

Google Ads appears to be adding a new bidding choice inside ad groups. Until now, automated strategies mostly lived at the campaign or portfolio level, and ad group bid fields were for manual defaults or targets. This guide covers what has been reported, what is still unknown, and a simple way to test it.

## What has Google actually changed?

According to Search Engine Roundtable, Google Ads now offers automated bidding options at the ad group level. The option is labeled "Automated" and carries the description "Let Google optimize your bid based on real-time auction dynamics." Barry Schwartz credits advertiser Arpan Banerjee, who posted a screenshot on LinkedIn saying Google is rolling out the option.

That is the whole public record so far. GrowthEngineer.ai, which summarized the report on December 30, notes that Google has not published a formal changelog entry or release note describing which campaign types, regions or account tiers are included. Treat this as a staged rollout seen in at least one live account, not a documented feature.

## How does automated bidding decide a bid?

Google's help documentation explains the general logic behind its Smart Bidding strategies. They use Google AI to optimize for conversions or conversion value in each auction, which Google calls auction time bidding. Google says the system also weighs auction time signals such as device, location, time of day, language and operating system.

Google also states a requirement for conversion focused bidding: conversion tracking must be set up correctly, and the conversion actions you want to optimize for must be set as Primary. That condition does not go away because the control moved into the ad group screen. Weak conversion data will produce weak automated bids at any level.

## Why does the ad group level matter?

Many accounts mix structures. A campaign might hold one ad group on manual bids for a brand term, another with a tight keyword theme you track closely, and a third you added recently. Campaign level strategies treat them all the same way. An ad group level switch could let you test automation on one slice without rebuilding the campaign.

Be careful with this idea, though. The public reports describe the label only. They do not say how this option interacts with a campaign strategy, with targets, or with portfolio strategies. Google's help pages also note that not every bid strategy is available for every campaign type, and it is fair to assume the same caution applies here until Google says otherwise.

## How do you check and test it safely?

First, look. Open an ad group in each account, go to its settings and see whether a bidding option appears. Note which accounts and campaign types show it, since eligibility is unpublished.

Second, write down a baseline before touching anything: spend, conversions, cost per conversion and impression share for that ad group over the last 28 days. Without a baseline you cannot tell whether a change helped.

Third, change one ad group only, and keep everything else steady. Do not edit ads, keywords or budgets at the same time. Record the change in an annotation with the date.

Fourth, read results after a full cycle of your normal conversion delay, not after two days. Automated systems need data before bids settle, and early swings are noise.

> UNO take: Anything Google rolls out quietly deserves a small, controlled test and a written baseline, not an account wide switch. The label promises more automation, but nobody has published how it behaves yet.

## What are the risks?

The main risk is losing control without noticing. If a manual ad group starts bidding automatically, cost per click can move, and you may not see it until the weekly report. A second risk is mixed signals: if conversion tracking is flawed, automation optimizes toward the flaw. A third is reporting confusion, because a campaign that mixes manual and automated ad groups is harder to read.

Because the sourcing is thin, a final caution applies. This post rests on one trade publication report, one summary of it and Google's general bidding documentation. We have not seen Google's own description of the ad group option. Check Google's release notes and your account manager before building a plan on it.

## What to do this week

1. Open ad group settings in your biggest accounts and note whether the Automated option appears, and for which campaign types.
2. Confirm that your Primary conversion actions are correct before testing any automated bidding.
3. Pick one low risk ad group, record a 28 day baseline, change only the bidding setting and add an annotation.
4. Review the result after your normal conversion delay, then decide whether to expand, revert or wait for Google's documentation.
