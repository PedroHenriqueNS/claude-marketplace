# First-Party Tracking

How to join marketing touches to conversions on a site or app the user controls, including bookings and checkouts on another company's domain. The examples use PostHog and SavvyCal. [Other tools](#other-tools) covers the differences for Segment, Amplitude, GA4, Cal.com, Calendly, and Stripe. **analytics** covers events and UTMs, and **conversion-tracking** covers ad pixels.

**Plan, review, and edit local code freely.** Deploying, changing analytics, booking, or CRM settings, sending test events, updating records, and deleting or splitting profiles each need the user's explicit approval. First, show the exact change, where it applies, and whether it can be undone.

## Contents
- The Idea
- Consent Comes First
- Audit What You Have
- Join Profiles After Sign-In
- Bookings and Checkouts on Another Domain
- Add an ID to a Booking Link
- Record the Booking Without Merging
- Why a Signed Token Isn't Enough
- Keep Sources Clean
- Report
- Put the Source on the Record
- Check It Works
- Other Tools

---

## The Idea

With consent, your analytics tool gives each browser an **anonymous ID** and records where the visit came from. When the person signs in, `identify()` links that ID to their account, so you can report signups and purchases by first source:

```
anonymous visit            sign-in, same browser          report
ID + first source   ->     identify(internal user ID) ->  conversions by first source
```

If nothing makes that link, a new customer can look as if they came from nowhere. If the wrong profiles are linked, one person's data ends up in another's. **A missing link leaves a gap. A wrong link mixes people's data, so don't guess.**

## Consent Comes First

*This isn't legal advice. It covers parts of EU law only. Check the rules wherever your visitors are, including the UK, whose rules differ.*

In the EU, storing information on someone's device, or reading it from there, usually needs consent unless an exemption applies (Article 5(3) of the ePrivacy Directive). The EDPB says that this article covers [tracking links that carry an identifier](https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf) (Guidelines 2/2023, paragraphs 49–51). Those guidelines don't decide which exemptions apply. Under the GDPR, [online identifiers can be personal data](https://gdpr-info.eu/art-4-gdpr/), so an anonymous ID may still need a legal basis (all checked 2026-11-30).

Until you have consent, or another legal basis that covers the purpose **and** every company that gets the data:

- **Don't read or store an ID,** including one in an existing analytics cookie.
- **Don't add anything to a link,** such as an ID or saved campaign labels.
- **Don't pass an ID to another domain** or company.
- **Don't call `identify()`.** Sending an email address to an analytics tool **shares personal data with that vendor**, even in a property or through your server. Use an internal user ID that isn't an email address or other contact detail.

If someone withdraws consent, stop new collection and link changes. Then follow your deletion process. Tell people which companies get the data and why, and set a retention period.

**In PostHog,** load the SDK only after consent, or use its documented [consent controls or cookieless mode](https://posthog.com/docs/privacy/data-collection). Connect them to your consent tool and test them before launch. Even when subdomains share an analytics cookie, they **don't share the consent choice** by default. PostHog's page shows how to share it when one choice covers them all (checked 2026-11-30).

## Audit What You Have

Many apps already identify users at sign-in. Check before you rebuild:

- Do signed-in profiles have a first source, such as `$initial_utm_source` or `$initial_referring_domain` in PostHog?
- Can you report signups and payments by source, or is almost everything direct?
- Is the user ID an email or an internal ID? Changing it can split one person in two, so plan the move.
- Does one visit carry on from your main site to `app.yourdomain.com`?
- When are the first ID, `identify()` call, and link change made, and is consent in place each time?

Fix only the conversions that aren't joined. Often that's just one booking or checkout step.

## Join Profiles After Sign-In

Call `identify()` only **after sign-in or email verification**, in the **browser that holds the anonymous ID**, and while consent applies. Use a stable internal ID. Follow the vendor's current instructions ([PostHog](https://posthog.com/docs/product-analytics/identify)), and call its reset function at logout so the next user on a shared device isn't linked to the last one.

**Don't call it just because someone typed an email into a form.** Anyone can type another person's address, and the call could add their browsing to that person's profile. Instead, record the form event without merging. With permission, save the campaign labels with the form in your CRM. You keep the channel and lose only the earlier visits.

**First source in PostHog:** browser SDKs get initial values, such as `$initial_utm_source`, [from saved browser data](https://posthog.com/docs/data/anonymous-vs-identified-events), not from past anonymous events. Across subdomains, this works with PostHog's default storage or with cookies. It doesn't carry over to an unrelated domain (checked 2026-11-30).

## Bookings and Checkouts on Another Domain

Your analytics can't follow someone onto a booking or checkout domain. Use the first option that answers the question:

1. **Campaign labels only (simplest).** With permission, add labels such as `utm_source` and `utm_campaign` to the link, if the tool returns them. Don't include an ID or personal data. You get the channel without following a person.
2. **A signed-in user.** If your server creates the checkout, keep its ID next to the user's internal ID on your server. When the verified webhook arrives, look up that record. Don't trust a user ID taken from an editable link.
3. **An ID in the link, never merged.** Use this only if the labels aren't enough and you need earlier visits. The next two sections show how.

With option 3, you can look up the visits for the ID **the link claims**, then group results by channel. You **can't** safely say who booked, build that person's history, or join it to CRM revenue. Links can be edited or forwarded, so label these results **link-claimed**. Count bookings in the booking tool or CRM. For revenue by channel, use campaign labels, a survey answer, or a signed-in record.

## Add an ID to a Booking Link

SavvyCal saves query parameters named [`metadata[KEY]`](https://docs.savvycal.com/storing-custom-metadata-on-events) with the booking. This browser code adds PostHog's anonymous ID on a left-click, middle-click, or keyboard activation. It then restores the clean link, so copying the link doesn't copy the ID.

`hasConsent()` must ask your consent tool for its **current** choice. It must return `true` only when that choice covers analytics **and** sending the ID to SavvyCal. Any other result, or an error, means no. The check runs **before** the code asks PostHog for an ID.

```js
// Set this to a function that reads the current choice from your consent tool.
const hasConsent = () => false;
// The start of your own booking links. Include your booking name and keep both slashes. Never use only "/".
const BOOKING_PATH = "/your-booking-name/";
const PARAM = "metadata[visitor_id]";
const ANON_ID = /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;

function anonymousId() {
  try {
    if (hasConsent() !== true) return null;
    const id = window.posthog?.get_distinct_id?.();
    // After identify(), these differ. If either is missing or they differ, send nothing.
    const anonymous = id === window.posthog?.get_property?.("$device_id");
    return typeof id === "string" && anonymous && ANON_ID.test(id) ? id : null;
  } catch {
    return null;
  }
}

function decorate(event) {
  const link = event.target?.closest?.("a[href]");
  if (!link || event.button > 1) return; // not on right-click: "Copy link" must stay clean
  let url;
  try { url = new URL(link.href); } catch { return; }
  if (url.origin !== "https://savvycal.com" || !url.pathname.startsWith(BOOKING_PATH)) return;

  url.searchParams.delete(PARAM);
  const clean = url.href;
  link.href = clean;
  const id = anonymousId();
  if (!id) return;
  url.searchParams.set(PARAM, id);
  link.href = url.href;
  setTimeout(() => { link.href = clean; });
}
document.addEventListener("click", decorate, true);
document.addEventListener("auxclick", decorate, true);
```

PostHog treats someone as anonymous when [`distinct_id` equals `$device_id`](https://posthog.com/docs/libraries/node). After a logout that keeps the device ID, they differ, so the code sends nothing. If you use custom IDs, use a check that only an anonymous ID can pass. Not containing `@` isn't enough, because internal user IDs don't contain one either (checked 2026-11-30).

- **Other ways to open the link:** links opened from the right-click menu, dragged, or printed stay clean. Links in emails and PDFs need to be clean from the start. Copying the booking page's address can still share the ID.
- **Other links:** if your booking link uses a custom domain, change the exact origin in the check, and set `BOOKING_PATH` for its links. Don't match part of a domain name. Other SavvyCal pages never get the ID.
- **Embeds:** pass the ID in the embed's metadata only if the same checks pass. Never hold up the calendar while you wait for an ID. If consent is withdrawn, clear the metadata from an open embed or reload it without the ID.

## Record the Booking Without Merging

This Node code checks SavvyCal's signature on the **raw body**, then validates the ID. [SavvyCal's documentation](https://docs.savvycal.com/developers/webhooks) describes an HMAC-SHA256 signature in `x-savvycal-signature`, written as `sha256=` and hex. It retries failed deliveries (checked 2026-11-30).

Pass the request's exact bytes as a `Buffer`, before any middleware parses them. **Verify the signature before you save anything, and save the booking before this block sends analytics.** If the save fails, return an error so SavvyCal tries again. The signature doesn't cover a timestamp, so skipping repeats also limits replays.

**`saveBooking()` must be atomic.** In **one database transaction**, save the booking and claim both `hook.id` and `hook.payload.id`, each with its own **unique constraint**. Return `true` only to the request that inserted the booking. If either ID is already saved, return `false`. Checking first and inserting later isn't enough, because two deliveries can arrive at once. If anything else fails, roll back both claims and the booking, and throw the error. SavvyCal's docs don't say whether `hook.id` stays the same when it retries, so `payload.id` (the booking's ID) also stops repeats of the same `event.created` booking.

`consentAllows(id)` must check your server's **current** consent record for that ID, and that record must cover analytics and this use. Return `true` only if it does. If you have no such record, always return `false`. An ID in a link doesn't prove consent. The code waits up to 2 seconds for this check, and no answer in time means no consent. Analytics then gets up to 3 seconds. SavvyCal asks for a quick reply and recommends a queue, but this code doesn't use one. **Don't put the visitor ID in a queue, and don't retry the analytics event.** A queue could keep the ID or tie it to the booking, and a retry could count the booking twice.

```js
import { createHmac, randomUUID, timingSafeEqual } from "node:crypto";

// host: your PostHog region, such as "https://eu.i.posthog.com"
export async function handleBooking(rawBody, signature, config) {
  const { secret, host, token, saveBooking, consentAllows } = config;
  if (!secret || !Buffer.isBuffer(rawBody) || typeof signature !== "string") return 401;
  const expected = Buffer.from("sha256=" + createHmac("sha256", secret).update(rawBody).digest("hex"));
  const received = Buffer.from(signature.toLowerCase());
  if (received.length !== expected.length || !timingSafeEqual(received, expected)) return 401;

  let hook;
  try { hook = JSON.parse(rawBody.toString("utf8")); } catch { return 400; }
  if (hook?.type !== "event.created") return 204;
  if (typeof hook.id !== "string" || !hook.id) return 400;
  if (typeof hook.payload?.id !== "string" || !hook.payload.id) return 400;

  // Take the ID out first, so it isn't saved with the booking or tied to the person who booked.
  const claimed = hook.payload.metadata?.visitor_id;
  if (claimed !== undefined) delete hook.payload.metadata.visitor_id;

  // Atomic: save once per hook.id and payload.id (see above). Let errors reach your framework, so it returns a 5xx.
  if ((await saveBooking(hook)) !== true) return 204;

  // Check the type, the length (36), and the format. A valid ID can still be someone else's.
  const valid = typeof claimed === "string" && claimed.length === 36 &&
    /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(claimed);
  if (!valid) return 204;

  try {
    const check = consentAllows(claimed);
    let timer;
    const tooSlow = new Promise((resolve) => { timer = setTimeout(resolve, 2000); });
    const allowed = await Promise.race([check, tooSlow]).finally(() => clearTimeout(timer));
    if (allowed !== true) return 204;
    const response = await fetch(`${host}/i/v0/e/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        api_key: token,
        event: "booking_created",
        distinct_id: randomUUID(), // new each time, so it belongs to no one
        properties: {
          $process_person_profile: false,
          $geoip_disable: true,
          claimed_visitor_id: claimed, // unproven: for grouped reports, never for merging
          link_basis: "link_claimed",
        },
      }),
      signal: AbortSignal.timeout(3000),
    });
    if (!response.ok) console.warn("Analytics rejected the booking event", response.status);
  } catch {
    console.warn("The booking is saved, but its analytics event wasn't sent");
  }
  return 204;
}
```

**This code never merges profiles.** It doesn't send `$identify`, `$anon_distinct_id`, an alias, or person properties. It sends nothing about the person who booked: no name, email, or booking ID. PostHog's docs explain that an event sent with an existing person's ID [still belongs to that person](https://posthog.com/docs/api/capture). That's why each event gets a **new random ID**, and the ID from the link is only a property (checked 2026-11-30).

**The format check doesn't prove who the ID belongs to.** Someone can replace it with another valid ID. The signature proves that SavvyCal sent the message, not that the visitor, the link, and the person who booked match. Consent also belongs to the visitor behind the ID, who may not be the person who booked.

Without a valid ID and a current consent record, the code still saves the booking but sends no analytics event. Don't treat a missing event as a missing booking, or the results as a random sample. Report **coverage** as link-claimed events ÷ saved bookings. Accept missed analytics events, and don't resend them. Don't log emails, IDs from links, or request bodies.

The code removes the ID before your server saves the booking. SavvyCal still keeps it in its own event record, so your notice, legal basis, and deletion process must cover that copy.

## Why a Signed Token Isn't Enough

Don't merge profiles from a link parameter, even a token that's signed by your server, expires, works once, and is tied to a browser ID:

| Protection | What it stops | What it doesn't prove |
|---|---|---|
| Provider's webhook signature | Fake webhook messages | That the link wasn't edited or forwarded |
| ID format check | Emails and other invalid values | That the ID belongs to the person who booked |
| Server-signed, single-use token | Edited tokens and reuse | That the link wasn't forwarded, and that the person who booked owns the email they typed |

[PostHog's documentation](https://posthog.com/docs/product-analytics/identity-resolution) says it can merge what you tell it to merge, but it can't work out that two IDs belong to the same person. It offers "Split IDs", but [doesn't guarantee what happens to past events](https://posthog.com/docs/product-analytics/identify). So a wrong merge may be impossible to fully undo. Don't use `$merge_dangerously` here. PostHog calls it irreversible and says it has no safeguards (checked 2026-11-30).

**A confirmed email doesn't link it to the original browser either.** Wait until the person signs in on your site, in the same browser and with consent, then follow [Join Profiles After Sign-In](#join-profiles-after-sign-in). If they never sign in, keep the booking unmerged. **The trade-off is clear:** you lose some individual histories, but you can still measure channels, and one person's history doesn't end up in someone else's profile.

## Keep Sources Clean

Login and payment steps can look like new sources. Start with settings before code:

- **Sign-in and checkout:** review domains such as `accounts.google.com`, `login.microsoftonline.com`, and `checkout.stripe.com`
- **Your own domains:** the main site, app, and sign-in subdomains
- **Test traffic:** `localhost`, `127.0.0.1`, and test accounts

In GA4, use [unwanted referrals](https://support.google.com/analytics/answer/10327750). In PostHog, check the referrer data first, then decide whether a report filter or a [custom channel type](https://posthog.com/docs/data/channel-type) fits. Neither repairs a first source that was saved wrong. Don't exclude a domain that also sends real visitors. Show the exact list and get approval before changing settings, and record the date so trends stay clear.

**Visits across subdomains:** use the same analytics project on each site. PostHog's [`cross_subdomain_cookie`](https://posthog.com/docs/libraries/js/config) setting is on by default, but check it on your domain. Follow a visit from the main site to the app, with and without consent. For unrelated domains, follow the analytics vendor's cross-domain instructions and the consent rules above. Until this works, low numbers may be a setup problem, not a channel problem.

**If a conversion has no tracked source:**
- **Use campaign timing only for a channel estimate.** It's reasonable when the date, landing page, and current UTMs all point to **one** campaign and nothing else fits. Overlapping campaigns, always-on ads, email, direct visits, or a shared landing page can explain it too. Then use `unknown`.
- **Fill only blank sources.** Never replace a stronger source with an estimate. Mark it as estimated and low confidence, and show it separately from tracked results. That way, the launch date doesn't look like a real change.

## Report

- **Check which touch you're using.** Tools and reports can use different models. For first-touch, choose first-touch fields or set the model, and put its name on the report.
- **Start with one report:** conversions by first source, such as `$initial_utm_source` or `$initial_referring_domain`. Keep signed-in conversions apart from link-claimed ones. For link-claimed bookings, look up the visitor's first **recorded** source through `claimed_visitor_id`, then report only grouped counts. A custom property doesn't join to that visitor on its own. Hide small groups that could point to one person.
- **Use current revenue.** Group revenue from the billing system or CRM by its recorded source. Some analytics tools save the values from when an event arrived, so old events can show old or empty revenue. Don't guess a link between analytics events and individual customers.
- **Track coverage.** Compare joined and link-claimed conversions with the real total. Watch for changes in consent, blocking, missing IDs, and links opened another way.
- **Keep the order of touches if you need more than first-touch.** If consent covers it, save each permitted touch's channel, campaign, and time for a limited period. Then you can use the [position-based, linear, and time-decay models](attribution-models.md) on your own data. With only first-touch, you can't calculate them. Don't save full page addresses, which may contain personal data.

## Put the Source on the Record

Sales and lifecycle teams need the source on the CRM record, not only in a dashboard. When there's a legitimate use, record **what you think the source is and how you know**:

| Field | What it holds |
|---|---|
| `source` | The channel, or `unknown` |
| `source_basis` | `signed_in`, `campaign_labels`, `self_reported`, or `estimated` |
| `source_confidence` | `high`, `medium`, or `low`, based on the quality of the evidence, not only its type |
| `cost_type` | `paid`, `owned`, `earned`, `direct`, or `unknown` |

- **Confidence:** a signed-in journey with clean UTMs may be high, and one with missing UTMs may be low. A detailed survey answer can be stronger than a vague one. Campaign labels in an editable link are only a claim, so a valid format isn't enough to make them high. Keep conflicting sources instead of hiding them. Don't put a **link-claimed** visitor history on a person's record.
- **Cost type:** set `paid` only when a clear paid label, such as `cpc`, `ppc`, `paid_social`, or `display`, or another reliable record shows it. Email you send, push, and SMS are usually `owned`. Organic search, organic social, and unpaid referrals are usually `earned`. Sponsored newsletters and paid affiliate links are `paid`. `direct` isn't the same as organic. Let the team change the list, but keep **paid and not paid** clear.
- **CRM updates:** show a sample of the field values and get approval before updating. Don't replace stronger evidence, and keep the old value. **revops** decides how routing, scoring, nurture, and reports use these fields.

### Group contacts by account

In B2B, several people from one company may sign up with work or personal emails. Keep each person's source, then group the results by account so one form fill doesn't stand for the whole company:

- **Use your CRM's contact-to-account link,** or ask a person to check it.
- **A work email domain is only a suggestion.** Parent companies, agencies, and contractors may share one.
- **Never match companies by free email domains** such as `gmail.com`, `yahoo.com`, or `outlook.com`. They'd put unrelated people in one account. Don't look up someone's employer from a personal email. Use a confirmed CRM link, or leave the account `unknown`.

## Check It Works

In staging, use test accounts, fake bookings, and fake personal data. Check the analytics tool's request log as well as the page:

1. **No choice, rejected, or withdrawn:** no ID is read or stored, links and embeds stay clean, and nothing calls `identify()`.
2. **Accepted:** the link contains the anonymous ID for a left-click, middle-click, or keyboard activation, then becomes clean again. Copying it doesn't copy the ID.
3. **Signed in or logged out:** a user ID or email never appears in the link. After logout, the next user isn't linked to the last one.
4. **Bad webhook:** a missing or wrong signature, or a changed body, is rejected before any data is saved or sent.
5. **Wrong ID:** an email, array, long value, or bad format isn't sent. A **different valid ID** can't merge anyone and appears only as `claimed_visitor_id`.
6. **Network failure:** the booking is saved even if analytics is down. Repeating the webhook, one after another **and several at the same time**, doesn't save the booking or send the event again. Test this against your real database, and also with a new `hook.id` and the same `payload.id`. A consent check that never answers sends nothing.
7. **Subdomains:** start on the main site, sign up in the app, and check the first source.

Sending an event to live analytics needs separate approval, even for a test. Show the destination and exact data first. After launch, compare the saved bookings with the link-claimed events. A successful API response shows that the event was accepted, not that your reports are correct.

## Other Tools

The same rules apply to every tool: **consent before reading an ID, sign-in before joining profiles, and no merges from a link.**

| Tool | What to know |
|---|---|
| **Amplitude** | [Set the user ID at sign-in](https://amplitude.com/docs/data/sources/instrument-track-unique-users). Past anonymous events on that device can then merge into the user's profile, so follow its logout guidance |
| **GA4** | [User-ID](https://support.google.com/analytics/answer/9213390) has a 256-character limit and can't contain anything that could identify someone, including an email. The [Measurement Protocol](https://developers.google.com/analytics/devguides/collection/protocol/ga4) adds to normal tagging and doesn't replace it. It isn't permission to merge people |
| **Segment** | Its identity system [uses IDs such as `user_id`, `anonymous_id`, and `email`](https://www.twilio.com/docs/segment/unify/faqs) to match profiles. If you use it, check its identifier and merge settings. Don't send an ID from a link, or an email from a form, as a matching ID |
| **Cal.com** | Its [embed settings](https://cal.com/help/embedding/prefill-booking-form-embed) document `metadata[myKey]`, which comes back in the webhook. We didn't find this documented for plain links, so test it first. With a signing secret, the [`x-cal-signature-256` signature](https://cal.com/help/webhooks) covers the raw body |
| **Calendly** | [It supports](https://calendly.com/help/how-to-source-track-your-calendly-embed-with-utm-parameters) five UTMs, each under 255 characters, and `salesforce_uuid`. It doesn't support other custom tracking parameters. Use campaign labels, and **don't put a visitor ID in a UTM**. Its [signature guide](https://developer.calendly.com/api-docs/overview/webhooks/webhook-signatures) includes a timestamp and an example three-minute limit |
| **Stripe** | On Payment Links, [`client_reference_id`](https://docs.stripe.com/payment-links/url-parameters) is in an editable URL. It allows up to 200 letters, numbers, dashes, or underscores, and drops invalid values without an error. It comes back in `checkout.session.completed`. For signed-in users, create the Checkout Session on your server and keep its ID with the user. Use [Stripe's library](https://docs.stripe.com/events/manage-webhook-endpoints) to check signatures on the raw body. Before counting revenue, check the payment status and handle refunds and delayed payments |

Vendor details in this table were checked on 2026-11-30. Open the links again before you build.
