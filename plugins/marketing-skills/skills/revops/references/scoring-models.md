# Lead Scoring Models

Detailed scoring templates, example models by business type, and calibration guidance.

## Explicit Scoring Template (Fit)

### Company Attributes

| Attribute | Criteria | Points |
|-----------|----------|--------|
| **Company size** | 1-10 employees | +5 |
| | 11-50 employees | +10 |
| | 51-200 employees | +15 |
| | 201-1000 employees | +20 |
| | 1000+ employees | +15 (unless enterprise-focused, then +25) |
| **Industry** | Primary target industry | +20 |
| | Secondary target industry | +10 |
| | Non-target industry | 0 |
| **Revenue** | Under $1M | +5 |
| | $1M-$10M | +10 |
| | $10M-$100M | +15 |
| | $100M+ | +20 |
| **Geography** | Primary market | +10 |
| | Secondary market | +5 |
| | Non-target market | 0 |

### Contact Attributes

| Attribute | Criteria | Points |
|-----------|----------|--------|
| **Job title** | C-suite (CEO, CTO, CMO) | +25 |
| | VP level | +20 |
| | Director level | +15 |
| | Manager level | +10 |
| | Individual contributor | +5 |
| **Department** | Primary buying department | +15 |
| | Adjacent department | +5 |
| | Unrelated department | 0 |
| **Seniority** | Decision maker | +20 |
| | Influencer | +10 |
| | End user | +5 |

### Technology Attributes

| Attribute | Criteria | Points |
|-----------|----------|--------|
| **Tech stack** | Uses complementary tool | +15 |
| | Uses competitor | +10 (they understand the category) |
| | Uses tool you replace | +20 |
| **Tech maturity** | Modern stack (cloud, SaaS-forward) | +10 |
| | Legacy stack | +5 |

---

## Implicit Scoring Template (Engagement)

**Set email-open points to 0 unless your own test shows they help.** Apple Mail Privacy Protection can load images even when nobody opens the email. The open points below are only examples.

### High-Intent Signals

| Signal | Points | Decay |
|--------|--------|-------|
| **Demo request** | +30 | None |
| **Pricing page visit** | +20 | -5 per week |
| **Free trial signup** | +25 | None |
| **Contact sales form** | +30 | None |
| **Case study page (2+)** | +15 | -5 per 2 weeks |
| **Comparison page visit** | +15 | -5 per week |
| **ROI calculator used** | +20 | -5 per 2 weeks |

### Medium-Intent Signals

| Signal | Points | Decay |
|--------|--------|-------|
| **Webinar registration** | +10 | -5 per month |
| **Webinar attendance** | +15 | -5 per month |
| **Whitepaper download** | +10 | -5 per month |
| **Blog visit (3+ in a week)** | +10 | -5 per 2 weeks |
| **Email click** | +5 per click | -2 per month |
| **Email open (3+)** | +5 | -2 per month |
| **Social media engagement** | +5 | -2 per month |

### Low-Intent Signals

| Signal | Points | Decay |
|--------|--------|-------|
| **Single blog visit** | +2 | -2 per month |
| **Newsletter open** | +2 | -1 per month |
| **Single email open** | +1 | -1 per month |
| **Visited homepage only** | +1 | -1 per week |

### Product Usage Signals (PLG)

| Signal | Points | Decay |
|--------|--------|-------|
| **Created account** | +15 | None |
| **Completed onboarding** | +20 | None |
| **Used core feature (3+ times)** | +25 | -5 per month inactive |
| **Invited team member** | +25 | None |
| **Hit usage limit** | +20 | -10 per month |
| **Exported data** | +10 | -5 per month |
| **Connected integration** | +15 | None |
| **Daily active for 5+ days** | +20 | -10 per 2 weeks inactive |

---

## Negative Scoring Signals

| Signal | Points | Notes |
|--------|--------|-------|
| **Competitor email domain** | -50 | Auto-flag for review |
| **Student email (.edu)** | -30 | May still be valid in some cases |
| **Personal email (gmail, yahoo)** | -10 | Less relevant for B2B; adjust for SMB |
| **Unsubscribe from emails** | -20 | Reduce engagement score |
| **Bounce (hard)** | -50 | Remove from scoring |
| **Spam complaint** | -100 | Remove from all sequences |
| **Job title: Student/Intern** | -25 | Low buying authority |
| **Job title: Consultant** | -10 | May be evaluating for client |
| **No website visit in 90 days** | -15 | Score decay |
| **Invalid phone number** | -10 | Data quality signal |
| **Careers page visitor only** | -30 | Likely a job seeker |

---

## Example Scoring Models

### Model 1: PLG SaaS (ACV $500-$5K)

**Weight: 30% fit / 70% engagement (heavily favor product usage)**

**Fit criteria:**
- Company size 10-500: +15
- Target industry: +10
- Manager+ role: +10
- Uses complementary tool: +10

**Engagement criteria:**
- Created free account: +15
- Completed onboarding: +20
- Used core feature 3+ times: +25
- Invited team member: +25
- Hit usage limit: +20
- Pricing page visit: +15

**Negative:**
- Personal email: -10
- No login in 14 days: -15
- Competitor domain: -50

**MQL threshold: 60 points**
**Recalibration: Monthly** (fast feedback loop with high volume)

---

### Model 2: Enterprise Sales-Led (ACV $50K+)

**Weight: 60% fit / 40% engagement (fit is critical at this ACV)**

**Fit criteria:**
- Company size 500+: +20
- Revenue $50M+: +15
- Target industry: +15
- VP+ title: +20
- Decision maker confirmed: +15
- Uses competitor: +10

**Engagement criteria:**
- Demo request: +30
- Multiple stakeholders engaged: +20
- Attended executive webinar: +15
- Downloaded ROI guide: +10
- Visited pricing page 2+: +15

**Negative:**
- Company too small (<100): -30
- Individual contributor only: -15
- Competitor domain: -50

**MQL threshold: 75 points**
**Recalibration: Quarterly** (longer sales cycles, smaller sample size)

---

### Model 3: Mid-Market Hybrid (ACV $5K-$25K)

**Weight: 50% fit / 50% engagement (balanced approach)**

**Fit criteria:**
- Company size 50-1000: +15
- Target industry: +10
- Manager-VP title: +15
- Target geography: +10
- Uses complementary tool: +10

**Engagement criteria:**
- Demo request or trial signup: +25
- Pricing page visit: +15
- Case study download: +10
- Webinar attendance: +10
- Email engagement (3+ clicks): +10
- Blog visits (5+ pages): +10

**Negative:**
- Personal email: -10
- No engagement in 30 days: -10
- Competitor domain: -50
- Student/intern title: -25

**MQL threshold: 65 points**
**Recalibration: Quarterly**

---

## Threshold Calibration

### Setting the Initial Threshold

1. **Choose the decision and the outcome first.** For example: at the first qualification review, predict whether a lead will become a customer within 90 days. Match the period to your sales cycle. Include **every eligible lead**, even those that never became MQLs, and both wins and losses. Keep open leads separate until the full period has passed. At the end, count eligible leads that didn't buy as non-wins.
2. **Use only what you knew at that moment.** Today's CRM values and a lead's full history aren't a record of the past. Leave out anything that happened, or reached the CRM, after the decision: later stages, the result, onboarding, or inviting teammates. Product activity from before the decision is fine. If you don't have those past values, start saving them now. Until then, call the historical test incomplete.
3. **Split the leads by time before choosing any points.** Use earlier leads to set points and thresholds, and save a later group for testing. Every outcome used for training must have been **known before the first decision in the test group**. Keep related contacts and deals from the same account in one group. Freeze the rule before testing, and never tune it on the test results. See scikit-learn's guide to [data leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).
4. **Choose a threshold based on cost and sales capacity**, using only the earlier leads. Compare precision (wins among flagged leads), recall (flagged wins among all wins), false positives, missed wins, and workload with the current rule. Finding 80% of wins isn't enough: you may also be sending sales many leads that won't buy.
5. **Test the frozen rule on the later group**, and compare it with the current rule on the same leads. Report the dates, decision point, outcome period, number of eligible leads and known outcomes, precision, recall, false positives, missed wins, and cost. Show your assumptions. If the group is small or incomplete, the result is inconclusive. Even a good historical score doesn't prove the rule adds revenue. Run a pilot with monitoring and a way to undo it.

**No usable history?** Use the matching example model and threshold above as an **untested pilot**. Adjust the threshold to what sales can handle, and review a sample of leads below it to look for missed ones. Save what you knew at each decision and what happened later. Then follow the steps above.

**Example (illustrative):** 200 leads include 20 wins. The rule flags 50 leads, including 15 wins. Precision is 15 ÷ 50 = **30%**, recall is 15 ÷ 20 = **75%**, there are 35 false positives, and 5 wins are missed.

**Data leakage example (illustrative):** a lead has 20 points when it's qualified. After becoming a customer, it earns 20 for onboarding and 25 for inviting a teammate. Today's score is 65, above a 60-point threshold, but its score at the decision was only 20. The other 45 points don't prove the rule would have found this customer.

### Calibration Cadence

| Business Type | Recalibration Frequency | Why |
|---------------|------------------------|-----|
| PLG / High volume | Monthly | Fast feedback loop, lots of data |
| Mid-market | Quarterly | Moderate cycle length |
| Enterprise | Quarterly to semi-annually | Long cycles, small sample size |

### Calibration Steps

1. **Rebuild the full group of eligible leads**, using only what you knew at each decision and outcomes whose full period has passed. Include leads below the threshold. If you look only at MQLs, you can't see which wins you missed.
2. **Compare results with the current rule on the same leads:**
   - High score + win = correctly flagged
   - High score + no win = false positive
   - Low score + win = missed win
   - Low score + no win = correctly left out
   - Report precision, recall, sales workload, and group sizes.
3. **Suggest new points or thresholds using only the earlier group.** Before blaming the market, check for missing history, changed definitions, and outcomes that aren't known yet. If the number of MQLs changes, raise or lower the threshold only after checking precision, recall, and sales capacity.
4. **Test the new version on a new, later group** before using it. Once a test group affects a choice, use it only for development, and save a new group for the next test.
5. **Save each version and the reasons for changes:** dates, cutoff rules, points, threshold, results, owner, and how to undo it. Get approval, tell sales, and monitor the pilot.

### Warning Signs Your Model Needs Recalibration

- MQL-to-SQL acceptance rate drops below 30%
- Sales consistently rejects MQLs as "not ready"
- High-scoring leads don't convert; low-scoring leads do
- MQL volume spikes without corresponding revenue
- New product/market changes since last calibration
