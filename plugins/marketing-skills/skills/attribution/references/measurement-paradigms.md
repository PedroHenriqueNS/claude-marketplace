# MTA, MMM, and Incrementality Tests

[Attribution models](attribution-models.md) split credit *inside* tracked data. These three methods come closer, in different ways, to showing what would have happened without the marketing. Use this file to choose one and read its results. It doesn't teach the statistics.

## Contents
- Compare the Three
- Multi-Touch Attribution
- Marketing Mix Modeling
- Incrementality Tests
- Reading a Test
- Using Them Together
- Documented Adjustments

## Compare the Three

| | **MTA** | **MMM** | **Incrementality test** |
|---|---|---|---|
| **Approach** | Bottom-up: joins a person's touches and applies a model | Top-down: models results against spend and other factors | Controlled: compares marketing with a withheld group |
| **Answers** | "Which touches are on paths that convert?" | "How much did each channel add overall?" | "What did this marketing *cause*?" |
| **Detail** | Each person and touch | Channel by week, and often by region | One test question at a time |
| **Data needed** | Consented tracking across visits and devices | Usually two or more years of weekly data, plus changes in spend | Random assignment where possible, and enough volume |
| **Speed** | Daily | Weeks or months | One test cycle |
| **Offline and brand** | Mostly no | Yes, with good data | Yes, if you can control exposure |
| **Privacy** | Needs person-level tracking | Can use aggregate data | Geo tests use aggregate data; person-level tests still need a legal basis |
| **Cost and effort** | Low to medium | High | Medium to high |

## Multi-Touch Attribution

**What it does:** it joins one person's touches and applies a first-touch, linear, position-based, or data-driven model.

**Good for:** day-to-day questions, such as whether a campaign appears on paths that convert. It's quick and detailed if tracking is already in place.

**Why it's incomplete:** it has to follow one person across touches and devices. Consent choices, blockers, in-app browsers, device switching, and browser limits get in the way. For example, Safari deletes cookies set by JavaScript, and other storage that scripts can write, [after seven days without user interaction on the site](https://webkit.org/tracking-prevention/). Apple requires apps to [ask permission](https://developer.apple.com/app-store/user-privacy-and-data-use/) before tracking people across other companies' apps and websites. Chrome dropped its plan to phase out third-party cookies. It [kept its existing cookie choices](https://privacysandbox.google.com/blog/privacy-sandbox-next-steps) and [retired several Privacy Sandbox technologies](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies), including the Attribution Reporting API. So don't plan around "Chrome's cookies are going away" (all checked 2026-11-30).

Click data has a second bias. **If someone sees a social, video, or display ad but doesn't click, the ad often never enters the path.** The model then tends to favor channels that capture demand (search, email, and direct) over channels that create it. MTA is incomplete, and its bias can go **either way**. Its results aren't a safe minimum, because retargeting and branded search can be too high.

**Use it for** trends and routine optimization, never as the only reason for a large budget move.

## Marketing Mix Modeling

**What it does:** it models sales, signups, or another result against spend and factors such as season, price, promotions, and the economy. It can use aggregate data, so it doesn't need to follow people. Open-source options include [Meridian](https://developers.google.com/meridian) (Google) and [Robyn](https://facebookexperimental.github.io/Robyn/) (Meta).

**What it can add:**
- **Offline and hard-to-track channels**, such as TV, podcasts, outdoor ads, and PR, when the data is good enough
- **Diminishing returns**: where extra spend brings less
- **The whole mix**, not one person's journey

**What it needs:**
- **Enough data.** Robyn's guide asks for [at least two years of weekly data](https://facebookexperimental.github.io/Robyn/docs/analysts-guide-to-MMM/). Meridian gives no fixed number: it depends on how much the model has to estimate. In its example, two years of weekly national data is too little for 12 channels and 14 other parameters. [It suggests](https://developers.google.com/meridian/docs/pre-modeling/amount-data-needed) fewer channels, more data, or regional data. More history can also make results less relevant (both checked 2026-11-30).
- **Changes in spend.** If Meta spend never changes, the model can't learn its effect. You may need planned budget changes, with approval.
- **Care.** Missing factors or weak assumptions can change the answer. On its own, the model is observational. It isn't a button in a dashboard.
- **Patience.** It helps plan the next quarter, not tomorrow's campaign.

**Use it for** quarterly or yearly budgets across many channels, especially with offline spend. Where you can, calibrate it with tests. Meridian, for example, can [use past experiments as priors](https://developers.google.com/meridian/docs/advanced-modeling/set-custom-priors-past-experiments).

## Incrementality Tests

**What they do:** assign people, regions, or time periods to **get the marketing** or **have it withheld**, at random where possible. The difference in results is the **incremental effect**: what wouldn't have happened without it. Don't compare people who saw the ad with people who didn't. Those groups weren't random, so they may differ in other ways.

**Common designs:**
- **Geo test:** run marketing in some regions and withhold it in similar ones, assigned at random where possible. It works when you can't split people. See [Google's geo experiment method](https://research.google/pubs/measuring-ad-effectiveness-using-geo-experiments/) and [Meridian GeoX](https://developers.google.com/meridian/geox/intro-to-geox), Google's open-source tool.
- **Platform lift study:** the platform withholds ads from a control group. Check its assignment, outcomes, and eligibility. Google's [Conversion Lift](https://support.google.com/google-ads/answer/12003020), for example, isn't available to every account (checked 2026-11-30).
- **Ghost ads:** the platform records when your ad *would* have been shown to someone in the control group and shows what would have run instead. That identifies a comparable group without paying for placeholder ads. The [original paper](https://conference.nber.org/conf_papers/f84173.pdf) explains why this works with delivery that optimizes in real time.
- **PSA test:** the control group sees a public-service ad. **It isn't valid when the platform optimizes delivery,** because it may pick different people for each ad. The same paper found that a PSA test would have been severely biased for the retargeting campaign it studied. PSAs also cost money.
- **Intent-to-treat:** this is a way to analyze a test, not a type of test. Compare the **groups as assigned**, even if some people never saw the ad. It measures the effect of being assigned and keeps the random comparison. It doesn't mean turning a channel off. See [Cochrane's explanation](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08), section 8.2.2.
- **On/off test:** turn a channel off for a set time. A simple before-and-after comparison can't separate it from season, demand, or other campaigns. Where you can, randomize regions or time blocks. Allow for effects that carry over or spread.
- **Holdout audience:** withhold an email or retargeting program from a random share of people. Compare everyone assigned to each group, not only people who opened or clicked.

**Plan the test first.** Write down the main outcome, the groups, the dates, how long effects might carry over, the **smallest effect that would change the decision**, and the stopping rule. Estimate whether the test can detect that effect. Don't stop early because a result looks good. A test that withholds ads or changes spend needs the user's approval. Show the expected cost, including possible lost sales.

## Reading a Test

1. **Subtract the rates.** Suppose the randomized groups are comparable, and 4.2% of the treatment group and 3.6% of the control group convert. The lift is **0.6 percentage points**. That's about 17% above the control rate and 14% of the treatment group's conversions. The other 86% would probably have happened anyway. If attribution counts them all, it overstates the effect.
2. **Check the interval.** "5% lift, from -2% to +12%" includes zero and losses, so it isn't a proven win. Compare the interval with the smallest lift that would change the decision. If it contains values that would lead to different decisions, the test can't settle the question.
3. **Look for leaks.** If control users still saw the marketing, on another device or in another region, the measured gap often shrinks. "No clear lift" can mean a leaky or small test, not a channel that doesn't work.
4. **Work out the cost.** Incremental CPA = extra spend ÷ *incremental* conversions, not total. In a geo test, scale for group size first. Use this for the decision, with a range. If the conversion range includes zero or losses, don't quote a single CPA. Compare it with the platform's CPA, and don't assume which is higher.
5. **Stay within the test.** One result covers one audience, period, offer, and spend level. Returns can change when spend does.

**Save tests for big questions:** "Does retargeting add sales?" "Would we get these branded-search sales without the ads?" "Which of our two largest channels drives growth?"

## Using Them Together

- **MTA:** daily and weekly trends and routine changes
- **MMM:** quarterly and yearly budgets. For the next dollar, use **marginal return and the response curve**, not average platform ROAS
- **Tests:** high-stakes decisions and tiebreakers. They can calibrate both MTA and MMM, but only for what was tested

**Match the method to the size of the decision.** Many small teams need good UTMs, last non-direct, a survey, and an occasional controlled test. Consider MMM when offline or brand spend is large and tracked paths can't show its effect. Use a formal test when being wrong about one channel would cost a lot. No single monthly spend figure fits every company.

## Documented Adjustments

If tests show that click-based MTA gives a channel too little credit, adjust the report in the open. Survey answers and platform gaps can point to the problem, but they can't set its size. **Never use a platform gap as a multiplier.**

1. **Adjust by channel.** Keep the raw MTA table. In a separate reporting table, move a limited share of conversions from direct or branded search to the under-credited channel. Use only the period your evidence covers, such as the test dates. Record the rule, source, dates, range, owner, and expiry date. The total must still match the source of truth. This is quick, but it only works at channel level.
2. **Don't add made-up touches to people's paths.** A survey answer, region, or group average doesn't show that a particular person saw an ad. If you need more detail, use a separate aggregate model and label its output as modeled. Keep it out of customer records.

Start with one channel, one rule, fixed dates, and the low end of the effect's range. If that range includes zero, don't adjust. Add more rules only after the people who use the report understand the first one. Writing adjusted values to a live dashboard or CRM needs approval.
