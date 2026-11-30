# Payback Period Budgeting

Load this to decide whether a paid channel is affordable, set a CAC limit, or check a healthy-looking LTV:CAC ratio. Payback adds the question that ratio leaves out: **when does the cash come back?**

## What a blended LTV:CAC can hide

1. **When customers leave.** A single average churn rate hides early losses, which come before CAC is recovered.
2. **Differences between plans.** Averaging a $9 plan and a $999 plan describes neither one.
3. **When money arrives.** Free trials, sales cycles, and payment terms put revenue weeks or months after the ad spend.

A 3:1 ratio can sit on top of a channel that runs out of cash. Use both measures, per plan or cohort.

To calculate, run `python3 -I "<this file's folder>/../../../scripts/calc.py" cohort --help` (or `payback`, `break-even`) for the options, then run it. If it can't run, use the formulas below.

## The formula

**Gross-margin payback (months) = CAC ÷ (monthly ARPU × gross margin)**, with margin as a fraction. Gross margin is what's left to [recover CAC](https://chartmogul.com/saas-metrics/cac-payback/) after the cost of serving the customer. CAC ÷ ARPU alone assumes a 100% margin.

This simple version assumes steady monthly revenue, no churn, and no payment delay. Set the target from your cash runway, margin, and measured retention. A payback number alone doesn't justify changing spend.

### Example: same CAC, different plans

CAC is $300, and each plan has an 80% gross margin:

| Plan | Monthly ARPU | Revenue only | Gross-margin payback |
|---|---:|---:|---:|
| Starter | $9 | 33.3 months | 41.7 months |
| Pro | $99 | 3.0 months | 3.8 months |
| Enterprise | $999 | 0.3 months | 0.4 months |

At a 20% margin, Pro takes 15.2 months. Each plan's CAC can also differ, so use its own CAC, margin, retention, and payment terms.

## Cohort recovery

A single year-end retention rate can't show when CAC comes back. Find the first month when cumulative gross profit per **originally acquired** customer reaches CAC:

```
recovery through month n = sum for months 1..n of
  (ARPU for the month × gross margin × share of original customers still paying)
```

If you already have revenue per original customer, multiply it by gross margin and don't apply retention again. For cash recovery, use the months when money is collected and costs are paid. If the cohort hasn't recovered its CAC yet, say so instead of inventing a date.

Example with $300 CAC, $99 ARPU, and an 80% margin. Both cohorts keep 70% of customers at month 12:

- **Early loss:** 70% pay in every month. $55.44 a month per original customer reaches $300 in **month 6**.
- **Late loss:** 100% pay through month 11, then 70%. $79.20 a month reaches $300 in **month 4**.

Same year-end retention, different payback.

## Break-even cost per lead and click

These show the **most** a lead or click can cost. Payback shows how long the cash is tied up. Check both.

```
break-even CPL = expected gross profit per new customer over the chosen period × lead-to-customer rate
break-even CPC = break-even CPL × click-to-lead rate
```

If a new customer brings $2,000 in expected first-year gross profit, 8% of leads buy, and 4% of clicks become leads, break-even is $160 per lead and $6.40 per click. First subtract other acquisition costs per new customer, such as sales, from the gross profit per customer, then apply the rates. With $500 in sales cost per customer, those limits become $120 and $4.80. Then set the target low enough to leave room for profit. Take the rates from closed cohorts: leads that can still buy are pending, not lost.

## Deciding on a channel

1. Calculate **fully loaded CAC**: media, creative, tools, agency, and sales cost ÷ new customers from the same closed cohort.
2. Calculate gross-margin payback and cohort recovery **by plan**.
3. Compare them with cash runway and the target agreed with the user.
4. Look at the **marginal** CAC of the added spend. Average CAC can hide a costly last step.
5. Repeat when spend, price, margin, or retention changes.

Mark missing inputs as missing. Don't fill them with benchmarks. Show any budget change as a draft and get explicit approval before changing a live account (see [audit-guardrails.md](audit-guardrails.md)).

Use **pricing** for plan structure, **analytics** for measurement, and **revops** for CRM cohorts.

---

*The payback-first approach comes from Corey Haines, "Founding Marketing", ch. 7, as adapted in the upstream marketingskills project.*
