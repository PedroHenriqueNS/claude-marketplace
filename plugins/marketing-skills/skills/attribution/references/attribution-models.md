# Attribution Models: A Worked Example

One journey scored with six rules, then data-driven attribution. Use this when the user wants to know *why* two models disagree, or needs to defend the model they choose.

**Google's reports don't offer most of these.** Google Ads and GA4 dropped first-click, linear, time-decay, and position-based. The main skill lists what's left. Use the rest as ideas, or calculate them on your own data.

## Contents
- The Journey
- Six Rules Applied
- Data-Driven Attribution and Shapley Values
- Choosing a Model

## The Journey

This made-up B2B buyer has five touches over 38 days, then signs a $12,000 annual deal:

| # | Day | Touch | Role |
|---|---|---|---|
| T1 | 0 | LinkedIn ad (paid social) | First known contact |
| T2 | 5 | Blog post (organic search) | Came back to learn more |
| T3 | 12 | Retargeting ad (paid social) | Came back while comparing |
| T4 | 30 | Branded search ad (paid search) | Searched for the brand |
| T5 | 38 | Direct visit, then a demo request | Converted |

**The path doesn't change, but each model credits it differently.**

## Six Rules Applied

How each rule splits the $12,000. Last non-direct is a kind of last-touch that skips direct:

| Touch | Channel | First-touch | Last-touch | Last non-direct | Linear | Time-decay | Position (U) |
|---|---|---|---|---|---|---|---|
| T1 | Paid social | **$12,000** | $0 | $0 | $2,400 | $175 | **$4,800** |
| T2 | Organic | $0 | $0 | $0 | $2,400 | $287 | $800 |
| T3 | Paid social | $0 | $0 | $0 | $2,400 | $575 | $800 |
| T4 | Branded paid search | $0 | $0 | **$12,000** | $2,400 | $3,417 | $800 |
| T5 | Direct | $0 | **$12,000** | $0 | $2,400 | **$7,545** | **$4,800** |

- **Time-decay** uses a 7-day half-life. Each weight is `0.5^(days before conversion / 7)`, divided by the sum of all five weights: 1.5%, 2.4%, 4.8%, 28.5%, and 62.9%. Each amount is rounded, so the column adds up to $11,999. With a 7-day half-life on a 38-day path, most credit goes to the last two touches. A longer half-life spreads it out.
- **Position-based** is 40/20/40: 40% to the first touch, 40% to the last, and 20% split across T2–T4.

**What each result says:**
- **First-touch** credits the **LinkedIn ad**. It shows where the first known contact came from, not what closed the deal or whether the ad caused it.
- **Last-touch** credits **direct**, which often means the source is unknown. Acting on it alone can take money away from marketing that creates demand.
- **Last non-direct** credits **branded search**. The earlier touches may have led to that search, but this path alone can't prove it.
- **Linear** gives every touch the same credit, so it can't tell you what to cut.
- **Time-decay** favors recent touches, so the first ad gets little credit on a long path.
- **Position-based** credits both ends. It suits B2B teams whose main questions are "What started this deal?" and "What closed it?" The 40/20/40 split is still a choice, not a measurement.

**What to tell the user:** show **first-touch and last-touch side by side**. Here, the gap suggests testing whether paid social creates demand that later shows up as direct or branded search. It doesn't prove it. Use surveys or an incrementality test to check.

## Data-Driven Attribution and Shapley Values

Data-driven models ask: **how does adding a touch change the estimated chance of converting?** Tools answer it in different ways, so read the vendor's method before you explain its numbers.

**Shapley values** are one common method. They come from cooperative game theory, and they're simple to picture:

1. Treat each channel as a player on a team.
2. Estimate the conversion rate for every combination of channels, using both paths that converted and paths that didn't.
3. Add a channel to each combination of the others, in every order, and note how the rate changes.
4. Its credit is the **average change**.

If adding retargeting consistently raises the estimated rate, it gets more credit. If it adds nothing, it gets about none, even when it's on every path. These results still depend on the data and how paths are grouped. Retargeting often reaches people who already planned to buy, so a Shapley value from ordinary path data doesn't prove that the ad caused the sale.

**Google uses its own method.** [GA4's documentation](https://support.google.com/analytics/answer/10596866) describes a counterfactual model of paths that did and didn't convert. For exposure to Google ads, it's trained with data from randomized controlled trials. That page doesn't mention Shapley values (checked 2026-11-30). This training doesn't make each account's result a controlled test, and it doesn't cover touches Google can't see.

**It's worth using when:**
- **There's enough data.** The main skill has Google's recommended volume. With less, report low confidence and compare with last click. On your own data, compare first-touch, last-touch, and position-based.
- **Most of the journey is tracked.** The model can't score events, private messages, or lost visits. If word of mouth drives many sales, it can look precise and still be wrong. Pair it with survey answers.

**Limits:**
- **It's hard to explain.** "The model says so" won't convince a finance team that LinkedIn earned 23%.
- **It isn't a test of your own spend.** To learn what a channel caused, use [incrementality tests](measurement-paradigms.md).
- **It inherits tracking gaps.** If half the paths are only direct visits, the model is missing much of what happened.

## Choosing a Model

- **Short cycle, few touches, or low volume:** last non-direct plus a survey. Don't over-model.
- **Long B2B cycle with clear start and close points:** position-based on your own path data, with first-touch and last-touch beside it.
- **High volume and mostly digital, with daily budget decisions:** data-driven, checked with a test from time to time.
- **Large offline or brand budget:** don't rely on person-level models. Use MMM and incrementality tests ([measurement-paradigms.md](measurement-paradigms.md)).

In every case, **choose the main model before seeing its result, keep it consistent, and check it with outside evidence.** Switching models to make a channel look better costs the team's trust. If you need to change models, report both for a while.
