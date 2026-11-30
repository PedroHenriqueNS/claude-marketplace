# Prompt Portfolio Design

The prompts you track decide what your visibility numbers mean. Read this when choosing prompts, running them, comparing results over time, or testing multi-turn buying conversations.

## Start With the Decision

Write down what the results will help decide. "Are we on the shortlist for mid-market buyers in the US?" needs different prompts from "Did our docs update fix how assistants describe our API limits?"

## Build From Real Demand

Use these sources, in order:
1. What buyers say they asked, shared with consent and without personal or confidential details
2. Demand data from a tracking tool, with its method and limits
3. Customer research, support topics, and sales objections
4. Your search terms, rewritten as someone might ask an assistant

Don't turn a keyword list into questions automatically. Choose prompts tied to a real customer decision.

| Family | Example |
|---|---|
| Category discovery | "What tools do teams use for [job]?" |
| Problem and solution | "How do I stop [problem]?" |
| Comparison | "[You] vs [competitor]" |
| Recommendation | "Best [category] for [segment or constraint]" |
| Trust and risk | "Does [you] have SOC 2?" |
| Price, availability, and limits | "Does [you] work with [tool]?" |
| Setup and troubleshooting | "How do I set up [you] with [stack]?" |
| Local, shopping, or regulated | Use only when relevant |

Weight each family by its business value.

## Use Three Groups

| Group | Purpose | Rule |
|---|---|---|
| **Stable core** | Track trends | Change only through a new version |
| **Exploratory** | Find new demand, segments, or competitors | Add and remove freely, but don't mix with the core trend |
| **Diagnostic controls** | Spot changes in the tool or engine | Include prompts with a known expected result. A change is a reason to investigate, not proof of the cause |

Keep engines, markets, languages, and personas separate. Group wording variants by intent, unless you're testing how wording changes the result.

## Choose How Often to Run

One AI answer is an example, not a rate:
- **For an audit of 10-20 prompts:** run each prompt 3-5 times on each engine. This is a low-cost start, not a statistical guarantee. Use a fresh conversation with the same settings each time, and record personalization and location. Report counts as well as rates ("cited in 3 of 5 runs").
- **For a monthly manual check:** repeat your top five prompts 3-5 times on each engine. Run the rest once, labelled as single examples, unless you have time for more. Don't report single runs as rates or trends.
- **For a large set in a tracking tool:** once a day may be enough for overall visibility. Profound ran 753 prompts across seven platforms for two weeks. Running them once a day gave visibility results within about 2 percentage points of running them 10 times a day. Extra runs helped citation share more, but couldn't remove changes in the platforms themselves ([study](https://www.tryprofound.com/blog/is-once-a-day-enough), June 2026; Profound sells this kind of tracking).

Compare results over time, and don't treat a small change as a trend. Runs of the same prompt on the same day may not be independent. Use official interfaces or tools that follow each provider's terms. Don't automate a chat interface, get around limits, or use other people's accounts.

## Version the Portfolio

Number each version. Log every change with its date and reason. When versions differ, compare only prompts used in both. Freeze the core while testing a change.

## Map Multi-Turn Buying Journeys

First check that AI conversations matter in this category. In Profound's sample, conversations with commercial intent rose from 13.9% to 19.2% between June 2025 and June 2026. Its highest and lowest industries differed by about 10 times ([study](https://www.tryprofound.com/blog/commercial-conversations-in-chatgpt-more-than-doubled-in-a-year); modeled vendor data).

| Stage | Follow-up |
|---|---|
| Define the need | "What should I look for in a [category]?" |
| Build a shortlist | "Which work for [constraint]?" |
| Compare | "How do [A] and [B] compare on [criterion]?" |
| Validate | "What do users criticize about [A]?" |
| Resolve risk | "Can I move my data from [current tool]?" |
| Choose | "Which fits a team like mine?" |

For each journey, write one opening prompt and a few realistic follow-ups. Run them in one conversation, then repeat in fresh ones. At each turn, record whether you were mentioned, recommended, cited, or left out, and how you were described. Look into repeated drop-offs, but don't assume that missing content caused them. [citations-vs-recommendations.md](citations-vs-recommendations.md) explains the difference between these outcomes.

---

*The prompt groups, run schedules, and journey map are adapted from Profound's `ai-prompt-portfolio-builder` and `commercial-ai-journey-mapper` skills in [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) (MIT, Copyright (c) 2026 Profound).*
