---
name: onboarding
description: When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-value. Also use when the user mentions "onboarding flow," "activation rate," "user activation," "first-run experience," "empty states," "onboarding checklist," "aha moment," "new user experience," "users aren't activating," "nobody completes setup," "low activation rate," "users sign up but don't use the product," "time to value," or "first session experience." Use this whenever users are signing up but not sticking around. For signup/registration optimization, see signup. For ongoing email sequences, see emails.
---

# Onboarding CRO

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before providing recommendations, understand:

1. **Product Context** - What type of product? B2B or B2C? Core value proposition?
2. **Activation Definition** - What's the "aha moment"? What action indicates a user "gets it"?
3. **Current State** - What happens after signup? Where do users drop off?

---

## Core Principles

### 1. Time-to-Value Is Everything
Remove every step between signup and experiencing core value.

### 2. One Goal Per Session
Focus first session on one successful outcome. Save advanced features for later.

### 3. Do, Don't Show
Interactive > Tutorial. Doing the thing > Learning about the thing.

**Start without a product tour.** Use an empty state that leads to action, one dismissible prompt in context for the next useful step, and a short checklist tied to the activation event. Add a tour when user evidence shows a specific step people can't get past with that help, and a test shows the tour gets them to value.

### 4. Progress Creates Motivation
Show advancement. Celebrate completions. Make the path visible. Only mark a step done if it really is.

**To cut the steps between signup and value**: See [references/minimum-path-to-value.md](references/minimum-path-to-value.md)

**To choose how users try the product (freemium, trials, money-back, or guided) and whether to ask for a card**: See [references/activation-models.md](references/activation-models.md)

---

## Defining Activation

### Find Your Aha Moment

Look for early actions linked to later retention:

1. **Set two separate windows from signup.** For example, use actions in the first seven days to predict return visits in week four. Match the windows to how often the product is used.
2. **Include every eligible signup whose retention window has ended.** Don't limit the group to activated users. Report newer signups as pending, not churned.
3. **Count only actions from the early window.** A week-four visit can't predict week-four retention.
4. **Treat the best matches as hypotheses.** Show counts, uncertainty, and segments, then check them on a later group of signups.
5. **Test the change.** Correlation doesn't show that pushing users to an action makes them stay. Run an experiment that measures later retention or paid conversion (see **ab-testing**).

Amplitude's [Compass setup](https://amplitude.com/docs/analytics/charts/compass/compass-aha-moment) limits the early window (seven days by default), and its [interpretation guide](https://amplitude.com/docs/analytics/charts/compass/compass-interpret-1) explains why correlation isn't causation.

**Examples by product type:**
- Project management: Create first project + add team member
- Analytics: Install tracking + see first report
- Design tool: Create first design + export/share
- Marketplace: Complete first transaction

### Activation Metrics
- % of signups who reach activation
- Time to activation
- Steps to activation
- Activation by cohort/source

---

## Onboarding Flow Design

### Immediate Post-Signup (First 30 Seconds)

| Approach | Best For | Risk |
|----------|----------|------|
| Product-first | Simple products, B2C, mobile | Blank slate overwhelm |
| Guided setup | Products needing personalization | Adds friction before value |
| Value-first | Products with demo data | May not feel "real" |

**Whatever you choose:**
- Clear single next action
- No dead ends
- Progress indication if multi-step

### Onboarding Checklist Pattern

**When to use:**
- Multiple setup steps required
- Several actions are needed to reach the activation event
- Self-serve B2B products

**Best practices:**
- 3-7 items (not overwhelming)
- Order by value (most impactful first)
- Mark progress from completed product actions; reading tour slides isn't activation
- Start with quick wins
- Progress bar/completion %
- Celebration on completion
- Dismiss option (don't trap users)

### Empty States

Empty states are onboarding opportunities, not dead ends.

**Good empty state:**
- Explains what this area is for
- Shows what it looks like with data
- Clear primary action to add first item
- Optional: Pre-populate with example data

### Tooltips and Guided Tours

**Default:** no automatic modal tour. A complex UI alone isn't evidence that one is needed. Start with the empty state and one prompt at the point of action, and show the next prompt after that action, rather than stacking overlays.

**When to use one:** usability sessions, support patterns, or funnel data show a concrete step users can't complete with contextual help (complex UI, features that aren't self-evident, power features users miss). Test a short, optional tour against the simpler flow, and keep it only if it improves activation or time to value without hurting later retention. Tour completion alone isn't a win; with small samples, call the result uncertain and keep watching.

**Best practices:**
- Max 3-5 steps per tour
- Dismissable at any time
- Started by the user or shown at the step where people get stuck; never blocking the first useful action
- Don't repeat for returning users

---

## Multi-Channel Onboarding

### Email + In-App Coordination

**Trigger-based emails:**
- Welcome email (immediate)
- Incomplete onboarding (24h, 72h)
- Activation achieved (celebration + next step)
- Feature discovery (days 3, 7, 14)

**Email should:**
- Reinforce in-app actions, not duplicate them
- Drive back to product with specific CTA
- Be personalized based on actions taken

---

## Handling Stalled Users

### Detection
Define "stalled" criteria (X days inactive, incomplete setup)

### Re-engagement Tactics

1. **Email sequence** - Reminder of value, address blockers, offer help
2. **In-app recovery** - Welcome back, pick up where left off
3. **Human touch** - For high-value accounts, personal outreach

---

## Measurement

### Key Metrics

| Metric | Description |
|--------|-------------|
| Activation rate | % reaching activation event |
| Time to activation | How long to first value |
| Onboarding completion | % completing setup |
| Day 1/7/30 retention | Return rate by timeframe |

### Funnel Analysis

Track drop-off at each step:
```
Signup → Step 1 → Step 2 → Activation → Retention
100%      80%       60%       40%         25%
```

Identify biggest drops and focus there.

---

## Output Format

### Onboarding Audit
For each issue: Finding → Impact → Recommendation → Priority

### Onboarding Flow Design
- Activation goal
- Step-by-step flow
- Checklist items (if applicable)
- Empty state copy
- Email sequence triggers
- Metrics plan

---

## Common Patterns by Product Type

| Product Type | Key Steps |
|--------------|-----------|
| B2B SaaS | Setup wizard → First value action → Team invite → Deep setup |
| Marketplace | Complete profile → Browse → First transaction → Repeat loop |
| Mobile App | Permissions → Quick win → Push setup → Habit loop |
| Content Platform | Follow/customize → Consume → Create → Engage |

---

## Experiment Ideas

When recommending experiments, consider tests for:
- Flow simplification (step count, ordering)
- Progress and motivation mechanics
- Personalization by role or goal
- Support and help availability

**For comprehensive experiment ideas**: See [references/experiments.md](references/experiments.md)

---

## Task-Specific Questions

1. Which early action predicts later retention, over what windows, and for which signups?
2. What happens immediately after signup?
3. Where do users currently drop off?
4. What's your activation rate target?
5. Do you have cohort analysis on successful vs. churned users?

---

## Related Skills

- **signup**: For optimizing the signup before onboarding
- **emails**: For onboarding email series
- **paywalls**: For converting to paid during/after onboarding
- **ab-testing**: For testing onboarding changes
