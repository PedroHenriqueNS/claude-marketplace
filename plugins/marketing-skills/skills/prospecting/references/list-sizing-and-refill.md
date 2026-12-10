# List Sizing and Refill

How to size and segment a list when outbound runs as experiments, and how to keep a running campaign stocked without letting unvalidated or mismatched leads in. An agent prepares and tags the files. Pulling leads and spending credits need the user's approval for that run (see [sourcing-and-enrichment.md](sourcing-and-enrichment.md)), and the user uploads leads to the sending tool and assigns them to campaigns, since an agent never enrolls (see **cold-email**).

For testing whether a signal works, see [signal-testing.md](signal-testing.md). For validation and deduplication, see [sourcing-and-enrichment.md](sourcing-and-enrichment.md). The figures below come from one sender's campaigns (see the note in **cold-email**, `references/experiment-design.md`); they aren't benchmarks.

## Segment first, then source

Build one list per segment or signal, not one big list. In one project, a narrow segment with a specific pain got about 3× the human replies per contacted lead of a broad one (5.9% against 2.1%). A segment is narrow when one problem fits all of it.

Before pulling a lead, write the segment's pain in one line: "[Who] struggles with [problem] because [reason]." If two parts of the list need different lines, they are two segments.

## Cohort size

| Motion | Default cohort | Why |
|--------|----------------|-----|
| SaaS / B2B | About 80 leads | Big enough to read, small enough to stop |
| Local SMB | About 100 leads | Lower reply rates need more sends per read |

A cohort under about 25 leads can't say anything alone: in one set of runs, lists of 1, 17, 19, 26, 37, 54 and 73 leads were built across different signals, and the ones under 25 could only be read with others. For a list that small:

- **Merge** it with another list that shares the same pain line and offer, keeping `signal_name` so the readout can still split them, or
- **Wait** for the next wave to fill it.

Write the lead count per segment down before launch, next to the readout date. A pilot split between a signal arm and a control arm is the exception: run it small to catch a large effect, and say so up front (see [signal-testing.md](signal-testing.md)).

## Order of operations

Validation costs credits, so cut before you validate:

1. **Source** candidates for one segment.
2. **Cut obvious non-fits:** competitors, wrong persona, out of ICP, and anyone on the do-not-contact list.
3. **Dedupe** in the order in [sourcing-and-enrichment.md](sourcing-and-enrichment.md), and keep one contact per company per campaign.
4. **Validate** what's left, with the catch-all rules there.
5. **Tag and route:** persona, wave, source tool, signal, signal date.

## Weekly refill

A running campaign needs fresh leads. Refill it the same way every week, as a new cohort rather than by trickling leads into a campaign being read:

1. **Pull** new candidates from the same sources and filters.
2. **Dedupe** against the workspace, the suppression list, earlier campaigns and sister brands.
3. **Tag each lead with a persona** using the persona signal packs below.
4. **Validate**, and validate again anything that waited more than 7 days before upload.
5. **Mark** each lead with the campaign for its persona; the user uploads it there.
6. **Hold the rest.** Leads whose persona has no campaign yet go in a hold file, not into the nearest campaign. When the hold file reaches cohort size, it becomes a campaign.
7. **Set the `wave` field** (`w1`, `w2`, ...) on every lead, so refills stay separable in the readout.

Every lead goes through your own validation. Don't turn on a sending tool's automatic top-up that adds leads your validation never saw.

## Persona signal packs

A persona signal pack is the written rule set for tagging a lead to one persona. It makes tagging fast and consistent, and lets the weekly refill run without judgment calls.

```markdown
## Persona: [name, e.g. founder_agency]

**Title rules:** [include: Founder, Owner, Managing Director] [exclude: Intern, Assistant]
**Company rules:** [industry, size band, geography, business model] [exclude: competitors, agencies we partner with]
**Signal rules:** [which signals qualify, with the freshness window for each]
**Pain line:** [one line: who struggles with what, and why]
**Target campaign:** [campaign name, or "hold" if none yet]
```

One pack per persona. A lead that matches no pack goes to the hold file; a lead that matches two goes to the one with the stronger signal.

## Common mistakes

- Sourcing one broad list and segmenting it afterwards.
- Running a 15-lead campaign and reading its reply rate as a result.
- Validating before cutting competitors and duplicates, and paying for leads you'll drop.
- Pushing an unmatched persona into the nearest campaign instead of the hold file.
- Mixing refill waves with no `wave` field, so the readout can't tell week 1 from week 4.
