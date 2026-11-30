# Implementation Platforms for Pages at Scale

Where programmatic pages get built and how the data reaches them. Read this once the playbook and data model are settled. The platform decides how many pages you can publish, how fresh the data stays, and how much control you have over each page's indexation.

## What the Platform Has to Do

Check these before building the pages.

| Requirement | Why it matters | What to check |
|---|---|---|
| **Enough items** | Each page is often one CMS item or database row | The plan's limit at the volume you'll reach in a year |
| **Data refresh** | Stale data makes pages wrong | How rows update (import, API, sync, webhook), and how you spot a failed update |
| **Content in the HTML** | Some crawlers don't run JavaScript | Main content is rendered on the server or at build time |
| **Conditional sections** | A missing field shouldn't leave an empty or generic section | Templates can branch on field values, not just print them |
| **Indexation control** | Thin variations may need `noindex` | Per-page `noindex` and canonicals, plus sitemaps split by page type |
| **Sitemap limits** | [Google's limit](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) is 50,000 URLs or 50 MB uncompressed per file | The platform splits large sitemaps |
| **Internal linking** | Hubs and related links help people and crawlers find pages | Templates can query related items |
| **Publish time** | Large sets can make every publish slow | Whether one change rebuilds everything |
| **Safe rendering** | Imported values are untrusted data | Output is escaped for its context (HTML, attributes, URLs, and JSON-LD), and links are validated |
| **Rights to the data** | Being publicly visible doesn't grant a right to republish | License, source terms, and any personal data |

## The Options

Products are examples, not recommendations. Confirm current limits and pricing with the vendor.

| Option | How pages get built | Good fit | Watch out for |
|---|---|---|---|
| **Visual builder with a CMS** (Framer, Webflow) | A collection template turns items into pages | Design-led sites within the plan's item limit | Item limits, bulk updates, and complex conditions |
| **WordPress** | Custom post types and fields, with an import or the REST API | Teams already on WordPress | Plugin and hosting performance; database size |
| **Hand-coded framework** (Astro, Next.js, and similar) | Templates read data at build time or on request | Complex logic and full control | Engineers own it; large sets may need incremental builds |
| **Headless CMS + framework** (Contentful, Sanity, Storyblok, Strapi) | Structured content in the CMS, templates in code | Editorial teams with engineering support | Two systems; schema changes need engineering |

## Choosing

1. **Start with the site you already have.** If its CMS meets the requirements above, build there.
2. **If it can't, choose a subpath or a subdomain by the work involved.** Google says to do what makes sense for the business ([SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)). A proxied subpath keeps one site structure but adds routing. A subdomain needs its own deliberate links and sitemap. The **site-architecture** skill has a proxy checklist in `references/platforms-and-migration.md`.
3. **Size for the next year**, with room for the variations you plan to add.
4. **Prove it on a small batch.** Draft 20-50 of the strongest pages, check them by hand, and publish only with the user's approval. Confirm that the pages are indexed and useful before scaling.
