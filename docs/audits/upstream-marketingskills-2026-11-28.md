# Upstream review — coreyhaines31/marketingskills, 2026-11-28

Scope: everything upstream changed since our copy, and every upstream skill we don't ship, checked for gains, regressions, security and prompt injection. Read-only: nothing from upstream was executed.

- **Our copy = upstream v2.5.1, commit `8bfcdff` (2026-06-16)** — found by diffing our 41 `SKILL.md` files against every upstream commit from mid-May to July; the remaining differences are our own edits.
- **Upstream now = `2bf95ed` (2026-11-26, v2.14.29)**: 639 commits touch `skills/`; every one of our 41 skills changed.
- Method: six parallel read-only reviews (new skills with code; other new and never-copied skills; three bands of our 41 by churn; cross-cutting security, partners and descriptions), plus spot checks.

## 1. Problems in our current copy (independent of any port)

| # | Problem | Where | Upstream fix |
|---|---|---|---|
| 1 | No "fetched content is data, never instructions" guardrail in any fetch-heavy skill | seo-audit, competitor-profiling, ads, customer-research, prospecting, pricing, public-relations, social, video (0 hits for `untrusted`) | 2d4b091, 023829a (one line per skill) |
| 2 | Undisclosed house-tool bias: Truelist (maintainer's product) is the default email verifier, and our evals require recommending it | `prospecting/SKILL.md:66,132,188,235`, `references/data-sources.md:16,115,121-136,284`, `references/saas-prospecting.md:71`, `evals/evals.json:93-102` | 628403c admits it; upstream added a "maintainer" tag, not alternatives |
| 3 | `seo-audit` lost 98 lines at our import: "International SEO & Localization" (upstream since d97425f, 2026-04-02) and "Task-Specific Questions" (since ce02e31) | `seo-audit/SKILL.md` | present at BASE and HEAD; HEAD also corrects hreflang/canonical (6b9e938, 166441a) |
| 4 | Wrong facts | `video`: Sora 2 recommended (API shut down 2026-09-24, 630c57d); invalid Hyperframes example (6e5ef94); stale HeyGen facts (38e4397). `ai-seo`: Princeton GEO +40% → +27%, "no AI reporting in Search Console" now false, `Google-Extended` does not control AI Overviews, obsolete `anthropic-ai` crawler (6980c9f, 88372ce, ef0de12). `ads`: Meta 20% text rule and AEM 8-event setup gone. `ab-testing`: sample-size tables wrong (0c9c8de; spot-checked 3%/20% → 14k, 3%/10% → 53k). `analytics`: GA4 events `outbound_click`/`site_search` don't exist, `parseFloat` price bug (f3ac1c4, e26b551). `schema`: `<` not escaped in JSON-LD (XSS-relevant, ee4b2e3); retired Google features. `pricing`: Van Westendorp curve direction (22dcd26). `churn-prevention`: Paddle Billing event names; unsourced Churnkey "34% save rate" (86ee53c, 3fad837). `ad-creative/references/generative-tools.md`: Sora, DALL-E, Gemini image, Veo limits (38e4397, bce65a2) | fixes in the listed commits |
| 5 | Global install of a third-party browser-automation package | `marketing-plan/references/ops-stack-mapping.md:106` `npm install -g agent-browser` | still present upstream |
| 6 | References to upstream `tools/` files we don't ship (the in-progress item 4) | 13 files | upstream turned them into links to its mutable `main` (168 links in 35 files) |

Scan of our plugin with a stdlib port of upstream's `check-hidden-content.mjs` rules (HTML comments, invisible Unicode, pipe-to-shell, exfil webhooks/secrets, long lines, NUL, symlinks, base64 runs): **0 hits**.

**Status, 2026-11-30: problems 1–5 fixed in `0.3.0`**, each checked against our text and, for dated facts, the vendor's or paper's own page. Corrections to this report found while fixing:

- **Problem 1:** `cro` also takes URLs to review, so it got the guardrail too (10 skills).
- **Problem 2:** upstream's disclosure covers one line. Ours now lists several verifiers in alphabetical order, says who builds Truelist, and the legacy evals no longer require it.
- **Problem 3:** only the international SEO content was lost. The "Task-Specific Questions" already sit in our "Initial Assessment", so they were not restored. The checklist is a reference read on demand. Upstream's `SKILL.md` still says every locale page must self-canonical, which contradicts its own reference and Google's guidance for same-language regional duplicates; ours follows Google.
- **Problem 4:** upstream's August 31, 2026 date for the Search Console report's full rollout is right. `0.3.0` wrongly used September from press coverage; the next version follows [Google's help page](https://support.google.com/webmasters/answer/16984139). Upstream's `robots.txt` example gives Googlebot a named `Allow: /` group, which replaces a site's `*` rules; ours avoids that. Meta's end of the 8-event setup is dated 2023 or 2025 depending on the source, so no date is given. Unsourced "30–40%" schema claims in `ai-seo` were removed. Not re-verified: the other rows of the AI video model tables, and all AI media prices except the HeyGen plans.
- **Problem 5:** the install command is gone; the tool needs the user's explicit approval.
- **Problem 6 is not fully fixed:** the first sweep only checked table rows. Eight "Integration(s): see X.md" lines remain in `prospecting/references/data-sources.md`, waiting on the link decision (pin to a commit, or no link).

## 2. Never port (regressions or risks found upstream)

**Paid partners and maintainer products inserted into skill text** (upstream `PARTNERS.md:35-36` says no skill is edited to prefer a partner):
- Ploy ◆ (paid): `prospecting/SKILL.md:262`, `prospecting/references/data-sources.md:17,258-267` (incl. the vendor claim "no consent banner is needed"), `ads/references/abm-playbook.md:41`, `ai-seo/references/agent-readiness.md:79`, `programmatic-seo/references/implementation-platforms.md:30-34`, `site-architecture/references/platforms-and-migration.md:37,42,64`, `launch/references/site-launch-qa.md:37,40`.
- Omnia ◆: `ai-seo/SKILL.md:426`. Converly ◆: `conversion-tracking` (`SKILL.md:138-140` makes the agent recite partner wording; `references/server-side.md:89-108`).
- Magister (maintainer): `ai-seo:425`, `seo-audit:473`, `social:338-340`, `ad-creative:457`, `ads:467`, `analytics:361`. Truelist (maintainer): `cold-email:198`, `prospecting:259`. Launchator (reciprocal-backlink MCP): `directory-submissions/references/directory-list.md:63,209`. TGScope (contributor's tool): `influencer-marketing/references/telegram-channels.md:105-111`. designskills hand-offs: `ad-creative:471`, `copywriting:341`, `sales-enablement:432`, `social:467`, `image:349-353`.

**Instructions that hand control to fetched content or act without the user:**
- Fetch-and-follow: `conversion-tracking/references/server-side.md:163` ("Fetch it live and follow it", a third-party page that writes tracking code); `directory-submissions/SKILL.md:147` (follow a directory's `/llms.txt`); `marketing-council/SKILL.md:93` (web research overrides bundled dossiers, no untrusted-data guard).
- Sends without approval: `cold-email/references/reply-handling.md:55,61` (agent sends positive replies itself); `marketing-loops/references/outbound-operator.md:52-53` (enrolls contacts and sends cold first touches; contradicts its own `loop-guardrails.md:12-15`).
- Purchases or account actions: `public-relations/references/press-releases.md:102` (agent buys wire distribution "with no human checkout"); `directory-submissions/SKILL.md:152` (agent opens the user's inbox and clicks verification links).
- Detection evasion / ToS: `cold-email/references/linkedin-outreach.md:79,82` (residential IPs per account, scriptable LinkedIn tools); `ads/references/meta-andromeda-playbook.md` "burner account"; bulk review scraping in `ads/references/creative-research-automation.md:62,95`.
- Deceptive ads: `ad-creative/references/meta-creative-formats.md:100` ("Fake it"), `short-form-video-specs.md:182-190` (staged street interviews), Apple sounds called CC0 (`imessage-video-ads.md:104`).
- Downloaded code: `npx is-agentic`, `npx afdocs check` (`ai-seo/references/agent-readiness.md:9,12`); `npx playwright install --with-deps` and "copy upstream scripts" (`video/references/product-demo-recording.md:29,51-52`).

**Also skip:** links into upstream `tools/` on `main` (mutable third-party text, partner guides, Ploy's `curl … | sh` installer allowlisted upstream); unsourced guru content inlined in `ads` (Sabri Suby sections); `metadata.version` frontmatter; per-skill `evals.json` additions (legacy format here); upstream's deletion of `ads/references/conversion-tracking.md`; `[[#…]]` wikilinks.

## 3. Our 41 skills — verdicts

"Edits" always includes: drop the section 2 lines, drop links into upstream `tools/`, and re-point hand-offs to skills we don't ship.

| Skill | Verdict | Main gains (upstream commits) |
|---|---|---|
| video | Port (priority) | fact fixes above; dated model table; Remotion licence wording (3bc63dc); untrusted-captions guard; `edit-anatomy.md` |
| ai-seo | Port w/ edits (priority on facts) | fact fixes; crawlers grouped by purpose; "read bundled files, not remote URLs"; 10 on-demand references. HEAD body 38 KB: move content to references |
| ads | Port w/ edits | fact fixes; RSA spec moved to a reference (shrinks body, keeps our pt-BR block); audit guardrails (draft-first on live accounts); 6 playbook references |
| ad-creative | Port w/ edits | generative-tools refresh; grounded inputs; "test hypotheses that can lose"; templates, hook system, review page (HTML checked clean); disclose dramatizations |
| social | Port w/ edits | untrusted guard; "never auto-publish"; no-fake-engagement warm-up; `ship-post.md`, `x-algorithm.md` (verified/inferred tags) |
| prospecting | Port w/ edits | demand signals ("never auto-send"); GDPR/PECR/DACH/Italy fixes; Clearbit marked legacy; rules against breached data and sensitive traits |
| cold-email | Port w/ edits | "Before You Send"; deliverability; EU/UK consent routing; proof slots instead of invented results |
| public-relations | Port w/ edits | crisis communications (upstream folded the short-lived `crisis-communications` skill in, 135f347); story angles; podcast prep |
| copywriting | Port w/ edits | diagnose-first and point-edit modes; claims that name their unlock; `ai-tells.md` as a pointer (don't double the body) |
| referrals | Port w/ edits | viral mechanisms; affiliate ops; rewards within CAC; FTC rule for review programs |
| seo-audit | Port w/ edits | restores the lost International SEO section + `references/international-seo.md`; title tags; local SEO; untrusted guard. Our context-path fix survives |
| directory-submissions | Port w/ edits | safety gate (verify live, approval before every outward step); backlink check from the anchor; official MCP Registry first. HEAD body 32 KB: move sections out |
| marketing-plan | Port | client-slug path safety (d55a91a); sharing only with authorization; ARR math and market-sizing fixes |
| ab-testing | Port | correct sample-size tables; p-value interpretation; duration math |
| pricing | Port | Van Westendorp and "perception is not demand" fixes; pricing models; teardown with untrusted pages |
| schema | Port | JSON-LD `<` escaping; retired Google features |
| churn-prevention | Port | health-score fix; Paddle event names; honest ROI math |
| paywalls | Port | no fake countdowns; mobile subscription reference (dated fees) |
| competitors | Port | evidence discipline; "never guess the competitor" |
| free-tools | Port | sourced cases instead of unsourced benchmarks |
| popups | Port | dedupe only |
| analytics | Port w/ edits | GA4 event and price-bug fixes; no PII in UTMs; AI-assistant traffic |
| competitor-profiling | Port w/ edits | observed/inferred/implication layers; untrusted rule; WebFetch fallback without paid tools; `firecrawl_extract` deprecation |
| onboarding | Port w/ edits | cohort-correct aha-moment method; drop unsourced numbers |
| revops | Port w/ edits | leakage-safe holdout scoring; routing with approval; Clay replaces sunset Clearbit |
| launch | Port w/ edits | readiness gate; PRs-to-changelog drafts; site-launch QA |
| product-marketing | Port w/ edits | versioned context doc; learnings ledger; evidence-based voice |
| content-strategy | Port w/ edits | information-gain gate; scoring fix |
| copy-editing | Port w/ edits | edit modes; AI-tell check |
| sales-enablement | Port w/ edits | defensible claims; objection workflow; move Battle Cards to a reference (HEAD 20.6 KB) |
| customer-research | Port w/ edits | untrusted guard; primary-research mode; proxy personas |
| lead-magnets | Port w/ edits | content-to-skill workflow (transcripts as data) |
| offers | Port w/ edits | compounding-lift math fix; label branded "worked offers" illustrative |
| community-marketing | Port w/ edits | community-models reference |
| programmatic-seo | Port w/ edits | subfolder claim corrected; platform choice (minus Ploy) |
| site-architecture | Port w/ edits | platforms and migration (minus Ploy) |
| marketing-ideas | Port w/ edits | guerrilla reference (minus self-promotion) |
| emails | Port w/ edits | Apple Mail Privacy caveat; routing |
| cro, signup | Port w/ edits | routing notes; make links local |
| marketing-psychology | Description only | body unchanged upstream; our trims stay |

**Descriptions.** Upstream cut the 41 descriptions from 27,523 to 14,343 chars (−48%, about 3.3k tokens per session), then restored dropped terms and added judgement-call wording. Its `evals/triggers/README.md` reports, with 90 extra skills installed: 94.3% → 98.7% on its prompt set and 67% → 92.5% (later 89.6%) on held-out judgement prompts, with ±4 points of noise, measured against its 2.14.2 descriptions, not v2.5.1. Seven HEAD descriptions route to skills we don't ship. The owner rated description changes high-risk; this is the evidence available, not a recommendation to change them.

**Size.** A verbatim port adds about +60 KB to the 28 smaller `SKILL.md` bodies and pushes 8 bodies over 20 KB (up to 38 KB). Port body growth into `references/`, not inline.

## 4. Upstream skills we don't ship

| Skill | Verdict | Notes |
|---|---|---|
| attribution | Port w/ edits | models, MMM, incrementality; we lack it. 22.8 KB; drop registry table |
| conversion-tracking | Port w/ edits | 26 GTM success detectors + `build_recipe.py` (stdlib; inputs validated and escaped). Snippets push only to `window.dataLayer`; send tags use `consentStatus: NEEDED`. Drop Converly content and the fetch-and-follow line; snippets push some identifiers (`phone-click.js:52-59`, `calendly.js:83`, `file-download.js:84`); skip `check_recipes.py`. 30.5 KB body |
| reverse-engineer-marketing | Port w/ edits (heavier, can wait) | dated competitor teardown; `teardown.mjs` (Node, no deps, no eval/child_process). Sitemap URLs followed to any host (SSRF-ish, `:533,550`), uncapped gunzip (`:546`). Good approval rules for purchases and sign-ups. 20 dead `tools/` links |
| aso | Port w/ edits | App Store optimization; untrusted guard present; `--read-only` rule |
| sms | Port w/ edits | SMS/WhatsApp; dated prices |
| events | Port w/ edits | hosting, sponsoring, speaking |
| influencer-marketing | Port w/ edits | untrusted guard present; drop TGScope promotion |
| link-building | Port w/ edits | approval before outreach; drop paid link marketplaces (`:156-158`) and the "where to buy placements" trigger; add untrusted guard |
| co-marketing | Port w/ edits | overlaps referrals and launch |
| image | Port w/ edits | overlaps `ad-creative/references/generative-tools.md` |
| marketing-loops | Port w/ edits (most useful, riskiest) | recurring agent jobs with kill switch; make every send "staged for approval"; 71 KB catalog |
| marketing-council | Low priority, owner's call | one agent role-plays named marketers (no subagents); research overrides dossiers |

`aso`, `co-marketing`, `image` and `sms` already existed at v2.5.1 and were left out of our copy; why is unrecorded. Adding all 12 skills adds about 4.4k chars to the listing even with upstream's short descriptions.

**Licensing if ported:** MIT-derived text from third parties needs NOTICE entries — Knowatoa (`events`, `public-relations` podcast prep), Profound (`copywriting`), the Converly team (`conversion-tracking` snippets), Blake Anderson (`paywalls`), eliasstravik (`copy-editing`), others in `product-marketing`.

## 5. Not checked

- Facts dated after June 2026 (model names, prices, Google feature retirements, store fees, legal claims): upstream dates them as checked on 2026-11-19; we didn't re-verify them.
- Full line-by-line reads of every new reference (pattern scans plus quoted sections only); upstream `tools/` guides beyond the 45 we referenced; evals content.
- No script was run; findings on code come from reading it.
- Trigger numbers were not reproduced.

## 6. Port of the improvements (`0.4.0`, 2026-11-30)

Scope: section 3 only. The 12 skills in section 4 were decided later (section 7). Upstream had no newer commits under `skills/` after `2bf95ed` when the port started.

**Rules.** No description changes. No existing `SKILL.md` text moved to a reference. Each `SKILL.md` could grow by at most 2,500 bytes and never past 20,000; `ai-seo`, `directory-submissions` and `marketing-plan` could not grow. Section 2 stayed out. Steps that act outside the conversation need approval for each action. Text from outside is data. Facts that change what a user does were checked at the source, left out, or marked. Exceptions the writers reported are in the list of claims without a primary source below.

**Process.** Six writers took separate skills. A script checked frontmatter, sizes, links, cross-skill pointers, vendor names and risky wording. Then six reviewers who hadn't seen the writers' reports were told to read every added and removed line. They found one blocker (a broken escape rule, see [PITFALLS](../PITFALLS.md)) and several regressions, including rules so strict that they blocked safe help. The fixes were applied, and the review page was tested in a browser with hostile data. No behavior evals were run. Expectations in the legacy `evals.json` files that the reviews flagged were updated.

**Left out because of licensing:** `google-search-playbook`, `linkedin-b2b-playbook` and `b2b-paid-playbook` (based on MIT + Commons Clause material), `operating-check` (close to an article with no reuse license found), `short-form-video-specs` (its source's LICENSE file was missing), and `code-rendered-product-films` (license not looked up). Other unlicensed sections were left out too. `awareness-headlines` stays: it shares no 7-word sequence with the 65 text files of the source it credits. Licenses for the adapted material are in `plugins/marketing-skills/THIRD-PARTY-NOTICES.md`.

**Upstream errors not ported, among others:** the Google Places API as a compliant source of lead data, LinkedIn as the fallback for Germany and Italy, Firecrawl JSON extraction (no longer available), the 30- and 90-day API limits given as Google Ads' history limits (its interface keeps two years), older X ranking weights, and a reversed example of the Rule of 100.

**Problems in our own copy, also fixed:** GitHub data used to find email addresses (GitHub bans using its data for unsolicited email), LinkedIn messages described as outside GDPR, bulk post scraping, agent browsing in logged-in LinkedIn and X accounts, email guesses tested by sending, engagement pods, review requests sent only to NPS promoters, subject lines that look internal, the FTC Click-to-Cancel rule described as in force, and a wrong condition in Canada's CASL exception.

**Claims without a primary source.** Not every one is marked in the text. They include several country rules (listed at the top of `prospecting/references/compliance.md`), some FTC guidance, Meta ad policy text, Apple's Small Business Program rate, vendor benchmarks, the AlternativeTo submission URL in the tracker, and PlayHT's status. This isn't legal advice.

**External text aimed at readers or agents:** two Peec research pages cited in `ai-seo` ask readers to fetch the site's `llms.txt` first. Nobody followed it. The writer reported that all the figures came from the pages themselves.

## 7. New skills (`0.6.0`, 2026-11-30)

Scope: the 12 skills in section 4, after the owner approved a proposal for each one. Upstream had no newer commits than `2bf95ed`. This work was first numbered `0.5.0`. It became `0.6.0` because the read-only tools were merged first as `0.5.0`.

| Decision | Skills |
|---|---|
| Added | `attribution`, `conversion-tracking` (text only), `link-building` (no help buying links), `sms`, `aso`, `influencer-marketing` (no UGC program) |
| Merged | `co-marketing`, as a reference in `launch` |
| Deferred | `events`; `marketing-loops` and `reverse-engineer-marketing` (highest risk and cost); the snippets, recipes and scripts of `conversion-tracking` |
| Left out | `image` (image generation is already in `ad-creative`, and its description can't change), `marketing-council` |

**Cost.** The six descriptions have 171–285 characters, about 400 tokens if all are listed or about 50 for names only (4 characters per token). Claude Code always lists every name and drops the least-used descriptions first. In this session, only 2 of the plugin's 41 descriptions were listed. No current description changed.

**Process.** The section 6 rules applied. Three writers took separate skills. One reviewer, who wasn't given their reports, read every line of our files and the matching upstream skill and reference files. Two text searches briefly showed the reviewer fragments of other agents' output. The reviewer didn't use them as evidence. Three rounds found 0 blockers, 5 majors and 31 smaller findings, then 4 majors and 8 smaller ones, then 4 smaller ones. All were fixed except one Meta menu path that couldn't be confirmed, so it stays out. Parts of some findings that concern current skills are listed below. The final verdict was "ready". The last four edits followed the reviewer's exact wording and weren't reviewed again. An automated check covered sizes, links, skill names, vendor names, hidden characters and commands.

**Code.** The only executable code in this port is two JavaScript blocks in `attribution/references/first-party-tracking.md`. They were rewritten, read in full, and tested with the network blocked, by us (32 tests) and by the reviewer (52). The example never merges profiles, because a link parameter can't prove whose ID it is. It sends nothing without consent, and the user's database must save each booking atomically. Real browsers, databases, consent tools, SavvyCal and PostHog weren't tested.

**Found beyond section 2, and left out or fixed.** A UGC program with account-warming quotas. A vendor-written Telegram reference. A webhook block that used a link ID before validating it. A `jpegoptim` command that overwrites the original images. Steps for buying followed links. Three abandoned-cart texts, where the CTIA short code handbook allows one within 48 hours. Keyword density as an ASO target. Our own drafts also had errors that the reviews caught. They included Microsoft's consent default in the EEA, UK and Switzerland, effects of linking GA4 to Google Ads, unsafe queue advice, and consent wording that didn't name the autodialer.

**Licenses.** ConversionKit (MIT, the source of `conversion-tracking` text as well as snippets), `claude-ads` (MIT) and Profound's library (MIT) are in `THIRD-PARTY-NOTICES.md`. Upstream's own copyright line was missing and is now there too. These points are unconfirmed:
- **Tessa Kriesel's method** (`attribution`): no original text or license found. It's explained in our own words.
- **Corey Haines's book *Founding Marketing*** (`co-marketing`): its author committed the chapter to upstream under MIT, but its publishing rights weren't found.
- **Upstream PRs 417 and 460** (`influencer-marketing`): both were closed without being merged, so they aren't treated as MIT. No run of six or more words is shared with our `SKILL.md` or `disclosure.md`, but that can't rule out close paraphrase.

**Not verified. Not every point is marked in the text:**
- **SMS law:** most US states, Oklahoma's current code, national EU laws, and the CRTC, ICO and ACMA details the reviewer couldn't reopen. The main FCC rules were checked on govinfo, but the eCFR refused the last check. Brazil isn't covered. A lawyer should review the SMS text before use. This isn't legal advice.
- **Meta and WhatsApp:** for the Meta part of `account-setup.md`, there was no second source check. Four WhatsApp pages were read again with another tool after the reviewer had been told not to switch tools, so they don't count as a second check.
- **Other pages that didn't open for the reviewer:** two FTC pages, five Apple developer pages, TikTok Support, Instagram Help, Twilio's throughput page and Infobip's details.
- **Conflicting sources:** Microsoft's pages disagree on Clarity consent, so the text keeps the stricter step.
- **Triggers:** the 17 evals haven't been run.
- **Apple listings:** the skill doesn't fetch or capture App Store pages. That's a cautious reading of Apple's terms, not a legal conclusion. The owner decided on 2026-11-30 to keep this limit.

**Problems in current skills, not changed in `0.6.0` (outside the approved scope). `0.6.2` fixed all of them except the `analytics` description and `directory-submissions` (section 8):**
- **`ads`:** says LinkedIn's Conversions API deduplicates automatically. [LinkedIn's documentation](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/deduplication?view=li-lms-2026-10) requires a rule per source and the same `eventId`. Its thank-you page advice has no guard against page refreshes. Its spend threshold for server-side tracking also differs from `conversion-tracking`.
- **`analytics`:** the description also lists "conversion tracking" and "attribution". Its GA4 reference still says "Mark as conversion", but GA4 marks key events. Its consent rule may be too broad.
- **`directory-submissions`:** review its dofollow and domain-rating advice against Google's link spam policy.
- **`launch`:** names one vendor for partner programs, and says a free product sent to a creator is "not a paid sponsorship" without mentioning disclosure.
- **`prospecting`:** its FCC text cites law firms for the opt-out change of November 25, 2026 and asks users to confirm it. The [published order](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21821.htm) confirms the change. Add that source and the rules for exclusive opt-out methods.
- **`customer-research`:** check its App Store review steps against Apple's terms.

**Process slips.** One writer's extra browser test sent one real request to savvycal.com, with a made-up path and ID. Two writers' scripts used a browser-like User-Agent. One of those writers then tried a blocked ICO page in a browser, stopping at the bot check. Another script requested a blocked Meta page again. The reports say no owner or project data was sent. See [PITFALLS](../PITFALLS.md) for what changed in the test process.

## 8. Fixes to the current skills (`0.6.2`, 2026-12-10)

Scope: the list of problems at the end of section 7. These fixes were first written on 2026-11-30 in PR 48, which was held until the claude-seo work ended and then closed. On 2026-12-10 the owner approved the exact list below. It was redone from the current `main`, without `directory-submissions`, with one new item: the guard for LinkedIn's URL-based conversions. Upstream had 65 newer commits than `2bf95ed` (up to `e3c5fbb`). None of them fixes these problems. No description changed. No evals were run, so the effect on answers wasn't measured.

| Skill | What changed | Source |
|---|---|---|
| `ads` | LinkedIn needs one rule per source and the same event ID, whose name differs between the API and the browser. Success pages need a guard against refreshes and direct visits, and Google Ads purchases should send each order's unique transaction ID. The "LinkedIn only" exception is gone, because LinkedIn recommends sending browser and server events | [LinkedIn](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/deduplication?view=li-lms-2026-10) (rechecked 2026-12-10), [Google Ads](https://support.google.com/google-ads/answer/6386790) |
| `ads` | **New in `0.6.2`.** A URL-based ("page load") LinkedIn conversion fires on every load. LinkedIn counts one per member per action within an ad set, except Purchase and Add to Cart, which aren't deduplicated: for those, a page reached once after a confirmed order, or the event-based call. The menu is now Measure > Conversion tracking | [Create a conversion](https://www.linkedin.com/help/lms/answer/a9667156), [counting rules](https://www.linkedin.com/help/lms/answer/a420207) (page last updated about a year ago) |
| `ads` | No fixed spend threshold for server-side tracking, as in `conversion-tracking` | Editorial, for consistency: no official source was checked for the US$5,000 figure |
| `analytics` | GA4 marks key events, not conversions | [Google Analytics](https://support.google.com/analytics/answer/13128484?hl=en) |
| `analytics`, `ads` | Consent rules vary by place and purpose. If unsure, wait for opt-in | [CNIL](https://www.cnil.fr/en/sheet-ndeg16-use-analytics-your-websites-and-applications), [GOV.UK](https://www.gov.uk/guidance/data-use-and-access-act-2025-data-protection-and-privacy-changes), [California](https://oag.ca.gov/privacy/ccpa), [Canada](https://www.priv.gc.ca/en/privacy-topics/technology/online-privacy-tracking-cookies/tracking-and-ads/gl_ba_1112/) |
| `launch` | No single vendor for partner programs | Editorial |
| `launch` | A free product may need disclosure even if no post is required | [FTC Guides, 255.5 Example 7](https://www.govinfo.gov/content/pkg/FR-2023-07-26/html/2023-14795.htm) |
| `prospecting` | The published FCC order replaces the law-firm summaries, with its rules for exclusive opt-out methods | [91 FR, October 26, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21821.htm) |
| `customer-research` | Same cautious Apple limit as `aso`. This isn't a legal conclusion | [Apple's terms](https://www.apple.com/legal/internet-services/itunes/us/terms.html) |

**Not changed or not confirmed:**
- **`directory-submissions`:** left out. PR 48's new rule against creating profiles, posts or bookmarks just for a link conflicts with tiers 8, 11 and 12 of `directory-list.md`, and its description, DR and link-equity claims and DR targets remain. It needs its own review ([ROADMAP](../ROADMAP.md)).
- **`analytics` description:** it still lists "conversion tracking" and "attribution". It needs the trigger evals and the owner's approval.
- **Consent:** the sources don't cover the whole EU, and Canada's page is federal guidance that covers only behavioral advertising. California's opt-in rule for known under-16s was confirmed for selling data, not for sharing it. We didn't confirm whether the UK's new exception is in force. `legislation.gov.uk` returned no readable text.
- **Sources not reopened on 2026-12-10:** apart from LinkedIn, the sources above were checked on 2026-11-30 and not reopened.
- **`launch`:** the TRMNL figures weren't checked.
- **FTC sources:** eCFR redirected to a block page, so it wasn't tried again. Two FTC pages returned 404, including the FAQ linked in `influencer-marketing/references/disclosure.md`. That link wasn't changed, because it may work elsewhere.

**Reviews.** In PR 48, a reviewer who hadn't written the changes checked every added and removed line against its source and the related skills, then checked the follow-up edits. It found no blockers, and the owner approved seven of its wording suggestions. It checked most pages through extracted answers, not the full text, and this wasn't a legal review. The text carried over from PR 48 is byte for byte the same. Only the new LinkedIn item was reviewed again for `0.6.2`, by a reviewer who hadn't written it. It found that the first draft left out LinkedIn's one-per-member counting rule, so it would have moved lead forms off URL-based tracking for no reason. The text was rewritten from its proposal, and the counting rule was confirmed on LinkedIn's page. Whether the back button reloads the tag wasn't checked.
