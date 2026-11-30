# Mobile Subscription App Paywalls

Load this for consumer iOS and Android subscription apps. The stores usually handle billing, and the paywall often comes near the end of onboarding. The rest of the skill still applies to copy, design, and testing.

## Placement: after the first personalized result

A common order is **onboarding → personalized result → paywall**. The app asks about the user's goal, shows something made for them (a plan, a score, a first analysis), then shows the paywall. The result must be real and come from their answers, with no fake analysis or progress.

The main skill says not to show a paywall during onboarding because it's too early. Here, the personalized result must deliver that value first. A paywall on first launch doesn't meet that rule.

## Hard paywall vs. freemium

A hard paywall requires a trial or purchase to use the core app. Freemium has a limited free tier. In RevenueCat's [State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps) (vendor data), median download-to-paid conversion by day 35 was 10.7% for hard paywalls and 2.1% for freemium. Median first-year retention on yearly plans was nearly the same: 27% and 28%. This compares different apps, so it doesn't prove that switching models causes the gap. Freemium can still be the better choice when free users bring others through word of mouth or network effects.

## Plan presentation

1. **If you lead with the yearly plan, make its full renewal price clear and prominent.** A weekly or monthly equivalent is supporting text: "$29.99 per year (about $0.58/week)."
2. **Consider one shorter plan** as a comparison. Don't hide it or make it hard to choose.
3. **Set prices by storefront** instead of only converting one price.
4. **Test price, plans, trial length, and design.** Remote configuration can avoid an app release. Adapty, RevenueCat, and Superwall offer paywall tools; choose by fit. Keep terms correct in every variant.

## Trials

- **Remind users before a trial ends,** with the date, the price, and how to cancel.
- **Test trial length.** In the same RevenueCat report, median trial-to-paid conversion was 42.5% for 17–32 day trials and 25.5% for trials of 4 days or less. This also compares different apps, and longer trials delay revenue. Match the length to how long users need to see value.

## After the user closes the paywall

You can test one real discounted offer after a user closes the paywall. Don't show it after every close. Keep an equally clear way to decline. Say "one time" or use a countdown only if the offer really ends. Show both the discounted price and the full renewal price.

## Store fees and web checkout

Fees vary by country and program. **This snapshot was checked on 2026-11-30. Check the links again before modeling revenue:**

- **Apple, standard terms:** Apple keeps [30% in a subscriber's first year and 15% after one year of paid service](https://developer.apple.com/app-store/subscriptions/). Members of the [Small Business Program](https://developer.apple.com/app-store/small-business-program/) pay 15%. To qualify, total proceeds across associated accounts can't exceed $1M, last year or this year. Some regions have other terms.
- **Google Play:** in Australia, the EEA, Japan, the UK, and the US, subscriptions have a [10% service fee plus a 5% billing fee](https://support.google.com/googleplay/android-developer/answer/112622) when Google Play Billing is used. This started on June 30, 2026 in the EEA, UK, and US, and on September 30, 2026 in Australia and Japan. Elsewhere, auto-renewing subscriptions pay 15% until the new fees arrive. Check the current rules before modeling alternative billing or web links.
- **Web links on iOS:** apps on the US storefront can link to other ways to buy [without a special entitlement](https://developer.apple.com/app-store/review/guidelines/#in-app-purchase). Other storefronts may need one. Check the current commission rules, and don't assume it's zero.

A **web-to-app funnel** (ad → web onboarding → web checkout → app) lets you test onboarding without an app release, but adds a step. Include payment fees, taxes, refunds, and support costs, and check each store's rules before building it.

## Revenue per download

For one yearly plan sold only through a free trial:

```
first-year net revenue per download =
  trial start rate × trial-to-paid rate × yearly price before tax × (1 − store fee)
```

Illustration, not a benchmark: 10% × 40% × $30 × (1 − 0.15) = **$1.02**. Subtract refunds and the cost of serving users before using this to set an acquisition budget. Calculate it by country, plan, and closed download cohort, and leave out cohorts whose trials are still running. Add direct purchases and other plans separately.

## App Store checklist

Apple requirements, from its [subscription guidance](https://developer.apple.com/app-store/subscriptions/) and [developer agreement, Schedule 2](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/#S2):

- [ ] Subscription name, length, and what the user gets
- [ ] Full renewal price, clear, prominent, and localized
- [ ] A way for current subscribers to sign in or restore purchases
- [ ] Privacy Policy and Terms of Use links that work inside the app

This skill also asks for:

- [ ] Trial length, the date of the first charge, automatic renewal, and how to cancel, all shown before purchase
- [ ] A visible way to close or go back, with no dark patterns
- [ ] A trial-ending reminder that works
- [ ] `paywall_viewed`, `trial_started`, and `subscription_started` recorded with the variant ID, and no personal data

Check the latest store rules and local consumer law before release.

---

*Patterns adapted from [ai-app-playbook](https://github.com/blakeandersonw/ai-app-playbook) by Blake Anderson (MIT).*
