# claude-marketplace — Conventions

Canonical home for project coding rules. Every rule that applies across the codebase lives here — naming, call-site patterns, error shapes, banned shortcuts, library choices, branching and PR workflow, anything else.

When a rule conflicts with what's in `AGENTS.md`, `CLAUDE.md`, the spec docs, or any inline comment, **this file wins**. The other files should be updated to match.

New conventions land HERE in the same PR that establishes them — never in commit messages, AI-assistant private notes, or buried inline comments.

---

## Claude Code best practices (the baseline every skill follows)

**All skills and plugins in this repo MUST follow Claude Code best practices.** Canonical source: <https://code.claude.com/docs/en/best-practices>. When that page and this section disagree, update this section to match it (this file still wins over `AGENTS.md`/`CLAUDE.md`, but it tracks upstream).

Everything below flows from the page's one core constraint: **Claude's context window fills up fast and performance degrades as it fills.** Skills here are written to spend that budget well — a bloated `SKILL.md` costs every session that loads it.

### Authoring skills and plugins

- **Lean `SKILL.md`, progressive disclosure.** Keep the skill body focused on *what to do*; push deep reference material into `references/` and reusable output into `templates/`. Don't inline what a sibling file can hold on demand.
- **`description` drives triggering.** Write it to say *when* to use the skill, with concrete trigger phrases — not just what it does. This is what Claude matches against.
- **Minimal frontmatter.** `name` + `description`. Add `disable-model-invocation: true` for side-effecting workflows you want invoked manually, not auto-triggered.
- **Don't restate what Claude already knows.** Skip standard language conventions, self-evident advice ("write clean code"), and file-by-file codebase descriptions. Link to external/API docs instead of pasting them — pasted docs go stale and cost context.

### `CLAUDE.md` / `AGENTS.md` content (include vs. exclude)

| ✅ Include | ❌ Exclude |
|---|---|
| Commands Claude can't guess | Anything Claude can infer from the code |
| Style rules that differ from defaults | Standard conventions Claude already knows |
| Testing instructions / preferred runner | Detailed API docs (link instead) |
| Repo etiquette (branch, PR, commit format) | Info that changes frequently |
| Project-specific architecture decisions | Long explanations or tutorials |
| Environment quirks (required env vars) | Self-evident practices |
| Common gotchas / non-obvious behavior | File-by-file descriptions |

Keep these files short. If a rule keeps getting ignored, the file is probably too long and the rule is getting lost — prune it. Use `IMPORTANT`/`YOU MUST` for emphasis on rules that must stick. Treat them like code: review and trim when behavior drifts.

### Working in this repo

- **Explore → plan → implement → commit.** Use plan mode when a change spans multiple files or the approach is unclear; skip it for trivial edits (typo, version bump, a single link).
- **Give Claude a check it can run.** Here that check is `claude plugin validate`, plus `claude plugin eval` where a plugin has eval cases. Show the validate output as evidence — don't assert "it's valid" without running it. See [Testing](#testing).
- **Be specific.** Scope the task (which plugin, which skill), point to the file or existing pattern to follow, and for a fix describe the symptom + what "fixed" looks like.
- **Course-correct early; keep sessions focused.** `/clear` between unrelated tasks, `/compact` on long ones. Commit in small, descriptive steps.
- **Add an adversarial review before "done."** Run the bundled `/code-review` skill (reviews the diff in a fresh subagent) for correctness before treating work as complete.

---

## Languages and code style

This repo has no application to build or deploy. The "source" is Markdown skill content and JSON manifests, plus small helper scripts that some skills call ([Plugin scripts](#plugin-scripts)). (Skill-authoring rules live in [Claude Code best practices](#claude-code-best-practices-the-baseline-every-skill-follows) above.)

- **JSON manifests** (`marketplace.json`, `plugin.json`, `evals.json`): 2-space indent, double-quoted keys, no trailing commas, no comments (JSON, not JSONC). Match the existing files exactly.
- **`SKILL.md`**: YAML frontmatter with `name` and `description`, then the body. The `description` is what drives triggering — write it to say *when* to use the skill, with concrete trigger phrases, not just what it does.
- **Leanness / progressive disclosure**: keep `SKILL.md` focused; push deep reference material into `references/` and reusable output into `templates/`. Don't inline what a sibling file can hold.
- **Where `references/`/`templates/` live**: **skill-local by default** (`skills/<skill>/references/`) — that is the common case and matches most plugins here. Put them at the **plugin root** (`plugins/<name>/references/`) only when two or more skills in that plugin share the same file, linked as `../../references/<file>.md`. Copying one reference into several skill folders is banned: the copies drift on the first edit. `linear-flow` is the worked example of both halves.
- **No persona preambles, no non-standard frontmatter, no dead repo-relative links** in skills (these were stripped from derived content — don't reintroduce them; see [PITFALLS.md](./PITFALLS.md)).
- **Versions**: a plugin's `version` appears in both its `plugin.json` and its `marketplace.json` entry. They MUST match — bump both in the same commit.
- **Descriptions**: the same holds for a plugin's `description` — identical in both manifests, changed in the same commit. The Installed tab and `claude plugin details` show the marketplace one (Claude Code 2.1.265+).
- **Agent Skills spec limits** ([specification](https://agentskills.io/specification)): a `SKILL.md` `name` is 1–64 lowercase letters, digits and single inner hyphens, equal to its directory name; its `description` is at most 1,024 characters.
- **Marketplace `name`**: never starts with `claude-`/`anthropic-` (reserved). Current name: `pedrohenriquens`.
- **`source` paths**: relative to repo root (`./plugins/<name>`); keep them in lockstep with folder names.

---

## Branching and PR workflow

Trunk-based on `main`. This is a small personal repo:

- Work directly toward `main` (branch for anything non-trivial or risky).
- A PRD still in planning (`docs/prds/`, `status: proposed`) commits directly to `main` — no branch, no PR. Only its implementation goes through a PR.
- Adding a plugin is one atomic change: its folder (`plugin.json` + at least one `SKILL.md`) **and** its `marketplace.json` entry land together.
- After any manifest change, run validation before committing (see Testing).
- A plugin change is done only when it is installed: once it lands on `main`, run `claude plugin marketplace update pedrohenriquens` and `claude plugin update <name>@pedrohenriquens`, then check that `claude plugin list` shows the version in `plugin.json`. Every change under `plugins/<name>/` bumps the version, or no install receives it. The `SessionStart` hook in `scripts/marketplace-update/` only catches what this step misses ([PITFALLS.md](./PITFALLS.md)).
- Do not push to a remote or create a GitHub repo unless explicitly asked.

> TODO: Revisit if external contributors appear — may need PRs-only-to-main with required validation.

---

## Conventional Commits

Follow [Conventional Commits](https://www.conventionalcommits.org/). Types in use:

- `feat` — new plugin, new skill, or new capability.
- `fix` — correct a manifest, name, link, or skill error.
- `chore` — repo housekeeping (gitignore, attributes, NOTICE).
- `docs` — changes to `docs/`, `README.md`, `AGENTS.md`, `CLAUDE.md`.
- `refactor` / `test` — as applicable.

**Scope** is the plugin name or `marketplace` (e.g. `feat(project-initializer):`, `fix(marketplace):`). Matches existing history.

---

## Plugin scripts

A plugin may ship a small script when prose keeps getting a result wrong, such as a formula or a check of raw HTTP data, or when a skill gathers many facts from the repo that one read-only run can print as JSON instead of dozens of reads and greps (`repo_signals.py`, `docs_inventory.py`, `check_skills.py`; from the Code Mode study, 2026-12-06). `marketing-skills` is the worked example. The rules:

- **Python 3.9+, standard library only**, one self-contained file per tool in `plugins/<name>/scripts/`. Nothing to install, no keys, no files written, no changes to outside services. Prefer an official MCP server over a script that calls a service's API.
- **Never use a plugin's `bin/` folder:** claude.ai and Cowork [don't install a plugin that has one](https://code.claude.com/docs/en/plugins/manifest-reference.md).
- **Paths:** in a `SKILL.md`, write `python3 -I "${CLAUDE_PLUGIN_ROOT}/scripts/<file>.py"`. References are read as plain files, where that variable isn't replaced, so write `python3 -I "<this file's folder>/../../../scripts/<file>.py"`. `-I` keeps environment variables and user packages out of the run.
- **One short line per skill:** when to run it and what to do if it can't run. The skill must still work without the script. Don't add `allowed-tools` for a script that uses the network. Tell the agent to put URLs in single quotes and percent-encode any quotes, straight or curly. A script that takes URLs has no options, so no "URL" can act as one.
- **Output:** JSON. Anything that came from outside goes under a key that says it is untrusted. Cut or unreadable data is "incomplete", never "absent". Calculators print the formula, the assumptions and the result, and refuse invalid input.
- **Network scripts** check the resolved address before every connection, redirects included, and connect to that address. They cap redirects, time, download size and decompressed size, and have no option to turn these protections off.
- **Tests** go in `tests/` at the repo root, so they don't ship with the plugin. They use `unittest` and no internet. A formula copied from a reference is tested against that reference's examples. For each protection, remove it in a scratch copy and confirm that a test fails. A script that uses the network also gets an independent security review before its PR.

---

## Testing

There is no test framework beyond Python's `unittest`, used for plugin scripts. Validation is the gate — run it locally exactly as CI does (`.github/workflows/validate.yml`):

```
python3 -m unittest discover -s tests  # plugin scripts (CI uses Python 3.9 and the latest 3.x)
python3 scripts/check_compliance.py       # version/description sync, frontmatter + spec limits, dead links, reserved names
claude plugin validate .                  # the marketplace manifest
claude plugin validate ./plugins/<name>   # a single plugin + its skills
```

- Run the compliance script + the relevant `validate` after any manifest or skill change, and the unit tests after changing a plugin script, its tests, a line that calls it, or a reference whose formula it uses. All must pass before commit. The compliance script exits non-zero on a hard failure (size warnings don't fail).
- After changing `scripts/marketplace-update/`, run `sh scripts/marketplace-update/test-update-own-plugins.sh` (macOS only, so not in CI) and copy both scripts to `~/.claude/marketplace-update/` ([its README](../scripts/marketplace-update/README.md)).
- The judgment-based best-practice rules a script can't measure (`description` quality, progressive disclosure) are audited by the `skill-auditor` plugin on demand — not part of the blocking gate.
- Behavior evals live in `plugins/<name>/evals/<case>/` (`prompt.md` + `graders/*.md`) and run with `claude plugin eval ./plugins/<name> --trust-plugin --no-publish` (Claude Code ≥ 2.1.269), which scores each case with and without the plugin. Runs call the model on your plan, so they are manual, not a CI gate. An `--allow-tools` grant covers every case in a run; cases that need different grants carry tags and run separately. Grade long replies with `regex` graders and keep `llm` graders for short, concrete PASS/FAIL criteria — the default judge misreads long replies (see [PITFALLS.md](./PITFALLS.md)). Add or update cases when changing a skill's `description` or behavior.
- `prompt-creator` is the pilot: run `--tag online --allow-tools "WebFetch(domain:code.claude.com)"`, then `--tag offline` with no grant. Without the grant its online cases take the fallback path and fail. `linear-flow` carries four negative cases (`--ablation none` is enough for them). `marketing-skills` carries 17 `trigger-*` cases that only check which skill fires: `claude plugin eval ./plugins/marketing-skills --trust-plugin --no-publish --ablation none`. `--tag new-skill` or `--tag existing-skill` runs one group. Its 2 `seo-audit` cases check behavior, so run them with both arms: `--tag behavior`, without `--ablation none`. Every per-skill `evals/evals.json` is legacy: no runner reads them, so convert them to cases rather than extending them.
- `agent-operating-model` needs fixtures and write grants: `claude plugin eval ./plugins/agent-operating-model --trust-plugin --no-publish --scaffold --ablation with-without --allow-tools Write Edit "Bash(find *)" "Bash(wc *)" "Bash(git *)"`. Without the grants its "nothing written before approval" checks pass trivially. Without `--scaffold` every case runs in an empty folder: the update-mode cases then report "no operating model found", and their "no floor proposed" and "nothing written" checks pass trivially. `--ablation with-without` is what gives `approved-writes-files` a baseline arm, since it resumes a `history_file`; it changes nothing for the other cases. Headless runs deny writes under `.claude/`, so that case grades the agent files through the `Write` calls' inputs ([PITFALLS.md](./PITFALLS.md)). Its baseline arm still replays the recorded turns, which already hold the loaded skill, so its `Δ` is about 0 by construction: read it as a write check, not a measure of the plugin.

---

## Diagramming

> Mermaid only (plain text → agent-readable, diffable, renders for humans; never an exported image). Diagram a flow only when it has branching, ordering that matters, or 4+ non-obvious relationships AND is stable. Otherwise use prose, tables, or ASCII trees. Topology goes in the diagram; constraints ("idempotent", "never retry on 4xx") go in prose beside it. Derive strictly from code, cap ~7 nodes (split bigger flows), and update any diagram in the same commit as the code change it depicts.

---

## Documentation maintenance

These files are living documents. Every change updates, in the same commit, every piece of information in them that it makes stale; the map below says where each kind of change lands:

- Architectural change (manifest layering, install flow) → `docs/ARCHITECTURE.md` (and any Mermaid diagram it depicts, in the SAME commit).
- New/changed plugin or skill → `docs/FEATURES.md`.
- Discovered a gotcha → `docs/PITFALLS.md`.
- Stack change (new format, validation tooling, CI) → `docs/STACK.md`.
- Scope or requirements change → `docs/PRD.md` and `docs/SUMMARY.md`.
- New coding rule, banned shortcut, or workflow convention → add HERE (the source of truth).
- Phase reached or priorities shifted → `docs/ROADMAP.md`.
- An audit run (a tool's report plus this repo's triage of it) → `docs/audits/<tool>-<YYYY-MM-DD>.md`, linked from the ROADMAP item it serves.

A stale living doc is a failure, never a choice noted in the commit. No brief, scope or file list excludes the living docs, and an agent's report names the living docs it checked and the ones it changed.

---

## Where conventions live

| Scope | File |
|---|---|
| This file | Project-wide coding rules |
| Past failures + fixes | `docs/PITFALLS.md` |

When establishing a new convention (in code review, brainstorming, direct user instruction), add it HERE in the same PR.

> Note: this is a **single-scope** repo for conventions. Although `plugins/` looks like a monorepo, every plugin follows the *same* authoring conventions (this file) — there are no plugin-specific coding rules, so no per-plugin `CONVENTIONS.md` is scaffolded. If a single plugin ever grows genuinely distinct rules, give it its own `plugins/<name>/docs/CONVENTIONS.md` and have it link back here, with service-level rules overriding these on conflict.
