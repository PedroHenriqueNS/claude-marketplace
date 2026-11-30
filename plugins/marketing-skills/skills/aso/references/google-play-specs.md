# Google Play: Specs and Guidance

Checked on 2026-11-30 with the Google pages linked below. Play Console decides what each account can use. Check the linked page before creating or submitting anything.

**In this file:** "required" or "policy" means Google requires it. "Google recommends" means it's advice, not a ranking promise. Everything else is our advice.

---

## Listing Text

Source: [store listing fields](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en), [metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en), and [preview assets](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en).

| Field | Limit | Guidance |
|---|---:|---|
| App title | 30 characters | Make it accurate and unique. Google suggests avoiding common terms. |
| Short description | 80 characters | Explain the main purpose simply. It can appear outside the listing. |
| Full description | 4,000 characters | Focus on the user and what they get. Put the most important information near the top. |

Full-width and half-width characters both count. The pages checked don't give a developer name limit, so use the limit shown in the form.

**Policy:**

- Listing text and images can't be misleading, irrelevant, excessive, badly formatted, or inappropriate.
- Don't use anonymous or unattributed testimonials in the app description.
- In the **title, icon, and developer name:** no emojis, emoticons, or repeated special characters. Avoid all caps unless it's part of the brand name. Don't suggest store ranking, price, promotion, or a Google Play program.
- Google warns that repeated or irrelevant keywords in the title or descriptions can harm the user experience and lead to suspension. Lists of unrelated words are a common violation.

**Google recommends:**

- For the short description, avoid ranking, award, testimonial, price, and promotional language. Avoid claims that quickly go out of date.
- Follow the content guidance on calls to action. For screenshots and videos, it says not to use phrases such as "Download now". Check the rules for each asset.

**There's no official keyword density target.** Use the words people need to understand the app, and write the description to be useful.

---

## Screenshots

Source: [preview asset requirements](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en).

**To publish:** at least **2 screenshots** across device types. You can add **up to 8** for each supported type.

| Device | Requirement or guidance |
|---|---|
| **General** | JPEG or 24-bit PNG without alpha. For phones, up to 8 MB each. Each side 320-3,840 px. On phones and standard tablets, the long side can't be more than 2.3 times the short side. |
| **Phones** | Google recommends 2-8 screenshots, in 9:16 portrait, 16:9 landscape, or both |
| **Tablets and Chromebooks** | For this asset set, Google recommends at least 4 screenshots of the app in use. The large-screen guidance lists 1,080-7,680 px, with 9:16 or 16:9. Check the form for the limit that applies to your device. |
| **Wear OS apps** | At least 1 current screenshot, 1:1, at least 384 x 384 px. Show only the interface, with no device frame. |
| **Android TV** | At least 1 TV screenshot and a TV banner before publishing |
| **Foldables, cars, and XR** | Rules vary by format and app type. Follow the current page and form. |

**To be eligible for recommendations in placements with large screenshots:**

- **Apps:** at least **4**, with at least 1,080 px resolution: at least 1920 x 1080 for 16:9, or 1080 x 1920 for 9:16
- **Games:** at least **3** in one of those orientations and sizes. They must show the in-game experience.

This makes a placement possible. It doesn't promise it, or a better search rank.

Google also recommends:

- Show the real interface, especially in the first 3 screenshots. You can use one design across several images.
- Add short text only if it helps explain the app. It should take up at most 20% of the image. Make sure it's readable at phone size, and localize it.
- Don't use ranking, award, testimonial, price, or promotional claims, calls to action, or time-sensitive text that will soon be out of date.
- Add useful **alt text** to each image. This improves accessibility. Don't fill it with keywords.

---

## Icon, Feature Graphic, and Video

Source: [preview asset requirements](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en).

| Asset | Requirements |
|---|---|
| **Icon** | 512 x 512 px, 32-bit PNG with alpha, up to 1,024 KB. Follow the icon design rules. No text or badges that mislead, or suggest a ranking, price, or Play category. |
| **Feature graphic** | **Required to publish.** Exactly 1024 x 500 px, JPEG or 24-bit PNG without alpha. Keep key parts away from the edges that may be cropped. |
| **Preview video** | Optional in this guide. A YouTube video link, not a playlist or channel. Public or unlisted, embeddable, not age-restricted, and without ads. Copyrighted content can still cause ads. |

A preview video may autoplay without sound for up to **30 seconds**. It depends on the device, settings, connection, and placement. Otherwise, people see a play button over the feature graphic. Show the main use early, make it clear without sound, and add captions. A tap-to-play rate doesn't show how many people saw it autoplay. A view doesn't prove more installs.

---

## Store Listing Tests

Source: [store listing experiments](https://support.google.com/googleplay/android-developer/answer/12053285?hl=en).

- **Number of tests:** one default graphics test **or** up to five localized tests at the same time.
- **Default graphics:** icon, feature graphic, and screenshots in the default language. If any graphic is localized, people using that language aren't included.
- **Localized:** icon, feature graphic, screenshots, or descriptions, in up to five languages. The page doesn't list titles or preview videos.
- **Variants:** up to **2**, plus the current listing.
- **Result:** choose a target metric: unique user clicks to install, open, or pre-register. This isn't retention. Check quality and retention separately.
- **Duration:** Play Console estimates the time and data needed. If it says more data is needed, keep waiting. There's no universal seven-day rule in the guidance. A full week can still cover weekday and weekend differences.
- **One asset at a time** helps explain the result. Decide the metric, smallest useful difference, and confidence level before you start.

Creating, applying, or stopping a test needs approval. Show the affected language, traffic share, assets, metric, stop rule, and how to restore the current version.

---

## Custom Store Listings

Source: [custom store listings](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en).

- Up to **50 store listings**, according to Play Console Help. Use your console's number if it differs.
- You can change the name, icon, descriptions, and graphics. Contact details, privacy policy, and category stay the same.
- **Ways to target:** country, pre-registration, search keywords, a unique link, a Google Ads campaign, and audiences. **Lapsed** means someone hasn't opened the app for 28 days. **Churned** means they uninstalled it. Other options include non-buyers and one-time or repeat buyers.
- For keyword listings, choose from the available keywords, or search for others. Look at spelling variations and translations before including them.
- Play Console may offer descriptions generated with Gemini. Check their accuracy, policy, language, and claims. Don't publish them automatically.

Don't make a near-copy for every keyword. Use a separate listing when people need a really different message or page.

---

## Promotional Content

Source: [promotional content guide](https://support.google.com/googleplay/android-developer/answer/12932541?hl=en). Not every account can use it.

- Promotions include offers, time-limited events, and major updates. Check the current categories and quality rules.
- The setup guide gives a general maximum of **four weeks**. The FAQ says time-limited events must end **within 30 days** of their start. Check the limit for that event in Play Console. Major updates run for **28 days**. Pre-registration announcements run for **one week**.
- Google recommends submitting at least **4 days** before the start. If you **request featuring, submit at least 14 days before.** A request doesn't guarantee featuring. Some events have a preview period of up to 14 days, but offers don't.
- Featuring requests have quarterly limits that depend on the account and audience. Use Play Console's current number.

Publish only useful events with accurate dates, rewards, and product content. Don't copy Google's average results into a forecast for one app.

---

## Android Vitals

Source: [Android vitals](https://developer.android.com/topic/performance/vitals).

Google calls these **bad behavior thresholds**. They apply only if the metric applies to the app:

| Core vital | Overall | Per phone model | Per watch model |
|---|---:|---:|---:|
| User-perceived crash rate | **1.09%** | **8%** | **4%** |
| User-perceived ANR rate | **0.47%** | **8%** | **5%** |
| Excessive partial wake locks | **5%** | - | - |
| Excessive battery use, watch face apps | **1%** | - | **1%** |

- Going over a bad behavior threshold **may** reduce visibility. Google may also show a warning on the listing. It doesn't cause a fixed drop in rank.
- Play uses the **last 28 days**. It checks daily, using a 28-day average, to decide when a warning ends. A store listing warning may end sooner.
- **Memory use and bitmap memory** are also core vitals for mobile apps. Their limits depend on the app, its state, and device memory. These and code optimization may affect visibility **starting in February 2027**. Check the guide and Console before advising on a fix.

Check the affected devices, Android versions, app version, and number of users. Give engineers the relevant reports, without personal or secret data.

---

## Search and Discovery

Google describes how it helps people find apps in [Get discovered on Google Play search](https://support.google.com/googleplay/android-developer/answer/4448378?hl=en) and [App Discovery and Ranking](https://support.google.com/googleplay/android-developer/answer/9958766?hl=en):

- Listing text helps people discover the app. The title, description, category, and graphics help Google understand it. Other app details and user feedback do too.
- What matters depends on where people look and on the query, device, and user. Search results depend heavily on relevance. Top Charts depend heavily on popularity.
- Other main factors are app quality, user experience, editorial choices, and ads.
- Feedback such as ratings, reviews, and engagement also helps Google understand apps.
- Google recommends SEO best practices in the description, but not keyword spam. Professional translations can lead to better search results.

**Not stated:** field weights, an ideal keyword density, a fixed effect from each install or update, or ranking based on caption text. Don't say regular updates improve rank unless your own data supports it. Update when it improves the app or listing.

---

## Ratings and Reviews

- The [in-app review guide](https://developer.android.com/guide/playcore/in-app-review) says not to ask any question before or during the prompt. That includes "Do you like the app?" and "Would you rate this app 5 stars?". Don't change how the review card looks.
- Google controls the quota and can change it. Don't open the prompt from a button, because it may not appear. A button can open the app's Play listing instead.
- [Policy](https://support.google.com/googleplay/android-developer/answer/9898684?hl=en) bans manipulating ratings, reviews, and installs, including incentives, forced pop-ups, and fake reviews.
- Read recent reviews by version, device, country, and language. Use private support to handle personal details. Draft an honest public reply, then get approval for that reply.
