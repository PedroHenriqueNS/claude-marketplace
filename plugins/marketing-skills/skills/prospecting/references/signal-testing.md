# Signal Testing

A signal is a hypothesis: "people showing this will reply more than people who don't." This reference covers how to test that against a control, which fields every signal lead carries so you can learn from it later, and how to search public posts and transcripts without putting a misquote in copy.

For which signals to try and how fresh they must be, see [signal-plays.md](signal-plays.md). For cohort sizes, see [list-sizing-and-refill.md](list-sizing-and-refill.md). The figures below come from one sender's campaigns (see the note in **cold-email**, `references/experiment-design.md`); they aren't benchmarks.

## A signal has to tie to the pain

A signal only helps when it connects to the problem the offer solves. Otherwise it is just a nicer first line. In one run, generic signal openers (a mention of the signal with no link to the problem) got 1 reply, an unsubscribe, from 27 contacted leads. A hiring post for a marketing role is a signal for a marketing agency; for an accounting tool it is trivia.

Before sourcing a signal, write one sentence: "This signal means they probably have [problem], because [reason]." If you can't write it, don't source the signal.

## Signal vs control split

To learn whether a signal earns its sourcing cost, split one lead pool into two arms that differ only in the signal:

| | Signal arm | Control arm |
|---|---|---|
| Leads | Half the pool, at random | The other half |
| First line | The specific signal, tied to the problem | No signal line |
| Offer, body, CTA | Same | Same |
| Inboxes, daily limits, send window | Same | Same |

1. **Same pool, split 50/50 at random.** Don't put the best-looking leads in the signal arm. Sort by a random column, then alternate.
2. **Change only the signal line.** If the offer or inboxes differ, the result says nothing about the signal.
3. **Write down before launch:** the metric (human replies per contacted lead, without auto-replies and out of office), the readout date, the leads per arm, and the smallest difference that size can detect.
4. **Say up front what the test can detect.** Small arms only catch large effects. With 19 leads per arm, the signal arm needs about 5 human replies against 0 in the control before the difference is unlikely to be chance (two-sided Fisher exact test, p < 0.05). With 80 per arm, it needs about 8 against 1. "No difference" at these sizes means "no large difference," not "the signal doesn't work."
5. **Don't read it early.** Wait for the readout date, after the last follow-up has had time to land.

A pilot with 19 leads per arm is worth running to catch a large effect cheaply. Treat anything smaller as direction, and confirm it on the next wave. For more sample-size math, see **ab-testing**.

## Fields every signal lead carries

Set them at upload:

| Field | Example | Rule |
|-------|---------|------|
| `project` | `acme-outbound-q4` | Required; missing blocks the upload |
| `source_tool` | `job-board`, `podcast-index` | Required; missing blocks the upload |
| `signal_name` | `hiring_marketing_role` | Required; missing blocks the upload |
| `persona` | `founder_agency` | Required; missing blocks the upload |
| `wave` | `w3` | Required; missing blocks the upload. Keeps refills separable in the readout |
| `signal_detail` | `Posted a Head of Growth role` | Required before the lead gets the signal line |
| `signal_date` | `2026-11-12` | Required before sending. A date field, not a note, so its freshness can be checked against [signal-plays.md](signal-plays.md) |
| `signal_url` | Link to the post, page, or episode | Required before sending. An audit trail only, never shown in copy |
| `validation_status` | `valid`, `catch_all_resolved` | Required before sending. See [sourcing-and-enrichment.md](sourcing-and-enrichment.md) |

A lead without these fields can't be traced back to its signal, so it can't count in the readout. Control-arm leads carry the same fields; the copy just doesn't use the signal ones.

## Record what each signal costs

Keep a table of the signals you have measured, filled only from your own runs: where you found it, the cost per lead, the hit rate, and how it failed. A cost or hit rate copied from a vendor page doesn't belong there. Count the cost of finding the contact after the signal too, and compare lookups by cost per contact found (cost ÷ hit rate), not per lookup.

Common failure modes to record: posts that use the words without having the problem; accounts with no company to qualify; podcast results with no category filter, which need ICP checks; a job post already filled or reposted by a recruiter; funding news every vendor sees, stale after about 60 days; a pricing change with no saved copy to date it; and "weak website" judgments with no record of what was checked.

## Phrase search in posts, blogs, and podcasts

When the signal is someone describing the problem in public:

1. **Search for the problem in the buyer's words**, not your category name. "Our onboarding emails don't get opened" finds more than "lifecycle marketing."
2. **Add a date filter** so every hit is inside the freshness window (on X, the `since:` and `until:` operators).
3. **Qualify every hit against the ICP.** A good quote from outside the ICP is still a skip.
4. **Check the quote word for word against the source** before it goes in copy: open the post, page, or episode and match the line. In one run, six lines that were paraphrases, not the speaker's words, were caught this way. If you can't match it, describe the point in your own words, without quotation marks.
5. **Confirm who said it.** Transcript speaker labels can be wrong, and hosts paraphrase guests. Check the episode page.
6. **Store the URL in `signal_url`**, not in the message.

A person's public post is still personal data. Keep the source and date, give the notice [compliance.md](compliance.md) requires, and check the country rules there before any outreach: a message on a social network counts as electronic mail in several countries. Search by hand or through the platform's official tools, within its terms; never scrape.

## Common mistakes

- Treating a signal as proven because the signal arm got a reply or two.
- Changing the offer between arms, then crediting the signal.
- Reading a 19-per-arm test as "the signal doesn't work" when it could only have detected a large effect.
- Keeping the signal date in a free-text note, so nobody checks it at send time.
- Quoting a paraphrase as if it were the prospect's words.
