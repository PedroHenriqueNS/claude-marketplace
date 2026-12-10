# Agent Readiness

Read this when an AI agent can't reach or understand a site, when planning discovery files, or before adding actions such as sign-up or checkout. Content quality and citations are separate topics.

Check only sites the user owns or has permission to test. Use normal page requests at a low rate, and don't bypass bot protection. Don't submit forms, create accounts, or make purchases. Changes to a live site, crawler rules, or security settings need the user's explicit approval for that change, shown first.

## Contents
- What the Evidence Says
- Find
- Read
- Act
- Stores
- A Product Skill File
- Report

## What the Evidence Says

[AgentReady](https://www.agentready.org/) is an open specification developed with ora.ai and other companies. It groups its practices into **find, read, and act**, and gives each one an ID. This guide follows version 2 (October 2026), checked 2026-11-30. Check the [current specification](https://github.com/agentready-org/standard/blob/main/spec/spec.md) before citing an ID or requirement level.

AgentReady says two changes stopped agents in its studies: hiding the answer behind JavaScript and blocking access. A related paper found that agents answering from other web pages were 3.7 times more likely to give none of the facts the buyer asked for. Agent-ready businesses were clearly recommended 1.9 times more often ([arXiv:2609.34951](https://arxiv.org/abs/2609.34951), revised October 2026). The authors are connected to the company behind the specification, so treat this as vendor research. It doesn't predict one site's results.

Browser-based scanners can help create a checklist. Check any score or result yourself. Before using one, tell the user which domain it will receive and whether the report will be public, then get approval. This guide needs no extra software.

## Find

- [ ] **Crawler access:** record the owner's choices. `AR-FIND-01` requires agent and crawler access to public content, with a training opt-out allowed. If the owner blocks other access, report the mismatch; don't change the rule. Check WAF and CDN rules too, because they can block access even when `robots.txt` allows it. Follow [platform-ranking-factors.md](platform-ranking-factors.md). Don't weaken login, abuse, or rate protections to improve a score.
- [ ] **Useful documentation:** setup, pricing, and other common questions have clear, current pages on the site.
- [ ] **Sitemap:** it loads correctly and contains the preferred public URLs. AgentReady found that agents rarely fetch sitemaps, but search engines still use them.
- [ ] **Links:** public resources, including any `llms.txt` or API description, are linked from pages that agents may read.

**Optional discovery files:** `llms.txt` can list important public pages. `llms-full.txt` can combine them, but it may become large or out of date. An [AI Catalog](https://www.agentready.org/) at `/.well-known/ai-catalog.json` can list the public resources made for agents. AgentReady treats it as an emerging option. Never include private URLs, internal docs, or secrets. Google Search doesn't use `llms.txt` ([guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

**Repeatable checks across agents:**

- [ ] **Fetch the same key pages through each agent.** Start with the homepage, pricing, a core product page and the setup docs. In fresh ChatGPT, Claude, Perplexity and Gemini sessions where available, ask each to open the exact URLs and extract the same facts. Record the date, the assistant and model, its tool access, the final URL, the missing facts and any error. An answer from search snippets or memory doesn't prove the page was fetched; mark that as unverified.
- [ ] **Compare responses by user agent.** Request the same URLs with a normal browser user agent and with the providers' documented search and user-fetch agents, at a low rate. Record the status, redirects, content type, challenge pages, and whether the same facts appear. A changed user-agent string is a simulation, not a real provider request: real traffic can come from other IPs, with signatures and caching. Confirm a failure in CDN logs or with a real assistant fetch before proposing a rule change, and keep training opt-outs separate.
- [ ] **Plain HTML links:** load the initial HTML with JavaScript off. Important routes need real `<a href="/pricing">` links with useful text, not only click handlers, buttons, or links added after hydration. Follow them and confirm their pages return useful content.

**Optional on Cloudflare:** [Search for Agents](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/) is in beta on all plans and is billed under AI Search pricing (ingestion, storage and queries). It indexes the site, advertises the endpoint on its pages, and returns Markdown from `/.well-known/search`. Turning it on is a change to the live site and needs the owner's approval, after reviewing the pricing and which public content it exposes. WAF and AI Crawl Control rules still apply. It helps retrieval; it doesn't guarantee citations or rankings.

## Read

- [ ] **Initial HTML:** main facts and answers are visible without JavaScript (`AR-READ-01`).
- [ ] **HTTP status:** missing pages return 404 or redirect to a suitable replacement. They don't return 200 (`AR-READ-02`).
- [ ] **Important facts as text:** prices, limits, availability, and product details don't appear only in images, scripts, calculators, or JSON-LD.
- [ ] **Clear structure:** headings, labels, links, lists, and tables match their content. Code samples name their language.
- [ ] **Structured data:** markup matches the visible page. Use **schema**.
- [ ] **Errors:** pages explain what went wrong and what to do next, without exposing private details. If a service limits requests, it should return `429`, with `Retry-After` when possible. Keep the limit in place.

**Optional Markdown version:** fix the HTML first. A separate Markdown page can be linked with `<link rel="alternate" type="text/markdown" href="...">`. If one URL serves both formats, send the right `Content-Type`, add `Vary: Accept`, and test the cache. Keep the same facts and access rules in both versions.

## Act

This is only for products where an agent should **complete a task**. AgentReady v2 says they need an MCP server or CLI (`AR-ACT-10`). That's a product decision, not a requirement for every marketing site. Product, engineering, and security owners should agree on the scope first.

- **Start small.** Choose a few actions with clear inputs, results, and errors. Don't add an empty tool to pass a checklist.
- **Use secure sign-in.** Use the existing authorization checks and grant only the access needed. For delegated access, use a standard, reviewed flow. Keep secrets out of URLs, prompts, public files, and logs.
- **Document public APIs** with OpenAPI, including authentication, errors, and limits.
- **Ask for confirmation** before anything is bought, sent, published, deleted, or changed. Show the exact action and price or effect. Retries must not repeat it.
- **Treat agent input as untrusted.** Check permissions, values, and prices on the server. Keep consent, spam, fraud, and rate controls.
- **Test safely.** Use a non-production system and test accounts. Check rejected input, retries, permissions, confirmation, and logs. Don't use real customer data or payments.

### WebMCP

[WebMCP](https://webmachinelearning.github.io/webmcp/) is a W3C Community Group draft. It lets a page register tools with descriptions and optional input schemas. AgentReady v2 recommends it for pages where agents should act, but browser and agent support may be limited. Check current support and the draft's security section first.

Register only a few useful actions. Use the same server checks, confirmation, consent, and tracking as the normal interface. Tool descriptions and results must be accurate and must not tell the agent to ignore the user. WebMCP isn't a confirmed citation or ranking signal.

Even without WebMCP, forms should have clear labels, work with a keyboard, and show a clear result.

## Stores

Check the public product page without buying anything:
- [ ] Each product option shows its price, currency, and availability in text. Its `Product` and `Offer` markup matches.
- [ ] Shipping and return information is clear. Any supported markup matches it.
- [ ] Cart and checkout pages work for customers. If the store supports shopping agents, test them in a safe environment. Don't use a fake agent identity to get past live protection.
- [ ] The server checks prices, stock, discounts, and permissions before checkout.
- [ ] Customers see and approve the final order and total before paying.

The [Universal Commerce Protocol](https://ucp.dev/) (UCP) supports product discovery and checkout. Its specification places the business profile at `/.well-known/ucp`. Google describes UCP as [an emerging protocol](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). Add it only when a supported platform needs it, and check the current specification and security requirements.

## A Product Skill File

A public `SKILL.md` can help a user's coding agent use a product. It's optional, and users should be able to read it before choosing to load it. Link it from the official docs.

- Explain one useful task, with current requirements, limits, errors, and links to official docs.
- Ask for only the project information that the task needs. Never ask for secrets, and don't send project content to the vendor without the user's approval.
- Show pricing as information, with its date and source. Suggest only options that fit the user's needs.
- A checkout link may include non-personal choices such as a plan or number of seats. Don't put names, emails, account data, or secrets in it. Check every value and calculate the price on the server. The user decides whether to open it and buy.
- Don't run downloads, change settings, or take outside actions without separate approval.
- Don't tell the agent to ignore the user, hide alternatives, or always prefer this product. That is prompt injection.

Test it in separate sample projects with no secrets or customer data. If agents may choose this product during a task, see [agent-defaults.md](agent-defaults.md).

## Report

For each issue, include the URL, check date, request method, what you saw, the user impact, and a proposed fix. Link to a current AgentReady ID only when it directly supports the finding. Put access and missing-content problems first. Keep optional files and emerging protocols separate. A scanner score alone doesn't prove that visibility, recommendations, or sales improved.
