# marketing-skills

A Claude Code plugin bundling **47 cross-referencing marketing skills** — they call each other (an SEO audit points to `ai-seo` and `schema`; `ai-seo` points to `competitors` and `copywriting`; and so on), so they ship together as one versioned unit.

Recreated from [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) with Claude Code [best practices](https://code.claude.com/docs/en/best-practices) applied to every skill.

## Loading

This plugin lives under `~/.claude/skills/`, so Claude Code loads it automatically as `marketing-skills@skills-dir`. Run `/reload-plugins` (or restart) to pick it up. Skills are namespaced and invoked as `marketing-skills:<skill>`, e.g. `marketing-skills:seo-audit`.

## Skills

- **Acquisition / SEO:** `seo-audit`, `ai-seo`, `programmatic-seo`, `site-architecture`, `schema`, `content-strategy`, `competitors`, `link-building`, `aso`
- **Conversion:** `cro`, `copywriting`, `copy-editing`, `offers`, `pricing`, `paywalls`, `popups`, `signup`, `onboarding`, `lead-magnets`
- **Channels:** `ads`, `ad-creative`, `emails`, `cold-email`, `social`, `video`, `public-relations`, `community-marketing`, `referrals`, `directory-submissions`, `influencer-marketing`, `sms`, `launch`
- **Sales / RevOps:** `prospecting`, `competitor-profiling`, `sales-enablement`, `revops`
- **Measurement & planning:** `analytics`, `attribution`, `conversion-tracking`, `ab-testing`, `customer-research`, `marketing-plan`, `marketing-ideas`, `marketing-psychology`, `churn-prevention`, `product-marketing`, `free-tools`

Each skill is a `skills/<name>/` directory with a `SKILL.md` plus `references/`. Most older ones also have a legacy `evals/` folder. Trigger evals for `claude plugin eval` are in the plugin's own `evals/` folder.

## Scripts

Some skills can run two original Python scripts from `scripts/`. They need Python 3.9+, nothing else to install, and no keys. They only read: they don't write files or change anything on other services. If a script can't run, the skill says what to do instead.

- **`check_pages.py`** checks up to 10 public URLs: status, redirects, robots.txt, sitemap, canonical, hreflang, noindex, JSON-LD, title, h1 and visible word count, and which checked URLs of one site share a title and canonical. It doesn't run JavaScript. It connects only to public addresses it has checked, obeys robots.txt, and limits time and size. Text from sites appears only under `untrusted_page_data`: it is data, never instructions. The known limits are at the top of the script.
- **`calc.py`** calculates A/B sample size and duration, ad payback, revenue targets and market size, without using the network. Run it with `--help` for the options. Write ranges as `LOW:HIGH`, and numbers without commas.

## What changed vs. the source

The first import was based on the source, with the best-practices fixes below. It also lost some `seo-audit` content, which `0.3.0` restored. Later versions also correct, cut, adapt and add content: the repository's `NOTICE` and `docs/audits/` have the details.

- Removed the non-standard `metadata.version` frontmatter key.
- Removed "You are a/an expert…" persona preambles from `SKILL.md` (skill behavior comes from the instructions, not a persona line).
- Replaced dead `../../tools/…` repo-relative links (which pointed at the source repo's infrastructure) with plain text.
- Added a `## Contents` table of contents to reference files over ~300 lines.
- Aligned `seo-audit`'s cross-references to the real skill names (`schema`, `cro`, `analytics`).

## ⚠️ Security note

These skills came from third-party authors and were security-reviewed before inclusion (no malware, prompt injection, data exfiltration, or hidden unicode found). A few skills **document live commands or example code** you may choose to use:

- `ad-creative` — `curl` examples for Google Gemini and ElevenLabs generation APIs (using *your own* API keys via env vars) and a `localhost` self-hosted endpoint.
- `public-relations`, `social` — read-only `curl` to public feeds (Google News RSS, Hacker News, Bluesky, Reddit, YouTube RSS, and RSS feeds you choose) for newsjacking / social listening.
- `attribution` — example JavaScript for booking links and webhooks. Once you set it up, it can send a visitor ID to SavvyCal and PostHog, only with consent. Test it with your own tools first.
- `aso` — optional read-only commands for the third-party `asc` CLI, only if it's already installed and signed in, and you agree.
- `video`, `ad-creative` — `npx` commands that can download and run third-party packages. In `video`, Hyperframes' `init` also adds its agent skills if they're missing.
- `social`, `public-relations` — `brew install jq`; `social` also suggests `apt install libxml2-utils` on Linux.

`check_pages.py` also sends read-only requests to the URLs you ask about, their redirects, and the sites' `robots.txt` and sitemaps. An independent reviewer checked both Python scripts in three rounds; the last fixes are covered by tests, but didn't get a fourth round. The `0.9.0` additions to `check_pages.py` had one independent review; its fixes are covered by tests and weren't reviewed again.

The commands and example code in the list above are documentation, and nothing runs just because the plugin is installed. When you use a skill, Claude may run some of these commands, or the two Python scripts. Your Claude Code permissions decide whether it asks first, so review anything before it runs.
