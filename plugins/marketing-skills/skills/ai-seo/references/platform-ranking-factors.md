# How Each AI Platform Picks Sources

Each AI search platform has its own search index, ranking logic, and content preferences. This guide covers what matters for getting cited on each one.

Sources cited: Princeton GEO study (KDD 2024), BrightEdge's AI Overviews tracking, SE Ranking's ChatGPT study, Sellm's ChatGPT citation model, and Profound's citation data. Apart from the GEO study, these are vendor data or correlations, not official ranking factors.

**Weigh evidence in this order:** official engine documentation, controlled research, large observational studies, then practitioner reports. Follow the documentation on eligibility and crawler controls. Check the date of each figure before quoting it, and never use one as a forecast for a client.

## Contents
- The Fundamentals
- Google AI Overviews (and EEA aggregator and supplier features)
- ChatGPT
- Perplexity
- Microsoft Copilot
- Claude
- Meta AI
- Allowing AI Bots in robots.txt
- Where to Start

---

## The Fundamentals

Every AI platform shares three baseline requirements:

1. **Your content must be in their index** — Each platform uses a different search backend (Google, Bing, Brave, or their own). If you're not indexed, you can't be cited.
2. **Your content must be reachable for search** — Check that robots.txt, the WAF, and the CDN allow the relevant search crawler. Controls for model training are separate.
3. **Your content must be extractable** — AI systems pull passages, not pages. Clear structure and self-contained paragraphs win.

Beyond these basics, each platform weights different signals. Here's what matters and where.

---

## Google AI Overviews

Google AI Overviews pull from Google's own index and lean heavily on E-E-A-T signals (Experience, Expertise, Authoritativeness, Trustworthiness). BrightEdge found them on about 48% of the queries it tracked in [February 2026](https://brightedge.com/resources/weekly-ai-search-insights/ai-overviews-one-year-presence-size-citing). The share varies with the queries tracked, so this isn't a figure for all Google searches. Sites also need to be included under Settings > Search generative AI in Search Console. [Inclusion is the default](https://support.google.com/webmasters/answer/16908024), but check any parent property too.

**What makes Google AI Overviews different:** They already have your traditional SEO signals — backlinks, page authority, topical relevance. Google says its AI features use its core Search systems and need no special markup. Useful, supported information still helps readers. On its own metric, the GEO study found gains of 41% for quotations, 31% for statistics, and 27% for citing sources. Don't add these together or use them as a Google forecast.

**AI Overview sources don't always match the top 10 results.** Overlap varies by study, date, and query. A page outside the top 10 may be cited, but core Search quality still matters.

**What to focus on:**
- Use schema markup that matches visible content, such as Article or Product. Google recommends structured data for Search in general and says AI Overviews need no special markup
- Build topical authority through content clusters with strong internal linking
- Include named, sourced citations in your content (not just claims)
- Author bios with real credentials matter — E-E-A-T is weighted heavily
- Get into Google's Knowledge Graph where possible (an accurate Wikipedia entry helps)
- Target "how to" and "what is" query patterns — these trigger AI Overviews most often

**Watch for OKF.** In June 2026 Google introduced the [Open Knowledge Format](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing) — a markdown spec for agent-readable site bundles. There is no confirmed signal that AI Overviews factor it in today, but the spec is published, the GitHub repo lives under `GoogleCloudPlatform`, and it ships inside Knowledge Catalog. For protocol-layer "register early" plays, it has the same shape as early schema.org adoption did a decade ago. See **Machine-Readable Files for AI Agents** in the main `SKILL.md` for how to generate and serve a bundle.

### EEA aggregator and supplier features

**Checked December 10, 2026.** Google's [aggregator](https://developers.google.com/search/docs/appearance/aggregator-feature) and [supplier](https://developers.google.com/search/docs/appearance/supplier-feature) features can also appear in AI Mode and AI Overviews **for users in the EEA**, where those AI features are available. To be eligible there, a site must be included in Search generative AI features in Search Console, and it still needs each feature's own requirements. Nothing guarantees placement. The standard aggregator feature also runs in South Africa for hotels and flights, but the documented AI extension is EEA-only.

**The control and what it costs.** The [Search generative AI control](https://support.google.com/webmasters/answer/16908024) has covered all sites worldwide since August 31, 2026; there is no separate EEA opt-out. Under Settings > Search generative AI, excluding a property removes its links and content from AI Overviews, AI Mode and generative AI in Discover, and its content no longer grounds those answers. The site then gets no impressions or traffic from those features. Other Search results aren't affected, and the control doesn't govern training: that stays with `Google-Extended`.

Before recommending a change, check whether a child property overrides its parent and which URLs are affected. Record the current setting and the baseline AI impressions, clicks and conversions. Explain the trade-off to the owner and agree on the scope; changing the setting needs the owner's approval.

---

## ChatGPT

ChatGPT search combines OpenAI's own crawler (`OAI-SearchBot`) with third-party search providers; check OpenAI's help center for which ones. It combines this with its training knowledge to generate answers, then cites the web sources it relied on.

**Referring domains correlate with ChatGPT citations.** [SE Ranking](https://seranking.com/blog/how-to-optimize-for-chatgpt/) studied 129,000 domains. Sites with up to 2,500 referring domains averaged 1.6-1.8 citations. Those with more than 350,000 averaged 8.4. This is a correlation, so more links may not cause more citations.

**Recently updated pages also had more citations.** In the same study, pages updated within three months averaged 6.0 citations, compared with 3.6 for outdated pages. Update the facts when they change; don't just change the date.

**Answer the question directly.** [Sellm's model](https://sellm.io/post/chatgpt-ranking-factors) of more than 400,000 URLs ranked content-answer fit first, at 55%. On-page structure had 14% and domain authority 12%. These are weights in one vendor's model, not ChatGPT's official formula. Don't copy a chatbot's style at the reader's expense.

**Where ChatGPT looks beyond your site:** In [Profound's data](https://www.tryprofound.com/blog/ai-platform-citation-patterns) from August 2024 to June 2025, Wikipedia had 7.8% of ChatGPT citations, Reddit 1.8%, and Forbes 1.1%. These are older figures, so check current sources for your own prompts. See [citations-vs-recommendations.md](citations-vs-recommendations.md).

**What to focus on:**
- Earn relevant links and independent coverage; don't buy links to manipulate rankings
- Review competitive content regularly and update facts that change
- Answer directly, with a clear, useful structure
- Include verifiable statistics with named sources
- Clean heading hierarchy (H1 > H2 > H3) with descriptive headings

---

## Perplexity

Perplexity always cites its sources with clickable links, making it the most transparent AI search platform. It combines its own index with Google's and runs results through multiple reranking passes — initial relevance retrieval, then traditional ranking factor scoring, then ML-based quality evaluation that can discard entire result sets if they don't meet quality thresholds.

**What makes Perplexity different:** It's the most "research-oriented" AI search engine, and its citation behavior reflects that. Third-party analyses (2025, unconfirmed by Perplexity) report curated lists of authoritative domains (Amazon, GitHub, major academic sites) that get ranking boosts, and a time-decay factor that gives fresh content a real shot at citation.

**Practitioners report these content preferences.** Perplexity hasn't confirmed them, so treat them as ideas to test:
- **FAQ content** — Clear, visible answers may help. Don't promise more citations from `FAQPage` markup
- **PDF documents** — Public reports may be found. An HTML version is usually easier to read and access. If a useful report is gated, the owner can decide whether to make a version public
- **Useful updates** — Don't publish more often just to increase volume
- **Self-contained paragraphs** — Write clear paragraphs that make sense on their own

**What to focus on:**
- Check that `PerplexityBot` can reach pages the owner wants in search
- Make answers visible on the page. Add FAQ markup only when a known consumer uses it
- Host PDF resources publicly (whitepapers, guides, reports)
- Add Article schema with publication and modification timestamps
- Write in clear, self-contained paragraphs that work as standalone answers
- Build deep topical authority in your specific niche

---

## Microsoft Copilot

Copilot is embedded across Microsoft's ecosystem — Edge, Windows, Microsoft 365, and Bing Search. It relies entirely on Bing's index, so if Bing hasn't indexed your content, Copilot can't cite it.

**What makes Copilot different:** It connects to Bing and other Microsoft products. LinkedIn or GitHub may be useful when your audience uses them, but don't promise a ranking boost. Keep pages fast for readers; Microsoft hasn't published a two-second citation cutoff.

**What to focus on:**
- Submit your site to Bing Webmaster Tools, with the owner's approval (many sites only submit to Google Search Console)
- If available, check its **AI Performance** report ([public preview, February 2026](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)). It covers Copilot, Bing AI summaries, and some partners. It shows cited pages and a sample of **grounding queries**, the key phrases AI used to retrieve cited content. They aren't the exact user prompts
- Use IndexNow protocol for faster indexing of new and updated content
- Improve slow pages using real performance data
- Write clear entity definitions — when your content defines a term or concept, make the definition explicit and extractable
- Consider LinkedIn or GitHub when they fit the audience (for LinkedIn, see [linkedin-and-youtube-citations.md](linkedin-and-youtube-citations.md))
- Ensure Bingbot has full crawl access

---

## Claude

Brave Search was reported added to Anthropic's subprocessor list for web search in March 2025, and independent tests matched Claude's citations to Brave's results. Anthropic does not document Brave as the only source, and it runs its own search crawler (`Claude-SearchBot`), so treat Brave visibility as a strong signal to check, not the whole picture.

**What makes Claude different:** Claude is extremely selective about what it cites. While it processes enormous amounts of content, its citation rate is very low — it's looking for the most factually accurate, well-sourced content on a given topic. Data-rich content with specific numbers and clear attribution performs significantly better than general-purpose content.

**What to focus on:**
- Verify your content appears in Brave Search results (search for your brand and key terms at search.brave.com)
- Decide separately whether to allow `Claude-SearchBot` for search discovery, `Claude-User` for user-directed retrieval, and `ClaudeBot` for potential model training
- Maximize factual density — specific numbers, named sources, dated statistics
- Use clear, extractable structure with descriptive headings
- Cite authoritative sources within your content
- Aim to be the most factually accurate source on your topic — Claude rewards precision

---

## Meta AI

[Meta's crawler documentation](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) (checked 2026-11-30) says that `meta-webindexer` improves Meta AI search results, and that allowing it helps Meta AI cite and link to your content. `meta-externalagent` is for uses such as training AI models or improving products by indexing content. `meta-externalfetcher` gets links at a user's request and may bypass robots.txt. Decide on each one separately, and check the page again before changing a rule. Don't promise citations or use one crawler as a substitute for another.

---

## Allowing AI Bots in robots.txt

To see which of these bots a page's robots.txt allows, run `python3 -I "<this file's folder>/../../../scripts/check_pages.py" '<url>'` (up to 10; `%XX`-encode any quotes). If it can't run, read the file by hand.

Don't copy one blanket allowlist. Choose by documented purpose, then check WAF and CDN rules too. If nothing in robots.txt blocks a crawler, it needs no `Allow` group. **A group that names a bot replaces the `User-agent: *` rules for that bot**, so repeat in it every path you block for everyone, or those paths open up.

Example for a site that allows AI search and opts out of training. `/admin/` stands for the paths already blocked under `*`:

```text
# Automatic search discovery
User-agent: OAI-SearchBot
User-agent: PerplexityBot
User-agent: Claude-SearchBot
Disallow: /admin/

# Training and Gemini grounding (the owner's choice, shown as an opt-out)
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: CCBot
User-agent: Google-Extended
Disallow: /
```

- **Google AI Overviews and AI Mode** follow `Googlebot` plus the snippet controls (`nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`). `Google-Extended` is a robots.txt token, not a crawler, and limits Gemini training and grounding only.
- **ChatGPT search** inclusion is managed with `OAI-SearchBot`, independently of `GPTBot`. OpenAI says robots.txt may not apply to `ChatGPT-User`, which fetches pages at a user's request.

Verify current names and effects before changing a live site: [OpenAI](https://developers.openai.com/api/docs/bots), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers), [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Google crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers), and [Google AI features](https://developers.google.com/search/docs/appearance/ai-features).

---

## Where to Start

If you're optimizing for AI search for the first time, focus your effort where your audience actually is:

**Start with Google AI Overviews** — They're part of Google Search, where you may already have strong SEO foundations. Confirm that the site is eligible, then improve useful, supported content. Google's AI features need no special schema.

**Then address ChatGPT** — It's the most-used standalone AI search tool for tech and business audiences. Focus on search access, direct answers, current facts, and genuine independent coverage.

**Then expand to Perplexity** — Especially valuable if your audience includes researchers, early adopters, or tech professionals. Make useful sources public when the owner agrees, and write clear, self-contained paragraphs.

**Copilot and Claude are lower priority** unless your audience skews enterprise/Microsoft (Copilot) or developer/analyst (Claude). But the fundamentals — structured content, cited sources, schema markup — help across all platforms.

**Actions that help everywhere:**
1. Let AI search crawlers through robots.txt, WAF, and CDN rules; training crawlers are the owner's choice
2. Implement schema markup that matches visible content (such as Article and Organization)
3. Include statistics with named sources in your content
4. Review important content regularly and update facts when they change
5. Use clear heading structure (H1 > H2 > H3)
6. Improve slow pages using real performance data
7. Add author bios with credentials
