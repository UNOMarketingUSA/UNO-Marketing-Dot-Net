---
title: How To Audit Performance Max Image Extraction Before Dec. 4
date: 2026-12-02
topic: paid-search
type: guide
draft: false
description: Google turns on landing page image extraction for new Performance Max campaigns on Dec. 4. Here is how to audit and control it.
answer: From Dec. 4, every new Performance Max campaign has image extraction on by default, even if your account level Dynamic images setting is off. If you want it off, you must opt out campaign by campaign, so build that step into your launch checklist now.
sources:
  - Search Engine Journal: Google To Turn On PMax Image Extraction By Default Starting Dec. 4 | https://www.searchenginejournal.com/google-pmax-image-extraction-default/599475/
  - Search Engine Roundtable: Google Ads AI Disclosure Label: Ad Created Or Edited With AI | https://www.seroundtable.com/google-ai-disclosure-ad-label-42656.html
faq:
  - Does the Dec. 4 change affect my existing Performance Max campaigns? | According to Search Engine Journal, citing Google, existing campaigns keep their current settings. The new default applies only to campaigns created from Dec. 4 onward.
  - Do I need to do anything if I want image extraction? | No. Per Google's post as reported by Search Engine Journal, advertisers who want it on do not need to change anything. Only advertisers who want it off must opt out.
  - How do I find campaigns that follow the account level setting? | Google published a Google Ads Query Language query that lists asset automation settings for each Performance Max campaign. A campaign with no image extraction entry is using the account level setting.
---

Google is changing a default that many advertisers set once and forgot. According to Search Engine Journal, which cites a Google Ads Developer Blog post, new Performance Max campaigns will have image extraction switched on starting Dec. 4. That holds even when the account level Dynamic images setting is off. This guide walks through what changes, how to audit your account, and how to keep control of the creative that serves.

## What exactly changes on Dec. 4?

Image extraction lets Google's AI scan your landing pages for high resolution images and use them to enrich your creative assets. Per the report, those assets can reach Search, YouTube, Display, Discover, Gmail and Maps.

Until Dec. 4, a new Performance Max campaign with no specific image extraction setting follows the account's Dynamic images setting. If the account has that setting off, the campaign does not pull images. After Dec. 4, the campaign level default is on. Google's post says it applies even if Dynamic Image Extensions are disabled at the account level.

Two limits matter. The change covers new campaigns only, and existing Performance Max campaigns keep what they have. It also applies across the Google Ads interfaces, including the API, the web interface and Google Ads Editor.

## Why should a media buyer care?

Because the account setting stops being a guardrail. Search Engine Journal notes that Dynamic images has always been an opt-in that an advertiser had to turn on by hand. Accounts that never opted in will still start getting extraction on every campaign they build from now on.

There is also a documentation gap. The publication reports that, as of Nov. 30, Google's help pages on landing page images and its API asset automation page still tie the default to the account setting and do not mention the change. If your team trains new hires from those pages, they will learn the old rule.

> UNO take: A default that flips quietly is a process problem, not a creative problem. Treat it like a new tracking requirement and put it on the launch checklist before the first campaign goes out after Dec. 4.

## How do I audit what is running now?

Start with the campaigns you already have. Search Engine Journal says Google supplied a Google Ads Query Language query that lists the asset automation settings for each Performance Max campaign. Any campaign that shows no image extraction entry is currently following the account level setting.

That list is useful because it shows which campaigns depend on an inherited value. Existing campaigns keep their settings under the new default, but a campaign with no explicit entry is the one most likely to surprise you in a later review, so decide on each one whether you want the setting written down.

Next, check the landing pages those campaigns point to. Google says the images it selects or creates go through automated and manual quality checks before they can serve. That is a Google process, not yours. Look at what is on the page and decide whether you are comfortable with it appearing in an ad.

## How do I opt out, and what are the rights issues?

In the interface, the control is a Landing page images check box. It sits in the Images section of campaign settings when you create a campaign. For an existing campaign it is in the Images section under the Asset optimization menu, according to the report.

For API users, the report says to add the GENERATE_IMAGE_EXTRACTION option set to OPTED_OUT in campaign creation requests before Dec. 4. To change an existing campaign, you update the repeated asset_automation_settings field. That update replaces all asset automation settings on the campaign, so you must resend every other setting you want to keep, such as TEXT_ASSET_AUTOMATION.

On rights, Google's opt-out help page says that by opting in you confirm you own all legal rights to the images on your landing page and have permission to share them with Google for advertising or other commercial use. Google's developer post also recommends confirming those permissions. If your pages use stock photos, licensed images or user generated content, check the terms before you leave extraction on.

## Does the AI label matter here?

It is a separate control, but related. Search Engine Roundtable reports a new label format reading "AI Disclosure: Ad created or edited with AI," spotted by an advertiser on X. Google's help document, quoted in that report, says the Ads AI label setting lets you disclose assets as AI generated or edited. Those ads then show a disclosure in the How this ad was made section of My Ad Center, available on Search, YouTube and Discover.

The reports do not say that image extraction triggers this label, and neither source links the two. Still, if you use AI assisted assets, review your disclosure settings at the same time as your image settings.

## What to do this week

1. Run Google's query for asset automation settings and list every Performance Max campaign with no image extraction entry.
2. Decide per client or brand whether image extraction should be on, and write the answer into your campaign launch checklist before Dec. 4.
3. For API or script based builds, add the opt out option to campaign creation requests before Dec. 4 if you want extraction off.
4. Review the images on your landing pages for usage rights, and check your AI disclosure settings while you are in the account.
