# ASO Report Template

Adapt this structure. **Always keep every part Phase 5 of [SKILL.md](../SKILL.md#phase-5-report) requires, plus Scope and Missing Evidence and the approval list.** When it's true, say "none found" or "not checked". Leave out only optional sections, such as Competitor Comparison. Never fill a blank with a guess.

Every recommendation needs one of **five labels**, plus its source: store requirement, store guidance, your data, third-party study, or idea to test.

---

## Header

```markdown
# ASO audit: {App}

- **Store and link:** {Apple App Store / Google Play} - {link}
- **Target:** {country, language, device}
- **Checked:** {date}, version {version or "not visible"}
- **Goal:** {search visibility / conversion / both / diagnosis}
- **Brand tier:** {tier} - {evidence, or "assumption because..."}
- **Overall:** {X}/100 ({grade}), {X}% coverage, N/A: {dimensions}, unchecked: {parts of scored dimensions}
```

The coverage limits are [our own](scoring-criteria.md#calculate-the-score). Below 80%, replace the last line:

- **60% to under 80%:** `- **Overall:** {X}/100, provisional, no grade, {X}% coverage, N/A: {dimensions}, unchecked: {parts of scored dimensions}`
- **Under 60%:** `- **Overall:** not scored, {X}% coverage. Needed: {missing evidence}`

## Summary

```markdown
**What to do first:** {one or two sentences}

**Why:** {short explanation and evidence}

**What we don't know:** {the missing information that matters most}
```

If downloads fell, say what changed in traffic, conversion, or results after install. Say "possible cause" unless a test or other strong evidence shows the cause.

---

## Scope and Missing Evidence

```markdown
| Evidence | Source and date | Access | What wasn't visible |
|---|---|---|---|
| Listing text | {source} | {owner export / allowed public page / shared by user} | {missing} |
| Images | {source} | {access} | {missing} |
| Ratings and reviews | {source, country, dates, number seen} | {access} | {missing} |
| Store analytics or quality data | {source and dates} | {owner data / none} | {missing} |
```

The Apple keyword field, private analytics, full test results, and Android vitals usually need access from the app owner. "Not visible" doesn't mean missing. For competitors, say what you were allowed to use, and name any limits.

---

## Fix First

List policy, accuracy, privacy, and product quality issues. If none were found, say: `No issue was found in the evidence checked. This doesn't replace store review.`

```markdown
### {Issue}
- **Evidence:** {text, image, report, or source}
- **Requirement or risk:** {what the rule says and what could happen}
- **Label and source:** {one of the five labels} - {source}
- **Fix:** {exact change}
- **Check after:** {how to confirm it}
```

---

## Scores

```markdown
| Dimension | Score | Weight | Evidence, main reason, and unchecked parts |
|---|---:|---:|---|
| Title and subtitle or short description | {1-10 or N/A} | 20 | {reason} |
| Description | {1-10 or N/A} | 15 | {reason} |
| Visuals | {1-10 or N/A} | 25 | {reason} |
| Ratings and reviews | {1-10 or N/A} | 20 | {reason} |
| Details and product quality | {1-10 or N/A} | 10 | {reason} |
| Purchase clarity | {1-10 or N/A} | 10 | {reason} |
| **Overall** | **{80% or more: X/100 (grade) / 60% to under 80%: X/100, provisional, no grade / under 60%: not scored}** | **{scored weight} scored** | **{X}% coverage** |
```

Use the [scoring rules](scoring-criteria.md#calculate-the-score). Missing evidence is N/A, never 0. The score is ours, not a store score. It doesn't predict rank or downloads.

---

## Quick Wins

Include up to 3 useful, supported changes that take less than an hour. Don't invent one to reach 3.

```markdown
### 1. {Action}
- **Why this:** {problem and user benefit}
- **Evidence:** {store requirement / store guidance / your data / third-party study / idea to test} - {link or source}
- **Confidence:** {high / medium / low, and why}
- **Effort:** {minutes}
- **Current:** {exact text, or a short description of the image}
- **Suggested:** {exact text, or a clear image change}
- **Length:** {characters used / limit}. {For Apple's keyword field, add UTF-8 bytes used / 100}
- **How to check:** {metric, test, or review}
- **Approval:** {exact live action that needs approval, or "none, draft only"}
```

---

## Detailed Findings

### Title and subtitle or short description

```markdown
**Title or name:** "{current}" ({X}/30 characters)
**Subtitle or short description:** "{current or not visible}" ({X}/{30 or 80} characters)
**Apple keyword field:** {owner provided, X UTF-8 bytes / 100; or N/A, not visible}

**What works:** {observation and evidence}
**Issues:** {specific issue and evidence}
**Suggested:** {exact text and counts, or "keep"}
**Why:** {benefit, not a promise about rank}
**Label and source:** {one of the five labels} - {source}
**Policy check:** {relevant rule}
```

### Description

```markdown
**First visible text:** "{exact text}"
**Source, country, and language:** {details}

**What works:** {value, features, limits, structure, and honest proof}
**Issues:** {specific issue and evidence}
**Suggested:** "{exact text, or key lines to change}" ({X}/4,000 characters)
**Why:** {user benefit}
**Label and source:** {one of the five labels} - {source}
**Store check:** {relevant rule, accurate claims, and natural wording}
```

Don't show keyword density, or use it as a target.

### Visuals

```markdown
**Evidence:** {all images seen / X of Y seen / N/A}
**Icon:** {recognition and accuracy}
**Feature graphic, Google Play only:** {meets the rules / needs work / not visible}
**Video:** {not used, no score change / finding / not visible}
**Languages and alt text:** {finding / not visible}
**For each icon, graphic, video, language, or alt text suggestion:** {change and why} - {label} - {source}

| Image | What it shows | Accuracy and readability | Suggestion, reason, label, and source |
|---|---|---|---|
| 1 | {description} | {finding} | {keep, or change and why} - {label} - {source} |
| ... | ... | ... | ... |
```

Suggest an order, shorter text, or another image for a reason people can understand. Don't promise an improvement.

### Ratings and reviews

```markdown
**Country, language, and dates:** {details}
**Rating:** {X, or N/A} ({number, or N/A})
**Reviews checked:** {number and sample}
**Trend:** {finding, or not enough information}

| Theme | Evidence, with personal details removed | Possible product or listing action, label, and source |
|---|---|---|
| {theme} | {number seen and short summary} | {action} - {label} - {source} |

**Replies:** {useful / missing where one would help / not visible}
**Draft replies:** {one draft for each review, or none}
```

Keep reviewer names, email addresses, and personal details out. Each reply needs its own approval. A draft approval isn't approval to post it.

### Details and product quality

```markdown
**Category:** {fit and evidence}
**Languages and countries:** {fit for target market, not total count}
**Version and What's New:** {date, usefulness, evidence}
**Privacy, data safety, and age rating:** {finding, or needs owner check}
**Android vitals, Google Play only:** {metric, dates, value, threshold; or N/A}
**Events or custom pages:** {useful need found / none needed / not visible}

**Issue and fix:** {specific evidence, action, and owner}
**Label and source:** {one of the five labels} - {source}
```

Don't reduce the score only because there's no event, custom page, or recent update.

### Purchase clarity

```markdown
**Price, purchases, and trial:** {visible facts, or not visible}
**What's included and limited:** {finding}
**Proof and developer information:** {verified / needs proof / not used}

**Issue and suggested change:** {specific finding}
**Label and source:** {one of the five labels} - {source}
**Policy or legal check:** {details, if needed}
```

---

## Terms to Investigate

```markdown
| Term | What people may want | Label and source | Accurate and allowed? | Best field to test | Confidence |
|---|---|---|---|---|---|
| {term} | {intent} | {one of the five labels} - {customer words / owner's search data / allowed competitor text} | {yes / fix} | {field} | {level} |
```

Without a suitable source, write **"Search volume, difficulty, and rank are unknown."** Don't say a competitor ranks for a word because it's in their listing. Leave out competitor names, trademarks, and irrelevant terms. For Apple's keyword field, count UTF-8 bytes.

---

## Competitor Comparison (Optional)

```markdown
| Item | Our app | {Competitor A} | {Competitor B} |
|---|---|---|---|
| Source, date, country, language, and access | ... | ... | ... |
| Main promise and proof | ... | ... | ... |
| Title and subtitle or short description | ... | ... | ... |
| First screenshots seen | ... | ... | ... |
| Rating, number, and sample | ... | ... | ... |
| Price and limits | ... | ... | ... |
| Missing information | ... | ... | ... |
| Score, only if evidence and coverage are similar | ... | ... | ... |

**Difference to test:** {specific idea}
**Label and source:** idea to test - {source}
**Why it may matter:** {audience need and evidence}
**What we can't conclude:** {rank, traffic, conversion, cause, or other limit}
```

Follow each store's access terms. Don't automatically copy a competitor's choice.

---

## Action Plan

```markdown
| Priority | Action and reason | Evidence | Effort | Confidence | Owner | How to check | Approval needed |
|---:|---|---|---|---|---|---|---|
| 1 | {action and reason} | {label and source} | {effort} | {level} | {person or team} | {metric or test} | {exact live action, or none} |
| 2 | ... | ... | ... | ... | ... | ... | ... |
```

Fix policy, accuracy, privacy, and serious quality issues first. Then balance the likely value, confidence, and effort. Call the value **possible**, or leave it out. **Don't include a promised improvement.**

For each test, include:

```markdown
**Question:** {what we want to learn}
**Change:** {one asset or idea}
**Audience, country, and language:** {details}
**Main metric and quality check:** {metrics}
**Traffic share:** {share of visitors in the test, and how it's split between versions}
**Smallest useful difference:** {decided before the start, or "Not decided: don't start the test"}
**Confidence level and stop rule:** {decided before the start, or "Not decided: don't start the test"}
**Store tool's estimated time or data needed:** {estimate and date, or "not available"}
**Other changes to watch:** {release, ads, featuring, holiday, or other change}
**Restore plan:** {how to return to the current version}
```

---

## Approvals

List each live action separately. Don't combine several review replies or listing updates into one approval.

```markdown
| Action | Exact text or asset | App, store, country, and language | When it goes live and how to restore it | Status |
|---|---|---|---|---|
| {change or reply} | {final version} | {target} | {details} | Needs the user's explicit approval |
| {start a test} | {the complete test block above, including traffic share} | {target} | {details} | Needs the user's explicit approval |
```

**This report isn't approval, and neither is a box or status changed in it.** Ask the user just before each action. One approval doesn't cover the next. Drafting this report doesn't need approval. Submitting, publishing, replying, starting or stopping tests, applying results, and resetting ratings do.

---

## What This Audit Can't Show

Include the limits that apply:

- Owner-only data, unless the owner gave it to us: Apple's keyword field, Android vitals, and private impressions, downloads, conversion, search terms, traffic sources, and test results
- Search volume, difficulty, and exact rank, without a suitable and current source
- A competitor's private data
- What caused a change, without a suitable test or other strong evidence
- Store review results, rank, or future downloads

Use App Store Connect or Play Console first for the user's own app. If that isn't enough, compare current data tools by their method, coverage, country, terms, and cost. A third-party estimate isn't store data, even when the tool is paid.
