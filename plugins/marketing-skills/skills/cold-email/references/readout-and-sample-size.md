# Reading Small Campaigns

Most outbound starts with 20 to 100 leads per campaign. At that size, people either call a winner after a handful of sends or never decide at all. This reference covers what a small campaign can and can't tell you, when to read it, and default rules for keeping, extending, or stopping a source.

Contents: [expected positives](#start-with-expected-positives) · [what a test can detect](#what-a-test-can-detect) · [wait for step 2](#wait-for-step-2) · [classify every reply](#classify-every-reply) · [decision rules](#decision-rules) · [cohorts](#cohorts) · [inconclusive](#inconclusive-is-a-result) · [cadence](#readout-cadence) · [the weekly readout](#the-weekly-readout)

Campaign structure, the four variant slots and the ledger are in [experiment-design.md](experiment-design.md). The figures below come from one sender's three projects run that way (see the note there); they aren't benchmarks. The decisions belong to the user: an agent prepares the readout and proposes.

## Start with expected positives

Before reading a campaign, work out how many positives it should produce if nothing special is going on:

**Expected positives = contacted × your positive rate**

In the one project with enough volume to measure it, the rate was about 0.4 positives per 100 contacted. At that rate:

| Contacted | Expected positives | Chance of zero positives from a merely average source |
|-----------|--------------------|-------------------------------------------------------|
| 20 (one variant slot) | 0.08 | 92% |
| 80 (one campaign) | 0.32 | 73% |
| 300 | 1.2 | 30% |
| 1,000 | 4 | 2% |

Use your own rate once a few hundred people have been contacted. Until then, 0.4 per 100 is a cautious starting assumption.

## What a test can detect

To catch a real lift about 80% of the time, the control arm needs to expect about:

| Lift to detect | Positives expected in the control arm | Contacted per arm at 0.4 per 100 | At 2 per 100 |
|----------------|---------------------------------------|----------------------------------|--------------|
| 3× | about 7 | about 1,750 | about 350 |
| 2× | about 20 | about 5,000 | about 1,000 |

(One-sided test at 5% significance, two arms of equal size. Smaller lifts need far more.)

- **One 80-lead campaign can't compare variants.** Each slot gets 20 leads and expects well under one positive. Read slots only pooled across campaigns.
- **One campaign can only screen a source**, telling "nothing here" from "clearly alive." The decision rules below do that.
- **Lifts under about 3× are noise at these volumes.** When two variants are close, stop tuning and test a bigger change: another source, offer, or ask.
- **Report counts next to every rate.** "1 positive of 80" is honest; "1.25% positive rate" sounds like a measurement.

## Wait for step 2

Follow-ups carry many replies. In the largest project, 15 of 27 human replies came after step 1, and one positive came on step 4.

- **Don't read a campaign before step 2 has gone to the whole cohort.**
- **The final read waits for the last step**, plus a few days for late replies.

## Classify every reply

Sort every reply with the types in [reply-handling.md](reply-handling.md), then count positives and calls. Raw reply rate goes up when more people say no.

## Decision rules

Defaults to start from and tune once you have your own rates. Each assumes a cohort of about 80 leads that has finished at least step 2:

| Decision | Default rule |
|----------|--------------|
| **Keep and refill** a source | 2+ positives, or 1 booked call, per ~80 leads |
| **Extend** | 1 positive: run one more cohort of the same size from the same source |
| **Stop** | 0 positives at the final read. With 0 after step 2, stop loading new cohorts from the source, but let the running cohort finish its steps |
| **Promote a variant slot** to the new default | 3+ positives, and at least 2 more than every other slot, pooled across campaigns |
| **Insight from another brand** | Runs as a test in this brand first; becomes the default only after it wins twice |

**Know what the stop rule does.** At 0.4 positives per 100, an average source gets zero positives in an 80-lead cohort about 73% of the time, and a source three times better still does about 38% of the time. So "stop" means "not clearly better than average," not "proven dead." The rule hunts for sources several times better than your baseline and spends little on the rest; "extend" is the hedge for the borderline case. If good sources are scarce, extend one you have a strong reason to believe in, and say so in the ledger.

The keep rule of 2 positives per 80 leads is about 2.5 per 100, more than six times the 0.4 baseline.

## Cohorts

- **About 80 leads per campaign**, loaded once, run through every step, then read: 20 per variant slot.
- **Don't trickle leads into a campaign you're reading.** New leads reset the clock and blur the read. Refill with a new cohort campaign.
- **Size the wave to the volume [deliverability.md](deliverability.md) allows**, not to the leads you have. More leads are never a reason to send more.

## Inconclusive is a result

Write **inconclusive** in the ledger when a cohort ends without enough positives to decide, and move on. Don't change copy because of fewer than about 3 positives.

Things that looked like signals in those projects and weren't: generic signal openers (1 reply from 27 contacted, an unsubscribe), two offer variants tested on 13 leads in total, and AI-personalized sequences (0 replies from 30). None proves the idea bad; each is too small to say anything.

## Readout cadence

- **First read:** 10 business days after the first send. Usually only enough to catch problems in the sending setup and early positives.
- **Final read:** about 4 weeks after the first send, once the last step and late replies are in.
- **Deadline:** no campaign runs past 6 weeks without a keep, extend, stop, or inconclusive decision.

## The weekly readout

The same shape every week, in this order:

```
1. Calls booked and positives this week, by name or account
   (count of each, with the campaign and slot that produced them)

2. Sending problems
   Campaigns not sending, leads stuck pending, inboxes disconnected,
   bounce rate (the daily check in sending-ops.md)

3. Per source: campaign | contacted | step reached | replies | positives | calls | status
4. Per variant slot, pooled: slot | contacted | positives | calls

5. Proposed decisions: keep, extend, stop, inconclusive, and what refills next
```

Calls and positives come first because they're the result. Sending problems come second because a stalled campaign or a disconnected inbox costs more than any copy change will win.
