# Link Rules and Risks

Google's link rules, how to mark paid placements, how to spot risky vendors, and what to do about past bought links. Before advising on a borderline case, open the linked pages again, because rules change.

## Contents
- What Google Says
- Site Reputation Policy
- Marked Sponsorships
- Spot a Risky Vendor
- Links Already Bought
- Manual Actions
- When to Disavow
- Unexpected Spam Links
- Disclose Connections

## What Google Says

[Google's spam policies](https://developers.google.com/search/docs/essentials/spam-policies) describe link spam as creating links to or from a site **mainly to manipulate search rankings**. Its examples include:

- **Buying or selling links for ranking.** This includes trading money, goods, or services for links or posts with links, and giving someone a product to write about it and link to you.
- **Too many link exchanges,** or partner pages made only to link to each other.
- **Automated tools or services** that create links to a site.
- **Requiring a link in terms or a contract** without letting the other site choose how to qualify it.
- **Ads or text links** that don't block ranking credit.
- **Paid articles** with links that pass ranking credit.
- **Optimized link text** in articles, guest posts, or press releases on other sites.
- **Low-quality directory or bookmark links,** keyword-heavy or hidden widget links, links spread across footers or templates, and optimized links in forum comments.
- **Low-value content** made mainly to manipulate links and rankings.

Google says links for ads and sponsorships are **allowed** when they use `rel="nofollow"` or `rel="sponsored"`. Its [guide to `rel` values](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) explains which to use:

| Link | Use |
|---|---|
| **Ad or paid placement** | `sponsored` (preferred) or `nofollow` |
| **Comment or forum post by a user** | `ugc` |
| **Other links you don't want Google to connect with your site** | `nofollow` when the other values don't fit |

You can combine values, such as `rel="ugc nofollow"`. Links with them generally won't be followed, though Google may find the page another way. There's no `dofollow` value.

The spam policy page was last updated on **2026-11-23**. [Google's update log](https://developers.google.com/search/updates) lists the **2026-08-28** update as a change to its site reputation policy, not its link spam rules. Since **2026-05-15**, Google has made clear that its spam policies also apply to AI answers in Google Search (all checked 2026-11-30).

## Site Reputation Policy

[This policy](https://developers.google.com/search/docs/essentials/spam-policies) covers **third-party content placed on another site mainly to use that site's ranking signals**. It's separate from the link spam rules, and Google judges each case. Content made by someone else isn't a problem on its own. Publishing a paid article to borrow a site's rankings can be, even if its links are marked.

Google's allowed examples include native ads or advertorials meant to **reach that site's readers directly**, such as through promotion inside the publication, rather than to manipulate rankings. The whole purpose matters. A "partner content" label alone doesn't make a page allowed or break the rule.

On **2026-08-28**, Google changed how it enforces this policy in the **European Economic Area (EEA)**. What happens depends on **where the searcher is**, not where the company is:

| Searchers | What can happen to affected pages after human review |
|---|---|
| **Outside the EEA** | A manual action may affect those pages in search results |
| **In the EEA** | Google may treat them as separate from the main site and rank them on their own merits. Manual actions under this policy don't affect these results |

Google sends a notice in Search Console. Site owners can fix the problem or request reconsideration, and some may later be able to use mediation. **These EEA rules don't allow paid links that pass ranking credit.** The link spam rules are separate (checked 2026-11-30).

## Marked Sponsorships

Paying for visibility is fine when **search engines and readers** can tell that it's paid. The table covers link rules, not every law or the site reputation policy:

| Placement | Link rules | What to do |
|---|---|---|
| **Paid directory or "best X" listing** | Allowed if qualified | Use `sponsored` or `nofollow`, with a visible disclosure. Don't show a paid position as an independent ranking |
| **Newsletter, event, or podcast sponsorship** | Allowed if qualified | Clearly say it's sponsored. Qualify web links, including show notes, event pages, and online newsletter copies |
| **Sponsored article or ad** | Allowed if qualified | Label it, qualify paid links, and publish it for that site's readers. Check the site reputation policy too |
| **Free product for a review with a link** | Allowed if qualified | Use a qualifying `rel` value and disclose the product. Let the reviewer share an honest opinion |
| **Paid post, link insert, rented link, or footer package that passes ranking credit** | Not allowed | Explain the rule and risk, don't help buy it, and offer earned links or a properly marked sponsorship |
| **Private blog network or automated link package** | Not allowed | Don't help set it up or buy it |

In the US, the FTC's [Endorsement Guides (16 CFR 255.5)](https://www.law.cornell.edu/cfr/text/16/255.5) say to clearly disclose a connection if it could affect how people judge an endorsement and they wouldn't expect it. Money, free products, and discounts can count, **even if no review was required** (checked 2026-11-30). *This covers one US rule and isn't legal advice. Check the rules for every other country.*

Help the user compare **marked** options by audience, editorial quality, price, referral traffic, and useful exposure. Before they buy, write down:

1. The site, page or format, dates, full price, and cancellation terms
2. The exact `rel` value, using `sponsored` if possible. Mark **every** paid link, including any that point to other pages
3. The disclosure's wording and where readers will see it
4. Who checks the page after it's published and fixes a missing label or `rel` value

Show these details, and **get approval for that purchase**. The user pays. Once the page is live, check its source and the visible disclosure. Never promise better rankings or AI citations. A paid mention may appear in an AI answer, but it's still paid.

## Spot a Risky Vendor

Use these questions to **explain the risk**, not to choose a vendor for unmarked links:

1. **Do they sell "dofollow" links by the link or domain score?** They're selling ranking credit.
2. **Can they show their work and disclose paid work?** Hidden sites, or a group that publishes anything for a fee, may be a link network. A list of real sites doesn't make unmarked paid links okay.
3. **Do their sites publish and link to anything?** Watch for posts on every topic, unrelated commercial links, or no clear audience or editorial process. A "write for us" page or falling traffic alone doesn't prove a problem.
4. **Do they let you choose exact-match keywords?** Google names this pattern in guest posts.
5. **Do they guarantee links, rankings, or hidden placements?** That's a warning sign. So is reporting only link counts or domain scores.
6. **Do they call paid links "editorial", "niche edits", or "white hat"?** A label doesn't change who paid for the link or why.

Paying an agency for content, digital PR, or outreach isn't a problem **by itself**. The risk depends on what it does. Editors need to make their own choices, and no one may pay or trade for unmarked links. Every paid or sponsored result needs the right label and link. The agency can't guarantee independent coverage.

**If a vendor sells links that pass ranking credit:** explain the rule and consequences, and stop. Don't compare vendors, sites, anchors, or prices. Suggest an earned-link plan or a properly marked sponsorship instead.

## Links Already Bought

If there's **no manual action**:

1. Stop buying links, cancel any renewals with approval, and keep the records. Don't hide the link's history or make it look natural.
2. List each link you know was bought or traded. Include the page, its destination, what was given, the date, the vendor, and its current `rel` value.
3. Ask the site to **remove the link or add `rel="sponsored"` or `rel="nofollow"`**. If the page still advertises something, it needs a clear disclosure too. The user approves and sends each request. Don't pay for another unmarked link to replace it.
4. Record the result. Use the **disavow** section below to decide whether a file is needed.
5. Spend future effort on earned links. If Google has removed the benefit from spammy links, [it can't be restored](https://developers.google.com/search/docs/appearance/spam-updates). Don't promise rankings will recover (checked 2026-11-30).

## Manual Actions

For **"Unnatural links to your site"**, follow [Google's current steps](https://support.google.com/webmasters/answer/9044175) (checked 2026-11-30):

1. The user opens the notice in Search Console and checks which pages it covers.
2. Export the links. Start with sites that link most often, or with recent links, then find ones that break the rules. The Links report is only [a sample](https://support.google.com/webmasters/answer/9049606), so also use purchase records and vendor reports.
3. Ask site owners to remove or qualify the links. The user approves and sends each request. Keep a record of replies.
4. If a bad link can't be removed, follow the disavow section. Don't disavow good links or **every** link. Google says adding every backlink without trying to remove them isn't a good-faith effort, and the request may fail.
5. Draft a truthful request that explains the problem, what changed, which links were removed or qualified, and which weren't and why. The user approves the final text and submits it.
6. Wait for Google's decision. Don't promise when it will arrive or that rankings will come back.

For **"Unnatural links from your site"**, the problem is links **on the user's site**. Remove or qualify the paid or manipulative ones, then follow the same Google guide. A disavow file doesn't change links on your site. Changing the live site and requesting a review each need approval.

## When to Disavow

Most sites **don't need** this tool. Google says to use it **only if both** are true:

1. A **considerable number** of spammy, artificial, or low-quality links point to the site, **and**
2. Those links **have caused, or are likely to cause, a manual action**.

A tool calling a link "toxic" isn't enough. Try to remove the bad links first. [Google warns](https://support.google.com/webmasters/answer/2648487) that using the tool incorrectly can hurt the site's search performance.

Before any upload:

- **Save a copy of the current file.** A new upload **replaces the whole list** for that property. Include every old entry that still applies, or it will be lost. "Cancel Disavowals" **removes the whole list** for that property.
- **Use the right property.** The tool doesn't support Domain properties. Only a property owner can upload a file. Check which `http`, `https`, and subdomain properties it covers. `http` and `https` need separate uploads.
- **Follow the file rules.** Use a `.txt` file in UTF-8 or 7-bit ASCII, up to 2 MB and 100,000 lines, including blank lines and comments. Put one full URL or `domain:example.com` entry on each line. URLs can have up to 2,048 characters. You can't disavow a folder such as `example.com/en/`. A `domain:` entry covers **every link** from that domain, so check for good links first.
- **Show the user** the old and new files, the property, the changes, the evidence, and the risks. **Get approval for that upload.** The user uploads it, or approves that exact upload. Changes can take a few weeks to be processed.

Disavowed links still appear in Search Console's Links report. An upload doesn't guarantee that rankings will recover. File rules were checked on 2026-11-30.

## Unexpected Spam Links

If strange links appear that the user **didn't buy or request**, don't disavow them just because they look bad. Google says it [works hard to stop other sites' actions from hurting a site](https://support.google.com/webmasters/answer/2648487), and most sites don't need the tool. In some cases, links can still affect how Google sees a page or site. Check Manual Actions, possible past vendors, and the **disavow** conditions above. Keep records, and watch for a notice. If you're not sure what happened, don't claim that a competitor did it (checked 2026-11-30).

## Disclose Connections

When you recommend paying a site, creator, or vendor, **say that it's paid**. Explain the link's `rel` value and what readers need to see. Give more than one marked or earned option when there are good choices. Say if you know the person recommending a vendor has a financial connection to it.
