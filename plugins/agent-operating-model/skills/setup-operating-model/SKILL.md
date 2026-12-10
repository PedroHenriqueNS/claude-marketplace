---
name: setup-operating-model
description: >-
  Use when the user explicitly asks to set up an agent operating model or agent team for
  a project — "set up an agent team for this project", "set up an operating model",
  "which agents does this project need", "create leads and specialists", "organize
  subagents into leads and specialists". Reads the repo, sizes leads and specialists from
  its signals, proposes the whole model, and writes docs/OPERATING-MODEL.md,
  .claude/agents/ files and a CLAUDE.md pointer only after approval. Also re-runs on a
  project that already has agents, proposing only the delta. Do NOT use to create one
  single subagent ("create a code-reviewer subagent"), and NOT to initialize or scaffold
  project docs ("init this project") — that belongs to project-initializer — NOT to add
  or edit one rule in an existing CLAUDE.md ("add one line to CLAUDE.md so my main session
  stops browsing"), and NOT for Claude Code's experimental agent teams (multi-session) feature.
---

# Set up an agent operating model

Generate a project's agent operating model: a main session acting as CEO, leads per area, specialists, a fixed report format, per-task model and effort rules with a floor in every agent file by default, a review cadence, and per-area practices for how agents work on each kind of thing. Read, ask little, propose once, write after one "yes".

## Step 1 — Read the project

Collect signals and record the path each came from. The list and how to count areas are in [references/sizing-signals.md](references/sizing-signals.md). First run `python3 -I "${CLAUDE_PLUGIN_ROOT}/scripts/repo_signals.py" "<repo root>"`: one JSON with manifests, app dirs, code volume per area, docs, delivery, non-code dirs, existing agent setup and the 8-week commit count, each as a path to cite. Judge the risk signals by reading. If it can't run, count code volume with a command that prints totals (`find … | wc -l` style), never by reading files. Read, when present: `AGENTS.md`, `CLAUDE.md`, `docs/PRD.md`, `docs/ROADMAP.md`, `docs/CONVENTIONS.md`, `docs/ARCHITECTURE.md`, and the user's `CLAUDE.md` if it is reachable.

If `.claude/agents/` or an `OPERATING-MODEL.md` already exists, switch to update mode: follow [references/update-mode.md](references/update-mode.md) for every later step.

Count recent commits (the script's `commits_last_8_weeks`, or `git log --since="8 weeks ago" --oneline`) to set the periodic review's frequency: weekly at 8 or more commits in that window, every two weeks at 3–7, monthly at 2 or fewer.

From the `CLAUDE.md` files, note what the environment already decides and inherit it instead of inventing it:

- **Language.** The owner's language sets the language of questions, headings and the agent file names: Portuguese → `lider-<area>.md` / `especialista-<tarefa>.md`; any other → `lead-<area>.md` / `specialist-<task>.md`. It is also the report language's default, kept apart from the language the instruction files are written in.
- **Shell, context tooling and skills rules.** If a `CLAUDE.md` already has rules for shell commands, for reading files or for using installed skills, the protocol points at them; never copy them. If none exist, write nothing about it.
- **Commit attribution.** If a `CLAUDE.md` forbids AI attribution in commits, keep the protocol's no-attribution brief line.
- **Floor choice.** If the environment records the owner's choice of no `model`/`effort` floor in agent files, that is the floor default in Step 4, with its path.
- **Hook refusal.** If the environment records the owner refusing hooks or settings locks that enforce a preference (or item 30 of the owner working style is on), never offer the navigation hook of Step 5's closing report.
- **Owner working style.** Use the environment's own and never override it. Offer the items of [references/owner-working-style.md](references/owner-working-style.md) that it does not settle in Step 4, each off until the owner turns it on.

## Step 2 — Size the model

Count justified areas and pick the tier from the table in [references/sizing-signals.md](references/sizing-signals.md): Small (1–2, no leads), Medium (3–5), Large (6+). Code volume only breaks a tie at a boundary. Every area and every agent must trace to a signal; drop anything that doesn't. **Each lead owns exactly one area and each specialist does one kind of work:** never merge areas into one lead or kinds of work into one specialist. An area the owner names in answer to question 2 counts, with ``Signal: `owner answer, question 2` `` (or its ROADMAP path).

Map the justified areas to their practices files (`docs/practices/<area>.md`: how agents work on screens, APIs, deploys, security, legal texts, marketing, product) with the table in [references/practices.md](references/practices.md).

Map candidate skills to each agent from the session's skill list, and validate each one: a skill the session lists as bundled with Claude Code counts as present (it has no file on disk); any other has its `SKILL.md` on disk (`~/.claude/skills/`, `.claude/skills/`, or a plugin under `~/.claude/plugins/cache/` or `~/.claude/plugins/synced/`) and its description fits the agent's work. A missing or unfit skill is flagged on the agent's line, never silently dropped.

## Step 3 — Ask at most three questions

Only what the repo cannot show, one question per message, multiple choice, your inferred answer first as the recommendation. **Skip any question the request already answers**; if all three are answered, go straight to the proposal.

1. Who the human owner is: one person or a team.
2. Areas planned that have no code yet.
3. What must never happen without the owner (extends the owner-only list).

Every other open point goes into the proposal as an editable default — never a fourth question.

## Step 4 — Propose, in one message

Use this shape so it can be checked line by line, in the owner's language for prose but with these literal keys:

```
Tier: <Small|Medium|Large> (<N> justified areas)
Chain of command: owner → main session → <leads → >specialists

Areas
- <area> — <one line>. Signal: `<path>`

Agents
- <file name> (<lead|specialist|reviewer>, model <alias> / effort <level>) — <one line>. Skills: <a, b | none; a flagged one: "c (not on disk)" or "d (does not fit)">. Signal: `<path>`

Editable defaults
- Floor in agent files: <floor (each file sets model/effort, as on the Agents lines) | no floor (the dispatcher sets both on every spawn; your choice found in `<path>`)>
- Report language: <the owner's language> — every agent reports in it from the start; instruction files stay in <their language>
- Worktrees: one per task branch, created by the dispatcher (change to read-only if your tooling refuses `git` there)
- Protocol loaded every session: <on (default) — CLAUDE.md imports `@docs/OPERATING-MODEL.md` and the agent files skip it in Read first | off — a link only, as before>
- Decision register: <on (Medium and Large) | off (Small)> — docs/decisions/, an index loaded every session and one file per area, read on demand; turn it off if you don't want it
- Usage pause (option `usage-pause` of the protocol): off until you turn it on (pause dispatches near the plan's usage limit, keep the machine awake while agents run)
- Periodic agent review: off until you say yes; <weekly | from commit rhythm> when on
- Security posture: <pre-launch (guards only for production, real users' data, money or a hard constraint) | in production | off>
- Owner working style (items the environment does not settle), each off until you turn it on: <numbered item names from references/owner-working-style.md>
- Area practice options, each off until you turn it on: <the options of the proposed practices files, one line each>
- <other defaults>

Files
- create docs/OPERATING-MODEL.md
- create docs/practices/<area>.md  (one line per practices file)
- create docs/decisions/INDEX.md, resources.md, history.md, <area>.md  (only when the register is on; one area file per justified area)
- create .claude/agents/<name>.md  (one line per agent)
- create|change CLAUDE.md — adds the "Operating model" pointer section
```

For a `CLAUDE.md` that already exists, show the section's diff right after the block; that diff is its per-file approval, so the one "yes" covers it. Small tier lists no lead. Floors come from [references/model-effort.md](references/model-effort.md). Then stop and wait. Write nothing before an explicit yes.

## Step 5 — Write, after one "yes"

- `docs/OPERATING-MODEL.md` from [templates/operating-model.md](templates/operating-model.md); drop the lead layer and its sections for Small tier (keep § The hand-back script and the rotation checklist; the dispatch table's lead rows read "a specialist"), and fill the floor, report language, security posture and owner working style parts from the approved defaults. Its § The hand-back script gets the script from [references/practice-notes.md](references/practice-notes.md) § The hand-back script, with the project's transcript folder filled in. With the register off, drop § The decision register and its mentions.
- With the register on: `docs/decisions/` from [templates/decisions/](templates/decisions/) — `INDEX.md` with one row per justified area, `resources.md` with a row per resource the repo or the owner's answers name, and each area file and `history.md` with only a heading and the entry format.
- One `docs/practices/<area>.md` per approved practices file, from [templates/practices/](templates/practices/), keeping only the options turned on ([references/practices.md](references/practices.md) § Writing them).
- One `.claude/agents/` file per approved agent, from [templates/lead.md](templates/lead.md) or [templates/specialist.md](templates/specialist.md), each listing its area's practices files under **Read first** and its validated skills under **Skills and tools** (never in a `skills:` frontmatter). Every `description` is one line of at most about 160 characters, since the Agent tool lists every description on every turn. With the floor on, every file sets its `model` and `effort` floor; with no floor, the files carry neither. Reviewers and auditors also set `disallowedTools: Edit, Write, NotebookEdit`.
- The pointer section from [templates/claude-md-section.md](templates/claude-md-section.md), always in `CLAUDE.md` (even when it only imports `AGENTS.md`); create `CLAUDE.md` with only that section if it is missing. With the protocol loaded every session on, it imports `@docs/OPERATING-MODEL.md`, and the agent files drop it from **Read first**. With the register on it imports `@docs/decisions/INDEX.md`, the index only, never an area file. Every import sits alone on its line, never inside a sentence. `HALF` in the hand-back script and `{{half}}` in the template are half of the context window of the main session's model (for example 500k for a 1M window, 100k for a 200k one), resolved when writing. The periodic review's `{{dispatch-check path}}` is written as the resolved path of `${CLAUDE_PLUGIN_ROOT}/scripts/dispatch-check.py` (expanded, not the variable), and the script is copied into the project's tools folder only if the owner asks.
- **Never overwrite an existing file** without showing its diff and getting an OK for that file (the `CLAUDE.md` diff shown in the proposal counts).
- Name models by alias only (`opus`, `sonnet`, `haiku`), never by full model ID.
- If a write is denied, stop that write: no retry by another route or tool. Finish the rest, then report the denial text and the files not written, and let the owner pick the fix.

Close with a short report: files written, files skipped and why, and the editable defaults still open. As the owner's next step, suggest spawning each new agent once with a trivial read-only task, to learn whether a definition is refused before real work depends on it; don't spawn them yourself. Add the notes from [references/practice-notes.md](references/practice-notes.md) that fit the project. When the project has browser or web tools and the hook-refusal check of Step 1 finds none, offer that file's hook as an owner step, its JSON in the report; the report also names `${CLAUDE_PLUGIN_ROOT}/scripts/dispatch-check.py` (`--selftest`, `-v <session>.jsonl`) as the script of the periodic review's dispatch count; **never write `.claude/settings.json` yourself** — no `Write` or `Edit` to a `.claude/settings*.json` path: settings are owner-only.
