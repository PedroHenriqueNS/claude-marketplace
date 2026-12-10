# Architecture

This repo is a **catalog**, not a program. Its "architecture" is three nested layers of manifest plus the content they point at, and the install-time flow that resolves them. There is no runtime here — Claude Code is the runtime; this repo is data it reads, plus a few scripts that Claude runs when a skill tells it to.

## The three manifest layers

| Layer | File | Owns |
|---|---|---|
| Marketplace | `.claude-plugin/marketplace.json` | The catalog: marketplace `name`, `owner`, and the list of plugins with their relative `source` paths and versions. |
| Plugin | `plugins/<name>/.claude-plugin/plugin.json` | One plugin's identity: `name`, `version`, `description`, `author`, `keywords`. |
| Skill | `plugins/<name>/skills/<skill>/SKILL.md` | The actual capability — the prompt/instructions Claude loads when the skill triggers. Optional `references/`, `templates/` siblings (and a legacy `evals/evals.json`). |

The key non-obvious fact: a plugin's `version` and `description` are each written **twice** — in its `plugin.json` and in its `marketplace.json` entry — and each pair must match. `scripts/check_compliance.py` hard-fails on drift in either.

## Repository layout

```
claude-marketplace/
├── .claude-plugin/
│   └── marketplace.json              # catalog: name "pedrohenriquens", owner, 12 plugins
├── plugins/
│   └── <plugin>/
│       ├── .claude-plugin/
│       │   └── plugin.json           # plugin identity + version
│       ├── evals/<case>/             # eval cases for `claude plugin eval` (prompt.md + graders/; optional case.yaml, scaffold.sh, history.jsonl)
│       ├── scripts/                  # optional helper scripts that skills call (marketing-skills, agent-operating-model, project-initializer, skill-auditor)
│       ├── templates/                # optional, shared by two or more of the plugin's skills
│       └── skills/
│           └── <skill>/
│               ├── SKILL.md          # the capability
│               ├── references/       # optional deep-dive docs (progressive disclosure)
│               ├── templates/        # optional output templates
│               └── evals/evals.json  # legacy eval notes; no runner reads them
├── scripts/check_compliance.py       # the repo's own compliance gate
├── scripts/marketplace-update/       # SessionStart hook that updates this marketplace's installs (copied to ~/.claude)
├── tests/                            # unit tests for the plugin scripts; not copied on install
├── docs/                             # this living documentation
├── README.md
├── NOTICE                            # third-party attribution (marketing-skills; adapted material's licenses ship in the plugin)
├── .gitignore
└── .gitattributes                    # text=auto → LF normalization
```

The indentation **is** the diagram — agents parse these paths natively, so no graph is needed for structure.

## Install-time resolution

What happens when a user adds the marketplace and installs a plugin:

```mermaid
flowchart TD
    A["plugin marketplace add (path or owner/repo)"] --> B["Claude Code reads marketplace.json"]
    B --> C["plugin install name@pedrohenriquens"]
    C --> D["Resolve source path to plugins/name"]
    D --> E["Load plugins/name/plugin.json"]
    E --> F["Register skills as plugin:skill"]
```

**Constraints** (the diagram shows order; these are the rules it can't carry):

- `source` is a path **relative to the repo root** (`./plugins/<name>`), so the whole catalog resolves from one repo — local path or GitHub `owner/repo` both work without per-plugin packaging.
- The install suffix is the **marketplace name** (`@pedrohenriquens`), not the repo/folder name (`claude-marketplace`). They differ on purpose: `claude-*` names are reserved.
- Installed skills are **namespaced** `<plugin>:<skill>` (e.g. `marketing-skills:seo-audit`). Skill names need only be unique within their plugin, not globally.
- Install copies the plugin folder to `cache/<marketplace>/<plugin>/<version>/` and nothing above it. A script must therefore sit inside its plugin, and its path changes with each version. `${CLAUDE_PLUGIN_ROOT}` points at that folder, but Claude Code replaces it in a `SKILL.md` body, not in reference files. See [CONVENTIONS.md › Plugin scripts](./CONVENTIONS.md#plugin-scripts).
- `plugin.json` version and the `marketplace.json` entry version must agree, or installs pick up the wrong/stale version. Bump both together.

## Key design decisions

- **Single-repo catalog.** Every `source` points inside this repo rather than at external repos, so one clone/push distributes everything. Trade-off: this repo grows with each plugin, but there's no submodule or multi-repo coordination.
- **No build step.** Skills are authored Markdown; manifests are hand-written JSON; plugin scripts are single Python files that use only the standard library. The only "tooling" is `claude plugin validate`, the compliance script and `unittest`. This keeps contribution friction near zero.
- **Derived content is isolated and attributed.** `marketing-skills` is recreated from a third party and fenced off behind [../NOTICE](../NOTICE); everything else is original. See [CONVENTIONS.md](./CONVENTIONS.md).

## Related docs

- [STACK.md](./STACK.md) — the manifest formats and validation tool in detail
- [CONVENTIONS.md](./CONVENTIONS.md) — rules for authoring plugins and skills
- [FEATURES.md](./FEATURES.md) — what each plugin actually does
- [PITFALLS.md](./PITFALLS.md) — the gotchas this layout has already produced
