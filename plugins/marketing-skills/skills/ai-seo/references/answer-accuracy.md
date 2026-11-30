# Answer Accuracy: Auditing What AI Says About You

Visibility counts whether you appear. Accuracy checks what the answer says when you do. Read this when an assistant gives a wrong price, feature, limit, or policy; after a rebrand, repositioning, or pricing change; or on a schedule for regulated, safety, or price-sensitive products.

Answers often include claims nobody asked for. In Profound's analysis of 50,000 prompts, about 47% of the response content was unsolicited ([The Parrot Problem](https://www.tryprofound.com/blog/the-parrot-problem), 2026). Profound sells AI visibility tracking, so treat its figures as vendor research.

## The Claim Ledger

Save the answers first, then log one row per claim:

| Field | What goes in it |
|---|---|
| Engine and date | Engine, model or surface, locale, and capture date |
| Prompt | Exact wording and prompt family (see [prompt-portfolio.md](prompt-portfolio.md)) |
| Claim and type | The sentence as written; price, availability, compatibility, feature, limitation, comparison, or recommendation |
| Verdict | One of the seven below |
| Evidence | The current source that supports or contradicts it, with its date |
| Likely source | A page the answer cited, a likely page labelled as a guess, or unknown |
| Severity and owner | How much harm it could do, and who fixes the source |

Include claims the user didn't ask about. A pricing answer that adds "but it lacks SSO" contains two claims.

### Seven Verdicts

1. **Accurate and current**
2. **Accurate but incomplete**: a fact that matters is missing
3. **Ambiguous**: it could be read as true or false
4. **Stale**: it was true, but isn't now
5. **False**
6. **Subjective framing**: an opinion stated as fact
7. **Unverifiable**: no current source settles it

Check facts about your product against current product material, and outside facts against reliable independent sources. Preferred marketing wording isn't evidence.

### Severity

| Level | Examples |
|---|---|
| **Critical** | Safety, legal, eligibility, price, availability, or compatibility errors that could cause harm or a bad purchase |
| **High** | False comparisons, invented limits, or stale product facts in important prompts |
| **Medium** | Incomplete or slanted wording that could change a decision |
| **Low** | Wording that doesn't change the decision |

Show how often a claim appears separately, so a rare critical error isn't hidden.

## Fix the Source First

1. **Trace it.** Check the sources cited for that answer and search for the claim. A cited page may not have caused the wording, so label guesses.
2. **Draft fixes for your own sources.** State the fact plainly on the page that should own it, with a date when it may change. Then check docs, feeds, structured data, and old pages.
3. **List outdated profiles**, such as review sites, marketplaces, and partner directories.
4. **Draft third-party correction requests.** Give the exact fact and its source. Never ask a publisher to remove fair criticism.
5. **Retest the affected prompts** after the fix is crawled, 3-5 times each on the affected engines. The limits for monthly checks don't apply here. Report the change over time; one correct answer proves little.

Every site edit, profile change, and message needs the user's explicit approval, shown first. Never promise that fixing a source will change an answer.

**Off limits:** false corrections, undisclosed conflicts of interest, fake forum posts, and pressure to remove fair criticism. If you have a conflict of interest on Wikipedia, don't edit the article. Suggest a correction on its talk page and disclose the conflict.

## Report

1. Sample size, verdict counts, the most serious claim, and the main source problem
2. The claim ledger
3. Proposed fixes to your own sources: the exact fact and the page that should state it
4. Draft third-party correction requests
5. Retest plan and unknowns

For the wrong story rather than wrong facts, see [positioning-and-consensus.md](positioning-and-consensus.md).

---

*The claim ledger, verdicts, and severity scale are adapted from Profound's `ai-answer-accuracy-auditor` skill in [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) (MIT, Copyright (c) 2026 Profound).*
