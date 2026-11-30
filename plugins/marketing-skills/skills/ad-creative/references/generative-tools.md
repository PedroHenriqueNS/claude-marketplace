# Generative AI Tools for Ad Creative

Reference for using AI image generators, video generators, and code-based video tools to produce ad visuals at scale.

## Contents

- When to Use Generative Tools
- Image Generation
- Video Generation
- Voice & Audio Generation
- Code-Based Video
- Choosing the Right Tool
- Platform-Specific Image Specs

Parts marked "Checked 2026-11-30" were checked at the linked source on that date. The rest wasn't. Models, limits, and prices change often, so check the vendor's page before you build on a model or quote a price.

---

## When to Use Generative Tools

| Need | Tool Category | Best Fit |
|------|---------------|----------|
| Static ad images (banners, social) | Image generation | GPT Image, Nano Banana Pro, Flux, Ideogram |
| Ad images with text overlays | Image generation (text-capable) | Ideogram, Nano Banana Pro |
| Short video ads (6-30 sec) | Video generation | Veo, Kling, Runway, Seedance |
| Video ads with voiceover | Video gen + voice | Veo (native), or Runway + ElevenLabs |
| Voiceover tracks for ads | Voice generation | ElevenLabs, Cartesia, Fish Audio |
| Multi-language ad versions | Voice generation | ElevenLabs, Cartesia |
| Brand voice cloning | Voice generation | ElevenLabs, Resemble AI |
| Product mockups and variations | Image generation + references | Flux (multi-image reference) |
| Templated video ads at scale | Code-based video | Remotion, Hyperframes |
| Personalized video (name, data) | Code-based video | Remotion, Hyperframes |
| Brand-consistent variations | Image gen + style refs | Flux, Ideogram, Nano Banana Pro |

---

## Image Generation

### Nano Banana (Gemini)

Google DeepMind's image generation models, available through the Gemini API.

**Best for:** High-quality ad images, product visuals, text rendering
**API:** Gemini API (Google AI Studio, Vertex AI)
**Pricing:** Varies by model and resolution. See [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
**Models:** `gemini-nano-banana-2.1` (the main fast model), `gemini-3-pro-image` (Nano Banana Pro, for complex professional assets), and `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite). At 1K, Lite and 2.1 cost the same per output image: $0.0336 standard or $0.0168 batch. Lite's input and text/thinking tokens cost less. Checked 2026-11-30 at the pricing link above

**Strengths:**
- Strong text rendering in images (logos, headlines)
- Native image editing (modify existing images with prompts)
- Available through the same Gemini API used for text generation
- Supports both generation and editing in one model
- Up to 14 reference images in some models; check the model's limits

**Ad creative use cases:**
- Generate social media ad images from text descriptions
- Create product mockup variations
- Edit existing ad images (swap backgrounds, change colors)
- Generate images with headline text baked in

**API example:**
```bash
# Using the Gemini API for image generation
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-2.1",
    "input": [{"type": "text", "text": "Create a clean, modern social media ad image for a project management tool. Show a laptop with a kanban board interface. Bright, professional, 16:9 ratio."}]
  }'
```

**Model lifetime:** Google lists `gemini-2.5-flash-image` for shutdown on 2027-03-15, with `gemini-3.1-flash-lite-image` as its replacement. Check the [deprecations page](https://ai.google.dev/gemini-api/docs/deprecations) before building on any model.

**Docs:** [Gemini Image Generation](https://ai.google.dev/gemini-api/docs/image-generation)

---

### Flux (Black Forest Labs)

Image generation models, some with open weights, available through BFL's own API and third-party hosts.

**Best for:** Photorealistic images, brand-consistent variations, multi-reference generation
**API:** Replicate, BFL API, fal.ai
**Pricing:** FLUX 3 Image is priced per image by resolution. FLUX.2 pricing varies by model and resolution. See [BFL pricing](https://bfl.ai/pricing)

**Models** (checked 2026-11-30):
| Model | Best for |
|-------|----------|
| FLUX 3 Image | Generation, with output up to 4K |
| FLUX 3 Image Klein | Editing, with up to 10 references; compact, with open weights |
| FLUX.2 [klein] 4B | Real-time, high volume |
| FLUX.2 [klein] 9B | Balance of quality and speed |
| FLUX.2 [pro] | Production workflows, fast turnaround |
| FLUX.2 [max] | Highest quality |
| FLUX.2 [flex] | Fine control, typography |
| FLUX.2 [dev] | Local, non-commercial use only; no hosted API. **Don't use it for ads without a commercial license** |

The FLUX.2 "Best for" notes come from [BFL's docs](https://docs.bfl.ai/quick_start/pricing).

Read the license for any open-weights model before using it commercially.

**Strengths:**
- Multi-image reference for consistent identity across ads (limits vary by model)
- Product consistency — same product in different contexts
- Style transfer from reference images
- Open-weights models for self-hosting, each with its own license

**Ad creative use cases:**
- Generate 50+ ad variations with consistent product/person identity
- Create product-in-context images (your SaaS on different devices)
- Style-match to existing brand assets using reference images
- Rapid A/B test image variations

**Docs:** [BFL API](https://docs.bfl.ai/), [Replicate Flux](https://replicate.com/black-forest-labs/flux-2-pro)

---

### Ideogram

Specialized in typography and text rendering within images.

**Best for:** Ad banners with text, branded graphics, social ad images with headlines
**API:** Ideogram API, Runware
**Pricing:** See [Ideogram pricing](https://ideogram.ai/pricing)
**Models:** The API lists Ideogram 4.5 and 4.0. Checked 2026-11-30 in the [API overview](https://developer.ideogram.ai/ideogram-api/api-overview)

**Strengths:**
- Strong text rendering
- Edits guided by up to four reference images, with a mask to limit the change
- Strong at logos and branded typography

**Ad creative use cases:**
- Generate ad banners with headline text directly in the image
- Create social media graphics with branded text overlays
- Produce multiple design variations with consistent typography
- Generate promotional materials without needing a designer for each iteration

**Docs:** [Ideogram API](https://developer.ideogram.ai/), [Ideogram](https://ideogram.ai/)

---

### Other Image Tools

| Tool | Best For | API Status | Notes |
|------|----------|------------|-------|
| **GPT Image** (OpenAI) | General image generation | Official API | OpenAI shut down DALL-E 2 and 3 on 2026-05-12. Check its [deprecations page](https://developers.openai.com/api/docs/deprecations) for current replacements |
| **Recraft** | Vector (SVG) graphics and illustration | Official API | Use a `_vector` model for SVG. See the [API guide](https://www.recraft.ai/docs/api-reference/getting-started) |
| **Midjourney** | Artistic, high-aesthetic images | No official public API | Discord-based; unofficial APIs exist but risk bans |
| **Stable Diffusion** | Self-hosted, customizable | Open source | Best for teams with GPU infrastructure |

---

## Video Generation

### Google Veo

Google DeepMind's video generation model, available through Google Cloud and some third-party APIs.

**Best for:** High-quality video ads with native audio, vertical video for social
**API:** Google Cloud (Gemini Enterprise Agent Platform); also hosted by Runway and others. The Veo 3.1 preview models in the Gemini API shut down on 2026-10-22. Google points Gemini API users to Gemini Omni Flash (`gemini-omni-1.2-flash`), which makes 3-15 second videos with audio
**Pricing:** Through [Runway's API](https://docs.dev.runwayml.com/guides/pricing/), with audio: $0.15/sec (Veo 3.1 Fast) or $0.40/sec (Veo 3.1). Checked 2026-11-30; other hosts may charge differently

**Capabilities:**
- Clips of 4, 6, or 8 seconds; join several for longer ads
- Native audio generation (dialogue, sound effects, ambient)
- Vertical 9:16 output for Stories/Reels/Shorts
- 720p, 1080p, or 4K output on Veo 3.1 (`veo-3.1-generate-001`); other Veo models differ
- Text-to-video and image-to-video

**Ad creative use cases:**
- Generate shots for short video ads from text descriptions, then join them into 15-30 sec ads
- Create vertical video ads for TikTok, Reels, Shorts
- Produce product demos with voiceover
- Generate multiple video variations from the same prompt with different styles

**Docs:** [Veo 3.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate), [Gemini API video](https://ai.google.dev/gemini-api/docs/video)

---

### Kling (Kuaishou)

Video generation with simultaneous audio-visual generation and camera controls.

**Best for:** Cinematic video ads, longer-form content, audio-synced video
**API:** Kling API (official); fal.ai, PiAPI, Runway. Confirm that the host has this version
**Pricing:** Varies by provider, model, resolution, and inputs; check the provider you use

**Capabilities:**
- Kling 4.0: 3-30 seconds at 720p or 1080p, with audio included
- Kling 3.0 Standard and Pro: 3-15 seconds, with optional audio
- These limits come from [Runway's model list](https://docs.dev.runwayml.com/guides/models/), checked 2026-11-30; other hosts may differ
- Text-to-video and image-to-video
- Motion and camera controls

**Ad creative use cases:**
- Product explainers with longer single clips
- Cinematic brand videos with synchronized audio
- Animate product images into video ads

**Docs:** [Kling AI Developer](https://klingai.com/global/dev/model/video)

---

### Runway

Video generation and editing platform with strong controllability.

**Best for:** Controlled video generation, style-consistent content, editing existing footage
**API:** Runway API, which also hosts Veo, Kling, Seedance, and other models
**Pricing:** $0.01 per credit, with credits per second set by model. See [API pricing](https://docs.dev.runwayml.com/guides/pricing/), checked 2026-11-30

**Capabilities:**
- Gen-4.5: text-to-video and image-to-video
- Gen-4 Turbo: image-to-video
- Aleph 2.0: edits existing video, with keyframe control
- Models and features change, so check the [model list](https://docs.dev.runwayml.com/guides/models/)

**Ad creative use cases:**
- Generate video ads from an approved product image
- Style-transfer existing footage to match brand aesthetics
- Extend or remix existing video content

**Docs:** [Runway API](https://docs.dev.runwayml.com/)

---

### Seedance (ByteDance)

ByteDance's video generation model with simultaneous audio-visual generation and multimodal inputs.

**Best for:** Multimodal references and clips up to 30 seconds
**API:** BytePlus (official); fal.ai, Replicate, Runway, WaveSpeedAI. Confirm that the host has this version
**Pricing:** [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/), per second of output: 2.5 is $0.30 (720p), $0.68 (1080p), or $1.10 (4K); 2.5 Flash is $0.20 (720p). Input video costs extra, and each generation has a minimum charge ($0.80, or $0.52 for Flash). Checked 2026-11-30; other hosts may charge differently

**Capabilities:**
- Seedance 2.5: 4-30 seconds at up to 4K, with image, video, and audio references ([Runway's model list](https://docs.dev.runwayml.com/guides/models/), checked 2026-11-30; other hosts may differ)
- Seedance 2.5 Flash: a lower-cost option, up to 720p
- Text-to-video, image-to-video, and video-to-video

**Ad creative use cases:**
- Variations that need several references
- Video ads with synchronized voiceover and sound effects in one pass
- Multi-reference generation (feed product images, brand assets, style references)
- Rapid iteration on video ad concepts

**Docs:** [Seedance](https://seed.bytedance.com/en/seedance2_5)

---

### Higgsfield

Full-stack video creation platform with cinematic camera controls.

**Best for:** Social video ads, cinematic style, mobile-first content
**Platform:** [higgsfield.ai](https://higgsfield.ai/)

**Capabilities:**
- 50+ professional camera movements (zooms, pans, FPV drone shots)
- Image-to-video animation
- Built-in editing, transitions, and keyframing
- All-in-one workflow: image gen, animation, editing

**Ad creative use cases:**
- Social media video ads with cinematic feel
- Animate product images into dynamic video
- Create multiple video variations with different camera styles
- Quick-turn video content for social campaigns

---

### Video Tool Comparison

Kling, Seedance, and Runway rows come from Runway's [model list](https://docs.dev.runwayml.com/guides/models/) and [pricing](https://docs.dev.runwayml.com/guides/pricing/) pages; the Veo row comes from Google's and Runway's pages. All were checked 2026-11-30. Higgsfield wasn't checked.

| Tool | Clip length | Audio | Resolution | API | Best For |
|------|-------------|-------|------------|-----|----------|
| **Veo 3.1** | 4, 6, or 8 sec | Supported | Up to 4K | Google Cloud + third-party | Short vertical clips with audio |
| **Kling 4.0** | 3-30 sec | Always included | 720p/1080p | Kling + third-party | Longer single clips with audio |
| **Runway Gen-4.5** | See docs | Check the docs | See docs | Official | Text- and image-led clips |
| **Seedance 2.5** | 4-30 sec | Supported; check the setting | Up to 4K | Official + third-party | Mixed references |
| **Higgsfield** | See site | See site | See site | See site | Camera-led social clips |

---

## Voice & Audio Generation

For layering realistic voiceovers onto video ads, adding narration to product demos, or generating audio for code-rendered videos. These tools turn ad scripts into natural-sounding voice tracks.

### When to Use Voice Tools

Many video generators (Veo, Kling, Seedance) now include native audio. Use standalone voice tools when you need:

- **Voiceover on silent video** — Remotion and Hyperframes videos need a voice track if you want narration. So do clips made with audio off, such as silent Veo 3.1 Fast. Check the audio setting or docs for Seedance 2.5 and Gen-4.5
- **Brand voice consistency** — Clone a specific voice for all ads
- **Multi-language versions** — Same ad script in 20+ languages
- **Script iteration** — Re-record voiceover without reshooting video
- **Precise control** — Exact timing, emotion, and pacing

---

**Before using an AI voice:** get the speaker's documented consent to clone their voice for this use. Disclose AI audio where the provider, platform, or law requires it. OpenAI's [text-to-speech guide](https://developers.openai.com/api/docs/guides/text-to-speech), for example, requires telling listeners clearly that its voices are AI-generated.

### ElevenLabs

Voice generation and voice cloning.

**Best for:** Most natural-sounding voiceovers, brand voice cloning, multilingual
**API:** REST API with streaming support
**Pricing:** See [ElevenLabs pricing](https://elevenlabs.io/pricing)
**Models:** `eleven_v4` for expressive, high-quality speech, `eleven_v4_turbo` for low latency, and `eleven_multilingual_v2`. See the [model list](https://elevenlabs.io/docs/overview/models), checked 2026-11-30

**Capabilities:**
- 90+ languages on the v4 models; 29 on Multilingual v2
- Voice cloning from short audio clips (instant) or longer recordings (professional)
- Emotion and style control
- Streaming for real-time generation
- Voice library with hundreds of pre-built voices

**Ad creative use cases:**
- Generate voiceover tracks for video ads
- Clone your brand spokesperson's voice for all ad variations
- Produce the same ad in 10+ languages from one script
- A/B test different voice styles (authoritative vs. friendly vs. urgent)

**API example:**
```bash
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Stop wasting hours on manual reporting. Try DataFlow free for 14 days.",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
  }' --output voiceover.mp3
```

**Docs:** [ElevenLabs API](https://elevenlabs.io/docs/api-reference/text-to-speech)

---

### OpenAI TTS

Text-to-speech in the OpenAI API. **Check the shutdown dates before building on it:** `tts-1`, `tts-1-hd`, and `gpt-4o-mini-tts` shut down on 2027-01-06. OpenAI lists `gpt-realtime-2.1-mini` as the replacement ([deprecations](https://developers.openai.com/api/docs/deprecations), checked 2026-11-30).

**Best for:** Existing use only: plan the move before 2027-01-06. For new work, test OpenAI's listed replacement or another provider
**API:** OpenAI API (same SDK as GPT models)
**Pricing:** See [OpenAI pricing](https://platform.openai.com/docs/pricing)

**Capabilities:**
- 13 built-in voices on the speech endpoint (fewer on `tts-1` and `tts-1-hd`)
- Custom voices for eligible accounts, created from a consent recording and an audio sample
- Multiple languages
- Real-time streaming
- Simple API — same SDK you already use for GPT

**Ad creative use cases:**
- Existing draft or narration workflows, until you move them
- Comparing current output with a replacement before 2027-01-06

**Docs:** [OpenAI TTS](https://platform.openai.com/docs/guides/text-to-speech)

---

### Cartesia Sonic

Ultra-low latency voice generation built for real-time applications.

**Best for:** Real-time and multilingual voice, laughter, and emotional delivery
**API:** REST + WebSocket streaming
**Pricing:** See [Cartesia pricing](https://www.cartesia.ai/pricing)

**Capabilities:**
- `sonic-3.6`: 44 languages (checked 2026-11-30)
- Instant and professional voice cloning
- `[laughter]` tag, plus emotion controls (beta, English only). Cartesia's [controls page](https://docs.cartesia.ai/build-with-cartesia/capability-guides/volume-speed-emotion) covers "Sonic" without listing versions, so test them on 3.6 (checked 2026-11-30)
- Streaming API for real-time generation

**Ad creative use cases:**
- Real-time ad preview during creative iteration
- Interactive demo videos with dynamic narration
- Ads that need laughter or emotional reactions (use English for the emotion controls)
- Multilingual voiceovers in a consented brand voice

**Docs:** [Cartesia Sonic](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest)

---

### Voicebox (Open Source)

Free, local-first voice studio with nine text-to-speech engines, including Qwen3-TTS, Chatterbox, and Kokoro. Checked 2026-11-30 in the [project README](https://github.com/jamiepine/voicebox).

**Best for:** Free voice cloning, local/private generation, zero-cost batch production
**API:** Local REST API at `http://127.0.0.1:17493`
**Pricing:** Free app (MIT license). Each engine's model has its own license, and OmniVoice's is non-commercial, so check it before using the audio in an ad.
**Stack:** Tauri (Rust) + React + FastAPI (Python)

**Capabilities:**
- Voice cloning from short audio samples
- 23 languages across its engines; support varies by engine
- Multi-track timeline editor for composing conversations
- 4-5x faster inference on Apple Silicon via MLX Metal acceleration
- Local REST API for programmatic generation
- No cloud dependency — all processing on-device

**Ad creative use cases:**
- Free voice cloning for brand spokesperson across all ad variations
- Batch generate voiceovers without per-character costs
- Private/local generation when ad content is sensitive or pre-launch
- Prototype voice variations before committing to a paid service

**API example:**
```bash
curl -X POST http://127.0.0.1:17493/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "Stop wasting hours on manual reporting.", "profile_id": "abc123", "language": "en"}'
```

**Install:** The user installs it, following the [project's own instructions](https://github.com/jamiepine/voicebox).

**Docs:** [GitHub](https://github.com/jamiepine/voicebox)

---

### Other Voice Tools

| Tool | Best For | Differentiator | API |
|------|----------|---------------|-----|
| **PlayHT** | Large voice library, low latency | Check whether it still works; search results say it shut down | [play.ht](https://play.ht/) |
| **Resemble AI** | Enterprise voice cloning | On-premise deployment, real-time speech-to-speech | [resemble.ai](https://www.resemble.ai/) |
| **WellSaid Labs** | Ethical, commercial-safe voices | Voices from compensated actors, safe for commercial use | [wellsaid.io](https://www.wellsaid.io/) |
| **Fish Audio** | Voice cloning, expressive delivery | Instant and professional cloning; [emotion tags](https://docs.fish.audio/developer-guide/core-features/emotions), `[laughing]`, `[sighing]`. Test the model and language (checked 2026-11-30) | [fish.audio](https://fish.audio/) |
| **Murf AI** | Non-technical teams | Browser-based studio, 200+ voices | [murf.ai](https://murf.ai/) |
| **Google Cloud TTS** | Google ecosystem, scale | 220+ voices, 40+ languages, enterprise SLAs | [Google TTS](https://cloud.google.com/text-to-speech) |
| **Amazon Polly** | AWS ecosystem, cost | Neural voices, SSML control, cheap at volume | [Amazon Polly](https://aws.amazon.com/polly/) |

---

### Voice Tool Comparison

Checked 2026-11-30, except where marked. Test the same short script in two or three tools and judge by ear. Check each vendor's current price.

| Tool | Cloning | Languages | Laughter / emotion | Runs |
|------|---------|-----------|--------------------|------|
| **ElevenLabs** | Instant + professional | 90+ on v4 | Expressive v4 models; test delivery | Cloud |
| **OpenAI TTS** | Custom voices, if eligible | See guide | See guide | Cloud; existing use only |
| **Cartesia Sonic 3.6** | Instant + professional | 44 | `[laughter]`; emotion in English (beta). Test on 3.6 | Cloud |
| **Fish Audio** | Instant + professional | See docs | Emotion tags, `[laughing]`, `[sighing]` | Cloud |
| **WellSaid** (not checked) | Actor voices | See site | See site | Cloud |
| **Voicebox** | Yes | 23 across engines | `[laugh]`, `[sigh]` with Chatterbox Turbo | Your machine |

### Choosing a Voice Tool

```
Need voiceover for ads?
├── Need to clone a specific brand voice (with consent)?
│   ├── Cloud → ElevenLabs, Cartesia, Fish Audio
│   └── Enterprise/on-premise → Resemble AI
├── Need multilingual (same ad, many languages)?
│   └── ElevenLabs (90+ on v4), Cartesia (44)
├── Need laughter or emotion?
│   └── Cartesia, Fish Audio, ElevenLabs v4; test the model and language
├── Need free / open source / local?
│   └── Voicebox (check the engine's license)
├── Already using the OpenAI API?
│   └── Existing use only: plan the move before 2027-01-06. For new work, test OpenAI's listed replacement or another provider
├── Need licensed actor voices?
│   └── WellSaid Labs (check its terms)
└── Need real-time/interactive?
    └── Cartesia Sonic, ElevenLabs v4 Turbo
```

### Workflow: Voice + Video

```
1. Write ad script (use ad-creative skill for copy)
2. Generate voiceover with ElevenLabs, Cartesia, or Fish Audio
3. Generate or render video:
   a. Remotion, Hyperframes, or a clip without audio → layer voice track
   b. Or use Veo, Kling 4.0, or Seedance with audio on; add VO only if the generated speech doesn't work
4. Combine with ffmpeg if layering separately:
   ffmpeg -i video.mp4 -i voiceover.mp3 -c:v copy -c:a aac output.mp4
5. Generate variations (different scripts, voices, or languages)
```

---

## Code-Based Video

For templated, data-driven video ads, render the video from code. Two options are **Remotion** (React) and **Hyperframes** (HTML). Unlike AI video generators, both can render repeatable, on-brand video from templates and data. The **video** skill covers how to choose.

**Best for:** Templated ad variations, personalized video, brand-consistent production
**Remotion:** Source-available. Free, including for commercial videos, for individuals, for-profit organizations with up to 3 employees, and non-profits. Other for-profit organizations need a company license for commercial use ([license](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md), checked 2026-11-30)
**Hyperframes:** Apache 2.0 ([README](https://github.com/heygen-com/hyperframes), checked 2026-11-30)

### Why Code-Based Video for Ads

| AI Video Generators | Code-based video |
|---------------------|------------------|
| Unique output each time | Deterministic, pixel-perfect |
| Prompt-based, less control | Full code control over every frame |
| Hard to match brand exactly | Exact brand colors, fonts, spacing |
| One-at-a-time generation | Batch render hundreds from data |
| No dynamic data insertion | Personalize with names, prices, stats |

### Ad Creative Use Cases

**1. Dynamic product ads**
Feed a JSON array of products and render a unique video ad for each. This example uses Remotion:
```tsx
// Simplified Remotion component for product ads
export const ProductAd: React.FC<{
  productName: string;
  price: string;
  imageUrl: string;
  tagline: string;
}> = ({productName, price, imageUrl, tagline}) => {
  return (
    <AbsoluteFill style={{backgroundColor: '#fff'}}>
      <Img src={imageUrl} style={{width: 400, height: 400}} />
      <h1>{productName}</h1>
      <p>{tagline}</p>
      <div className="price">{price}</div>
      <div className="cta">Shop Now</div>
    </AbsoluteFill>
  );
};
```

**2. A/B test video variations**
Render the same template with different headlines, CTAs, or color schemes:
```tsx
const variations = [
  {headline: "Save 50% Today", cta: "Get the Deal", theme: "urgent"},
  {headline: "Join 10K+ Teams", cta: "Start Free", theme: "social-proof"},
  {headline: "Built for Speed", cta: "Try It Now", theme: "benefit"},
];
// Render all variations programmatically
```

**3. Personalized outreach videos**
Generate videos addressing prospects by name for cold outreach or sales.

**4. Social ad batch production**
Render the same content across different aspect ratios:
- 1:1 for feed
- 9:16 for Stories/Reels
- 16:9 for YouTube

Give each ratio its own layout: a product framed for 9:16 can be cut off in 16:9. In every size, check the frame with the most zoom for a cropped product, logo, or text.

### Code-Based Workflow for Ad Creative

```
1. Design the template, with one layout per aspect ratio
2. Define data schema (products, headlines, CTAs, images)
3. Feed data array into template
4. Batch render all variations and check every size
5. After the user approves those exact files, upload them as drafts
```

### Getting Started with Remotion

`npx` downloads the starter; get approval first.

```bash
# Create a new Remotion project
npx create-video@latest

# Render a single video
npx remotion render src/index.ts MyComposition out/video.mp4

# Batch render from data
npx remotion render src/index.ts MyComposition --props='{"data": [...]}'
```

---

## Choosing the Right Tool

### Decision Tree

```
Need video ads?
├── Templated, data-driven (same structure, different data)
│   └── Remotion (React) or Hyperframes (HTML); see the video skill
├── Unique creative from prompts (exploratory)
│   ├── Need dialogue/voiceover? → Veo 3.1, Kling 4.0, Seedance 2.5
│   ├── Need to follow references? → Seedance 2.5, Kling 4.0
│   ├── Need vertical social video? → Veo 3.1 (native 9:16)
│   ├── Need high volume at low cost? → Compare prices per second below; start with Gen-4 Turbo (image-to-video only), Gemini Omni Flash 1.2, or WAN 3.0
│   └── Need cinematic camera work? → Higgsfield, Kling
└── Both → Use AI gen for hero creative, code-based video for variations

Need image ads?
├── Need text/headlines in image? → Ideogram
├── Need product consistency across variations? → Flux (multi-ref)
├── Need quick iterations on existing images? → Nano Banana 2.1
├── Need polished final assets? → Nano Banana Pro, Flux, Midjourney
└── Need high volume at low cost? → FLUX 3 Klein; for Gemini, compare 2.1 and Lite, and use Batch
```

### Cost Comparison for 100 Ad Variations

Multiply the provider's current unit price by what you'll generate, including retries. The Veo rows use Runway's Veo 3.1 Fast price with audio ($0.15/sec, checked 2026-11-30). Veo clips are 4, 6, or 8 seconds, so each 15-second ad needs 16 generated seconds, then a trim.

| Approach | Tool | Approximate Cost |
|----------|------|-----------------|
| 100 images | Nano Banana 2.1 | $3.36 (1K), $5.04 (2K), $11.30 (4K) |
| 100 images | Nano Banana Pro | $13.40 (1K/2K), $24 (4K) |
| 100 images | FLUX 3 Image | $4.80 (1K) |
| 100 images | FLUX 3 Image Klein | $0.90 (1K) |
| 100 × 15-sec videos | Veo 3.1 Fast | 100 × 16 × $0.15 = $240 |
| 100 × 15-sec videos | Code-based (templated) | Rendering cost, plus any license |
| 10 hero videos + 90 templated | Veo 3.1 Fast + code-based | 10 × 16 × $0.15 = $24, plus rendering and any license |

Image prices were checked 2026-11-30 on [Google's](https://ai.google.dev/gemini-api/docs/pricing) and [BFL's](https://bfl.ai/pricing) pricing pages. Gemini rows use the standard tier and cover image output only: input and text/thinking tokens are extra.

**Video prices per second of output** ([Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/), checked 2026-11-30; other hosts may charge differently):

| Model | Price per second |
|-------|------------------|
| Gen-4 Turbo (image-to-video only) | $0.05 |
| Gemini Omni Flash 1.2 (720p) | $0.07 |
| WAN 3.0 (720p) | $0.10 |
| MiniMax H3 / Hailuo | $0.10 (768p), $0.15 (2K) |
| Veo 3.1 Fast | $0.10 silent, $0.15 with audio |
| Gen-4.5 | $0.12 |
| Kling 4.0 (720p, list price) | $0.157 |
| Seedance 2.5 Flash (720p) | $0.20 |
| Seedance 2.5 | $0.30 (720p), $0.68 (1080p), $1.10 (4K) |

Input images or video, minimum charges, and rounding can raise the total. Input video can also change Kling's rate, so check the full pricing entry before you budget.

### Recommended Workflow for Scaled Ad Production

1. **Generate hero creative** with AI (Nano Banana, Flux, Veo) — high-quality, exploratory
2. **Build templates** in Remotion or Hyperframes based on winning creative patterns
3. **Batch produce variations** from data (products, headlines, CTAs)
4. **Iterate** — use AI tools for new angles, code-based templates for scale

This hybrid approach gives you the creative exploration of AI generators and the consistency and scale of code-based rendering.

---

## Platform-Specific Image Specs

When generating images for ads, request the correct dimensions:

| Platform | Placement | Aspect Ratio | Recommended Size |
|----------|-----------|-------------|-----------------|
| Meta Feed | Single image | 1:1 | 1080x1080 |
| Meta Stories/Reels | Vertical | 9:16 | 1080x1920 |
| Meta Carousel | Square | 1:1 | 1080x1080 |
| Google Display | Landscape | 1.91:1 | 1200x628 |
| Google Display | Square | 1:1 | 1200x1200 |
| LinkedIn Feed | Landscape | 1.91:1 | 1200x627 |
| LinkedIn Feed | Square | 1:1 | 1200x1200 |
| TikTok Feed | Vertical | 9:16 | 1080x1920 |
| Twitter/X Feed | Landscape | 16:9 | 1200x675 |
| Twitter/X Card | Landscape | 1.91:1 | 800x418 |

Include these dimensions in your generation prompts to avoid needing to crop or resize.

**Vertical safe zones:** keep text, logos, and products clear of the app's controls. The safe area depends on the placement, caption length, and add-ons, so don't reuse remembered pixel margins. Use TikTok's [official safe-zone files](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads), and the placement preview in Meta Ads Manager.
