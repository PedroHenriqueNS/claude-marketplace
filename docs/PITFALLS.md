# Pitfalls

Gotchas and non-obvious constraints — past failures and how they were resolved. Forward-looking *rules* live in [CONVENTIONS.md](./CONVENTIONS.md); this file records the failure modes that motivated them. Each entry is dated.

## 2026-06-26 — Reserved marketplace name prefix

**Symptom:** marketplace named `claude-*` was rejected — `claude-*` and `anthropic-*` are reserved by Claude Code.

**Resolution:** the internal marketplace **name** is `pedrohenriquens` (used in the install suffix `@pedrohenriquens`), while the repo/folder stays `claude-marketplace`. They intentionally differ. See git history (`d275a79`, `e4f6c07`).

**Apply:** never start a marketplace `name` with `claude-`/`anthropic-`. The install suffix follows the marketplace `name`, not the folder.

## 2026-06-26 — Version written in two places

**Symptom:** a plugin's `version` lives in both `plugin.json` and its `marketplace.json` entry; they can silently drift, and installs then pick up a stale/wrong version.

**Resolution:** treat the two as one fact — bump both in the same commit. Now enforced: `scripts/check_compliance.py` hard-fails on drift, and CI runs it on every PR/push (`.github/workflows/validate.yml`).

**Apply:** when bumping a plugin, grep for its version in both files before committing.

## 2026-06-26 — Relative `source` paths must stay valid

**Symptom:** each plugin's `source` in `marketplace.json` is a path relative to repo root (`./plugins/<name>`). Renaming or moving a plugin folder without updating the catalog breaks install with no obvious error at author time.

**Resolution:** keep `source` paths and folder names in lockstep; validate with `claude plugin validate .` after any move/rename.

**Apply:** moving a plugin folder is a two-file change — the folder and its `marketplace.json` `source`.

## 2026-06-26 — Derived content carries license obligations

**Symptom:** `marketing-skills` is recreated from a third-party repo. Distributing it publicly without honoring the upstream license is a real risk.

**Resolution:** provenance is recorded in [../NOTICE](../NOTICE); the obligation to review the upstream LICENSE before public distribution is gated in [ROADMAP.md](./ROADMAP.md) Phase 1.

**Apply:** before any public push that exposes `marketing-skills`, read the upstream LICENSE and honor its attribution/redistribution terms.

## 2026-06-26 — Line endings across platforms

**Symptom:** content authored on both Windows (paths like `C:/Users/...` appear in the README) and Unix can introduce mixed CRLF/LF diffs.

**Resolution:** `.gitattributes` sets `* text=auto`, normalizing to LF in the repo with native checkout per platform.

**Apply:** don't disable `text=auto`; if a diff looks like it changed every line, it's a line-ending issue, not a content change.

## 2026-07-31 — Version numbers also drift in doc prose, not just the manifests

**Symptom:** a plugin's version is duplicated in prose across `docs/FEATURES.md`, `docs/STACK.md`, and `docs/ROADMAP.md`, in addition to `plugin.json` and its `marketplace.json` entry. `scripts/check_compliance.py` only compares the two manifests, so a stale version in one of those docs passes the gate silently. This has now been caught by review twice, both times on `linear-flow`.

**Resolution:** treat the docs as part of the same fact as the manifests when bumping a version; review is currently the only thing catching drift in the prose copies.

**Apply:** when bumping a plugin's version, grep all three docs (`FEATURES.md`, `STACK.md`, `ROADMAP.md`) for the plugin name, not just the two manifests.

## 2026-09-23 — Description written in two places

**Symptom:** a plugin's `description`, like its version, lives in both `plugin.json` and its `marketplace.json` entry. Two plugins (`marketing-skills`, `nestjs-api-architect`) had drifted unnoticed. Since Claude Code 2.1.265 the Installed tab and `claude plugin details` show the marketplace text, so an edit made to `plugin.json` alone no longer reaches users.

**Resolution:** both synced to the marketplace text; `scripts/check_compliance.py` now hard-fails on description drift, as it does on version drift.

**Apply:** edit a plugin's description in both manifests in the same commit.

## 2026-09-23 — A personal skill hides the bundled one with the same name

**Symptom:** `/claude-api prompt-audit` loaded a months-old personal copy of `claude-api` (a symlink in `~/.claude/skills/`) with no `prompt-audit` subcommand. A skill in a personal or project location replaces a bundled skill of the same name, and the session silently served the old copy.

**Resolution:** the symlink was moved out of `~/.claude/skills/` for the audit and restored afterwards; the session picked up the bundled skill once its listing refreshed. `skill-auditor` now tells the user this is the likely cause when the subcommand isn't recognized.

**Apply:** if a bundled command behaves like an old version, look for a same-named skill in `~/.claude/skills/` or `.claude/skills/` before debugging the command.

## 2026-09-23 — `claude plugin eval`: an old CLI, then four defaults

**Symptom:** on Claude Code 2.1.267 every `claude plugin eval` call, `init --bare` included, exited 1 with "currently in early access". Homebrew's `claude-code` cask tracks the stable channel, which had not reached 2.1.269, the release that made the command generally available.

**Resolution:** the live [plugin-evals](https://code.claude.com/docs/en/plugin-evals) page ties that message to a build predating general availability. Switching to the `claude-code@latest` cask (2.1.280) unblocked it. Four defaults then shape every run:

- cases are read from `plugins/<name>/evals/`, not from a skill's own `evals/` folder;
- without a terminal, a run refuses a directory it has not trusted yet — pass `--trust-plugin` for your own plugins;
- an `--allow-tools` grant applies to every case in the run, so a case that must run *without* a tool (prompt-creator's `offline` case) is selected by tag and run on its own;
- the HTML report is published to claude.ai unless you pass `--no-publish`.

The first pilot run also showed the default judge (haiku) failing compliant 3–4 KB replies and passing violating ones on the same rubric. The runner's docs say to suspect the judge first when a skill fires but the with/without delta is negative.

**Apply:** check `claude --version` is ≥ 2.1.269 before debugging a suite, and run evals with `--trust-plugin --no-publish`. Read a failing run's reply (the `evidence` field in `results/<run>/aggregate-result.json`) before blaming the skill, and move long-reply checks to `regex` graders.

## 2026-10-27 — Headless eval runs cannot write under `.claude/`

**Symptom:** in a `claude plugin eval` run granted `Write`, a write to `.claude/agents/<name>.md` is denied ("don't ask" permission mode), while `CLAUDE.md` and `docs/` in the same run are written. Granting `Write(.claude/**)` and `Edit(.claude/**)` explicitly did not change it (probe, Claude Code 2.1.280). Separately, `regex` graders reject inline `(?i)`; case-insensitivity goes in `flags: i`, and there is no `min`/`max` on a regex — a repeated group such as `(X[\s\S]*?){3}` asserts "at least three".

**Resolution:** `agent-operating-model`'s `approved-writes-files` case grades the agent files through `tool_used: Write` with an `input_match` on `.claude/agents/`, and its model- and effort-floor checks match those same `Write` inputs, anchored on `"file_path"`. A regex over the whole `trace` would pass on the templates the skill reads, which hold `model: opus` themselves. The generated agent files were validated by rebuilding them from those inputs and running `claude plugin validate` on the directory. A check for full model IDs must look at `Write` inputs, not the whole `trace`: the trace's own metadata names the session model by full ID.

A recorded `history_file` also carries the recorder's environment (sandbox paths, plugin names, the account e-mail in the session context). Scrub it before committing, and ignore the UUID-named transcript the runner writes beside it. It also pins the recorder's plugin path: on the resumed turn the skill reads its templates from a path that does not exist in the run, so the case's prompt asks for the skill to be loaded again.

**Apply:** a case that expects files under `.claude/` grades the tool calls, not `file_exists`. Confirm grader keys on the live [plugin-evals](https://code.claude.com/docs/en/plugin-evals) page before writing them.

## 2026-11-03 — A recorded proposal goes stale when the skill changes

**Symptom:** after `agent-operating-model` `0.3.0` added practices files and the one-area-per-lead rule, `approved-writes-files` wrote nothing in two of three runs. The resumed turn reloads the current skill, sees that the `0.2.0` proposal recorded in `history.jsonl` no longer matches what it would write, and asks for a new "yes", which is the right behavior (nothing unapproved gets written).

**Resolution:** re-recorded the history from a `monorepo-proposes-leads` run of the new skill (`--case monorepo-proposes-leads --runs 1 --keep-temp`; the transcript is under the kept sandbox's `config/projects/`). The scrub dropped the `session_context` and `sandbox_instructions` attachments and re-linked their children's `parentUuid`, mapped the plugin path to `/path/to/claude-marketplace/plugins` and home paths to `/path/to/home`, and checked for zero e-mail or user-path hits.

**Apply:** a change to what the skill proposes or writes means re-recording `approved-writes-files/history.jsonl` in the same change.

## 2026-11-25 — A grader anchored to a bucket word misses changes shown as diff lines

**Symptom:** `rerun-applies-0-4-deltas` scored below 1.00 with the plugin: its three `adjusts-*` regexes required the word "adjust" within 600 characters of the expected change, but the answer showed the 0.4.0 corrections only as `+` lines of a diff of the protocol, with no "Adjust" heading near them.

**Resolution:** each pattern takes either form, `(?:adjust[\s\S]{0,600}|(?:^|\n)[ \t]*\+[^\n]*)(<change>)`. Re-run on 2026-11-25 (`--runs 1`): 1.00 with the plugin, 0.17 without.

**Again on 2026-11-28 (`0.5.0`):** `adjusts-brief-opener` failed 3 of 3 runs whose answers did propose the brief's opener, once in a bulleted list of the rewritten protocol's sections and once paraphrased ("open with your request"); its pattern now also takes any bullet line and that paraphrase, proved on the three kept traces and on a copy with the proposal removed.

**Apply:** a grader for "the answer proposes change X" matches every form the answer can take (a heading, a bullet, a diff `+` line, a plain paraphrase), and is proved against a real trace that should pass and a counterexample that should fail before it is committed.

## 2026-11-30 — Derived content drifts from upstream, and its "dead" references point there

**Symptom:** `marketing-skills` references to missing files (`ga4.md`, `tools/clis/*.js`) were deleted as dead without opening upstream, where they all exist. The first improvement analysis also skipped the upstream diff and missed wrong facts, lost content and missing prompt-injection rules. The sweep that declared the references gone only checked table rows.

**Resolution:** our copy was matched to upstream `8bfcdff` (v2.5.1) and reviewed against `2bf95ed` ([audit](./audits/upstream-marketingskills-2026-11-28.md)). Upstream itself had errors, sponsored placements and unsafe instructions, so each fix was checked against a primary source before it landed.

**Apply:** start any work on a derived plugin with the upstream diff since our copy. Read upstream, never run it. Check each change for injection, unsafe automation and sponsored tools, confirm dated facts with the vendor, and sweep whole files, not only tables.

## 2026-11-30 — An editing tool decoded an escape inside a security rule

**Symptom:** `ad-creative`'s review page tells the agent to escape `<` in its JSON data. The saved reference said to replace `<` with a plain `<`, so it protected nothing. A test page built by that rule ran injected script. The template itself was right, and testing only the template missed the bug. An editing tool probably decoded the Unicode escape when the file was written.

**Resolution:** the line was rewritten with the escape built from its character code (`chr(92) + 'u003c'`), and its bytes were checked. The browser test now builds its data by following the reference's own rule.

**Apply:** after writing an escape sequence into a file, check its bytes. Test a security rule by following the written instruction, not only the code it describes.

## 2026-11-30 — Copying browser rules made a checker hide real tags

**Symptom:** `check_pages.py` skipped tags inside titles, textareas and SVG, as browsers do. On macOS's Python 3.9.6, a title such as `if a<b then` left the title open, so the checker reported "no noindex" on a page that had one. The tests passed on both Python versions, and only the second security review found it.

**Resolution:** a simpler parser, plus a search of the HTML text. If the parser finds no tag but the search does, the result is `mentioned_but_not_parsed`. The first version searched for bare words and wrongly flagged 3 of 5 ordinary sites, so for everything except JSON-LD it now looks only inside `<meta>` and `<link>` tags. The last review also found that `http.client` treats an early end of the connection as the end of the headers, which could hide an `X-Robots-Tag`. Those replies are now refused.

**Apply:** when "not found" matters, add a second, simpler check instead of copying more browser rules. Test on `/usr/bin/python3` too: CI's 3.9 is a newer patch. After changing a check, run it on real pages to catch false alarms.

## 2026-11-30 — A reference can't find its plugin's scripts through a link or a variable

**Symptom:** Claude Code replaces `${CLAUDE_PLUGIN_ROOT}` in a `SKILL.md`, but references are read as plain files. When a reference only linked to `calc.py`, Sonnet searched for the file with `find` instead of following the relative link, and the search was blocked.

**Resolution:** references now give the full command, `python3 -I "<this file's folder>/../../../scripts/calc.py" …`. In a temporary install, Sonnet worked out the path and ran the script, after two blocked attempts. `tests/test_marketing_script_paths.py` checks that every such command points to a real script.

**Apply:** give a command, not a link, and test it from an installed copy. Models may still do simple sums themselves, so the skill must also work without the script.

## 2026-11-30 — A comma in a number can look like a list

**Symptom:** `calc.py` used commas for ranges and lists, so `--annual-spend 2,400` silently became a range from 2 to 400, and `1,500,250` became three revenues.

**Resolution:** ranges use `LOW:HIGH`, lists use spaces, and commas are always refused.

**Apply:** don't use a character that people put inside numbers to separate values. Test inputs that someone could reasonably type, not only broken ones.

## 2026-11-30 — `ubuntu-latest` moved to a release without Python 3.9

**Symptom:** the new `tests (3.9)` CI job failed before running any tests: "The version '3.9' with architecture 'x64' was not found for Ubuntu 26.04". The matrix then cancelled the 3.x job, so nothing showed whether the tests passed on Linux. The Python versions list had been checked for 22.04 and 24.04, but not the release that `ubuntu-latest` uses.

**Resolution:** the 3.9 job uses `ubuntu-24.04`, and the matrix sets `fail-fast: false`.

**Apply:** pin the runner for an old language version, and check that version against the release the job really uses. Set `fail-fast: false` when each job's result matters.

## 2026-11-30 — A TLS protection worked on every local Python, but not on 3.9 with OpenSSL 3

**Symptom:** on Linux CI, Python 3.9.25 accepted a TLS connection cut without its closing message as a complete page, so a missing tag could be reported as "not found". Local tests and three security reviews, which used 3.14 (OpenSSL) and macOS's 3.9.6 (LibreSSL), missed it.

**Cause:** Python 3.9 turns on `OP_IGNORE_UNEXPECTED_EOF` when built with OpenSSL 3, which makes `suppress_ragged_eofs=False` useless. The TLS tests also replaced `tls_context()` with their own context, so they couldn't have tested a fix in it.

**Resolution:** `tls_context()` turns the option off. The tests use the real `tls_context()`, starting with the option on wherever the TLS library has it. Once the option was off, CI showed that 3.9 on OpenSSL 3 reports the cut as a plain `SSLError` with the reason `UNEXPECTED_EOF_WHILE_READING`, not as `SSLEOFError`. The checker now accepts both, and a test simulates each one on every version. Two other tests expected behavior that changed in Python 3.15 (`<!-->` comments and its limit on `100 Continue` replies). They now check the result that matters.

**Apply:** a security default depends on both the Python version and its TLS library, so set it explicitly. Test the real settings, not a copy built in the test. If a result can vary between versions, test the guarantee, not one version's exact output.

## 2026-11-30 — context-mode reads the main checkout, not the worktree

**Symptom:** in a worktree session, `ctx_execute` couldn't find files that were in the worktree. It runs in the main checkout, so a relative path can silently read another branch.

**Resolution:** the main checkout was clean and at the same commit, so earlier comparisons still held. Later scripts used absolute paths.

**Apply:** in a worktree, use absolute paths in context-mode code. Check `pwd` and `git rev-parse HEAD` there before you trust a comparison.

## 2026-11-30 — A browser test of link code reached a real website

**Symptom:** a test of code that changes booking links expected to cancel the click. The click wasn't canceled, so the browser requested a page from the real booking site.

**Resolution:** the request used a made-up path and ID. Later browser tests replaced the site's address with a local server, and the code tests ran in Node with the network blocked.

**Apply:** before testing link or tag code in a browser, replace every outside address with a local one. Don't count on canceling the click.

## 2026-11-30 — One matching sentence is not a checked page

**Symptom:** for the GTM Consent Mode fix, the source check confirmed the field names but missed the page's Tag Manager section. Two drafts had mistakes: the first only used `gtag` calls, and the second overstated an EEA rule and left out Google's page-code option. The alt text fix came from W3C's page on decorative images, but missed its page on functional images. It could have led to an icon-only link with no name.

**Resolution:** a recheck before editing and an independent review caught these problems before commit. We then read the full relevant sections and the pages for nearby cases.

**Apply:** before proposing a fix, read the whole section for the reader's setup, including its scope, exceptions and fallback. Then check the cases that the old rule covered and the new one might miss.

## 2026-11-30 — Installed plugins fell behind the repo, and nothing updated them

**Symptom:** a session ran `agent-operating-model` 0.1.0 while the repo was at 0.5.0, and 8 of the 11 installed plugins were behind. Nothing warned about it ([#47](https://github.com/PedroHenriqueNS/claude-marketplace/issues/47)).

**Cause:** auto-update is off by default for a third-party marketplace, and Desktop sessions run with `DISABLE_AUTOUPDATER=1`, which turns off the whole pass. Its only override, `FORCE_AUTOUPDATE_PLUGINS=1`, also covers every other marketplace with auto-update on. The cache can still hold a newer version than the install record: after a marketplace refresh, loading the plugins (`claude plugin list`, `/reload-plugins`) downloads the new version, but leaves the installed one unchanged. Content pushed without a version bump never reaches an install (`already at the latest version`).

**Resolution:** a `SessionStart` hook ([scripts/marketplace-update/](../scripts/marketplace-update/README.md)) runs `claude plugin marketplace update` and `claude plugin update` for this marketplace only. Those manual commands work under `DISABLE_AUTOUPDATER=1`. It skips `claude -p` and Agent SDK sessions: on 2026-12-02, batches of headless test runs fired it hundreds of times.

**Apply:** after a plugin change lands on `main`, install it right away and compare `claude plugin list` with `plugin.json`. The hook only catches what that step misses. Bump the version in every change to a plugin.

## 2026-12-10 — A page's title needs its own decoding, and SVG has titles too

**Symptom:** the page checker's first run on real pages showed python.org's title as `About Python&trade;`. `HTMLParser` doesn't decode character references inside `<title>`, because the checker reads it as raw text so that a stray `<` can't hide later tags. An `<svg><title>` in the body would also have been taken as the page's title.

**Resolution:** the title is decoded with `html.unescape` after parsing, and a `<title>` inside `<svg>` or `<noscript>` is skipped. Tests cover both.

**Apply:** text read from a raw-text element (`title`, `textarea`) still holds `&amp;` and similar references; decode it before comparing or showing it.

## 2026-12-10 — A small fixture can't reproduce a failure that depends on reading cost

**Symptom:** the first measurement of the decision index (#50) used six short docs. All 6 runs, with and without the index, read every doc and cited both constraints, so the run told us nothing.

**Resolution:** the docs were grown to the real project's sizes (~98k tokens). Agents then searched instead of reading, and the index made the difference: 3 of 3 plans against 1 of 3 ([measurement](./audits/decision-index-2026-12-10.md)).

**Apply:** when a failure depends on how much an agent chooses to read, build the fixture at the real sizes, and check that the arm without the fix fails before you trust the comparison.
