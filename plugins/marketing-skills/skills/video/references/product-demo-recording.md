# Scripted Product Demo Recording

Use this for a web-app demo you need to record again after each release. Browser automation runs a fixed flow and records it, with captions and a visible cursor. Narration is optional.

*Adapted from the klepfish contribution to [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills). This version doesn't include or use its scripts.*

## Choose the Format

| Need | Format |
|---|---|
| A flow you re-record after releases | Scripted recording (this guide) |
| A walkthrough where personality matters | Live screen recording |
| A launch video with motion design | Programmatic video over real screen captures |
| A demo for one prospect | Live recording or an interactive demo |

For a one-off that a person can record quickly, a live recording is simpler.

## Before Recording

1. **Confirm the audience, product, and scenes.** Write one caption per scene.
2. **Use a local or dedicated test environment.** Never record or reset production. Confirm the app, API, and database hosts before running anything.
3. **Use a disposable test account and fictional data.** Keep its credentials in environment variables, never in chat, scripts, URLs, or the recording. Don't bypass a login, CAPTCHA, or access control.
4. **Block real side effects.** Use test services, and confirm that the flow can't send messages, charge money, or change real records.
5. **Check the tools.** This method needs Playwright with a browser and ffmpeg. If any are missing, use a live recording or ask the user to set them up from the official documentation. Don't install anything yourself.
6. **Get the brand assets** from the user or the brand file.

Click through the flow by hand first. The page must load, and the session must last from scene to scene.

## Record

### 1. Set Up the Page

- Use the same viewport and recording size, with a layout made for the target aspect ratio.
- Add the caption bar, optional step number, and visible cursor on each page.
- Use `http://localhost` or a trusted local HTTPS certificate. Keep cookie protections and certificate checks on.
- If the content security policy blocks the overlay, add captions and the cursor in editing. Playwright's `bypassCSP` is only for an isolated local test context, with the user's approval. Never change the app's own policy for a video.

### 2. Script Each Scene

A step helper should show the caption, log its start time, run the action, and save a screenshot if it fails. Check failure screenshots for private data before sharing them.

- Keep captions short, and leave enough time to read them.
- Wait for a specific page state or element instead of a fixed delay.
- Move the visible cursor before each click or field entry.
- Don't let captions cover the active element.
- Never show a password, token, real customer record, or notification.

Give each scene the timing it needs:

| Mode | Order | Use for |
|---|---|---|
| **Before** (default) | Caption and narration, then the action | A click that changes the page |
| **During** | Both together; wait for both to finish | Filling a field or opening a menu |
| **After** | Action, then caption and narration | Explaining the result |

If a click changes the page too early, the narration describes a screen that's already gone.

### 3. Keep Runs Repeatable

Use the same starting data each time. If you need a reset:

- Show the user exactly what it deletes or changes, and get approval for that reset.
- Limit it to disposable records created for this demo. Check the database host first, and stop if it isn't the approved test host.
- Give the child process only the test values it needs. The shell may hold production credentials, so don't pass on its whole environment.
- Pass arguments as an array, not as a shell command built from text.

Afterwards, check that no recording-only settings remain in the app or its code.

### 4. Edit and Export

- Trim the blank opening frames, but keep the first caption.
- Add a title card if it helps, and check that it works as a thumbnail.
- You can crop out the local address. Don't add a fake address bar: it could suggest that a local or unreleased page is live.
- Add closed captions or a transcript, and export for the target platform.

## Optional Narration

1. Base the narration on the approved captions.
2. Get approval before sending unreleased text to a text-to-speech provider. Get documented consent for a cloned voice, and follow the provider's rules on disclosing AI voices.
3. Keep the API key in an environment variable. If a key is pasted into chat, don't use it: ask the user to replace it. Without a key, make a silent version.
4. Measure each audio clip and use its real length to time the scene. Don't let clips overlap.
5. Listen to the finished video from start to finish.

## Before Delivery

- [ ] The environment, account, and all data are for testing only
- [ ] Every label, action, and claim matches the product; edited or unreleased screens are labeled
- [ ] No secrets, personal data, private tabs, or notifications appear
- [ ] Each page loaded, and the session stayed active
- [ ] The cursor is clear, and captions don't cover what it's doing
- [ ] Captions and narration match the action
- [ ] All frames, the crop, and the thumbnail were checked at the target size
- [ ] Recording-only settings are gone

Give the user the video and a one-line summary. Publish or share it only with their approval for that exact file and destination.
