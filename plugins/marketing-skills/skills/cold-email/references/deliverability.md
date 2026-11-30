# Cold Email Deliverability

Set up deliverability before the first send, then check it every week. Good deliverability doesn't make an email legal. Check country and consent rules first (**prospecting**, `references/compliance.md`).

Contents: [provider rules](#provider-rules) · [sending setup](#sending-setup) · [volume](#build-volume-slowly) · [the email](#the-email-itself) · [verification](#verify-before-you-send) · [monitoring](#monitoring) · [when to stop](#when-to-stop) · [common mistakes](#common-mistakes) · [tool types](#tool-types)

An agent can check settings and draft a plan. Buying domains or tools, changing DNS, and creating mailboxes each need the user's approval of that exact change. **An agent never sends, enrolls, launches, or resumes, and never increases volume.** After checking the law, list, and every merged message, the user may launch their own email sequence. It must stop on replies and opt-outs.

## Provider rules

Checked 2026-11-30. These rules change, so check the linked pages before launch.

| Provider | What it requires | What happens if you don't |
|----------|------------------|---------------------------|
| **Gmail** ([guidelines](https://support.google.com/a/answer/81126), [FAQ](https://support.google.com/a/answer/14229414)) | Everyone: SPF or DKIM, and a spam rate below 0.3%. Bulk senders (close to 5,000 or more messages to personal Gmail accounts in 24 hours): SPF, DKIM, DMARC with alignment, and one-click unsubscribe on marketing mail | Temporary and permanent rejections, enforced more strictly since November 2025. Bulk-sender status doesn't expire |
| **Yahoo** ([best practices](https://senders.yahooinc.com/best-practices/)) | Bulk senders: SPF, DKIM, and DMARC with alignment; an easy unsubscribe, honored within 2 days; and a spam rate below 0.3% | Delivery may be affected |
| **Microsoft** consumer mail: Outlook.com, Hotmail, Live, MSN ([support page](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com)) | Domains sending 5,000 or more messages: SPF, DKIM, and DMARC | Rejected with `550 5.7.515` |

Google's sender guidelines cover mail to **personal** Gmail accounts, not Google Workspace addresses. Follow them for a small campaign too. Google advises keeping the spam rate **below 0.1%** and never reaching 0.3%. The count for the bulk-sender limit includes all mail from the same primary domain.

## Sending setup

**Keep cold email away from the domain your customers rely on.** Complaints could affect invoices, password resets, and support email.

1. **Use one clearly branded subdomain or separate domain**, with a website that shows who you are. Don't use lookalike domains, hide who owns it, or use it to get around a block. A subdomain may still affect the main domain's reputation.
2. **Set up SPF, DKIM, and DMARC** so they match the From domain. Starting with DMARC at `p=none` lets you see reports before you enforce it.
3. **Use a real person's mailbox.** They know it's being used, approve what's sent in their name, and read the replies. Never invent a sender, use someone else's photo, or rent mailboxes.
4. **Buy mailboxes only from the provider or an authorized reseller**, and check that its terms allow your campaign.

**Don't spread sending across many domains, mailboxes, or IP addresses, and don't rotate them, to stay under limits or replace ones that get blocked.** Spamhaus calls spreading mail this way to avoid filters [snowshoe spam](https://www.spamhaus.org/faqs/domain-blocklist/). If you get blocked, stop and fix the list, the consent, or the offer.

## Build volume slowly

Google advises starting small with engaged recipients, increasing slowly, sending at a steady pace, and avoiding bursts. It doesn't give a safe number of cold emails per mailbox.

- Start with normal messages that the user really needs to send, to people who expect them.
- The user adds cold emails they've checked, in small batches. A cautious start is 5–10 a day per real mailbox, counting follow-ups. **This isn't a provider limit.**
- Only the user increases volume, after checking bounces, complaints, opt-outs, and placement.
- Don't use warmup networks. Their automated opens and replies are fake engagement.

## The email itself

- **Use plain text** and say clearly who is sending it. Don't attach files.
- **Leave links out of the first pitch**, except one to your privacy notice where the law requires it. Don't use link shorteners.
- **Turn off open tracking.** Apple Mail Privacy Protection can load images in the background whether or not someone opens the email, so opens aren't reliable. The EDPB's Guidelines 2/2023 also apply the EU's cookie rule to tracking pixels, so EU pixels may need consent.
- **Turn off click tracking** unless you need it and may lawfully use it.
- **Keep the first email short** (see [benchmarks.md](benchmarks.md)).
- **Write for a specific segment.** Don't use spintax or random wording to get past filters.
- **Include a simple opt-out and your postal address.** For example: "If this isn't relevant, reply 'no' and I won't write again." US rules require both. Add the EU/UK notices, and one-click unsubscribe headers where required. A reply option doesn't replace those headers.

## Verify before you send

- Check the whole list before uploading it. Check again if your last check was more than 7 days ago.
- Follow the catch-all policy in **prospecting**, `references/sourcing-and-enrichment.md`.
- Check the suppression list before every send, not just when you upload contacts.
- Keep bounces under 2% per campaign. This is a practical limit, not a provider rule.

## Monitoring

| Check | Where | How often |
|-------|-------|-----------|
| Bounces and opt-outs | Your sending tool | Every sending day |
| Spam rate and Gmail compliance | Google Postmaster Tools, if it has enough data | Weekly |
| Complaints | Provider reports and replies | Every sending day |
| Placement | A test inbox you're allowed to use | Before launch and after major changes |
| Blocklists | The blocklist's own checker | Weekly |
| Authentication | DMARC reports | Monthly, and after DNS changes |

A small sample can't prove a complaint rate is safe, and no data doesn't mean zero complaints. Test inboxes aren't the same as your real audience.

## When to stop

Agree on these limits before launch. The sending tool can pause a campaign automatically. **Only the user can restart it, never an agent or automatic rule.**

| What happens | What to do |
|--------------|------------|
| Bounces go over 2% | Pause and check the list and its sources |
| Placement drops suddenly | Pause and find out why |
| Spam rate reaches 0.1% | Pause and review targeting, consent, and copy. Never reach 0.3% |
| A major blocklist lists the domain | Stop. Don't move the campaign to a new domain. Fix the cause before asking to be removed |
| Someone opts out or makes a legal complaint | Suppress that person on every channel. Send legal complaints to the user |
| Few positive replies after the agreed test | Stop and review the audience and offer. Don't just send more |

## Common mistakes

- Sending from the domain that handles customer email.
- Inventing senders or renting mailboxes.
- Replacing blocked domains instead of fixing the cause.
- Skipping checks because the data provider says it verified the list.
- Trusting open rates, or sending more to make up for few replies.

## Tool types

You need a sending tool that stops when someone replies and lets you preview each message. You also need official reputation data, DMARC reports, and an email verifier. **prospecting**, `references/data-sources.md`, compares verifiers. Use what the user already has, and check that its terms allow your campaign.
