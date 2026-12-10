---
name: copywriting
description: When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pages, about pages, or product pages. Also use when the user says "write copy for," "improve this copy," "rewrite this page," "marketing copy," "headline help," "CTA copy," "value proposition," "tagline," "subheadline," "hero section copy," "above the fold," "this copy is weak," "make this more compelling," or "help me describe my product." Use this whenever someone is working on website text that needs to persuade or convert. For email copy, see emails. For popup copy, see popups. For editing existing copy, see copy-editing. For the offer underneath the copy (bonuses, guarantees, value framing), see offers.
---

# Copywriting

## Before Writing

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. If it has **Learnings**, use `active` lessons. `watch` and `retired` angles can be retested if labeled as retests.

Gather this context (ask if not provided):

### 1. Page Purpose
- What type of page? (homepage, landing page, pricing, feature, about)
- What is the ONE primary action you want visitors to take?

### 2. Audience
- Who is the ideal customer?
- What problem are they trying to solve?
- What objections or hesitations do they have?
- What language do they use to describe their problem?

### 3. Product/Offer
- What are you selling or offering?
- What makes it different from alternatives?
- What's the key transformation or outcome?
- Any proof points (numbers, testimonials, case studies)?

### 4. Context
- Where is traffic coming from? (ads, organic, email)
- What do visitors already know before arriving?

---

## Diagnose the Situation First

Name the situation and your evidence for it in one line. It sets how much you may change.

| Situation | Input | Your job |
|---|---|---|
| **A. Blank or slop** | A one-line ask, or generic company-speak | Build the argument from the brief. Latitude on angle, none on facts |
| **B. Real voice** | A draft with a clear angle or voice, however rough | Keep their argument and words. Fix the buried lead, vague lines, and structure |
| **C. Point edit** | "Fix this headline" | Change only what was asked, plus the minimum around it to make it fit |

**Three-question gate** for every claim you write or change (not CTAs, labels, or reader questions): Can the reader picture it? Can it be proven true or false? Would it be wrong on a competitor's site? Three yeses: keep. Two: sharpen. Fewer: rewrite from the facts, or flag `[NEED: ...]`.

**Before a full page, or a draft in Situation B**: read [references/drafting-protocol.md](references/drafting-protocol.md)

*Diagnosis and gate adapted from Profound's `improved-copywriting` ([skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library), MIT).*

---

## Copywriting Principles

### Clarity Over Cleverness
If you have to choose between clear and creative, choose clear.

### Benefits Over Features
Features: What it does. Benefits: What that means for the customer.

### Specificity Over Vagueness
- Vague: "Save time on your workflow"
- Specific: "Cut your weekly reporting from 4 hours to 15 minutes"

### Customer Language Over Company Language
Use words your customers use. Mirror voice-of-customer from reviews, interviews, support tickets.

### Claims Need Support, and a Declined Claim Names Its Unlock
Write only claims the source material supports. Never drop an unsupported one silently: name it, say why it falls short, offer the closest supportable version, and say what evidence would unlock it (a review export, a written guarantee policy, a citable study).

Four ways an unsupported claim gets back in:

- **A condition dropped from a fact.** "Up to 40% off annual plans" can't become "Up to 40% off" in the headline with the condition in a footnote, because the headline is read alone. Cutting hedges ("almost," "very") never means cutting a fact's own condition.
- **An implication stated as a fact.** "Syncs every hour" doesn't supply "always up to date," and "SOC 2 Type II" doesn't supply "bank-grade security." Write what the source states. Absolutes ("every," "always," "zero") need a source that states them.
- **A softer version of a declined claim.** A review count you can't cite doesn't come back as "trusted by many," or a guarantee as "usually there fast." If a line only works because the reader infers the declined claim, it is the declined claim.
- **A credential nobody supplied.** "Licensed," "certified," "expert" and "trained" are claims about people. With no credential in the source, describe what the service does and leave out who does it.

An annotation or rationale is held to the same standard as the copy it explains.

### One Idea Per Section
Each section should advance one argument. Build a logical flow down the page.

---

## Writing Style Rules

### Core Principles

1. **Simple over complex** — "Use" not "utilize," "help" not "facilitate"
2. **Specific over vague** — Avoid "streamline," "optimize," "innovative"
3. **Active over passive** — "We generate reports" not "Reports are generated"
4. **Confident over qualified** — Remove "almost," "very," "really"
5. **Show over tell** — Describe the outcome instead of using adverbs
6. **Honest over sensational** — Fabricated statistics or testimonials erode trust and create legal liability

### Quick Quality Check

- Jargon that could confuse outsiders?
- Sentences trying to do too much?
- Passive voice constructions?
- Exclamation points? (remove them)
- Marketing buzzwords without substance?
- AI tells ("It's not X, it's Y," "no X, no Y, no Z," "The result? ...")? Before delivering, run the self-check in [references/ai-tells.md](references/ai-tells.md#the-self-check). For a full rewrite in Situation A, also read its "Build a Writer" section

For thorough line-by-line review, use the **copy-editing** skill after your draft.

---

## Best Practices

### Be Direct
Get to the point. Don't bury the value in qualifications.

❌ Slack lets you share files instantly, from documents to images, directly in your conversations

✅ Need to share a screenshot? Send as many documents, images, and audio files as your heart desires.

### Use Rhetorical Questions
A question that names the reader's pain can open a section well.
- "Hate returning stuff to Amazon?"
- "Tired of chasing approvals?"

A question in the reader's voice followed by what to do is fine (see Be Direct). A question that labels your own claim ("The result? 3x faster.") is an AI tell.

### Use Analogies When Helpful
Analogies make abstract concepts concrete and memorable.

### Pepper in Humor (When Appropriate)
Puns and wit make copy memorable—but only if it fits the brand and doesn't undermine clarity.

---

## Page Structure Framework

### Above the Fold

**Headline**
- Your single most important message
- Communicate core value proposition
- Specific > generic

**Example formulas:**
- "{Achieve outcome} without {pain point}"
- "The {category} for {audience}"
- "Never {unpleasant event} again"
- "{Question highlighting main pain point}"

**For comprehensive headline formulas and clarity tests** (the "Now you can" test, matching claims to the reader's risk tolerance): See [references/copy-frameworks.md](references/copy-frameworks.md)

**For natural transition phrases**: See [references/natural-transitions.md](references/natural-transitions.md)

**Subheadline**
- Expands on headline
- Adds specificity
- 1-2 sentences max

**Primary CTA**
- Action-oriented button text
- Communicate what they get: "Start Free Trial" > "Sign Up"

### Core Sections

| Section | Purpose |
|---------|---------|
| Social Proof | Build credibility (logos, stats, testimonials) |
| Problem/Pain | Show you understand their situation |
| Solution/Benefits | Connect to outcomes (3-5 key benefits) |
| How It Works | Reduce perceived complexity (3-4 steps) |
| Objection Handling | FAQ, comparisons, guarantees |
| Final CTA | Recap value, repeat CTA, risk reversal |

**For detailed section types and page templates**: See [references/copy-frameworks.md](references/copy-frameworks.md)

---

## CTA Copy Guidelines

**Weak CTAs (avoid):**
- Submit, Sign Up, Learn More, Click Here, Get Started

**Strong CTAs (use):**
- Start Free Trial
- Get [Specific Thing]
- See [Product] in Action
- Create Your First [Thing]
- Download the Guide

**Formula:** [Action Verb] + [What They Get] + [Qualifier if needed]

Examples:
- "Start My Free Trial"
- "Get the Complete Checklist"
- "See Pricing for My Team"

### On a Page You Build, the CTA Works

When the deliverable is a built page (HTML, a component, a template), the primary CTA is a control a visitor can use: a link to the destination the brief or brand gives (a URL, or `tel:` or `mailto:` when that's what the brief gives), or a form's own submit button. A placeholder (`#`, `example.com`, "TBD") isn't a destination.

With no destination given:

- Link the CTA to a section the page already has, such as its closing "next step" section, and repeat the CTA there
- Keep a form's fields, submit button and `method="post"`, and don't script a fake success state
- Tell the owner which link or form `action` to replace, in a code comment or the hand-off note, where visitors won't read it

Never ship the CTA disabled, or next to copy saying the action is unavailable, because you lack a URL. A limit the brief states (a date, a region, a waitlist) is a fact and stays next to the CTA. A missing URL is a note for the owner, never a reason to invent one.

---

## Page-Specific Guidance

### Homepage
- Serve multiple audiences without being generic
- Lead with broadest value proposition
- Provide clear paths for different visitor intents

### Landing Page
- Single message, single CTA
- Match headline to ad/traffic source
- Complete argument on one page

### Pricing Page
- Help visitors choose the right plan
- Address "which is right for me?" anxiety
- Make recommended plan obvious

### Feature Page
- Connect feature → benefit → outcome
- Show use cases and examples
- Clear path to try or buy

### About Page
- Tell the story of why you exist
- Connect mission to customer benefit
- Still include a CTA

---

## Voice and Tone

Before writing, establish:

**Formality level:**
- Casual/conversational
- Professional but friendly
- Formal/enterprise

**Brand personality:**
- Playful or serious?
- Bold or understated?
- Technical or accessible?

Maintain consistency, but adjust intensity:
- Headlines can be bolder
- Body copy should be clearer
- CTAs should be action-oriented

---

## Output Format

For a point edit (Situation C), return only the changed lines, each with a one-line reason. Skip the annotations, but still give 2-3 options for a headline or CTA.

When writing page copy, provide:

### Page Copy
Organized by section:
- Headline, Subheadline, CTA
- Section headers and body copy
- Secondary CTAs

### Annotations
For key elements, explain:
- Why you made this choice
- What principle it applies

### Alternatives
For headlines and CTAs, provide 2-3 options:
- Option A: [copy] — [rationale]
- Option B: [copy] — [rationale]

### Meta Content (if relevant)
- Page title (for SEO)
- Meta description

---

## Related Skills

- **copy-editing**: For polishing existing copy (use after your draft)
- **cro**: If page structure/strategy needs work, not just copy
- **emails**: For email copywriting
- **popups**: For popup and modal copy
- **ab-testing**: To test copy variations
