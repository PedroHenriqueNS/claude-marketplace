# Stack

Deliberately minimal. There is no package manager or build system, and the only language runtime is the Python 3 already on the machine, for a few scripts. Otherwise the "stack" is the Claude Code plugin spec plus the formats its manifests use.

## What we use

| Thing | Role | Notes |
|---|---|---|
| **Markdown** | Skill content (`SKILL.md`), references, templates, all docs | The primary "source code". Skills are prompts/instructions, not compiled artifacts. |
| **JSON** | Manifests (`marketplace.json`, `plugin.json`), legacy per-skill evals (`evals.json`) | Shape is dictated by the Claude Code plugin spec. |
| **Claude Code CLI** | The runtime, the validator, and the eval runner | `claude plugin validate` is the manifest gate. `claude plugin eval` (≥ 2.1.269) runs behavior evals by hand; Homebrew's stable `claude-code` cask can lag that version, `claude-code@latest` tracks it. |
| **Python 3 (stdlib only)** | Compliance gate script, plugin scripts and their tests | `scripts/check_compliance.py` — version and description sync, frontmatter and Agent Skills limits, dead links, reserved names. `plugins/marketing-skills/scripts/` — read-only page checker and calculators (Python 3.9+, optional for users: each skill says what to do without them). `tests/` — `unittest`, no internet; the certificate tests need the `openssl` command and are skipped without it. No pip deps. |
| **POSIX `sh` + `jq` + `lockf`** | The owner's `SessionStart` hook that keeps installs current | `scripts/marketplace-update/` runs the `claude` CLI. It needs macOS for `lockf`, and its test isn't in CI ([README](../scripts/marketplace-update/README.md)). |
| **GitHub Actions** | CI gate | `.github/workflows/validate.yml` runs the unit tests (Python 3.9 and the latest 3.x), the compliance script + `claude plugin validate` on PRs and pushes to `main`. Activates once the repo has a remote (Phase 1). |
| **Git** | Versioning + distribution | Remote install resolves a GitHub `owner/repo`; local install resolves a path. |
| **`.gitattributes` `text=auto`** | Line-ending normalization | Repo stores LF; checkout is native per platform. Matters because content was authored on Windows (`C:/Users/...`) and Unix. |

## What we deliberately do NOT use

- No `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod` — there are no dependencies to manage: the plugin scripts, their tests and the compliance script use only Python's standard library.
- No bundler, transpiler, or third-party test framework — `unittest` covers the plugin scripts, `claude plugin validate` plus `scripts/check_compliance.py` cover mechanical correctness, `claude plugin eval` (part of the CLI) covers behavior, and judgment-based skill quality is audited by the `skill-auditor` plugin on demand.
- No third-party Python/Node packages — every script is stdlib-only, so CI needs no install step for them.
- No external services, databases, or message brokers **in this repo**. The page checker in `marketing-skills` only reads the public URLs the user asks about, their redirects, and the sites' `robots.txt` and sitemaps. We [looked for a Search Console MCP server](./audits/search-console-mcp-2026-11-30.md) instead of building a reader, and none ships with the plugin. One plugin, `linear-flow`, depends at *runtime* on a Linear MCP server the user configures in their own session — nothing this repo builds, vendors, or validates. Its skills name no tools, and every one of them stops with a clear message when none is present. Its `ln-ship-loop` skill additionally reads git and, where available, a host CLI (`gh`, `glab`) to find a pull request; that CLI is optional, and a lookup that fails is reported as unknown rather than as "no PR".

## Manifest reference (what the spec requires of us)

- **`marketplace.json`** — `name`, `owner`, and `plugins[]`. Each plugin entry: `name`, `source` (relative path `./plugins/<name>`), `version`, `description`, `author`.
- **`plugin.json`** — `name`, `version`, `description`, `author`, optional `keywords`.
- **`SKILL.md`** — YAML frontmatter (`name`, `description`) then the skill body. `description` is what drives triggering — see [CONVENTIONS.md](./CONVENTIONS.md).

## Versions

Every plugin sits at **`0.1.0`** in both its `plugin.json` and `marketplace.json` entry, except `nestjs-api-architect` at **`0.1.1`** (manifest descriptions synced), `skill-auditor` at **`0.3.0`** (`0.2.0` measures with `/skill-doctor` and `prompt-audit`; `0.3.0` adds the `check_skills.py` frontmatter checker), `to-prd` and `azure-devops-card` at **`0.2.0`** (fixes from the 2026-09-23 prompt audit), `marketing-skills` at **`0.9.0`** (`0.2.0` took the prompt-audit fixes and synced its manifest descriptions; `0.2.1` removed most references to upstream tool files it never shipped; `0.3.0` added untrusted-data rules, neutral verifier options, the lost international SEO checklist and fact fixes from the upstream review; `0.4.0` brought upstream's improvements to 39 skills; `0.5.0` added the read-only page checker and the calculators; `0.6.0` added six upstream skills, a co-marketing reference and 17 trigger evals; `0.6.1` corrected the GTM Consent Mode guidance and the decorative-image checks; `0.6.2` fixed wrong facts and missing limits in five current skills; `0.7.0` ported the approved rules from the second upstream review; `0.8.0` ported its approved "port with changes" rows; `0.9.0` added rendering checks to `seo-audit`, the migration reference and the page checker), `agent-operating-model` at **`0.7.0`** (`0.2.0` added rules learned from running a generated model; `0.3.0` added per-area practices files and the owner working style pack; `0.4.0` added delegation, dispatch and wait rules, a decision register and per-task worktrees; `0.5.0` added validated skills per agent, editable floor and report language, budgets per task and a rotation checklist; `0.6.0` added the `repo_signals.py` signal collector; `0.7.0` added one fix round per task, turn caps, rotation by context, the dispatch line, the protocol import and `dispatch-check.py`), `linear-flow` at **`0.3.2`** (`0.2.0` gained the PR relation gate; `0.3.0` anchored its bare trigger phrases to Linear; `0.3.1` split project and issue naming patterns; `0.3.2` keeps MCP reads small), `project-initializer` at **`0.5.1`** (`0.2.0` gained a second skill, `update-for-model`; `0.2.1` moved its doc URLs to `platform.claude.com`; `0.3.0` gained a third, `refresh-docs`, and plugin-root templates; `0.4.0` added the `docs_inventory.py` survey script; `0.4.1` closed the living-docs skip loophole; `0.5.0` added the `AGENTS.md` decision index; `0.5.1` reads a linked doc whole) and `prompt-creator` at **`0.3.1`** (`0.2.0` gained request classification and a rebuilt fallback checklist; `0.3.0` gained explicit model assignment for prompts that dispatch work; `0.3.1` moved its evals to `claude plugin eval` and refreshed its model fallback for Opus 5.5). Twelve plugins, 69 skills. The two files must always agree — `scripts/check_compliance.py` hard-fails on drift. The Claude Code plugin spec version is whatever the installed `claude` CLI supports — there's no pin in this repo.

> TODO: Pin a minimum supported `claude` CLI version here if remote consumers ever report spec-compatibility issues.

## Authoritative source for the spec

The plugin/marketplace manifest formats are owned by Claude Code, not this repo: <https://code.claude.com/docs/en/plugin-marketplaces>. When the spec and this doc disagree, the spec wins — update this file.
