# ASO Evidence and Benchmarks

Checked on 2026-11-30. Use this file to decide how much to trust a claim, not to forecast results.

## Evidence labels

| Label | What it means | How to use it |
|---|---|---|
| **Store requirement** | A current rule or technical limit | Follow it, and check the source again |
| **Store guidance** | What Apple or Google recommends or says generally | Use it as advice, not a ranking formula |
| **Your data** | The user's own store reports, analytics, or tests | Best for decisions about this app. Check dates, traffic sources, and sample size |
| **Third-party study** | Data from a vendor, agency, or published test | Name who did it, the date, sample, countries, and limits. Don't apply it directly |
| **Idea to test** | An untested explanation or suggestion | Explain why it's plausible, how to test it, and the decision rule |

If you can't open the source and check its method, leave out its number. One case can give you an idea. It doesn't show what will happen next. A correlation in a ranking study doesn't show what caused the rank.

---

## Claims to Check or Avoid

Don't score, recommend, or forecast based on these claims without new, suitable evidence:

| Claim | What the evidence shows | Use instead |
|---|---|---|
| **"Aim for 2-3% keyword density on Google Play"** | Google's pages don't give a target. They warn about [repeated or irrelevant keywords](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en). | Use accurate, natural wording. Check it against policy and users' needs. Don't calculate density. |
| **"Apple ranks apps by words in screenshot captions"** | [Apple's search guide](https://developer.apple.com/app-store/search/) doesn't say this. [Appfigures](https://appfigures.com/resources/guides/app-store-algorithm-update-2025) says captions are used. In its test of 64 phrases from eight US apps, [ConsultMyApp](https://consultmyapp.squarespace.com/blog/-is-apple-now-indexing-screenshot-titles-on-the-app-store) found no strong evidence of wide use. **The studies disagree.** Apple's app tags use metadata and other data, but this doesn't prove a caption word affects rank. | Write clear captions for shoppers, not keywords. |
| **"90% of people never scroll past the third screenshot"** | No primary study with a clear method was found for this guide. Apple says one to three screenshots [may appear in search](https://developer.apple.com/app-store/product-page/). It doesn't give this percentage. | Make the first screenshots clear. Use your own test to learn which order works. |
| **"A video always improves downloads by X%"** | No general result was confirmed. In one of [Apple's test examples](https://developer.apple.com/app-store/product-page-optimization/), the original page **without** a video did better. | Test whether a video helps explain this app. A page without one isn't weaker by default. |
| **"A higher rating always improves downloads by X%"** | The stores say ratings matter in different ways. They don't give one result for every app. | Fix repeated problems, and compare changes over time. |
| **"Custom pages or events always improve results by X%"** | Vendors choose their examples, and audiences can differ. Apple's custom page average is in [apple-specs.md](apple-specs.md#custom-product-pages), with its limits. | Match the page or event to a real audience. Use a test or another comparison suitable for the decision. |
| **"Regular updates or filled fields improve rank"** | The store guidance checked doesn't give this rule or an effect. | Update or add text when it helps users or describes the app better. |
| **"An improvement under 2% is noise"** or **"a 10% improvement is a winner"** | Whether a difference is meaningful depends on sample size, uncertainty, and business value, not only the percentage. | Set the metric, smallest useful difference, and stop rule before the test. |

---

## Conversion Rates

**Don't use a category average as a target.** Vendors can define visits, listing visitors, installs, sources, countries, and dates differently. Search results can lead to installs without a product page visit. Apple and Google can define their metrics differently too, so compare them separately.

The older iOS, Google Play, and category averages aren't included. They weren't confirmed as suitable current targets. Build a baseline from the user's own data:

| What to compare | Keep the same |
|---|---|
| Before and after | Country, language, device type, source, campaign, and full-week dates |
| Search | Country, search terms if available, branded or non-branded searches, and whether a custom page was shown |
| Listing | Version, screenshots, icon, rating, price, and product quality |
| Test | Audience, traffic split, full test period, metric, and planned decision rule |
| After the download | Retention, refunds, support, and revenue, where available and allowed |

Check both the numbers and rates. Look for changes in traffic, ads, releases, featuring, holidays, tracking, and stock or service issues. If you can't compare like with like, say **"The data doesn't show what caused the change."**

---

## Reading a Test

1. Write the question, audience, changed asset, main metric, quality checks, and smallest improvement that would matter.
2. Use the store's own test tool. Check its current limits, estimated duration, and decision rules.
3. Don't change other important things during the test, if possible. Record what you couldn't control.
4. Don't choose a winner early because it's ahead. Use the planned rule, and consider uncertainty. "More data needed" and "no clear difference" are valid results.
5. Compare the likely value with the cost and risk. Check retention and reviews where possible, not only downloads.
6. Get approval for the exact change before applying it. Save the previous version so it can be restored.

Apple has [test guidance](https://developer.apple.com/app-store/product-page-optimization/) and Google has its own [tests](https://support.google.com/googleplay/android-developer/answer/12053285?hl=en). Their metrics and controls differ, so don't combine their results.

---

## If the User Has a Third-Party Report

Don't copy figures only because a tool gives them. Record:

- **Source:** publisher, page, and date
- **Scope:** platform, country, category, app types, dates, and sample size
- **Metric:** its exact definition, calculation, and whether it came from a listing, store, panel, or model
- **Method:** what changed, the comparison group, confidence, and funding or conflicts of interest
- **Use:** whether it suggests a question, or is strong enough for this decision

Never turn a vendor's average, estimate, ranking correlation, or case study into a promised result.
