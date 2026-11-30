# claude-seo study: what would improve `marketing-skills`? (2026-11-30)

**Question:** which parts of [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) would make our skills better?

**Decision:** don't integrate it. The study led to two small fixes to our own text, checked with Google and W3C and shipped in `0.6.1`. No claude-seo code, prompt, skill, agent, extension or dependency was added. The owner's rule: a feature goes in only if it is relevant and improves our skills.

## What was checked

- **Version:** commit `5d7d85ef32ade08dd4265cb678af8357ca6e6098` (v2.6.3 plus a README and image commit), and the `seo-cockpit` plugin, from another branch of the same repository, at `cf97b4785f4241b9367d654c60c7207dc3afcf68`.
- **Coverage:** all 608 files were inventoried with hashes. Four agents and the main session covered 587 text and code files and the 22 `seo-cockpit` files. Some identical or templated files were covered by full comparison. The 21 images and SVGs only got static checks.
- **Safety:** nothing from the project was run, installed, imported or built. All its text was treated as data.
- **Evidence:** the main session rechecked the main code findings and the facts that affected a decision. Other findings come from the agents.

## Inclusion rule

Each feature needed all six: a realistic request; a gap that our skills and a capable model don't already cover; a better answer; correct facts and formulas; no regression and a worthwhile token cost; and safe, licensed, maintainable material. If in doubt, it stays out.

**No feature came with evidence that it improves answers.** The study found no evals for claude-seo's prompts, and we didn't compare answers ourselves. The two fixes correct text that was incomplete or misleading.

## Decisions

| # | Feature | Decision |
|---|---|---|
| 1, 18, 62 | Parallel audit with a score, partial results, reasoning steps | Out: the score has gaps, and our audit already ranks by evidence and impact |
| 2 | Keep "not checked" separate from "passed" | Test first (T3) |
| 3, 6 | Page checks and sitemap audits | Out: `check_pages.py` covers part, with no proven gain |
| 4 | Raw vs rendered `noindex` and canonical | Test first (T1) |
| 5 | Saved page history | Out: needs stored data, and migration checks cover part |
| 7, 13, 28, 54 | News, image and video sitemaps; fetch limits; Preferred Sources; regional results | Out: narrow or volatile, so look them up when needed |
| 8 | Traffic drops and Google updates | Test first (T4): check the live dashboard, never a stored list |
| 9 | Search Console totals and the right property | Test first (T6) |
| 10, 16 | Core Web Vitals history; GA4, Matomo and PostHog reports | Out: method errors were reported, and the reports need accounts |
| 11 | Indexing API and IndexNow | Test first (T7): only which pages are eligible, with no submissions |
| 12 | TLS, headers and CVE lookups | Out: security work, and fixed version lists go out of date |
| 14 | Blocked vs lost links | Test first (T5) |
| 15 | Toxic-link scores and disavow rules | Out: unsupported limits and risky advice |
| **17** | Consent Mode fields | **Fixed** |
| 19-27, 29 | AI crawlers, agent readiness, `llms.txt`, WebMCP, UCP, GEO score, Lighthouse "X/N" and source grades | Out: already covered, volatile, too narrow, unsafe or unsupported |
| 30-39 | Clusters, page types, personas, briefs, E-E-A-T scores, text cleanup, metadata patterns, page limits and retired schema | Out: covered, unsupported or no proven gain |
| 40 | Merchant listing markup | Test first (T9) |
| 41 | Reviews about your own business | Test first (T2): use Google's rule, not claude-seo's wording |
| 42-45 | QAPage, rendered Product markup, served image types and AI image labels | Out: narrow, volatile or no proven gain |
| 46-53 | Comparison pages, industry plans, local SEO, map grids, profiles, multi-location schema, hreflang and localization | Out: ours is equal or better, or the feature is too narrow, incorrect, unsupported or dependent on new data |
| 55-61 | DataForSEO, Firecrawl, Ahrefs, Profound, SE Ranking, Shopify, Unlighthouse, Banana and FLOW | Out: risk, cost, new tools, unclear origins or no proven gain |
| **E1** | Alt text for decorative images (prompted by [upstream issue #517](https://github.com/AgriciDaniel/claude-seo/issues/517)) | **Fixed** |
| E2 | Untrusted-data rule in the `schema`, `programmatic-seo` and `site-architecture` bodies | Test first (T8) |

In total, rows 1-62 hold 1 fix, 8 tests and 53 features left out. E1 is another fix, and E2 another test. **T1-T9 were not approved.** A future request must start by testing the current skills. Anything they already handle well stays out.

Scripts, installers, hooks, CI, tests, templates, the update ledger, images and `seo-cockpit` were reviewed too. None was adopted.

## Fixes

1. **Consent Mode, `analytics/references/gtm-implementation.md`:** the example set two of the four [ads and analytics fields](https://developers.google.com/tag-platform/security/concepts/consent-mode) and only used `gtag` calls. For Tag Manager, [Google's guide](https://developers.google.com/tag-platform/security/guides/consent) prefers a consent template with `updateConsentState`, and offers page code when a template isn't possible. Our first draft only used `gtag` code. The second overstated Google's EEA rule and left out the page-code option. A recheck and an independent review caught these problems.
2. **Alt text, `seo-audit` and the site launch checklist:** both asked for alt text on every image, but decorative images need [`alt=""`](https://www.w3.org/WAI/tutorials/images/decorative/). The independent review found that our first wording missed images that are the only content of a link or button. Their alt text should say [what the link or button does](https://www.w3.org/WAI/tutorials/images/functional/).

Both were rechecked after PRs #45 and #46 were merged, and the owner approved the final wording. Neither fix uses claude-seo's text or code, so `THIRD-PARTY-NOTICES.md` didn't change. No description changed.

## Risks and licenses

This repository is public, so this record leaves out exploit details for problems that may not be public or fixed. No malware or text meant to control agents reading the repository was found. That doesn't prove the project is safe.

- **Don't run its installers, setup or tests on a personal machine.** The installers can overwrite, and the uninstallers can delete, unrelated skills and agents; an open [upstream fix](https://github.com/AgriciDaniel/claude-seo/pull/549) describes this for macOS and Linux.
- **Other risk areas:** setup and dependency trust, external actions without approval, remote content, untrusted text, output handling, cost handling, credentials, and crawl behavior.
- **Published advisories:** separately, seven [advisories](https://github.com/AgriciDaniel/claude-seo/security/advisories) cover versions before `2.6.1`. We didn't test the fixes.
- **Dependencies:** on 2026-11-30, OSV listed no known issues for the minimum versions of 21 direct Python packages or for 5 npm packages at the versions in its docs. Indirect dependencies and other versions weren't checked.
- **Licenses:** the project is MIT, but FLOW content is CC BY 4.0, and some text checks cite a CC BY-SA 4.0 list. Some contributed work, image prompts and assets have unclear origins. This isn't legal advice. Check each source before reusing anything.

## Facts that shaped the decisions

- A stored list of Google updates goes out of date. claude-seo's list, last verified on 2026-11-10, lacks two newer entries on the [ranking dashboard](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history).
- If a business controls the reviews about itself, its pages with `LocalBusiness` or another `Organization` type can't get review stars, [even through an embedded third-party widget](https://developers.google.com/search/docs/appearance/structured-data/review-snippet).
- Google may skip rendering when it finds `noindex`, so [removing it with JavaScript may not work](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics).
- Each page in a paginated series needs [its own canonical](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading).
- The [Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart) is only for pages with `JobPosting`, or `BroadcastEvent` in a `VideoObject`.
- Google aims to support a shared AI-training control [in 2027](https://developers.google.com/search/blog/2026/10/ai-training-control). Its final syntax isn't published, so there's no rule to add yet.

## Not checked

- Live behavior, APIs, Windows, and the project's tests.
- Answers with and without the two fixes.
- Indirect dependencies, every closed issue and PR, every commit, and embedded fonts and images.
- Facts needed only for features that were left out. Check them again if one comes back.
- T6's Search Console privacy rule and T9's shipping and return fields still need a primary source.
