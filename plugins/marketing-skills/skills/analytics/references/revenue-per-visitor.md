# Revenue per Visitor by Source

Show this beside conversion rate when comparing acquisition sources.

## The formula

**Revenue per visitor (RPV) for a source = revenue linked to that source's visitor cohort ÷ unique visitors in that cohort.**

- Count visitors who didn't buy in the denominator. Sessions, clicks and purchasers are different denominators, so don't swap them in.
- Choose one visitor identity and one source rule (for example, first-touch acquisition source), write them down, and keep unknown sources visible.
- With zero visitors, the rate is undefined, not zero.

## The window

Use a fixed follow-up window, such as revenue collected within 30 days of each visitor's first visit (rule 6 in the skill: matched closed windows).

- Compare only cohorts whose follow-up has ended, and show newer cohorts as pending.
- Join payments once, subtract refunds inside the window, and treat tax and pass-through amounts the same way for every source. Use one currency or a documented conversion method, and state the policy for later refunds.
- Never divide all-time customer revenue by this month's new visitors.

## Example (illustrative, same 30-day window)

| Source | Visitors | Buyers | Buyer conversion rate | Net revenue | RPV |
|---|---:|---:|---:|---:|---:|
| A | 1,000 | 50 | 5% | $2,500 | $2.50 |
| B | 1,000 | 20 | 2% | $4,000 | $4.00 |

Source B converts fewer visitors but brings more revenue per visitor. RPV equals buyer conversion rate × revenue per buyer for the same cohort; repeat purchases belong in revenue per buyer, not in an assumed single-order value.

## Decision rule

When conversion rate and RPV disagree, check order value, repeat purchases, refunds and customer mix before favoring the higher conversion rate. To test a budget change, use RPV with acquisition cost per visitor and contribution margin: a higher RPV alone doesn't mean more profit or extra sales. Show cohort counts and uncertainty, especially when a few large buyers dominate. Disputes about which touch deserves the credit go to **attribution**.

## The view

Include the source, cohort dates, follow-up window, visitors, buyers, conversion rate, revenue, RPV and acquisition cost. Reconcile the summed cohort revenue with the backend total for the same visitors and window, and explain any exclusions and identity gaps.
