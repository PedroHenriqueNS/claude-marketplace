# Prospecting Compliance Reference

The legal and platform-ToS constraints that apply to prospect list building. Read first, every engagement.

> Operational guidance, not legal advice. For high-volume programs or programs touching EU/UK residents, run your setup past a privacy attorney. Laws and platform terms below were last checked on 2026-11-30. They change, and this is not a list of every country: check the current official source before a campaign, and don't email a country whose rules you haven't checked.
>
> **Confirm these in the official text before relying on them.** On 2026-11-30 they were checked only in search excerpts or summaries: GDPR Article 21, the KNLTB ruling, German social-message case law, Austria (WKO summary), Italy's legitimate-interest position, the ICO's UK rules and fines, Australia's rules, the FTC's US email and B2B-call rules, the FCC's AI-voice ruling, the EDPB's position on device access and tracking pixels, the LinkedIn lawsuits and search limits, and Clearbit's status. Article 14 was checked in summaries and excerpts of an unofficial copy. CASL s.10(9)(b) and its two-year and six-month periods were checked on Canada's official site; the rest of the Canada section wasn't. Neither was 10DLC registration.

Contents: [US email](#united-states--can-spam-downstream) · [EU / UK GDPR](#eu--uk--gdpr) · [EU countries](#eu-country-rules) · [UK PECR](#uk--pecr) · [Canada](#canada--casl) · [Australia](#australia--spam-act) · [phone and SMS](#phone-and-sms) · [platform terms](#platform-terms-of-service) · [anti-patterns](#anti-patterns-dont-do-these) · [audit checklist](#quick-audit-checklist)

---

## United States — CAN-SPAM (downstream)

CAN-SPAM regulates the cold email **send**, not the list build. But the list build matters because:

- You must be able to identify the source of every email address you contact (required if challenged)
- The "from" line and email content rules apply at send time — but you can't lie about how you got the contact
- Opt-out requests must be honored within 10 business days and tracked
- Every commercial email needs a working opt-out and the sender's valid physical postal address, so plan both before the first send

**For prospecting specifically**: capture and retain the source URL + date for every contact you add to a list. CAN-SPAM doesn't require it explicitly, but defending your sender practices does.

---

## EU / UK — GDPR

The strictest applicable framework. Triggers when:

- Your prospect resides in EU/UK
- You're processing personal data (any identifiable info, including business emails tied to a named person)

### Lawful bases for cold B2B outreach

You have three credible options:

1. **Legitimate interest** (most common for B2B). Requires:
   - The contact is in a business role likely to be interested in your offer
   - The data was collected from a public, business-context source
   - You provide a clear opt-out
   - You can articulate the legitimate interest test in writing

2. **Consent** — typically not feasible for cold outreach (you don't have consent before first contact)

3. **Existing customer relationship** — only applies to current customers, not prospects

### What you must do

- Capture **source + date + lawful basis** for every contact
- Honor data subject access requests (DSARs) — you must be able to disclose, correct, or delete on request
- Include a privacy notice / opt-out in the first outreach
- Don't store personal data longer than necessary for the legitimate interest
- **Say where you got their data.** When it didn't come from the person, GDPR Article 14 requires the notice within a month, and no later than your first message to them. It includes who you are, the source, the categories of personal data, any recipients, the purpose and lawful basis, how long you'll keep the data, and their rights. Check the [full article](https://gdpr-info.eu/art-14-gdpr/) (unofficial copy) for the rest. Name the source in the message and link the full notice. One line is a start, not the whole notice: "I found your work email on [source]; reply 'remove' and I'll delete it. Privacy notice: [link]."
- **State the right to object** to direct marketing, clearly, no later than that first message (Article 21). When someone objects, stop

A commercial interest can be a legitimate interest (CJEU, C-621/22 KNLTB, October 2024), but only if it's lawful, the processing is strictly necessary, and the person's interests don't outweigh it. Write that assessment down. **A GDPR basis doesn't replace ePrivacy consent:** where national law requires consent to send, legitimate interest isn't enough.

### What disqualifies a list

- Bulk-scraped LinkedIn data — explicit ToS violation + GDPR risk
- Email addresses purchased from a list broker without source provenance
- "Anyone @ this domain" guessed emails sent without verification (multiplies risk + bounces)

### EU country rules

Each country applies its own version of the ePrivacy rules. These three require prior consent for advertising email, B2B included, so exclude contacts **without consent** from cold email. These checks gate sending, not drafting. Mark the draft "don't send without consent", then suggest inbound or another channel that has passed local checks:

- **Germany** (UWG §7): prior express consent for advertising by electronic mail. The only exception is for existing customers. German courts reportedly treat messages on social networks such as LinkedIn and XING as electronic mail, so **switching to LinkedIn doesn't avoid the rule**. B2B calls need at least presumed consent: a concrete reason to believe this company would welcome this call.
- **Italy** (Privacy Code, Art. 130): prior consent. The Garante (the data protection authority) has applied this to work addresses, including ones guessed from a name plus a company domain. It has also said that being on LinkedIn isn't consent to marketing, and that promotional messages on social networks fall under the same rules. It doesn't accept legitimate interest as a substitute.
- **Austria** (TKG 2021, §174): prior consent for direct-marketing email, with no difference between businesses and consumers (WKO, the Austrian chamber of commerce). The existing-customer exception covers only your own similar products, under strict conditions, so it never covers cold outreach. Advertising calls need consent too.

For any other EU country, check the national rule before sending. Several are as strict as these.

---

## UK — PECR

PECR sets the rules for marketing messages on top of UK GDPR. The ICO counts direct messages on social media as electronic mail, so they apply on LinkedIn too.

- **Corporate subscribers** (companies, LLPs, Scottish partnerships) can be emailed without PECR consent if you don't hide who you are and you give a valid address for opting out. UK GDPR still applies to a named person's work address, so you need a lawful basis and must stop when they object.
- **Sole traders and other partnerships** count as individuals and need consent. Many small agencies and consultancies fall in this group, and an email address can't tell you which type you have. If you aren't sure, treat them as individuals.
- **Calls:** screen numbers against the TPS and CTPS registers, and don't call a registered number unless that person or business told you they want your calls.
- **Fines:** the Data (Use and Access) Act 2025 raised the PECR maximum from £500,000 to £17.5 million or 4% of worldwide turnover. The Act also names direct marketing as an example of an ordinary legitimate interest. It is **not** a "recognised legitimate interest", so the balancing test still applies.

---

## Canada — CASL

Stricter than CAN-SPAM. Cold B2B outreach requires:

- **Express consent** (explicit opt-in) — typically not present for cold prospecting
- **OR implied consent** — an existing business relationship (generally within 2 years of a purchase, or 6 months of an inquiry), OR **all** these conditions in [CASL s.10(9)(b)](https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-2.html):
  - the recipient conspicuously published the address, or caused it to be published
  - nothing published with it says they don't want unsolicited commercial messages
  - the message is relevant to their business, or to their role, functions, or duties in a business or official capacity

**Practical implication for Canadian prospects**: use the published-address exception only when you can show **every** condition. Save the page, the date, and why your message is relevant. An address from a data provider, or one you guessed, doesn't show that the recipient published it. You must include sender identification, mailing address, and an unsubscribe mechanism in every message.

---

## Australia — Spam Act

You need consent, and you must be able to prove it. Publishing an address isn't consent in itself. It can only be inferred from an address published conspicuously for a work role, with no statement refusing unsolicited messages, and only when your message relates to that role. Every message must identify the sender and include a free, working unsubscribe, honored within 5 working days. Address-harvesting software, and lists made with it, are prohibited.

---

## Phone and SMS

Before a person dials, check the rules for both the caller's location and the recipient's. A person places every call. UK, German, and Austrian calling rules are above. For US calls and texts:

- **Do Not Call:** scrub numbers against the National DNC Registry and your own do-not-call list. The FTC's rule exempts most business-to-business sales calls, but a "business" mobile from a data provider is often someone's personal phone, and the FCC's DNC rules cover wireless numbers. Some states are stricter. Call between 8 a.m. and 9 p.m. in the recipient's time zone.
- **AI and recorded voices:** the FCC ruled in February 2024 that AI-generated voices are "artificial" under the TCPA. Marketing calls with one need prior express **written** consent. Having a person on the line while it plays doesn't change that. Don't use AI voice for outbound prospecting.
- **Revoking consent:** stop as soon as someone asks. The legal limit is 10 business days. Since November 25, 2026, the [FCC's rules](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21821.htm) let a caller name one or more exclusive opt-out methods, clearly and conspicuously disclosed on the call or in the text: a voice or keypress option on a call; a text reply with *stop, quit, end, revoke, opt out, cancel,* or *unsubscribe*; or a website or phone number. If replying is the exclusive method, showing one of those words in each text is enough, but all seven must work. With no exclusive method, any reasonable method counts. If texts can't receive replies, each one must clearly and conspicuously say two-way texting isn't available due to technical limitations of the texting protocol, and give reasonable alternatives. A marketing opt-out covers all that caller's marketing robocalls and texts. Whatever the minimum, honor every request, including one made on another channel.
- **Cost of mistakes:** TCPA damages are $500 per violation, and a court can award up to three times that for willful or knowing ones.
- **Text messages:** don't cold-text. Get consent first, and register with the carriers (10DLC in the US).

---

## Platform Terms of Service

### LinkedIn

- **Sales Navigator** as a research tool: fine. Use it to define account and persona filters, then get contacts from a licensed database. It shows at most 2,500 lead results or 1,000 account results per search
- **Scraping LinkedIn at any scale**: explicit ToS violation. Banned accounts are permanent. Don't.
- **Apollo, Clay, and ZoomInfo** claim LinkedIn-overlap data through various legitimate channels — verify their data sources before assuming compliance
- **Messages, InMail, and connection requests** use personal data, so GDPR applies: a lawful basis, source records, and stopping on request. National marketing rules can apply as well (see Germany, Italy, and the UK above). LinkedIn's own rules come on top
- **No automation.** LinkedIn bans third-party software, bots, and browser extensions that scrape or automate activity, plus fake accounts and fake engagement. That includes tools run from the cloud
- **"Publicly visible" doesn't mean free to use.** France's CNIL fined Kaspr €240,000 (December 2024), in part for collecting contact details that LinkedIn users had chosen to limit. LinkedIn also sues data vendors: Proxycurl shut down in July 2025 and is under a permanent injunction, and LinkedIn sued ProAPIs in October 2025. Ask vendors where their data comes from, and don't depend on one built on scraped LinkedIn data

### Google Maps

- ToS prohibits bulk extraction or productizing Maps data
- Browser-assisted research as a discovery aid: acceptable
- Place IDs are exempt from the Maps Platform caching limits, so you can store them to look a business up again
- Nothing else from Maps can be copied and saved outside the allowed exceptions. The Maps Platform terms name business names, addresses, and user reviews. **The Places API doesn't change this:** it isn't a way to build or export a lead list
- Use Maps to **find** local businesses. Take retained details from the business's own site or public business page, the business itself, or a registry/directory whose terms allow it. Don't retain Maps reviews. If there's no permitted source, keep only the Place ID and your own notes, without copying Maps details into them

### GitHub

- GitHub's Acceptable Use Policies ban using its information, **including data from its API**, to send unsolicited emails to users or to sell personal information
- Use stars, forks, and issues to understand demand, not to build an email list. Don't look up someone's email because they starred a repo

### Apollo / ZoomInfo / other licensed data providers

- All have their own ToS limiting reselling, downstream sharing, and use cases
- Read your contract — typically you can use the data for your own outreach but not productize it
- Don't share extracts publicly (e.g., on a leaderboard, in a public report)

### Crunchbase

- Free tier is read-only for personal use
- Paid tier permits broader use within contractual scope
- API access requires paid Pro+ tier

---

## Anti-Patterns (Don't Do These)

1. **Bulk-scraping LinkedIn / Google Maps / Yelp**. Browser-assisted research is OK; automated scrapers pointed at these platforms are not. **Firecrawl and Browserbase are fine for an individual prospect's own website** (the URL you found through manual discovery) — not for the platforms hosting prospects.
2. **Buying lists from random vendors** without source provenance. You inherit their legal exposure.
3. **Guessing emails and sending unverified**. Bounce rates over 2% destroy sender reputation; legally, you can't claim a "legitimate interest" basis for an email you fabricated.
4. **Harvesting personal email addresses** (Gmail, personal Outlook, etc.) from public profiles. Personal addresses raise GDPR risk significantly.
5. **Storing data you don't need**. Minimize retention. Don't keep prospect lists forever — GDPR right to deletion applies.
6. **Skipping the lawful basis documentation**. If challenged, you need to show your work. Capture source URL + collection date for every contact.
7. **Reselling prospect lists**. You may not have the right to share them downstream. Read your data provider contracts.
8. **Breached or leaked data, or scraped-contact marketplaces**, at any price.
9. **Targeting or inferring sensitive traits** (health, financial hardship, politics, religion, sexuality, and similar), even when a public post reveals them.
10. **CAPTCHA bypass / login wall bypass**. Even if technically possible, this signals bot behavior and violates virtually every ToS.

---

## Quick Audit Checklist

Before shipping a list to the user (or downstream to cold-email):

- [ ] Every contact has a source URL + collection date
- [ ] No contacts sourced from scraped LinkedIn data
- [ ] No Maps content retained except Place IDs, and no Maps reviews. Saved details come from the business's own site or public business page, the business itself, or a registry/directory whose terms allow it. With no permitted source, keep only the Place ID and your own notes
- [ ] No GitHub data used to find or email users
- [ ] Country rules applied: no cold email **or** social-media marketing messages to Germany, Italy, or Austria without consent, or to UK sole traders and partnerships without consent; CASL and the Spam Act met for Canada and Australia; every other country checked
- [ ] Phone numbers screened (US DNC, UK TPS/CTPS), and no AI-voice prospecting calls or cold texts
- [ ] Lawful basis documented (legitimate interest test for B2B, or relevant alternative)
- [ ] Email addresses validated (deliverability check before outreach)
- [ ] Personal addresses (Gmail, etc.) flagged or excluded
- [ ] Source provider contracts permit the intended use case
- [ ] Retention plan documented (when to delete)
- [ ] First outreach will include an opt-out, a postal address, and (EU/UK) the data source, the right to object, and a link to the privacy notice (downstream concern for cold-email skill, but mention it now)
