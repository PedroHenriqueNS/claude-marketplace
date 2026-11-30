# Choosing an SMS Platform

Start with the user's current platform. A new one needs a clear reason, such as a missing destination, consent record, integration, or a large cost difference. This list isn't complete, and no tool here is recommended over another. The pages linked below were opened on 2026-11-30. Features, countries, and prices change, so check them again. Use the vendor's calculator or a written quote that includes carrier fees.

**Creating an account, starting a trial, importing contacts, buying a number, registering, or signing a contract needs approval.** First show the cost, any renewal, what data is shared, and how to cancel.

---

## Options

### Marketing and customer messaging

| Platform | What its own pages list | Check |
|---|---|---|
| **Attentive** | SMS, email, RCS, and push | [Pricing](https://www.attentive.com/pricing) depends on factors such as messages, list size, and channels. Check contract length. |
| **AudienceTap** | SMS for online stores, with Shopify, flows, QR codes, and keywords | [Site](https://www.audiencetap.com/). Its cart recovery was marked "coming soon". Confirm what is live. |
| **Brevo** | Email, SMS, and WhatsApp | [Pricing](https://www.brevo.com/pricing/). Check SMS for each country. |
| **Customer.io** | SMS, WhatsApp, webhooks, and other channels | [Pricing](https://customer.io/pricing). Check SMS volume and provider. |
| **Klaviyo** | Email, SMS, RCS, and WhatsApp | [Pricing](https://www.klaviyo.com/pricing). Profiles and mobile messages can both affect cost. Check each country. |
| **Postscript** | SMS and RCS, with Shopify data for segments | [Pricing](https://postscript.io/pricing). Check minimums, message prices, carrier fees, and stores outside Shopify. |
| **SimpleTexting** | SMS campaigns and one-to-one texts, aimed at small businesses | [Pricing](https://simpletexting.com/pricing/). Check number, registration, extra-message, and carrier fees. |

### APIs for custom sending

| Platform | What its own pages list | Check |
|---|---|---|
| **Plivo** | SMS API and marketing platform | [US pricing](https://www.plivo.com/sms/pricing/us/) |
| **Twilio** | Messaging API for several number types, with carrier fees listed separately | [US pricing](https://www.twilio.com/en-us/sms/pricing/us) |

With an API, find out who handles consent records, keyword and natural-language opt-outs, HELP, quiet hours, suppression lists, retries, and logs. The provider may handle some keywords. The full opt-out process is still yours.

**Don't use "identity resolution" to find the phone number of an anonymous visitor.** Use only numbers people gave you for this purpose.

---

## Compare Options

| Situation | Consider first |
|---|---|
| The email platform already supports the countries and consent records you need | Add SMS there. It avoids another import. Compare the full cost. |
| A Shopify store needs its order data for segments | Platforms with a Shopify integration. Test the fields and opt-outs you need. |
| A product sends events, or uses several channels | Customer messaging platforms. Test whether old events can trigger wrong messages. |
| Custom product messages, with developers to run them | APIs. Include build, support, security, and compliance work in the cost. |
| A small team sends occasional campaigns | A simple tool you already own. Check roles, records, replies, and exit costs. |
| Recipients are in several countries | Check sender IDs, replies, opt-outs, and prices for each country before comparing features. |

---

## Total Cost

Use the same volume, message length, and countries for each option:

```text
Monthly cost = platform fee + number or short code fee + registration fees
             + (messages x average segments x [message price + carrier fee])
             + MMS, inbound, WhatsApp, support, and other usage fees
```

Add setup, migration, and any minimum spend. Check whether failed messages, replies, overages, and unused credits are charged. Calculate MMS and WhatsApp separately, because they don't use SMS segments. Show low, expected, and busy months.

---

## Questions to Ask

- [ ] Can it keep the exact consent wording, source, time, channel, and country?
- [ ] Does it handle double opt-in where needed?
- [ ] Does it accept all seven FCC opt-out words, other languages, and no-reply senders?
- [ ] Who monitors replies that aren't keywords, such as "please stop texting"? How do those opt-outs reach the suppression list?
- [ ] Can opt-outs apply to one category, all SMS, and every channel? Is suppression checked when each message is sent?
- [ ] Can you export consent and opt-out records, and keep opt-outs after cancelling?
- [ ] Are quiet hours based on the recipient's location or area code? What happens if it's unknown?
- [ ] Who submits 10DLC, toll-free, short code, or local sender registration? What does it cost, and how do you appeal?
- [ ] What are the real limits per number, carrier, brand, campaign, and day?
- [ ] For US carts, can it enforce one message within 48 hours and separate cart-reminder consent?
- [ ] Can you see delivery errors, filtering, segments, clicks, and costs by country and flow?
- [ ] Are there preview, test-number, approval, role, log, and pause controls?
- [ ] Where is data stored, for how long, and who else gets it? Is there a data processing agreement?
- [ ] How do you leave? Check number ownership, data export, notice, and auto-renewal.

A vendor's "compliant" claim doesn't make consent, content, or sending legal. The user stays responsible. See [compliance.md](compliance.md).
