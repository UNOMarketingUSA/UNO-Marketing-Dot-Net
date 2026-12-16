---
title: AI Max Tracking Fix: Move to Final URL Suffix
date: 2026-12-16
topic: paid-search
type: guide
draft: false
description: Google Ads is steering AI Max advertisers from tracking templates to the Final URL suffix. Here is how to audit your campaigns this week.
answer: According to Search Engine Journal and Search Engine Roundtable, Google Ads is rolling out a banner that points AI Max advertisers to the Final URL suffix instead of a tracking template when Final URL expansion or page feeds are on. Audit your templates now, because Google's own help page warns that mismatched templates can send people to broken pages.
sources:
  - Search Engine Journal: Google Ads Adds AI Max Filters & A Final URL Suffix Banner | https://www.searchenginejournal.com/google-ads-adds-ai-max-filters-a-final-url-suffix-banner/601690/
  - Search Engine Roundtable: Google Ads Rolls Out Four AI Max Updates This Week | https://www.seroundtable.com/google-ads-rolls-out-four-ai-max-updates-42773.html
faq:
  - What is the Final URL suffix? | Google's tracking help page, as Search Engine Journal quotes it, describes it as parameters attached to the end of your landing page URL in order to track information.
  - Why does Google want AI Max advertisers to stop using tracking templates? | Google's AI Max help page warns that tracking templates combined with the dynamic URLs from Final URL expansion can sometimes lead to broken expanded landing pages with a 404 error if the templates are not set up to work with those URLs.
  - Does this affect Dynamic Search Ads? | According to Search Engine Journal, Dynamic Search Ads campaigns will have Final URL expansion turned on when Google starts moving them to AI Max in February 2027.
---

Google Ads is rolling out four small AI Max workflow updates this week, and one of them can quietly break your tracking. Ginny Marvin, Google's ads product liaison, announced the changes, and both Search Engine Journal and Search Engine Roundtable covered them on December 15. The update that matters most for a media buyer is a banner that tells you to use the Final URL suffix instead of a tracking template. This guide walks through why, and how to audit your account before it bites.

One sourcing note: both articles summarize Marvin's social posts. Neither shows the banner inside a live account, so check what you see in yours.

## What are the four AI Max updates?

According to Marvin's post as reported by Search Engine Roundtable, Google is adding filters to find campaigns that use AI Max or text customization, which removes the need for naming and labeling workarounds. A proactive banner will steer you to the Final URL suffix when Final URL expansion or page feeds are on. Links in the Search terms and Asset reports now open the live landing pages directly, and campaign filters stay consistent between views. Finally, backend changes make text guidelines take effect faster, with smoother asset previews.

Marvin also said a Final URL expansion filter is coming soon. Search Engine Journal adds that text guidelines, the term exclusions and messaging restrictions behind text customization, are still described by Google as an experimental beta.

## Why do tracking templates clash with Final URL expansion?

Final URL expansion lets Google send a searcher to a different page on your site than the one you set, based on the query. Google's help page, quoted by Search Engine Journal, shows an example where a search for a serum and a search for a face cream land on different product pages of the same site.

That creates a problem for templates. Google's AI Max help page warns that tracking templates combined with these dynamic URLs can sometimes lead to broken expanded landing pages with a 404 error if the template is not built to work with them. The page lists recommended formats using the {lpurl} tag, such as {lpurl}? and {lpurl}&. It also says a template with a static URL and no {lpurl} tag may send people to that static page instead of the dynamic landing page.

In plain terms, a template that worked fine on a fixed final URL can misroute traffic once Google starts choosing the page.

## Why is the Final URL suffix the safer place for parameters?

Google's tracking help page describes the suffix as parameters attached to the end of your landing page URL in order to track information. Because it only appends parameters, it does not rewrite the destination, so it leaves the page Google picked alone. That is the reason Google is nudging advertisers toward it.

One oddity worth knowing: Search Engine Journal notes that as of December 15, the AI Max help page's tracking section does not mention the suffix. The banner and the documentation are not yet in sync.

## Who needs to act now?

Final URL expansion is on by default when an advertiser opts into AI Max, according to Search Engine Journal. So if you opted in and never touched the setting, it is probably on. Dynamic Search Ads are next: Google's upgrade announcement says it will start moving them to AI Max in February 2027, and those campaigns will have Final URL expansion turned on.

If you run a third party click tracker or redirect through a tracking template, you are the account most likely to see a problem.

> UNO take: A banner is Google admitting the default can break your measurement. Do not wait for a drop in conversions to find out which accounts were affected.

## What to do this week

1. Use the new filters to list every campaign running AI Max or text customization, then note which have Final URL expansion or page feeds turned on.
2. Open the tracking template at the account, campaign and ad group levels for those campaigns. If one has a static URL and no {lpurl} tag, or does not follow Google's recommended {lpurl} formats, plan to move those parameters to the Final URL suffix.
3. Open the Search terms and Asset reports, click through the expanded Final URLs to the live pages, and confirm none return a 404 and that your parameters still arrive.
4. Compare landing page sessions in your analytics against Google Ads clicks for the last two weeks, and flag any campaign where the gap is widening.
