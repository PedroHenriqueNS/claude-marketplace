# Measuring AI Search Beyond the Referral Click

Some buyers see a recommendation, then search for the brand or type its URL later. Referral reports miss part of that. Low AI referral traffic doesn't prove there was no effect, and it doesn't prove there was a hidden one.

Two vendor studies show why a same-session report isn't enough:
- **Profound:** it studied more than 2 million AI conversations and browsing activity from an opt-in US panel (January to June 2026). Of the site visits that followed a mention, 42% came within 24 hours, and more than 97% had no UTM. It measured visits, not purchases, and wasn't a randomized experiment ([The AI Mention Effect](https://www.tryprofound.com/blog/the-ai-mention-effect)).
- **Similarweb:** its panel found that people shown a ChatGPT recommendation were 2.5 times more likely to visit that brand within seven days. Much of that traffic came through branded search ([study](https://aisearch.similarweb.com/blog/ai-visibility-downstream-impact/), 2026).

Both companies sell related tools. Don't use either result as a forecast for one brand.

## Four Layers

Report each layer separately. More visibility doesn't prove more revenue.

| Layer | What it measures | Source |
|---|---|---|
| **Exposure** | Mentions, recommendations, framing, and citations | Repeated prompt tracking ([prompt-portfolio.md](prompt-portfolio.md)) |
| **Immediate behavior** | Visible AI referrals and what those visitors do | Analytics (see **analytics**) |
| **Delayed behavior** | Branded search, direct visits, and return visits | Search Console, analytics, and CRM |
| **Business outcome** | Qualified leads, purchases, revenue, and retention | CRM and billing |

## Setup

1. **Name the decision** the measurement will support.
2. **Define exposure** by engine, prompts, market, language, and dates.
3. **Group visible AI referrals** in one channel. Expect an undercount. Never put personal data in URLs or campaign tags.
4. **Choose follow-up windows** before you read the results, such as 24 hours and seven days. Compare changes in branded and direct traffic, but don't label all of it AI traffic.
5. **Add self-reported sources.** Offer AI as an option under "How did you hear about us?" An optional follow-up can ask what the person wanted to know. Tell them not to include personal or confidential details.
6. **Connect only the records you need** to business outcomes, with a lawful basis. Don't count one conversion twice.

Sales-call notes can help too. Follow recording and consent rules, and limit who can see and keep them.

## Evaluation Designs

Use the strongest design available, and say which one you used.

| Design | Use when | Strength |
|---|---|---|
| **Randomized holdout** | You can randomly leave comparable pages, products, or markets unchanged | Strongest, if exposure and results stay separate |
| **Matched comparison** | Similar pages or markets exist, but you can't randomize | Medium; unmeasured differences remain |
| **Interrupted time series** | There's one clear change and a long, stable baseline | Medium; other events can explain the change |
| **Before and after** | Nothing stronger is possible | Low |

First list other possible causes: campaigns, launches, press, seasonality, pricing, and updates to AI models or search. Define the main metric and stopping rule in advance. Use **ab-testing** for randomized designs.

## Say What the Evidence Supports

- **Observation:** "Branded search was higher after the change."
- **Association:** "Pages with more AI mentions also had more direct visits."
- **Causal result:** a well-designed holdout found a difference between the treated and untreated groups.

Most reports on AI visibility support only the first two. Combine small groups when reporting panel or self-reported data, and follow consent and retention rules.

---

*The four layers and evaluation designs are adapted from Profound's `ai-search-attribution-planner` skill in [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) (MIT, Copyright (c) 2026 Profound).*
