# ChatGPT Ads

**Checked December 10, 2026, on OpenAI's help pages.** Ads Manager is in beta, and access varies by account and country. Which countries can run ads wasn't checked, Brazil included. Check the linked pages and the actual account before recommending a control or a format. Label anything you can't see as MISSING, and don't invent benchmarks.

## When it fits

Consider a small, bounded test when buyers research, compare, or choose products or services in a conversation and your offer meets a concrete need. Start with a useful landing page and a measurable, qualified outcome. A new placement is not a reason to spend more before tracking and the offer work.

Ads don't influence ChatGPT's answers ([business agent guide](https://help.openai.com/en/articles/20001651-setting-up-a-sponsored-business-agent-in-ads-manager)). Ads appear below responses. They aren't shown to Plus, Pro or Business users, or to accounts identified as under 18 ([overview](https://help.openai.com/en/articles/20001207-chatgpt-ads-overview-for-advertisers)), so not every ChatGPT user is reachable.

## Targeting and formats

- **Where ads run:** check the countries and platforms the account supports in [campaign setup](https://help.openai.com/en/articles/20001210-creating-campaigns-for-chatgpt-ads). Some new self-serve accounts can advertise only in their home country at first, and selecting more countries doesn't override that.
- **Relevance:** [context hints](https://help.openai.com/en/articles/20001521-writing-context-hints-for-chatgpt-ads) on each ad group describe real product details, needs and situations. They aren't exact-match keywords, don't guarantee delivery in a conversation, and can't enforce an exclusion. Update them when the offer changes.
- **Creative:** single-image and multiple-image ads share one headline (up to 50 characters), one description (up to 100) and one landing page. An image carousel takes 4–6 square images. Product-feed ads are a separate, catalog-driven format. Check the current limits in the [overview](https://help.openai.com/en/articles/20001207-chatgpt-ads-overview-for-advertisers) before building assets, and use **ad-creative** for the copy.
- **Sponsored Business Agents:** an eligible advertiser can attach a published agent to a campaign with the Conversion optimization objective and agent chats turned on. Publishing the agent alone doesn't start delivery ([guide](https://help.openai.com/en/articles/20001651-setting-up-a-sponsored-business-agent-in-ads-manager)). Test its product facts, availability, policies and unsupported questions, and keep private data out of its business information.

## First test

1. Confirm the right account, the user's role, market access, billing, an approved budget cap and a stop condition. Review the whole setup before activating: a first campaign can become eligible to run after review, so don't publish just to see the scheduling controls. Creating or activating a campaign, and any spend, needs the user's approval of that exact change.
2. Pick one real use case, one destination and a few creative variants. Keep the country, offer and conversion definition fixed while testing the message.
3. Define a business outcome, such as a qualified lead or a completed purchase, and check which objective and optimization event the account offers. Set up the Pixel and Conversions API with **conversion-tracking**, including its consent rules. Keep the `oppref` click reference through redirects and send it with server events when you have it ([conversion measurement](https://help.openai.com/en/articles/20001409-measuring-conversions-for-chatgpt-ads)). Never invent identifiers or conversions.
4. Track tagged visits, backend or CRM outcomes and platform-reported results separately. When the browser and the server both send one action, use the same event ID.
5. Compare finished observation windows with the approved CPA or payback target. Keep delivery, clicks, qualified outcomes and revenue apart. Stop or investigate at the agreed condition, and don't scale on CTR or a count of agent chats.

## Reporting and its limits

[Ads Manager reporting](https://help.openai.com/en/articles/20001214-measuring-campaign-performance-in-ads-manager) shows delivery and spend, plus attributed conversions once measurement is set up. Order Created Sales and ROAS count only attributed `order_created` events.

- Impressions and clicks refresh about every 15 minutes, spend is about 7–8 hours behind, and attributed conversions can take 24–48 hours. Use the account's reporting cutoff, and expect revisions.
- Click windows of 7, 14 or 30 days and a view window of 0 or 1 day are reporting choices: they don't change bidding or optimization. Match the date basis, time zone, event and windows before comparing with the CRM.
- A received event doesn't prove attribution or extra sales. Totals can include modeled conversions where OpenAI offers them ([conversion measurement](https://help.openai.com/en/articles/20001409-measuring-conversions-for-chatgpt-ads)). Use **attribution** to reconcile sources, and never add up competing platforms' claims.

The [Ads Manager plugin](https://help.openai.com/en/articles/20001558-using-the-ads-manager-plugin-in-chatgpt-and-codex) doesn't receive conversion values, so it can't report revenue or ROAS. Its raw-event diagnostics cover only the latest 50 events from the previous 15 minutes. Billing and identity stay in Ads Manager, and it can't create business-agent ads. Treat any change through it as a proposal: confirm the account, the change, the spend and the public assets with the user before acting.
