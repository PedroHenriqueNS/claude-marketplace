# Roadmap

Phased plan. Update this whenever priorities shift, a milestone is reached, or new work is scoped.

## Phase 0 — Foundation ✅ (done)

- Marketplace catalog with six plugins, each at `0.1.0`.
- Local install working (`/plugin marketplace add <path>`).
- README, NOTICE, `.gitignore`, `.gitattributes` in place.
- Living agent docs scaffolded (this `docs/` set + `AGENTS.md`/`CLAUDE.md`).

## Phase 1 — Remote distribution (next)

- Push to `github.com/PedroHenriqueNS/claude-marketplace`.
- Verify remote install: `/plugin marketplace add PedroHenriqueNS/claude-marketplace` → `/plugin install <name>@pedrohenriquens`.
- Confirm `claude plugin validate .` passes in a clean clone.
- Before making `marketing-skills` publicly installable, review the upstream license per [../NOTICE](../NOTICE).

## Phase 2 — Validation automation (in-progress)

Realized by the **[best-practices compliance gate](./prds/best-practices-compliance-gate.md)** PRD. It supersedes the `docs/PRD.md` "no CI yet" non-goal for the validation half (publishing stays out).

- ✅ Mechanical compliance gate (`scripts/check_compliance.py`): version-sync, frontmatter, dead repo-relative links, reserved-name guard — green across all 12 plugins. Since 2026-09-23 it also hard-fails on description drift between the two manifests and on the Agent Skills `name`/`description` limits.
- ✅ CI (`.github/workflows/validate.yml`) runs the compliance script + `claude plugin validate .` + each `claude plugin validate ./plugins/<name>` on PRs and pushes to `main`. Since `marketing-skills` `0.5.0`, it also runs the plugin-script tests on Python 3.9 and the latest 3.x. (Runs once the repo has a remote — Phase 1.)
- ✅ Behavior evals run on `claude plugin eval` (Claude Code ≥ 2.1.269), piloted on `prompt-creator`: 7 cases, each scored with and without the plugin. Manual by decision, since every run costs model usage, so not a CI gate ([anthropic-updates PRD](./prds/anthropic-updates-2026-09.md), Q5).
- ⏳ Convert the other 46 per-skill `evals.json` files (39 of them in `marketing-skills`) to runner cases, now that the pilot shows the runner separating the plugin's behavior from the baseline.
- ⏳ Deep `skill-auditor` audit of all 69 skills against the [CONVENTIONS best-practices baseline](./CONVENTIONS.md#claude-code-best-practices-the-baseline-every-skill-follows) for the judgment-based rules (`description` quality, progressive disclosure). Run on demand; not a blocking CI gate until non-interactive Claude is wired into CI.
- ⏳ Extend `scripts/check_compliance.py` to flag a plugin version string in `docs/*.md` that disagrees with its `plugin.json` — see [PITFALLS.md](./PITFALLS.md) 2026-07-31 entry.

## Phase 3 — Growth (when scoped)

- ✅ `test-optimizer` (skill `test-memory-doctor`) — first Phase 3 growth plugin; diagnoses and fixes runaway test-run memory/OOM across Jest (NestJS), Vitest (React), and Playwright.
- ✅ `context-handoff` (skill `handoff`) — cold-start `HANDOFF.md` generator for surviving `/clear` / `/compact`; shipped at `0.1.0`.
- ✅ `prompt-creator` (skill `prompt-creator`) — rewrites rough Claude Code prompts against the live best-practices doc (re-fetched every invocation, offline fallback checklist); shipped at `0.3.1`, which moved its evals to `claude plugin eval` and refreshed its model fallback for Opus 5.5. `0.3.0` added explicit model assignment — a rewritten prompt that dispatches subagents, parallel agents, or a workflow now names a model per agent with one clause of justification, instead of letting them silently inherit the main session's model; step 1 fetches [model-config](https://code.claude.com/docs/en/model-config) and [sub-agents](https://code.claude.com/docs/en/sub-agents) alongside the best-practices page, each with its own dated fallback (`references/model-selection.md`). `0.2.0` applied all seven proposals (P1–P7) in [prompt-creator-superpowers-lessons.md](./prds/prompt-creator-superpowers-lessons.md): a `description` that no longer summarizes its own workflow (P1), one authority for the rubric instead of two (P2), a fallback checklist rebuilt around the live page's ten body sections (P3), a request-shape naming step (P4), a source-and-date line in the deliverable (P5), a tightened ambiguity protocol (P6), and a skill-absent baseline arm in the evals (P7). Its four rejections stay rejected.
- ✅ `project-initializer` gains a second skill, `update-for-model` — re-tunes an existing project's living docs for one user-chosen Claude model, writing `docs/MODEL-NOTES.md` and linking to it from the docs it affects; `project-initializer` bumped to `0.2.0`, then `0.2.1` when its doc URLs moved to `platform.claude.com`.
- ✅ `project-initializer` `0.3.0` ([living-docs-lessons PRD](./prds/living-docs-lessons.md)) — lessons from a real project whose imported docs grew to ~60k tokens a call: generated `CLAUDE.md` imports only the core docs and links the rest, a 200-line target per imported file, `PITFALLS.md` split into rules plus a history file nothing imports, and the doc formats moved to shared plugin-root templates. A third skill, `refresh-docs`, reviews existing projects' docs for format, drift and content, and writes only on approval.
- ✅ `linear-flow` (skills `ln-triage`, `ln-whats-next`, `ln-ship-loop`, `ln-project-lifecycle`, `ln-issue-lifecycle`) — drives Linear through its MCP tools from a user-supplied conventions file, shipping generic with no workspace values baked in; shipped at `0.3.1` (`0.2.0` gained the PR relation gate; `0.3.0` anchored its bare trigger phrases to Linear; `0.3.1` split project and issue naming patterns). First plugin here with a runtime dependency on an external MCP server.
- ✅ `agent-operating-model` (skill `setup-operating-model`) — reads any project, sizes leads and specialists from its signals, and writes `docs/OPERATING-MODEL.md`, `.claude/agents/` and a `CLAUDE.md` pointer after one approval, with a model/effort floor in every agent file; shipped at `0.1.0`, `0.2.0` added 23 rules learned from running a generated model, `0.3.0` the owner's wider teachings as per-area practices files and an owner working style pack, `0.4.0` delegation and dispatch rules, capped waits, conversation-measured rotation, a decision register and per-task worktrees, `0.5.0` the owner's issues #21–#39 (validated skills per agent, editable floor and report language, budgets per task, a rotation checklist, five owner working style items) ([PRD](./prds/agent-operating-model.md)). Deferred from `0.4.0` (PRD D28): agent files kept by the leads (the main session's half shipped in `0.5.0`), the brief's first-line pointer, skill use in the periodic review, production-first staging, and the description restyle. Tune its tier thresholds against evals 1 and 2 as real projects use it.
- Add new plugins as needs arise; each lands with its `marketplace.json` entry, `plugin.json`, and at least one skill in the same PR.
- Add eval cases (`plugins/<name>/evals/`) to plugins that lack them, to guard triggering quality.

### Follow-up from `update-for-model`

Choosing a target Claude model has knock-on effects on the other plugins' skills. `prompt-creator` `0.2.0` was the first one acted on; the Opus 5.5 prompt audit of 2026-09-23 covered the rest.

- ✅ `prompt-creator` done, in two halves. Its bundled checklist now carries the reviewer-scoping deviation in-file (recorded in [MODEL-NOTES.md](./MODEL-NOTES.md) § *Prompting adjustments*). Both of its `description` fields were rewritten to drop the workflow summary. **Q6's gate is now live:** that rule is plugin-local until P1's before/after evidence exists. The runnable arm now exists (`claude plugin eval`, see Phase 2); what is still missing is the run comparing the description with and without its workflow summary. Run it, then decide whether the no-workflow-summary rule goes catalogue-wide in [CONVENTIONS.md](./CONVENTIONS.md).
- ✅ Target model: **Claude Opus 5.5** (re-targeted from Opus 5 on 2026-09-23) — see [MODEL-NOTES.md](./MODEL-NOTES.md). All 61 skills were reviewed against it with the bundled `/claude-api prompt-audit`; the [report and triage](./audits/prompt-audit-2026-09-23.md) applied six edits across three plugins and declined or flagged the rest with reasons.
- ⏳ Trigger-language calibration, the part the audit could not settle: `description` wording tuned to stop a former model from *under*-triggering can make a newer, more instruction-sensitive model *over*-trigger. The description trims the audit proposed (`offers`, and `prompt-creator`'s near-synonym phrases) wait for trigger evals, which the runner can now measure (Phase 2).
- ✅ Port the [upstream review](./audits/upstream-marketingskills-2026-11-28.md)'s improvements to the existing `marketing-skills`: `0.3.0` fixed the problems in our own copy, and `0.4.0` brought upstream's improvements to 39 of the 41 skills.
- ✅ Replace the useful parts of upstream's `tools/` with our own read-only scripts: `0.5.0` adds a page checker and calculators. We left out its API clients: many services already have an MCP server, and 61 of the 69 programs use methods that can change data.
- ⏳ If Search Console data is needed, test the recommended MCP server under the conditions in the [evaluation](./audits/search-console-mcp-2026-11-30.md), outside the plugin. We won't build our own reader.
- ✅ Adapt the upstream skills worth shipping: `marketing-skills` `0.6.0` adds six, plus co-marketing as a reference in `launch` (section 7 of the [upstream review](./audits/upstream-marketingskills-2026-11-28.md)). `image` and `marketing-council` are out.
- ⏳ Run the 17 `marketing-skills` trigger evals, only with the owner's OK, since each run uses model quota. The `analytics` description also lists "conversion tracking" and "attribution", and no description changes before that run.
- ⏳ Deferred from that review: `events`, `marketing-loops`, `reverse-engineer-marketing`, and the snippets, recipes and scripts of `conversion-tracking`. Read in full, test in isolation and security-review any code before shipping it. Eight upstream guide references in `prospecting` still await a link decision.
- ✅ Fix the problems found in current `marketing-skills` skills (end of section 7 of that review): `0.6.1` fixed all of them except the `analytics` description, which waits for the trigger evals above, and part of the `directory-submissions` review, listed next (section 8).
- ⏳ Review the rest of `directory-submissions` against Google's link spam policy: its description, its DR and link-equity claims, its DR targets, and the dofollow advice that remains, mostly in `directory-list.md` (section 8 of that review). Start with its tiers 8, 11 and 12, which now conflict with its new rule against creating profiles, posts, or bookmarks just for a link.
- ⏳ Source or date the volatile statistics the audit flagged in `marketing-skills` (percentages, multiples, and prices stated as current fact); content work on derived text, listed in the [report](./audits/prompt-audit-2026-09-23.md).
- ✅ `linear-flow`'s two open review findings, re-decided by measurement ([anthropic-updates PRD](./prds/anthropic-updates-2026-09.md), P7 and Q2). The four unanchored trigger phrases — "close these", "relabel these", "groom the backlog", "track this" — are now anchored to Linear (`0.3.0`). Four negative eval cases put each bare phrase in a GitHub or local-file context: no `ln-*` skill fired in 12 of 12 runs before the anchoring, nor in 12 of 12 after. So `disable-model-invocation` stays off on all five skills, keeping auto-triggering. Still unmeasured: whether the anchored phrases trigger when Linear *is* meant — those positive cases sit in the legacy `evals.json` files.
- ✅ Decided: `update-for-model` stays scoped to living docs and never edits sibling plugins' `SKILL.md` files. Tuning skills for a model has a native tool now, `/claude-api prompt-audit`, which `skill-auditor` `0.2.0` runs.

> TODO: Decide whether to adopt a release/versioning convention (e.g. tags per plugin) once there are external consumers.
