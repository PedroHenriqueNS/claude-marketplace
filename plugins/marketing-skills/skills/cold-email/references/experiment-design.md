# Running Outbound as Experiments

A pile of campaigns that each had a different list, angle and offer tells you nothing, because no two of them can be compared. This reference sets up campaigns so their results can be compared and pooled: one source per campaign, fixed copy slots, one naming scheme and one ledger. How to read the results is in [readout-and-sample-size.md](readout-and-sample-size.md).

Contents: [which ask goes where](#which-ask-goes-where) · [one source per campaign](#one-campaign-per-source-or-signal) · [the four step-1 slots](#the-four-step-1-slots) · [naming](#naming) · [the ledger](#the-ledger) · [metric definitions](#metric-definitions) · [what counts as success](#what-counts-as-success) · [adding a new project](#adding-a-new-project)

**About the figures here:** they come from one sender's campaigns (three projects, about 3,700 sends, reported by the upstream skill's maintainer). They can't be checked, and they aren't benchmarks. Use your own numbers once you have them.

An agent drafts the campaigns, copy and ledger. The user loads leads, launches and changes campaigns in the sending tool (see the skill's "Before You Send").

## Which ask goes where

| Ask | Looks like | Use it when |
|-----|------------|-------------|
| **Interest CTA** | "Worth a look?" | The default. Low friction, but interest replies often go nowhere |
| **Done-for-you sample** | "Want me to send over a sample for your site?" | You can deliver a small piece of the work without a call |
| **Call ask** | One true proof point, then "Open to 15 minutes Tuesday at 10 or Thursday at 2?" | You have proof from a similar customer |
| **Numbered menu** | "Reply 1, 2, or 3" | Short emails and breakups. A one-character reply is the lowest effort there is |

**Test, don't choose.** If no step ever asks for a call, don't expect calls: in the three projects above, about 3,700 sends booked no calls, and no live step-1 email had asked for one. Put a proof-plus-call variant (where a true proof point exists) and a numbered-menu variant next to the default in every first wave.

Numbered menu template:

> [One line on the problem or the offer.] Easiest to just reply with a number:
>
> 1. Yes, send me two times for a quick call
> 2. Send the sample, I'll look
> 3. Not for us right now

**A free self-serve offer may not be enough alone.** In the same campaigns, free credits drew no takers from 1,102 people contacted, including both who replied positively, and a free audit drew no replies from 32. Those are small samples, not proof, but test a done-for-you sample and a call ask next to any free offer.

## One campaign per source or signal

Every campaign holds leads from exactly one source or signal: one directory, one job-post search, one funding list, one product-usage trigger. Then a difference between campaigns points to the source, not to a mix nobody can untangle.

- **Split a list that mixes signals** into one campaign per signal before upload, even if the campaigns are small. A blended list gives a blended result.
- **Keep the persona constant inside a campaign.** If one source yields founders and ops leads, that's two campaigns.
- **Segment sharpness shows up here.** In one project, human replies per contacted lead were 5.9% (11 of 186) for a narrow segment with a specific pain, 2.1% (9 of 422) for a broad agency list, and 1.25% (5 of 400) for an older enterprise list. Small counts, but a split like that only shows when sources are kept apart.

Where sources and signals come from is the **prospecting** skill's job.

## The four step-1 slots

Step 1 of every campaign carries the same four variants, and each slot means the same thing everywhere:

| Slot | Opener and body | Offer | Ask | What it tests |
|------|-----------------|-------|-----|---------------|
| **V1** (control) | The segment's problem | The default offer | Interest CTA | Baseline |
| **V2** | The signal that put them on the list | A done-for-you sample they can accept without a call | "Want me to send it?" | Whether giving work first beats asking |
| **V3** | One true proof point from a similar customer | The call | A short call with two proposed times | Whether asking for the call books more |
| **V4** | Two lines | All of them | A 1/2/3 numbered menu | Whether a near-zero-effort reply moves more people |

Because each slot means the same thing in every campaign, its results pool across campaigns and brands. Pooling is the only way small campaigns ever add up to a readable sample.

- **Keep steps 2 onward identical across the four slots** within a campaign, so a difference traces back to step 1. Credit a reply to the step-1 slot the lead received, even when it comes on a follow-up.
- **Turn off the sending tool's auto-optimize or winner selection** on step 1. It picks a "winner" from a handful of replies, which is noise at this volume, and starves the other slots.
- **Split leads evenly across the slots at random.** Don't give the best-looking leads to the slot you like.
- **Every V3 proof point is true and approved.** Without one for a segment, leave V3 out of that campaign rather than invent one.

## Naming

- **Campaigns:** `{PROJECT}-SRC-{nn} {signal}`, for example `ACME-SRC-07 hiring-revops`.
- **Variants:** `{campaign}-V{n}`, for example `ACME-SRC-07-V3`.
- **Rewritten copy takes a letter, never a new number.** A rewrite of V2 is `V2b`: the slot keeps its meaning, and `V2` and `V2b` can be read apart or together.

## The ledger

Keep one shared ledger for every project, one row per campaign per variant. A spreadsheet is enough.

| Column | Example |
|--------|---------|
| Campaign | ACME-SRC-07 hiring-revops |
| Variant | V3 |
| Source / signal | Job posts for a RevOps hire, last 30 days |
| Persona | Head of Sales, 50–200 employees |
| Angle | A new RevOps hire means the stack gets rebuilt |
| Offer | 15-minute call |
| Leads | 20 |
| Contacted | 20 |
| Sent | 68 |
| Replies | 2 |
| Positives | 1 |
| Calls | 1 |
| Bounces | 0 |
| First send / last send | 2026-11-02 / 2026-11-27 |
| Status | running · inconclusive · keep · extend · stop |

The CRM still holds each contact's reply type and outcome ([reply-handling.md](reply-handling.md)); the ledger is the roll-up you decide from.

## Metric definitions

Define these before the first send, and use the same ones in every project, or the pooled numbers mean nothing:

| Metric | Definition |
|--------|------------|
| **Leads** | Loaded into the campaign |
| **Contacted** | Received step 1 |
| **Sent** | All emails sent, every step |
| **Replies** | Unique humans who replied, without auto-replies or out of office |
| **Positive** | Interested, asked about price or details, accepted the offer, or asked for a call. "No," "remove me," "wrong person" and "not now" aren't positives |
| **Calls** | Calls booked |
| **Bounces** | Hard bounces |

Report every rate with its count ("1 positive of 80 contacted," not "1.25%").

## What counts as success

- **The goal is booked calls.**
- **The leading indicator is positives**, because calls are too rare to steer by week to week.
- **Raw reply rate isn't a success metric.** Most replies are "no," and an opt-out line that asks for a reply invites them: in one quarter, about 15 of 22 human replies were no, unsubscribe, or wrong person.

## Adding a new project

Before a new brand or product sends anything:

- [ ] Workspace and access set up in the sending tool, with the owner named
- [ ] Sending domains and mailboxes for **this brand only**, set up as in [deliverability.md](deliverability.md)
- [ ] Footer address taken from the brand's own published privacy policy or terms
- [ ] Signer chosen: the brand's owner, not whoever runs the outreach
- [ ] ICP and exclusions written down (customers, open deals, competitors, suppression list)
- [ ] The four offers written: default, done-for-you sample, proof point plus call, numbered menu
- [ ] Source matrix: which sources or signals become which campaigns (from **prospecting**)
- [ ] A validation route for every list before upload
- [ ] The ledger created, with the metric definitions above
- [ ] The first wave sized to the volume [deliverability.md](deliverability.md) allows, at about 80 leads per campaign
