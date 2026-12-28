---
title: "Google Ads Lets Gemini Edit Budgets While Tightening AI Agent Rules"
date: 2026-12-28
topic: ai-in-ads
type: brief
draft: false
description: "Gemini can now pause campaigns and change budgets, while Google plans to require permission for AI agents in its ad platforms."
answer: "Google says the Gemini app can pause Google Ads campaigns and change daily budgets after you confirm. At the same time, Google plans a January policy update requiring permission for AI agents in Display & Video 360 and Search Ads 360. Check who has edit access and how any AI tool reaches your accounts."
sources:
  - Search Engine Journal: Gemini App Can Change Google Ads Daily Budgets, Google Says | https://www.searchenginejournal.com/gemini-app-can-change-google-ads-daily-budgets-google-says/602887/
  - Search Engine Journal: Your AI Agent May Need Google's OK In Search Ads 360 | https://www.searchenginejournal.com/google-to-require-permission-for-ai-agents-in-display-video-360/602807/
faq:
  - Can the Gemini app change Google Ads budgets? | According to Google's help page as reported by Search Engine Journal, it can pause campaigns and change daily budgets in eligible accounts after you confirm the change.
  - Does Google's new AI agent rule cover Google Ads? | Google Ads is not on the policy's product list, but Google's Ads Liaison said Google Ads has similar restrictions and no blanket ban on agents.
  - What should advertisers check first? | Review who holds Standard or Admin access, and ask any AI tool vendor whether it works through an API or through the web interface.
---

Google is pushing AI into the account from two directions this week. One change lets you talk to Gemini and have it edit spend. The other tells outside AI agents to stay out of certain ad platforms unless Google says yes. Both affect how you control access to your accounts.

## What can the Gemini app change in Google Ads?

According to a Google Ads help page covered by Search Engine Journal, the Gemini app can pause or unpause campaigns and change daily budgets in eligible accounts. Gemini shows what it plans to do and asks you to confirm before anything changes.

Changes are reflected in Change history, and they are not reversed if you later disconnect your account from Gemini. Google also warns that Gemini can make mistakes and advises checking key information in Google Ads itself.

Setup has limits. The connection needs a personal Google Account linked to the Google Ads account, and work or school accounts are not supported. Users must be at least 18, have Keep Activity turned on, and use Gemini in a web browser. Google lists English as the only supported language, and says the range of changes depends on your account and may vary over time.

This is not the only chat route. Ask Advisor, the beta assistant inside the Google Ads interface, can already pause campaigns or alter a daily budget with your approval. Gemini is the same idea in a separate app.

## Who actually has edit rights?

Google says users get the same permissions in Gemini that they hold in Google Ads. Search Engine Journal points to the Access and security page in the Admin menu, where Standard and Admin levels are the ones that can edit campaigns.

The catch is the personal account requirement. A person with edit access through a personal Google Account could connect it to Gemini without anyone else on the team doing anything. That makes the user list worth a look, especially for agencies where several people and contractors touch the same account.

There is also an open reporting question. The Change history User column shows the email address of whoever made a change in the interface. According to Search Engine Journal, neither the Change history help page nor the Google Ads page says what that column shows for a change made through Gemini. Advertisers raised the same attribution question about AI actions at Google Marketing Live in May 2025.

## What is Google planning for AI agents in its ad platforms?

Google plans to update its policies in January so that AI agents and agentic browsers need its permission to work in Display & Video 360, according to an email from the product team that Jeromy Sonne of Daypart posted on X on Dec. 22. The platforms policies also cover Search Ads 360, Campaign Manager 360, Google Ad Manager, Google Ad Manager 360 and Authorized Buyers.

The rule applies to agents that only read data as well as agents that make changes. The email says they may not programmatically scrape, access, collect, interact with or modify accounts, campaigns or ad data unless Google permits it. Breaking the policies can get an account suspended or terminated. As of Dec. 23, the policy page had not been updated, and the email gives no exact January date, enforcement start or process for requesting permission.

Google Ads is not on the policy's product list. Google's Ads Liaison, Ginny Marvin, wrote on X that Google Ads has similar restrictions in its terms, but there is "no blanket ban on agents" and third-party integrations are fine if they follow Google's policies.

## Which workflows can move to an API?

The email tells customers to move any process that uses a third-party AI agent, cloud virtual machine or custom script in the Display & Video 360 web interface over to supported APIs or another authorized integration. Search Engine Journal notes the limits. The Display & Video 360 API cannot add or change certain line item types, including YouTube and partners types. The Search Ads 360 Reporting API is read-only, so an agent could use it for report downloads but not to edit campaigns. For edits, Search Ads 360 offers bulk upload and automated rules for bids and budgets.

> UNO take: Chat control of budgets is convenient, but the real issue is audit trails and access hygiene. Until Google says how Gemini changes appear in Change history, treat any AI edit as one you will verify by hand.

## What to do this week

1. Open Access and security in each Google Ads account and list who has Standard or Admin access. Remove anyone who no longer needs it.
2. Decide as a team whether Gemini or Ask Advisor budget changes are allowed, and tell people to confirm every change inside Google Ads afterward.
3. Ask every AI tool vendor that touches Display & Video 360 or Search Ads 360 whether it works through the web interface or an API, and what its plan is for January.
4. Move report downloads that rely on a logged in agent to API calls where the platform supports it, and keep a manual fallback for campaign edits.
