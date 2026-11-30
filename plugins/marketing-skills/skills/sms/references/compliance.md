# SMS and WhatsApp Compliance

**This isn't legal advice.** It summarizes sources opened on 2026-11-30 for marketing messages to people in the **United States, United Kingdom, European Union, Canada, and Australia**. It doesn't cover every state, EU country, or industry. Rules change, and US courts disagree on several points. Have a lawyer review the setup before launch, especially for a large list, several countries, or a regulated product.

**Brazil isn't covered.** Before any SMS or WhatsApp marketing to people there, check LGPD ([law text](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) and [ANPD](https://www.gov.br/anpd/pt-br)), consumer law, and telecom rules with official sources or a Brazilian lawyer. Do the same for **every other country not listed.** Don't apply one of the rules below to another country.

Each rule is marked **law**, **carrier or platform rule**, or **good practice**.

## Contents
- [US law: consent](#us-law-consent)
- [Opting out](#opting-out)
- [US hours](#us-hours)
- [Other state rules](#other-state-rules)
- [US carrier guidelines](#us-carrier-guidelines)
- [US registration and throughput](#us-registration-and-throughput)
- [Consent wording (US)](#consent-wording-us)
- [STOP and HELP replies (US)](#stop-and-help-replies-us)
- [United Kingdom](#united-kingdom)
- [European Union](#european-union)
- [Canada](#canada)
- [Australia](#australia)
- [Several countries](#several-countries)
- [Checklist](#checklist)

---

## US law: consent

The main rules are the Telephone Consumer Protection Act ([47 U.S.C. 227](https://www.law.cornell.edu/uscode/text/47/227)) and the FCC's [47 CFR 64.1200](https://www.ecfr.gov/current/title-47/section-64.1200).

- **Autodialed marketing texts need prior express written consent** under the FCC rule. Courts disagree on which texting systems are autodialers. Don't rely on "our platform isn't one".
- **Do Not Call rules are separate.** They can apply to marketing texts to wireless numbers even without an autodialer. The safest way to text a registered number is a signed, written agreement that names the seller and includes the number.
- **Being a customer isn't written consent.** An existing relationship can exempt a message from some telephone solicitation rules. It doesn't replace written consent for autodialed marketing texts.
- **Messages without any marketing** follow lighter rules, but may still need consent. Giving a number at checkout doesn't cover every kind of text. Adding an offer makes the message marketing.
- **Damages:** $500 per violation, or actual losses if higher. A court can award up to three times that amount for willful or knowing violations. Settlement totals vary, so don't quote one as typical.

**Written consent must (law):**

1. Be a written agreement, signed by the person. An electronic signature counts if it's valid under federal or state law.
2. Clearly authorize **this seller** to send marketing with an autodialer, and include the number.
3. Say clearly that the person is agreeing to that marketing.
4. Say that agreeing isn't a condition of buying anything.

**One appeals court disagrees.** In [Bradford v. Sovereign Pest Control](https://www.ca5.uscourts.gov/opinions/pub/24/24-20379-CV0.pdf) (February 25, 2026), the Fifth Circuit (Texas, Louisiana, and Mississippi) said oral consent can be enough for calls covered by the TCPA. The FCC's written rule is still in the CFR, so keep collecting written consent.

**Good practice:** keep the date and time, source page, exact wording and version, number, and confirmation reply for each opt-in. Protect these records and limit who can see them. Ask a lawyer how long to keep them.

---

## Opting out

**Our standard is stricter than the minimum: honor every clear request, in any words and on any channel.** That includes "pls stop texting me", "wrong number", a call, an email, a social message, or a request in another language. If you can't tell whether a message is an opt-out, pause marketing to that person and check.

1. Automatically suppress keyword replies right away, in any letter case and with extra spaces or punctuation.
2. Send **every other reply** to a monitored inbox. A person or classifier can flag possible opt-outs. Pause marketing to each flagged person at once, until someone checks. **Never use a classifier to ignore a request.**
3. Add requests from support, email, stores, and social media to the same list.
4. Check the list again **when each message is sent**, not only when it's scheduled.
5. If a sender can't receive replies, give people another free way to opt out. Don't require a login.
6. Every month, test keywords, natural wording, misspellings, and other languages with numbers you control. A test that sends a message needs approval.

### FCC rules since November 25, 2026 (law)

The FCC changed [47 CFR 64.1200(a)(10)-(12)](https://www.ecfr.gov/current/title-47/section-64.1200) in an order [published on October 26, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21821.htm). It replaced the "revoke-all" rule that had been delayed until January 31, 2027.

- **If you don't name an exclusive method,** you must process opt-outs made by any reasonable means. If a person uses an unlisted method and shows they made the request, the rule presumes they opted out. The sender can rebut this.
- **You may name one or more exclusive methods:** a voice or keypress option on a call, a reply with one of seven listed words, or a website or phone number you choose. Disclose the method clearly and conspicuously **in the text**.
- **The seven reply words** are *stop, quit, end, revoke, opt out, cancel,* and *unsubscribe*. If replying is the exclusive method, **each text** must show at least one of these words, and your system must accept all seven.
- **Even if the law lets you name an exclusive method, still honor every request.** The rule's separate do-not-call duties, carrier rules, and state laws remain, and the person has clearly asked you to stop.
- **An opt-out from a marketing message** ends all marketing calls and texts from that caller. You may treat an opt-out from a purely informational message as covering only that category. If the request is broader, honor it in full.
- **Deadline:** within a reasonable time, **no more than 10 business days.** This applies to every accepted method. Ten days is the limit, not the target.
- **Confirmation:** one text that only confirms the opt-out, with no marketing. If it's sent within 5 minutes, it's presumed to fall within the person's consent. If it's later, you must show the delay was reasonable.
- **No-reply senders:** if you choose a texting protocol that can't receive replies, **each text** must clearly and conspicuously say that **two-way texting isn't available due to technical limitations of the texting protocol**. Each text must also clearly and conspicuously give other reasonable ways to opt out.

The same [FCC order](https://docs.fcc.gov/public/attachments/FCC-26-67A1.txt) asks for comments on a shorter deadline, required two-way texting, and a required "revoke-all" method. Check for newer rules before launch.

**How often to show the opt-out.** The US sources reviewed here don't set a "once a quarter" rule. If replying is your exclusive method, the FCC requires a listed word in **each** text. CTIA says short code programs must give opt-out instructions "at regular intervals". Put "Reply STOP to opt out" in every marketing text.

---

## US hours

- **Federal law:** [47 CFR 64.1200(c)(1)](https://www.ecfr.gov/current/title-47/section-64.1200) bars telephone solicitations before 8am or after 9pm **where the recipient is**. The definition of "telephone solicitation" leaves out messages to people who gave prior express permission. Whether consent removes the time limit for marketing texts is disputed. Law firms report that a petition on this was still waiting for an FCC decision (not confirmed in the FCC docket). Don't treat consent as permission to text at any hour.
- **Florida:** [501.616](https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.616.html) bars covered commercial solicitation *phone calls* before 8am or after 8pm in the person's time zone. It also bars more than three in 24 hours on the same subject. A separate law, [501.059](https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.059.html), covers sales texts.
- **Oklahoma:** the [2022 act](https://oklegislature.gov/cf_pdf/2021-22%20ENR/hB/HB3168%20ENR.PDF), read as enacted, sets the same 8am-8pm window and three-call limit for phone calls. Its consent definition includes sales texts.
- **Washington:** [RCW 80.36.390](https://app.leg.wa.gov/RCW/default.aspx?cite=80.36.390) bars *calls* that arrive before 8am or after 8pm. A separate law ([19.190.060](https://app.leg.wa.gov/RCW/default.aspx?cite=19.190.060) and [.070](https://app.leg.wa.gov/RCW/default.aspx?cite=19.190.070)) bans commercial texts to Washington residents, with narrow exceptions. One is when the person clearly and affirmatively agreed in advance.

In these three states, a lawyer should confirm whether the calling-hour rules cover your texts. Use the stricter window either way.

**Good practice:** send marketing only between **9am and 8pm recipient-local time**, or a narrower window if a state needs it. This window isn't a federal or CTIA rule. An area code doesn't show where someone is now. Use a location the person gave you. If you don't know it, use hours allowed in every possible US time zone.

**HELP replies** answer the person's own message. With no marketing, they don't fit the federal definition of telephone solicitation. But there's no blanket exemption that lets a HELP reply carry an offer. Keep it to support information, and check state rules.

---

## Other state rules

These examples show why each state needs its own check. They aren't a full list:

- **Florida (501.059):** before suing over texts, the person must reply "STOP", and the sender gets 15 days to stop. That is a condition for suing, not permission to keep texting. The federal limit still applies.
- **Texas:** since September 1, 2025, [SB 140](https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00140F.htm) includes texts and images in chapter 302's definition of telephone solicitation. Ask a lawyer whether chapter 302's duties apply to you.
- **Virginia:** its telephone privacy law [covers marketing texts](https://law.lis.virginia.gov/vacode/title59.1/chapter44/section59.1-510/). Honor replies of "STOP" or "UNSUBSCRIBE" [for at least 10 years](https://law.lis.virginia.gov/vacode/title59.1/chapter44/section59.1-514/). The hours are [8am-9pm unless the person gave prior consent](https://law.lis.virginia.gov/vacode/title59.1/chapter44/section59.1-511/). Don't delete suppression records when you change platforms.

---

## US carrier guidelines

These are industry guidelines that carriers and providers can enforce, not law. Sources: CTIA's [Messaging Principles and Best Practices](https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf) (May 2023), and its [Short Code Monitoring Handbook 1.9](https://api.ctia.org/wp-content/uploads/2024/01/CTIA-Short-Code-Monitoring-Handbook-v1.9-FINAL.pdf) for short codes. Your provider may have stricter rules.

- **Confirm recurring programs** before any other message. Include the program, contact or HELP details, how to opt out, that messages recur and how often, and any fees.
- **One opt-in covers one sender and the campaigns it was given for.** Don't buy, sell, rent, or share opt-in lists.
- **Act on natural-language opt-outs** such as "please opt me out", not only keywords. Ignore differences in case and punctuation. CTIA also says to offer several ways to opt out, such as phone, email, or text. Send one final confirmation per campaign.
- **Links** must not hide who the sender is. If you use a shortener, its web address and IP addresses should be used only by the sender. The site it opens must clearly show its owner and contact details.
- **Short codes must answer HELP,** including from people who aren't subscribed. Give the program name and how to get more help.
- **Restricted content** includes sex, hate, alcohol, firearms, and tobacco ("SHAFT"), as well as gambling and sweepstakes. Some of it is banned. Some needs age checks, carrier approval, or both. Get the provider's answer in writing.

### Abandoned carts

The CTIA short code handbook (section 3.16) says:

- **At most one cart reminder per shopping event,** sent **within 48 hours** of abandonment.
- Adding an item to a cart **isn't consent.** The opt-in must mention cart reminders, and the terms must explain how a phone number is linked to a cart (for example, with cookies).
- Include an opt-out notice.
- People must finish the order **in the store,** not by text. Don't take payment details or a "text BUY" order.

This handbook covers short codes. [Infobip](https://infobip.com/docs/essentials/usa-and-canada-compliance/us-messaging-use-cases) says the same cart rules apply to every US sender type. It lists one reminder per event, the 48-hour limit, and double opt-in, says views or clicks alone must not trigger reminders, and cites T-Mobile's Code of Conduct (not opened for this guide). [Klaviyo](https://help.klaviyo.com/hc/en-us/articles/4404189657755) says US law, CTIA, or carriers require double opt-in, one cart text, the 48-hour limit, and disclosures. It strongly recommends the same for other abandonment flows. These are provider statements, not proof that each rule is law. Check your own provider's rules.

---

## US registration and throughput

### 10DLC

Business texts sent through an app from a regular 10-digit number need **brand** and **campaign** registration. Your provider submits it to The Campaign Registry. Twilio [blocks US messages](https://www.twilio.com/docs/api/errors/30034) from 10DLC numbers with no approved campaign. Other providers may respond differently.

Prepare:

- The legal business name, tax ID, address, and website, exactly as officially registered. Enter sensitive IDs directly in the provider's form, not in chat.
- A specific description of what you send, and to whom.
- Sample messages that match both the campaign type and the real messages. Show the brand and the opt-out where needed.
- How people opt in, with the exact wording and a link or screenshot reviewers can open.
- STOP and HELP replies, privacy policy, terms, and expected volume.

Common problems are vague descriptions, an unclear opt-in, samples that don't match the campaign, and website details that don't match the registration. Twilio says standard campaign review takes [up to 5 business days](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc/troubleshooting-a2p-brands/troubleshooting-and-rectifying-a2p-campaigns-1). Allow extra time for brand checks, corrections, and special cases. Approval doesn't make consent valid or promise delivery.

**Throughput differs by provider, carrier, brand, and campaign.** This is an example from [Twilio's table](https://help.twilio.com/articles/1260803225669-Message-throughput-MPS-and-Trust-Scores-for-A2P-10DLC-in-the-US) for standard campaigns. It shows SMS **segments** per second (checked 2026-11-30):

| Trust Score or type | Total to AT&T, T-Mobile, and Verizon | Each of those carriers |
|---|---:|---:|
| 75-100 | 225 | 75 |
| 50-74 | 120 | 40 |
| 1-49, or low-volume standard brand | 12 | 4 |
| Low Volume Mixed campaign | 3.75 | 1.25 |

Special campaign types have their own limits. Sole proprietors get 1 segment per second on Twilio, plus carrier limits. T-Mobile also has daily limits. [Twilio's brand guide](https://www.twilio.com/docs/trust-hub/registrations/a2p-10dlc-brand) gives these examples: 1,000 segments a day for sole proprietors, 2,000 for most low-volume standard brands, and a limit based on the Trust Score for standard brands. Use your provider's current limits to estimate how long a send takes. Leave time for retries, and stop when quiet hours start.

### Toll-free and short codes

- **Toll-free numbers need verification** to text the US or Canada. Since January 31, 2024, Twilio [blocks](https://help.twilio.com/articles/5377174717595-Toll-Free-Message-Verification-for-US-Canada) unverified numbers, including those still under review. Ask your provider for the throughput.
- **Short codes** are leased and need carrier approval. Twilio lists [100 messages per second](https://help.twilio.com/articles/115002943027) as its default for the US, Canada, and the UK. Ask about current cost, approval time, and limits.

---

## Consent wording (US)

Put this next to the phone field and button. Leave any checkbox **unchecked**. Match the text to your real program, have a lawyer check it, and replace every placeholder.

```text
By entering your number and tapping Sign up, you agree to receive recurring
marketing texts from [Brand], sent using an automatic telephone dialing
system (autodialer), at this number, including cart reminders. Consent isn't
a condition of any purchase. Up to [X] msgs/month. Msg & data rates may
apply. Reply HELP for help or STOP to opt out.
Terms: [link]. Privacy: [link].
```

The seller, number, marketing authorization, **autodialer wording**, signature, and no-purchase condition are there to cover the FCC's written-consent definition, [47 CFR 64.1200(f)(9)](https://www.ecfr.gov/current/title-47/section-64.1200). Keep all of them, and have a lawyer confirm that the form and signature meet it. The program, frequency, rates, HELP, STOP, and terms follow carrier practice. If you use a checkbox, write "By checking this box" instead. Remove "including cart reminders" if you won't send them. Don't add other senders.

**Double opt-in:** right after signup, send this once to the number entered:

```text
[Brand]: Reply Y for recurring autodialed marketing texts, incl. cart reminders, up to [X]/mo. Msg & data rates may apply. HELP for help, STOP to opt out.
```

Count the final text after you replace the placeholders, because it may need more than one segment. This isn't a promotion. Send nothing else until they reply Y. The reply confirms the signup. It doesn't replace the full wording above. If they don't, don't add them to marketing.

---

## STOP and HELP replies (US)

```text
[Brand]: You're unsubscribed and won't get any more marketing texts. Help: [support contact]
```

Send it once, with no offer, and make sure it describes exactly what stopped. If one opt-out covers all your messages, say "any more texts" instead.

```text
[Brand] texts: for help, visit [URL] or email [address]. Msg & data rates may apply. Reply STOP to opt out.
```

Providers recognize different words. Twilio's [default English opt-outs for long codes](https://www.twilio.com/docs/messaging/tutorials/advanced-opt-out) are STOP, UNSUBSCRIBE, END, QUIT, STOPALL, REVOKE, OPTOUT, and CANCEL. Provider filters may not catch "opt out" with a space, or other wording. Test all seven FCC words, common words in your languages, and natural requests. Send everything else to the inbox.

---

## United Kingdom

**Law:** the Privacy and Electronic Communications Regulations (PECR), [regulation 22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22), cover marketing by electronic mail, which includes SMS. The [definition](https://www.legislation.gov.uk/uksi/2003/2426/regulation/2) isn't limited to SMS, so check WhatsApp too. These marketing rules protect individuals. The term also covers unincorporated groups. UK GDPR still applies to personal data.

Get prior consent, unless **every** part of one of these exceptions applies:

- **Existing customer ("soft opt-in"):** you collected the details during a sale or sale negotiations with that person. You market only your own similar products or services. You offered a simple, free way to refuse when you collected the details **and in every message**. The only cost allowed is sending the refusal.
- **Charity:** since February 5, 2026, a similar exception covers defined charities when the message's only purpose is to support their charitable purposes. The charity must have got the details when the person showed interest in those purposes, or offered or gave support. The same refusal option applies at collection and in every message.

[Regulation 23](https://www.legislation.gov.uk/uksi/2003/2426/regulation/23) bans hiding who the sender is. You must also give a valid address for opt-outs. Under the UK and EU GDPR, withdrawing consent must be [as easy as giving it](https://www.legislation.gov.uk/eur/2016/679/article/7).

---

## European Union

**Law:** [Article 13 of the ePrivacy Directive](https://www.legislation.gov.uk/eudr/2002/58/article/13) generally requires prior consent to market to individuals by electronic mail. [Recital 40](https://www.legislation.gov.uk/eudr/2002/58/introduction) includes SMS. The links go to the directive's text on legislation.gov.uk. **Each country puts the directive into its own law, and details differ.** Check the national law and regulator for every destination, including the rules for businesses and WhatsApp.

- **There is an existing-customer exception.** It covers contact details obtained from a customer during a sale, for the same business's similar products or services. It requires a clear, free, and easy way to object when you collect the details **and in every message**. National law sets the details.
- Don't hide who the sender is, and give a valid address for requests to stop.
- When you rely on GDPR consent, it must be freely given and as easy to withdraw as to give ([Article 7](https://www.legislation.gov.uk/eur/2016/679/article/7), on legislation.gov.uk). Check the rest of GDPR too, including proof of consent and access, objection, and deletion rights.

---

## Canada

**Law:** Canada's Anti-Spam Legislation, "CASL" ([section 6](https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-1.html), [10-11](https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-2.html), and [20](https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-3.html)), covers commercial messages to phone and messaging accounts.

**Get express consent, or check that implied consent applies and hasn't expired:**

| Implied consent from | Lasts |
|---|---|
| A purchase, or certain other transactions | 2 years after the transaction |
| A written contract | While it's active, and for 2 years after it ends |
| An inquiry or application about a qualifying purchase, lease, or transaction | **6 months**, not 2 years |

Other kinds of implied consent have their own conditions, such as a work address the person published. [Section 10(9)-(13)](https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-2.html) has the full rules. Some message types, such as a quote the person asked for or an order confirmation, don't need consent under section 6(6). The identification and unsubscribe rules still apply to them.

**Include in each message:**

- Who is sending it, and who it's sent for, if that's someone else
- A mailing address, plus a phone number with an agent or voicemail, an email address, or a web address. Contact details must stay valid for at least **60 days.**
- A simple, free unsubscribe option through the same channel as the message, if practicable, plus an electronic address or web page for it. It must stay valid for at least **60 days.** Act **without delay, and within 10 business days** at most. Don't ask for anything else.

If this doesn't fit in an SMS, the [regulations](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2012-36/FullText.html) let you put the sender details and unsubscribe option on a web page. It must be free and easy to open. The message must link to it **clearly and prominently**.

**Maximum penalty per violation:** CAD $1 million for an individual and CAD $10 million for anyone else.

---

## Australia

**Law:** the Spam Act 2003, summarized in [ACMA's guidance](https://www.acma.gov.au/avoid-sending-spam):

- Get **express or inferred consent** first. You must be able to prove it. Check ACMA's conditions before you infer consent. A purchase alone doesn't settle it.
- **Don't send a message to ask for consent.** That message is itself marketing.
- Clearly identify who authorized the message, using the correct legal name, or the name and ABN. Give contact details that stay correct for at least **30 days.**
- Make unsubscribing clear and free, beyond the normal cost of a message. It must work for at least **30 days,** and you must act within **5 working days.** Don't ask for a login or more personal information.
- A sender name (alphanumeric ID) usually can't receive replies, so add another opt-out that meets these rules.
- Since **July 1, 2026**, sender names must be on the [SMS Sender ID Register](https://www.acma.gov.au/sms-sender-id-register). Get approval before you ask a provider to register one.

---

## Several countries

- Record each person's country, consent wording, source, date, and channel. Keep SMS, WhatsApp, and email consent separate, unless the law and wording clearly allow one consent for all.
- Check the rules where the **recipient** is and where the **sender** is. If the location is unclear, don't send marketing until you know which rules apply.
- The strictest rule here may still miss a local one. For example, US consent wording doesn't include the sender details or opt-out link Canada requires.
- Use one suppression list with clear scope. A "stop everything" request applies to every channel.
- If the rules for a country aren't known, don't send there.

---

## Checklist

- [ ] Every recipient's country is covered by current rules, or left out. Brazil and other unlisted countries have been checked with official sources.
- [ ] Each person's consent covers this channel, sender, and message type, and hasn't expired.
- [ ] The wording and records are saved, and personal data is limited.
- [ ] The messages match the registered campaign and samples. Numbers, sender names, or templates are approved.
- [ ] Every marketing text names the brand and has a working opt-out. Other required details are there.
- [ ] Keywords, natural wording, support, and other channels all feed the same suppression list. It's checked again at send time.
- [ ] Replies that aren't keywords are monitored. The no-reply method was tested where needed.
- [ ] Times use each person's location and the strictest allowed hours.
- [ ] US cart flow: the opt-in mentions cart reminders, and the provider's rules are met. It sends one text within 48 hours, and orders are completed in the store.
- [ ] STOP and HELP replies are correct, with no marketing.
- [ ] A lawyer reviewed risky or unclear points.
- [ ] The user approved the final content, audience, time, and cost.
