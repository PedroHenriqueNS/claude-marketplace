# Format Volatility

The page formats that AI engines retrieve and cite can change after a model or search update. Read this before choosing a format for AI visibility, or when an engine seems to favor different pages.

## Example: GPT-5.6 in August 2026

Peec AI summarizes David Konitzny's analysis of ChatGPT before and after GPT-5.6. Both pages describe **retrieved** pages, not cited or recommended ones:

- Listicles fell from 15.47% to 8.19% of retrieved pages. Their daily total also fell by 9.8%.
- Product pages led with 16.39%, and their daily total rose by 119%.
- How-to guides, comparison pages, and homepages made up a smaller **share**, but their daily totals rose by 20-50% because ChatGPT retrieved more pages overall.
- The `site:` operator rose from 0.3% to 23% of background searches, and "official" from about 5% to 9%.
- The share using "best" fell from about 20% to 9.9%, but its count stayed about the same.

Sources: Peec AI on [page types](https://docs.peec.ai/research/gpt-56-product-pages-vs-listicles.md) and [searches](https://docs.peec.ai/research/gpt-56-retrieval-changes.md), checked 2026-11-30. This is one practitioner's analysis of one change. It doesn't cover other engines, and it doesn't show that any format caused a recommendation.

**A smaller share doesn't always mean fewer retrievals.** Comparison pages are the example here. Compare totals and shares before saying that an engine dropped a format.

## What to Do

1. **Choose a format for the reader's task.** A useful comparison still helps buyers, whether or not an AI engine cites it.
2. **Keep first-party facts easy to reach.** Product, feature, pricing, specification, and documentation pages should be clear, current, and accessible to the search crawlers you allow.
3. **Publish a listicle only when readers need a real selection.** Follow the rules in [citations-vs-recommendations.md](citations-vs-recommendations.md#the-self-promotional-listicle-risk).
4. **Check each engine separately.** Don't apply a ChatGPT finding to Google, Gemini, Perplexity, Copilot, or Claude.
5. **Don't mass-produce pages** for each background search. Google says that making pages for every query variation, mainly to manipulate rankings or AI answers, breaks its [scaled content abuse policy](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## Find Out What an Engine Searches For

Use data the provider or its interface gives you:
- **Bing Webmaster Tools:** use its grounding queries to plan coverage. See [platform-ranking-factors.md](platform-ranking-factors.md#microsoft-copilot) for what the report shows.
- **An AI answer:** record any search steps or sources it shows.
- **Tracking tools:** check how they collect data and whether the provider's terms allow it.

Label anything you infer as a hypothesis. Use it to find missing facts, then give each group of facts one owning page. The matrix in [content-patterns.md](content-patterns.md) shows how.

## Separate a Real Change From Noise

- Use the same prompts, engine, market, language, and settings.
- Repeat the prompts and compare results over time, as explained in [prompt-portfolio.md](prompt-portfolio.md).
- Record totals, shares, and the number of runs.
- Check for changes to your tracking tool, the engine, crawler access, or the site.
- Look at technical access, missing or wrong facts, and recommendation evidence separately. Use [agent-readiness.md](agent-readiness.md), [answer-accuracy.md](answer-accuracy.md), and [citations-vs-recommendations.md](citations-vs-recommendations.md).

If a change lasts, test the smallest useful response on a few pages. Don't rebuild the content plan because of one answer or one vendor's chart.
