# Multilingual AI Visibility and AI Shopping

Read this when measuring AI visibility across languages or countries, or deciding whether AI shopping results suit a product.

## Languages and Countries

Query language can change the sources an engine cites. Profound analyzed 3.25 billion citations across seven models and 14 countries in March 2026, using only native-language prompts. Spain and Mexico had similar patterns, and Profound found that query language had a stronger effect than country ([study](https://www.tryprofound.com/blog/how-query-language-reshapes-ai-citations)). Profound sells AI tracking, so check these patterns in your category.

1. **Treat language and country separately.** Spanish in Mexico, Spanish in Spain, and English in Mexico are three setups.
2. **Start with local demand.** Use local customer research and search terms, with a native speaker. Don't translate the English prompt list word for word. Category names, units, and buying criteria may differ.
3. **Repeat each prompt on each target engine.** Group the sources as shown in [citations-vs-recommendations.md](citations-vs-recommendations.md).
4. **Look for relevant local sources.** Publishers, directories, reviews, and communities vary by market.
5. **Check local facts.** Include prices, currency, taxes, availability, policies, legal claims, and support hours. Use [answer-accuracy.md](answer-accuracy.md) for errors, and ask a qualified reviewer about legal claims.
6. **Identify the type of gap:**
   - **Translation:** the information exists, but not in this language.
   - **Information:** the local fact isn't published anywhere suitable.
   - **Identity:** local profiles describe the business inconsistently.
7. **Choose local channels based on evidence,** not their global popularity.
8. **Assign a native-language reviewer and someone to keep each page current.**
9. **Report each language, country, and engine** before combining results.

For `hreflang`, canonicals, and locale URLs, use **seo-audit**, `references/international-seo-checklist.md`.

## AI Shopping

AI shopping results vary by product, market, and platform. In Profound's tests of ChatGPT Shopping, product category mattered more than general buying language. Shopping results appeared for 56% of prompts about physical products. They rarely or never appeared for software, services, travel, and financial products (0-0.6%) ([study](https://www.tryprofound.com/blog/chatgpt-shopping-prediction), 2026). This is observational vendor research, so check the current product and the official merchant requirements.

### Check the Fit First

| Offer | Starting point |
|---|---|
| Physical consumer product | Test the category. If shopping results appear consistently, run the full data check |
| Large equipment or vehicle | Run a small test first |
| Software, service, travel, or financial product | Start with regular AI answers, unless current tests or official guidance show shopping support |
| Local-only offer | Start with local search and the Business Profile. Use **seo-audit** |

Repeat a representative set of prompts for each market. One product card doesn't show a lasting position.

### Check Product Data

Compare the product page, merchant feed, structured data, merchant account, and marketplace listings:
- Product name, description, brand, and identifiers such as GTIN or MPN
- Category, variants, sizes, colors, and compatibility
- Images that show the product accurately
- Price, currency, sale dates, and availability, including how quickly updates appear
- Shipping, returns, and merchant policies
- Genuine reviews and ratings

Draft fixes for conflicting or outdated facts before adding more content. Feed, account, and site changes need the user's explicit approval for each action, shown first.

Track whether the **product appears**, whether your store is the **main offer**, and whether it appears **among all offers**. Report how many times you checked. Never invent reviews, ratings, stock, or discounts. Use **schema** for product markup and [agent-readiness.md](agent-readiness.md) for shopping agents.

---

*The market checklist and shopping fit check are adapted from Profound's `international-aeo-strategist` and `ai-commerce-readiness-auditor` skills in [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) (MIT, Copyright (c) 2026 Profound).*
