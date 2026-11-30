# WhatsApp Marketing

Adapted from the WhatsApp reference in `coreyhaines31/marketingskills` (MIT), which adapts a contribution by @Inflimity (its PR #516).

Platform facts were checked with the Meta and WhatsApp pages linked below on **2026-11-30**, unless marked otherwise. Meta changes prices and limits often, so check them again before you quote a cost or plan a launch.

**Meta's policy doesn't replace local law. Brazil isn't covered.** Before any marketing there, check LGPD, consumer law, and telecom rules with official sources or a Brazilian lawyer. Do the same for any other country not covered in [compliance.md](compliance.md).

**Sending, importing contacts, submitting or editing a template, changing an account or number, and starting a live flow or ad each need approval.** First show the exact content, audience, and cost.

## Contents
- [When to use WhatsApp](#when-to-use-whatsapp)
- [App or Platform](#app-or-platform)
- [The 24-hour window](#the-24-hour-window)
- [Template categories](#template-categories)
- [Opt-in and opt-out](#opt-in-and-opt-out)
- [Quality and limits](#quality-and-limits)
- [Message formats](#message-formats)
- [Pricing](#pricing)
- [Click-to-WhatsApp ads](#click-to-whatsapp-ads)
- [Flows](#flows)

---

## When to use WhatsApp

Ask where customers are, whether they use WhatsApp, and whether they want your business to contact them there. Check with customers before assuming it fits a whole country.

| Situation | Consider first | Why |
|---|---|---|
| Customers already message your business on WhatsApp | WhatsApp | You can continue a conversation they know |
| Two-way sales or support | WhatsApp | Chat, buttons, and transfer to a person |
| Product messages with images or lists | WhatsApp | These formats are built in |
| Marketing to US numbers | SMS, if consent and other rules allow it | Meta [doesn't currently deliver](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/) marketing templates to +1 numbers with a US area code |
| Simple one-way alerts | Compare both | Check reach, consent, and full cost |
| Several countries | Choose by country | Don't use SMS as a fallback unless the person agreed to SMS |

Free-form service replies and eligible utility templates aren't the same as marketing templates. Check current delivery and consent rules for each message type.

---

## App or Platform

- **WhatsApp Business app:** manual conversations for a small team. Check current device, broadcast, and automation limits.
- **WhatsApp Business Platform (Cloud API):** templates, webhooks, and automated sending, directly from Meta or through a provider. Compare existing tools, countries, opt-outs, transfer to a person, support, data access, and exit terms. Ask for Meta's charges, provider fees, and any markup separately.

Don't use unofficial automation or extra accounts to get around WhatsApp's rules or limits.

---

## The 24-hour window

- A customer's message opens a **24-hour customer service window**. Each new message from them restarts it.
- **Inside the window,** you can reply without a template. It still must be relevant, and the person's consent and opt-outs still apply.
- **Outside the window,** only approved templates are allowed. A free-form message can return [error 131047](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes).
- If you automate replies, WhatsApp requires a prompt, clear, and direct way to get help, such as transfer to a person, phone, email, or a form.

The [Business Messaging Policy](https://whatsappbusiness.com/policy/) has the window and help rules. A cart reminder is usually outside the window. It's a marketing template even inside the window.

---

## Template categories

Meta checks the category you choose. See its [current guidelines](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization).

| Category | What it covers | Examples |
|---|---|---|
| **Marketing** | Promotion, awareness, retargeting, and anything that mixes these with utility content | Offers, launches, **cart reminders**, win-back |
| **Utility** | No promotion. Specific to the person's request or account, or essential to them | Order, delivery, appointment, and billing updates |
| **Authentication** | One-time codes in Meta's format | Login or verification code |

- **A cart reminder is marketing, even if the customer asked for it.** Meta gives "You left {{items}} in your cart" as a retargeting example.
- **Mixed content is marketing.** An order update with a promotion is marketing. So is a survey with promotional content.
- **Meta can change the category.** Since April 9, 2025, it can approve a submitted utility template as marketing. It can also recategorize a template that's already approved, usually with 24 hours' notice. After a warning for misuse, it can do this without notice.
- **You can ask for a review** up to 60 days after an approved template was created, or after its category was changed.
- **Authentication templates** can't include URLs, media, or emojis in their content or parameters.

Templates can include a header, body, footer, and buttons. Use [Meta's component guide](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components) for current formats and limits. Give a realistic example for each variable, but never real customer data. Show the user the category, language, variables, and buttons, and get approval before submitting. Show any category change and its cost before sending.

---

## Opt-in and opt-out

### Opt-in

[Meta requires](https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in) opt-in before you message someone:

- Say clearly that the person agrees to hear from your business, and name it.
- Follow all laws that apply. Meta allows a general opt-in that doesn't name WhatsApp, but **name WhatsApp as good practice.** Local law may require it.
- Meta suggests one opt-in that covers the categories, or a separate one for each. Keep order updates separate from offers.
- Website forms, SMS, phone, and in-person forms are some ways to ask. Don't use a channel without permission.

Sample separate opt-ins. Leave both boxes unchecked:

```text
[ ] Send me order updates from [Brand] on WhatsApp. I can opt out at any time.
[ ] Send me offers from [Brand] on WhatsApp. I can opt out at any time.
```

Neither box should be required to buy. Add links, frequency, and any details local law requires.

### Opt-out

[WhatsApp's policy](https://whatsappbusiness.com/policy/) says to honor **every request to opt out, on or off WhatsApp**. It's not limited to one button or keyword.

- Put a clear opt-out in every marketing template, such as a `Stop promotions` button or a footer about replying. Test that it works.
- Read every other reply for natural-language opt-outs. Apply requests from email, phone, support, or other channels too. **Suppress marketing right away.** If a request is unclear, pause it until someone checks.
- "Stop offers" covers marketing. If someone asks to stop everything, stop all optional messages, even separately agreed order updates. If a notice is required by law, check the right channel with a lawyer.
- [Error 131050](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes) means the person stopped marketing messages from your business. Don't retry. Update your suppression list. Don't send the offer through another channel.
- If you confirm an opt-out, do it once, without an offer:

```text
You won't get any more offers from [Brand] on WhatsApp.
```

Meta's block and opt-out features don't replace your own process.

---

## Quality and limits

### Quality

Customer feedback and engagement affect [template quality](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-quality). It's separate from the phone number's quality:

- **Green:** high. **Yellow:** medium, with negative feedback or low read rates. The template can still be sent, but may soon be paused or disabled. **Red:** low. It's at risk of being paused or disabled soon. **Unknown:** there isn't enough data yet.
- **Pacing:** Meta may hold some messages from a marketing or utility template until it gets feedback. Good signals release them. Bad signals [drop the rest](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-pacing). Utility templates are paced only after one of your utility templates has been paused.
- **Pauses:** a low-quality template is paused for [3 hours the first time and 6 hours the second](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-pausing). The third time, it's disabled. Pause every flow that uses it. Fix the cause before asking to resume.

### Messaging limit

The [messaging limit](https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits) counts unique users you can deliver to **outside a service window in a rolling 24 hours**. All phone numbers in a **business portfolio** share it.

| Level | Unique users in a rolling 24 hours |
|---|---:|
| New portfolio | 250 |
| After an approved scaling path | 2,000 |
| Later automatic levels | 10,000, then 100,000, then unlimited |

- **From 250 to 2,000:** complete business verification, or have an eligible partner verify you. Or, within a rolling 30 days, deliver 2,000 messages outside service windows to unique users, using high-quality templates. Meta then reviews quality and can deny the increase.
- **Above 2,000:** automatic scaling needs high-quality messages across all numbers and templates. You must also have used at least half the limit in the last 7 days. If you qualify, it rises one level within 6 hours.
- **Since October 7, 2025, a lower phone number quality rating doesn't reduce the limit.** The old "Flagged" status was also removed ([change notice](https://developers.facebook.com/documentation/business-messaging/whatsapp/upcoming-messaging-limits-changes)). Low quality can still block an increase, and other enforcement still applies.

**Meta can also limit marketing to one person.** That limit counts messages from all businesses and adapts to recent engagement. A blocked message can return error 131049. Wait at least 24 hours. A retry may still fail. Marketing sent in a service window opened by the person's response to a marketing message doesn't count toward [this limit](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/). Consent, opt-outs, and price still apply.

### Starting with a new number

This is good practice for a real business number with real opt-ins. It isn't a way around quality systems:

1. Check the real limit, and complete business verification if you qualify. Verification doesn't guarantee an increase.
2. Start with recent customers who clearly opted in to this kind of message.
3. Increase volume gradually, only while complaints, delivery errors, and quality look healthy.
4. Spread out large sends to allow time for feedback and replies. Set the point where you'll pause.
5. Don't create more numbers or portfolios to avoid limits or quality problems.

---

## Message formats

| Format | Limits | Good for |
|---|---|---|
| **[Reply buttons](https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-reply-buttons-messages)** | Up to 3, with unique labels of up to 20 characters | Short choices |
| **[List message](https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-list-messages)** | Up to 10 sections and **10 rows in total**. Row titles have up to 24 characters | Topics, times, product types |
| **Template URL, phone, or quick-reply button** | Check the component guide | Checkout, help, opt-out |
| **Media, catalog, and product messages** | Check the guide for that format | A useful product view |

These reply-button and list limits are for interactive messages in an open window. Templates have their own limits.

Put the brand in the first line. Use 1-3 short sentences and one clear action. Keep emojis rare. Meta doesn't use SMS segments or charge by length, so emojis don't change its message price. Meta Business Agent is different: it charges by token. Don't ask for full card, bank, or ID numbers. Check the policy for banned and regulated products, and for health information, before drafting.

---

## Pricing

Since July 1, 2025, Meta has charged **per delivered message**, by category and the recipient's country code. The categories below reflect [its current rules](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing). Use the rate cards linked there for current prices.

| Message | Charge, outside a free entry point window |
|---|---|
| **Marketing template** | Every delivery, inside or outside a service window |
| **Utility template** | Every delivery. Since **October 1, 2026**, this includes messages inside the service window |
| **Authentication template** | Every delivery. Check the rate, including any international rate |
| **Service message** (a reply without a template) | Since **October 1, 2026**, the first **1,000 delivered per phone number each month** are free, then each one is charged. Unused messages don't carry over |
| **Meta Business Agent** | By token, since August 1, 2026. It's charged even in a free entry point window |

- Dates and monthly resets follow the messaging account's time zone.
- Without a payment method, Meta stops delivering service messages after the free 1,000. Adding one needs approval, and the user must enter the details.
- [Service rates](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages) match utility and authentication rates in each market. Service messages have no volume discounts.
- Utility and authentication messages have volume tiers. Only charged messages count toward them. Marketing has no volume tiers. Meta offers a maximum-price option for eligible marketing. Check whether the account can use it, and how it may affect delivery.
- Providers may add their own fees.

Calculate the cost of each order **with marketing, utility, service, and agent messages counted separately**. Old plans that assume free replies or free in-window order updates are out of date.

---

## Click-to-WhatsApp ads

These ads on Facebook and Instagram open a chat. For campaign setup, use **ads**. A tap isn't consent to later marketing.

**Free entry point window:** if someone messages from a click-to-WhatsApp ad, using the **Android or iOS app**, your reply within the 24-hour service window can open this window. The eligible reply is free, and the window starts when you reply. Meta says it **may** stay open for up to 7 days. While it's open, Meta doesn't charge for marketing, utility, authentication, or service messages. It still charges for Meta Business Agent messages. Desktop and web messages don't qualify. This page doesn't list Facebook Page buttons as a way to open the window. Check the actual expiry in delivery data, not the 7-day maximum ([pricing guide](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)).

1. Give people a real reason to chat, such as sizing help, a quote, or a valid code.
2. Make the pre-filled message neutral. The person chooses whether to send it. For example: "Hi, can you help me choose a size?"
3. Reply with the promised help. Ask only the 2-3 questions you need. Say if it's automated, and offer a way to reach a person.
4. Link to checkout or booking, or transfer the chat. A free window doesn't extend the 24 hours for free-form messages or replace consent.
5. Ask separately for future marketing consent, explain it, and let the person say no.

---

## Flows

These are drafts, not proven benchmarks. Check consent, purchases, and opt-outs again when each message is sent. Check local hours and laws too. The US marketing restriction applies to all marketing templates.

### 1. Abandoned cart

- **When:** start by testing 45-60 minutes, only for people who opted in to WhatsApp cart reminders.
- **Type:** marketing template, inside or outside the window.
- **Stop:** purchase, opt-out, or 48 hours.
- **Second message:** optional, about 24 hours later, if allowed by law and the promised frequency. Don't assume that no read status means the person hasn't seen the first. Keep any discount for this message. If someone asks a question, a person should answer before another reminder goes out.

```text
Hi {{1}}, it's [Brand]. Your cart is still here: {{2}}. You can pick up where you left off.
Footer: To stop offers, tap below or tell us here.
Buttons: [URL: View cart] [Quick reply: I have a question] [Quick reply: Stop promotions]
```

Don't name sensitive products. "I have a question" starts the support flow below.

### 2. Welcome

- **When:** after opt-in, or when the customer starts a chat.
- **Type:** if they just messaged you, answer their question without a template. Otherwise, use the right template. An offer makes it marketing.

```text
Hi {{1}}, you're chatting with [Brand]. What can we help you find?
Buttons: [Skincare] [Haircare] [Talk to us]
```

Each choice should lead to relevant products or a person. Share a code only if you promised it or it's relevant. Ask for future marketing consent separately.

### 3. Win-back or reorder

- **Who:** people with current WhatsApp marketing consent, based on their real buying cycle. For win-back, 60-90 days without a purchase can be a starting point.
- **Type:** marketing template.
- **How often:** stay within the promised frequency. Start low, and reduce it if opt-outs or complaints rise.

```text
Hi {{1}}, it's [Brand]. You may be ready for more {{2}}. Would you like to see refill options?
Buttons: [Show options] [Not now] [Stop promotions]
```

"Not now" could pause this flow for 30 days. "Stop promotions" must stop all WhatsApp marketing right away. Never treat a reply as an order without a clear confirmation.

### 4. Transfer to a person

- **When:** the customer asks for a person, uses a help button, or the bot can't help after two tries. Transfer sensitive or urgent problems sooner.
- **Type:** a service reply in the window. It counts toward the free allowance or is charged, unless a free entry point window applies.

```text
I'll connect you with our team. They reply from 9am to 6pm [time zone]. Our current reply time is [real estimate].
```

Use real hours and wait times. Share only the context the team needs, and tell the customer what is shared. Outside those hours, say when they'll get a reply and offer another way to get help. If the window closes first, use only an approved template that fits. A template doesn't make a late reply utility by itself.
