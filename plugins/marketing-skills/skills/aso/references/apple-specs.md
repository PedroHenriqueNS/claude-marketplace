# Apple App Store: Specs and Guidance

Checked on 2026-11-30 with the Apple pages linked below. App Store Connect decides what your app can submit. Check the linked page before preparing files or submitting.

**In this file:** "required" or "guideline" means Apple requires it. "Apple recommends" means it's advice, not a ranking promise. Everything else is our advice.

---

## Listing Text

Sources: [app information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/), [version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/), [product page](https://developer.apple.com/app-store/product-page/), and [in-app events](https://developer.apple.com/app-store/in-app-events/).

| Field | Limit | Guidance |
|---|---:|---|
| App name | 2-30 characters | Simple, memorable, and distinctive. Not too generic, or too close to another app. |
| Subtitle | 30 characters | A short summary. Don't use unverifiable claims or refer to other apps. |
| Keywords | **100 bytes** (see below) | Each must have more than 2 characters. Don't use names of other apps or companies. |
| Promotional text | 170 characters | You can change it without a new version. Apple says it **doesn't affect search ranking**. |
| Description | 4,000 characters | Plain text, no HTML. People can read the first sentence without tapping "more". Apple also uses the description for web search results. |
| What's New | 4,000 characters | Not for the first version, but required after that. Describe important changes. A short general note may be fine for small fixes. |
| In-app purchase name | 35 characters | This is the product page limit. Check App Store Connect. |
| In-app purchase description | 55 characters | This is the product page limit. Check App Store Connect. |
| In-app event name | 30 characters | Title case. Use the real event name. |
| Event short description | 50 characters | Sentence case |
| Event long description | 120 characters | Sentence case |

Apple says not to add unnecessary keywords to the description to improve search results, and to avoid specific prices there.

### Keyword field

**Apple's pages give different units.** [App Store Connect Help](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/) says 100 **bytes**. The [search guide](https://developer.apple.com/app-store/search/) says 100 **characters**. Stay within **100 UTF-8 bytes**, then check App Store Connect accepts it. Apple doesn't name the encoding, so UTF-8 is a safe way to count, not proof of how the field counts. In UTF-8, basic English letters use 1 byte each. Accented Latin and Arabic letters usually use 2. Most Chinese, Japanese, and Korean characters use 3.

- Separate terms with commas and **no spaces around them**. Use spaces between words in a phrase, for example `Property,House,Real Estate`.
- Don't repeat the app or company name, or words from the name, subtitle, or category.
- Apple says plurals of words already in the list are duplicates. Leave out generic words such as "app" and filler such as "the". Leave out `#` and `@` unless they're part of the brand.
- Use only accurate, relevant words. Don't use competing app names, celebrity names, or trademarks without permission.
- Apple suggests balancing popular terms, which have more competition, with less common terms. You need reliable data to know a term's search volume or your rank.

The public listing doesn't show this field. **Never guess the user's keywords or say they repeat words.** Ask them to paste the field if they want it checked.

---

## Search and Discovery

Source: [App Store search](https://developer.apple.com/app-store/search/).

Apple says search results use:

- **Text relevance:** name, subtitle, keywords, and **primary category**
- **User behavior:** downloads, ratings and reviews, and more

Apple says its search also indexes the secondary category. Choose both categories based on what the app does, not only on competition. The long description isn't on Apple's text relevance list, and Apple says promotional text doesn't affect rank.

- Events, promoted in-app purchases, and custom product pages **can appear** in search. That doesn't prove every word in them is indexed.
- People who have downloaded the app may see an **event card**. Other people see screenshots or a preview.
- Screenshots and previews can appear in search. The exact display depends on the layout and device.
- **App tags** can appear in search and on product pages. They describe the app and lead people to similar apps. Apple says large language models create them from your metadata and other data, and [people review them](https://developer.apple.com/videos/play/wwdc2025/328/). [You can deselect tags](https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-tags/), but removing all of them may affect discoverability. Changing them needs approval. This help page says the default tags use English (US) metadata.
- **Caption text:** Apple doesn't say it uses caption words as ranking keywords. Studies disagree. See [benchmarks.md](benchmarks.md#claims-to-check-or-avoid).

---

## Screenshots

Source: [screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/).

- **1-10 per device size** in `.png`, `.jpg`, or `.jpeg`, without transparency
- [Guideline 2.3.3](https://developer.apple.com/app-store/review/guidelines/): show the app in use, not only a title, login, or splash screen. Text and image overlays are allowed, but they must be accurate.

| Device | Accepted portrait size |
|---|---|
| **iPhone, large Dynamic Island** | 1260 x 2736, 1290 x 2796, or 1320 x 2868 |
| **iPhone, medium Dynamic Island** | 1179 x 2556 or 1206 x 2622 |
| **iPhone, large Face ID** | 1284 x 2778 or 1242 x 2688 |
| **iPad, 13-inch** | 2064 x 2752 or 2048 x 2732 |
| **iPhone Duo** | 1398 x 2034 (outer), 2007 x 2853 (inner) |

For landscape, swap the two numbers. Use the source page for other sizes.

**Check which iPhone size is required.** The top of Apple's page requires at least one **medium Dynamic Island** screenshot. Its detailed table gives different rules. For example, it requires the large Face ID size if large Dynamic Island screenshots aren't provided. Before making a full set, confirm the required size in App Store Connect.

- **iPad:** at least one 13-inch screenshot if the app supports iPad.
- **iPhone Duo:** starting in April 2027, screenshots will be required for apps that use the iOS 27.1 SDK or later. With these screenshots, Apple shows a badge on the product page. Check the page before planning them.
- If your design works at every size, Apple can scale screenshots from the highest required resolution. Smaller sizes can also have their own.

**Mac:** 16:10 at 1280 x 800, 1440 x 900, 2560 x 1600, or 2880 x 1800. **Apple TV:** 1920 x 1080 or 3840 x 2160. **Apple Vision Pro:** 3840 x 2160. **Apple Watch** sizes vary by model.

Apple says one to three screenshots may appear in search when there's no preview, depending on their orientation. Show the app's purpose early and use later screenshots for its main benefits or features. If it supports Dark Mode, consider showing it. This guidance doesn't say what share of people stop at the third screenshot.

---

## App Previews

Source: [preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/). Previews are optional.

- **Up to 3** per supported device size and language. Each is **15-30 seconds** and up to **500 MB**
- **H.264:** 10-12 Mbps, up to 30 frames per second, in `.mov`, `.m4v`, or `.mp4`. Use stereo AAC at 256 kbps and 44.1 or 48 kHz.
- **ProRes 422 HQ:** `.mov`, variable bit rate around 220 Mbps, and up to 30 frames per second. Use stereo PCM or 256 kbps AAC, at 44.1 or 48 kHz.
- Check accepted resolutions on the source page. They may differ from the device's screen.
- Previews on product pages autoplay without sound. Make the first seconds and the poster image clear, with no need for sound.
- [Guideline 2.3.4](https://developer.apple.com/app-store/review/guidelines/): use only screen captures from the app, with the guideline's exception for stickers and iMessage extensions. Narration and text can explain what isn't clear.

Don't add a preview only to improve the score. Make one when movement helps explain the app. Then test it.

---

## Custom Product Pages

Source: [custom product pages](https://developer.apple.com/app-store/custom-product-pages/).

- Up to **70** additional pages on iPhone and iPad, each with its own link
- Change screenshots, promotional text, or previews. A page can open a specific place in the app on iOS or iPadOS 18 or later.
- Assigned keywords can make a page appear in **relevant search results** instead of the default page. Match the keywords to the page. Each keyword combination must be unique to one page.
- Their metadata needs review, even without an app update. Use App Analytics to compare results.

Apple reports an average **2.5 percentage point** increase when developers send people to a custom page, compared with a **1.6%** average conversion rate for default pages. Apple presents this as a 156% increase. It isn't a promise for one app, or proof of what caused the difference for yours. Apple's page doesn't say this figure is for organic search only.

---

## Product Page Tests

Source: [product page optimization](https://developer.apple.com/app-store/product-page-optimization/).

- Up to **3 alternative pages**, compared with your original page
- Test **app icons, screenshots, and app previews**. Use App Analytics to compare results.
- **One test at a time, for up to 90 days.** You can't change a test after it starts.
- New metadata in a treatment needs approval. All alternative **icons must be in the published app binary**. A test without alternative icons doesn't need an app update for review.
- More treatments can take longer to test. Apple estimates the duration and impressions needed. It recommends waiting until at least one treatment has been better or worse with **90% confidence** before applying a treatment or stopping a test.

Treat this as a decision rule, not proof of permanent improvement. If there's little traffic, test one clear idea. Creating, starting, stopping, and applying a test each need approval. Applying a treatment changes the live listing and may end the test.

---

## In-App Events

Sources: [in-app events](https://developer.apple.com/app-store/in-app-events/) and [badges](https://developer.apple.com/help/app-store-connect/reference/in-app-events/in-app-event-badges/).

- Up to **15 approved** events in App Store Connect and **10 published** at once
- Each lasts up to **31 days**. Promotion can start up to **14 days** before the event.
- **Badges:** Challenge, Competition, Live Event, Major Update, New Season, Premiere, and Special Event
- **Event card:** a 16:9 image or video from 1920 x 1080 to 3840 x 2160. **Details page:** a 9:16 image or video from 1080 x 1920 to 2160 x 3840. Video can use 30 or 60 frames per second.
- **Good uses:** challenges, competitions, and special content launches. **Poor uses:** repetitive daily activities, price promotions with nothing new, and general promotion of the app.

Use events for a real event in the app, not only for search. Details, dates, rewards, and access must be accurate. Publishing and submitting need approval.

---

## Ratings and Reviews

Sources: [ratings and reviews](https://developer.apple.com/app-store/ratings-and-reviews/) and the [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/).

- Use Apple's review prompt, shown **up to 3 times in 365 days**. Reaching 3 isn't a goal. Guideline 5.6.1 doesn't allow custom review prompts. Engineers should check the current StoreKit documentation, not an old API name.
- Don't force people to rate or review the app to use it. Paid, incentivized, filtered, and fake feedback can lead to removal from the developer program.
- Ratings are different in each country or region. You can reset the summary rating with a new version, but Apple recommends doing this only rarely. Having few ratings may put people off. A reset needs approval.
- You can reply to all reviews. Keep replies short and useful, without personal information, marketing, or spam. People are notified of replies and can update their review. You can edit your reply, but only the latest version is shown. Draft each reply separately, then get approval to post or edit that reply.

---

## Metadata Guidelines

Use the [full guidelines](https://developer.apple.com/app-store/review/guidelines/), not this short list, for final checks.

| Guideline | Check |
|---|---|
| 2.3.1 | No misleading marketing, false prices, or features the app doesn't have |
| 2.3.2 | Show when featured content needs another purchase |
| 2.3.3 | Show the app in use in screenshots |
| 2.3.4 | Use screen captures from the app in previews |
| 2.3.5 | Choose the category that fits best |
| 2.3.7 | Use a unique name and accurate metadata. No trademarks, popular app names, prices, or irrelevant phrases added to game the system |
| 2.3.8 | Make metadata suitable for everyone, including a 4+ rating for icons and images |
| 2.3.10 | No names or images of other mobile platforms, unless approved interactive features need them |
| 2.3.12 | Describe significant changes in What's New |
| 2.3.13 | Make event metadata accurate and about the event |
| 3.2.2 | Don't force people to rate or review the app to access it |
| 5.6.1, 5.6.3 | Use the official review prompt. Don't manipulate reviews, search, charts, or other parts of the App Store |

Apple's review makes the final decision. This list can't predict it.
