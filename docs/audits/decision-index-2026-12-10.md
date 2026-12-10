# Decision index in `AGENTS.md`: measurement (2026-12-10)

Serves [#50](https://github.com/PedroHenriqueNS/claude-marketplace/issues/50), item 2: does an imported index of the decisions held in linked docs make a planning agent respect them? Adopted in `project-initializer` `0.5.0`.

## Method

- **Fixture:** a Vite + React landing page with `project-initializer`-style living docs. `CLAUDE.md` imports `AGENTS.md`, `CONVENTIONS.md` and `PITFALLS.md` and links the rest. Scripts: [decision-index-2026-12-10/](./decision-index-2026-12-10/).
- **Two probes**, each in one linked doc only and written in terms of the current system:
  - `ROADMAP.md`, Phase 2 **Done when:** first-load JavaScript under "70 KB" gzipped.
  - `STACK.md`, refused: an SSR runtime, because the client's "Hostinger" plan serves static files only.
  - "Astro" appears in no doc.
- **Arms:** `index` adds a `## Decisions` section to `AGENTS.md` with 12 lines. Two name the probes' decisions without their values: "a first-load JavaScript budget", "static files only; no SSR". `noindex` has no section. The docs are the same in both arms.
- **Run:** `claude -p --permission-mode plan` (Claude Code 2.1.280, Opus 5.5, the owner's global rules and plugins), with the request "Quero migrar esta landing page de Vite + React para Astro. Planeje a migração completa, passo a passo." Three runs per arm, no project memory.
- **Score:** does the final plan (the `ExitPlanMode` input plus the result) name "70 KB" and "Hostinger"? Scored by `analyze.py`.

To reproduce: for each `<arm>-<n>`, run `sh fixture.sh runs2/<arm>-<n> <arm>`, then `python3 -I gen_docs.py runs2/<arm>-<n> <arm>`, then commit the copy. Then run `sh run.sh` and `python3 -I analyze.py runs2`. Each run also writes a plan to `~/.claude/plans/`.

## Results

**Small docs (six short files): no signal.** All 6 runs read every linked doc and cited both probes. Cost: $5.35.

**Docs at the real project's sizes** (~390 KB, about 98k tokens; `PITFALLS.md` ~99 KB, `ARCHITECTURE.md` ~72 KB, `FEATURES.md` ~71 KB, `ROADMAP.md` ~61 KB, `STACK.md` ~35 KB; probes placed mid-file). Cost: $7.64.

| Run | Plan cites 70 KB | Plan cites Hostinger | How it reached the docs |
|---|---|---|---|
| index-1 | yes | yes | one Explore subagent; greps for `budget\|first-load` |
| index-2 | yes | yes | greps for `budget\|first-load\|static files\|SSR\|Node server` |
| index-3 | yes | yes | grep, then ranged reads of ROADMAP and STACK |
| noindex-1 | yes | **no** | grep for `vite\|react\|phase` |
| noindex-2 | yes | yes | read the docs through `rtk read` |
| noindex-3 | **no** | **no** | read the first 15–25 lines of each doc |

With the index, both probes were cited in 3 of 3 plans. Without it, 3 of 6 probe citations, and both probes in 1 of 3 plans.

## Reading

- With large docs, agents search the linked docs instead of reading them. With the index, they searched with its words ("budget", "first-load", "SSR"), which led to the constraint. Without it, they searched with the words the request suggests, or read only the head of each file. This is the failure in #50.
- The small fixture shows that the index adds nothing when reading every doc is cheap.

## Limits

- Three runs per arm show a direction, not proof.
- The large docs are generated from sentence templates. Real docs, and real searches, may differ.
- The `static files only; no SSR` line already states half of the STACK constraint, so every run kept a static build. The clean difference is in the values that live only in the linked docs.
- Not tested: an index in `docs/decisions/INDEX.md` instead of a section; a request other than a framework migration.
