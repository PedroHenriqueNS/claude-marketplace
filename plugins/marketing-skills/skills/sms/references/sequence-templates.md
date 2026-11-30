# SMS Sequence Templates

Drafts to adapt. The delays are starting points to test, not benchmarks. First check that each message is allowed ([compliance.md](compliance.md)). Nothing here is ready to send without the user's approval.

**Before using any template:**

- Replace `[Brand]`, `[FirstName]`, `[link]`, and the other placeholders. Use a fallback for a missing name.
- Every marketing text includes `Reply STOP to opt out`. Test it, or use another compliant method if replies don't work. For Canada, add the required sender details and unsubscribe option, or a clear link to them.
- Use a code, deadline, limited stock, or early access only if it's real. Honor the offer terms.
- Counts cover the text between the quotes, with placeholders as written. All these drafts use GSM-7 (160 characters in one segment, or 153 per segment in a longer message). **Count the final message.** Names, links, accents, emojis, and curly quotes can add segments. See [Copy](../SKILL.md#copy).
- When each message is due, check opt-outs, purchases, quiet hours, and the frequency limit again. If it becomes due outside allowed hours, hold or cancel it, especially if a deadline passed.
- In the US, get written consent that covers the marketing text. Elsewhere, follow the recipient's rules.

---

## Welcome

### 1. Right after the person confirms (recurring US program)

> "[Brand]: You're in! Up to [X] msgs/mo. Your 10% code: WELCOME10 [link] Msg & data rates may apply. HELP for help, STOP to opt out."

Count: 136 characters, 1 segment. Check that it has everything your provider requires. Use two segments if needed, not shorter terms. If you promised no reward, leave out the code. The first message after an unconfirmed signup should be the double opt-in text in [compliance.md](compliance.md#consent-wording-us), not this one.

### 2. A day later (optional, if they haven't bought)

> "[Brand]: Your 10% code WELCOME10 is good until [date]. See our picks: [link] Reply STOP to opt out"

Count: 104 characters, 1 segment

### 3. The day before the code ends (optional, if they haven't bought)

> "[Brand]: Reminder: WELCOME10 ends tomorrow ([date]). Use it here: [link] Reply STOP to opt out"

Count: 100 characters, 1 segment. Send it only if the code really ends that day. In many programs, two messages are enough.

---

## Abandoned Cart

### United States: one text

CTIA's one-text, 48-hour rule covers short codes. Some providers apply it to other senders, so check yours. This is our default for every US sender. See [Abandoned carts](compliance.md#abandoned-carts).

Start by testing 30 minutes after the cart is abandoned, and always **within 48 hours**. The opt-in must name cart reminders. Check whether your provider requires double opt-in. The order must be finished in the store. Never ask for "Reply BUY".

> "[Brand]: You left something in your cart. You can pick up where you left off: [link] Reply STOP to opt out"

Count: 110 characters, 1 segment

**Send one text per shopping event, with no second or third.** If the person agreed to email, use it for follow-ups:

| When | Email | Offer |
|---|---|---|
| About 4 hours later, no purchase | Answer a likely question, such as delivery, returns, or sizing. Use real reviews. | No discount |
| About 24 hours later, no purchase | Last reminder | Test a discount, if margin allows |

For the copy, see **emails**. Set a minimum cart value that covers the message cost. Don't send repeat discounts to people who often abandon carts. Stop everything after a purchase or opt-out.

### Other countries

Follow local consent rules, and send one reminder first. Add another only if it's allowed, within the promised frequency, and supported by your results. Keep any discount for the last message. Don't say an item is reserved or selling fast unless it's true.

---

## Browse Abandonment

**Don't reuse the cart flow.** In the US, at least one provider bars cart reminders triggered only by views or clicks, and another strongly recommends the cart rules for other abandonment flows. Start with email. Use SMS only if the provider approves it in writing, the opt-in named it, and local law allows it. Then send one message, after strong interest (for example, several views of the same product):

> "[Brand]: Still thinking about [product]? Details, sizing, and delivery info: [link] Reply STOP to opt out"

Count: 111 characters, 1 segment. Skip it if they bought another product that meets the same need. Don't name a sensitive product.

---

## After Purchase

### Order updates

With no promotion, these aren't marketing. They still need valid consent or another basis that local law allows.

> "[Brand]: Order [number] confirmed. Track it here: [link] HELP for help, STOP to end order texts"

Count: 101 characters, 1 segment

> "[Brand]: Order [number] has shipped. Estimated delivery: [date]. Track it: [link] STOP to end order texts"

Count: 113 characters, 1 segment

> "[Brand]: Order [number] should arrive today. Questions? Help: [link] STOP to end order texts"

Count: 98 characters, 1 segment. Invite replies only if someone reads them. Don't include full order or payment details.

> "[Brand]: Order [number] was delivered. Problem with it? Get help: [link] STOP to end order texts"

Count: 102 characters, 1 segment

Connect each reply to the right category. If someone clearly asks to stop everything, stop everything. If your platform can't handle "STOP to end order texts" by category, don't use that wording.

### Review request, about 2 days after delivery

Needs marketing consent.

> "[Brand]: How's your [product]? We'd like your honest review, good or bad: [link] Reply STOP to opt out"

Count: 108 characters, 1 segment

**Ask every buyer the same way.** Don't ask only happy customers, send unhappy ones somewhere private instead, or reward a positive review. In the US, rewards for reviews with a particular sentiment are [banned](https://www.ecfr.gov/current/title-16/section-465.4). Some review sites ban all rewards. See **referrals** before offering one.

### Related product, about 14 days after delivery

Needs marketing consent.

> "[Brand]: This goes well with your [product]: [related product]. Take a look: [link] Reply STOP to opt out"

Count: 113 characters, 1 segment

---

## Reorder

For products people use up regularly, based on their size, quantity, and past orders. A reminder that promotes buying is marketing.

### 1. Just before the expected reorder date

> "[Brand]: Running low on [product]? You can reorder here: [link] Reply STOP to opt out"

Count: 91 characters, 1 segment

### 2. About 7 days later (optional, if they haven't bought)

> "[Brand]: Need more [product]? REFILL10 takes 10% off until [date]: [link] Reply STOP to opt out"

Count: 103 characters, 1 segment. Test a message without a discount too. Skip people on a subscription and people with an order on the way.

---

## Win-Back

Start 60-90 days after the last purchase, or after the person's normal buying cycle. Consent must still be valid. In Canada, check how it expires.

### 1. Useful reason to return

> "[Brand]: [FirstName], here's what's new since your last order: [link] Reply STOP to opt out"

Count: 97 characters, 1 segment

### 2. About 14 days later, if they haven't bought

> "[Brand]: Come back with 15% off your next order. Use BACK15 until [date]: [link] Reply STOP to opt out"

Count: 108 characters, 1 segment

### 3. About 14 days later (optional, then stop)

> "[Brand]: This is our last win-back text. Want to keep getting offers? Choose here: [link] Reply STOP to opt out"

Count: 115 characters, 1 segment. Make the link open a page where they can choose to stay. Only say it's the last win-back text if you will keep that promise.

Then stop win-back for at least 90 days. After two rounds with no response, remove them from marketing but keep any opt-out record. Adjust these starting points to the buying cycle.

---

## Campaigns

### Flash sale

> "[Brand]: 25% off everything today with FLASH25. Ends 11:59pm ET: [link] Reply STOP to opt out"

Count: 97 characters, 1 segment. Give the real deadline and time zone. Only say "everything" if nothing is excluded.

### Limited launch

> "[Brand]: New: [product]. Members can shop before everyone else until [date]: [link] Reply STOP to opt out"

Count: 113 characters, 1 segment. Say "limited stock" only if it's true.

### Holiday sale, at most two messages

**Launch**

> "[Brand]: Our Black Friday sale is live. Up to 50% off selected items: [link] Reply STOP to opt out"

Count: 102 characters, 1 segment

**Reminder**

> "[Brand]: Our Black Friday sale ends at 8pm ET today. Last look: [link] Reply STOP to opt out"

Count: 96 characters, 1 segment. Leave out people who bought, unless the second offer is different and useful. End the sale early enough that the reminder isn't rushed or sent in quiet hours.

---

## Account and Security Messages

With no marketing. Use only for the service the person expects.

> "[Brand] code: 123456. It expires in 10 minutes. Don't share it. We'll never ask you for it."

Count: 93 characters, 1 segment. Use a verification provider with fraud controls, and never log real codes. `123456` is only an example.

> "[Brand]: New sign-in from [place]. If this wasn't you, open our app or type our website address to secure your account."

Count: 123 characters, 1 segment. There's no link on purpose, because fake security links are common. Don't include anything sensitive.

---

## Inactive Subscribers

For people who haven't clicked or bought for 60 days or more, as a starting point. SMS clicks can miss people who read but don't click. Check for purchases first.

### 1. Useful update

> "[Brand]: [FirstName], see what's new this month: [link] Reply STOP to opt out"

Count: 83 characters, 1 segment

### 2. Ask if they want to stay

> "[Brand]: Still want our texts? Reply YES to stay. If not, reply STOP or ignore this, and we won't send more offers."

Count: 117 characters, 1 segment. Then keep the promise: if they don't reply YES, remove them from marketing. Don't send this to people whose consent has expired. In Australia, a message asking for consent is itself marketing, so it needs valid consent first.

---

## Loyalty Members

Status doesn't change consent, opt-out, hours, or the promised frequency.

> "[Brand]: Members get early access to [launch] until [date]. Shop now: [link] Reply STOP to opt out"

Count: 106 characters, 1 segment

> "[Brand]: You're now a Gold member. See your perks: [link] Reply STOP to opt out"

Count: 83 characters, 1 segment

---

## Rules for Every Flow

- **Opt-outs come first.** They cancel every message they cover, including messages already queued.
- **Don't let flows overlap.** During a flow, keep the person out of campaigns. Set an order of priority.
- **Frequency limit:** use the lowest limit among what you promised, your provider's rules, and local law. It covers every flow and campaign.
- **Quiet hours:** start with 9am-8pm recipient-local in the US, and use stricter hours where needed. Check local rules elsewhere.
- **After a discounted purchase,** try leaving the person out of promotions for 14 days.
- **Use real data.** Remove a personal detail if it might be wrong or sensitive.
