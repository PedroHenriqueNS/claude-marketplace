"""Grows a fixture's living docs to the sizes measured in the real project (#50).
Usage: gen_docs.py <dir> index|noindex
Probes stay unique: "70 KB" only in ROADMAP, "Hostinger" only in STACK, "Astro" nowhere."""
import random, sys, pathlib

D = pathlib.Path(sys.argv[1]); MODE = sys.argv[2]
R = random.Random(50)  # same text in every copy

AREAS = ["hero", "services grid", "lead form", "testimonials carousel", "pricing table", "FAQ accordion",
         "footer", "cookie banner", "WhatsApp button", "header menu", "blog teaser", "team section",
         "partners strip", "newsletter box", "map embed", "contact block", "careers page", "legal pages",
         "image pipeline", "font loading", "analytics tags", "consent mode", "sitemap", "robots file",
         "Open Graph tags", "structured data", "404 page", "deploy pipeline", "CI lint job", "preview builds",
         "form spam filter", "UTM capture", "A/B test harness", "accessibility audit", "i18n strings",
         "favicon set", "video hero", "icon sprite", "CSS tokens", "print styles"]
VERBS = ["broke", "regressed", "flickered", "double-fired", "lost its state", "shipped stale copy",
         "failed on Safari", "blocked the main thread", "shifted the layout", "dropped events"]
CAUSES = ["a hydration mismatch between server and client markup", "an effect that ran twice under StrictMode",
          "a CSS rule that relied on source order", "an image without width and height",
          "a third-party script loaded without defer", "a cached service response",
          "a locale-dependent date format", "a missing key on a mapped list",
          "an env variable read at build time instead of runtime", "a font swap without a fallback metric"]
FIXES = ["moved the logic into a single component with an explicit prop", "added explicit dimensions",
         "loaded the script after consent", "pinned the dependency and added a test page",
         "replaced the effect with an event handler", "documented the rule in CONVENTIONS",
         "added a lint rule", "split the bundle at the section boundary", "added a visual check to the PR template"]
OWNERS = ["the client's marketing team", "the agency", "the firm's IT contractor", "the client's SEO consultant"]


def para(n=3):
    out = []
    for _ in range(n):
        a, v, c, f = R.choice(AREAS), R.choice(VERBS), R.choice(CAUSES), R.choice(FIXES)
        out.append(f"The {a} {v} because of {c}; we {f}, and {R.choice(OWNERS)} signed off on the result.")
    return " ".join(out)


def date():
    return f"2026-{R.randint(1, 11):02d}-{R.randint(1, 28):02d}"


def fill(target_bytes, make, middle=None):
    parts, n, inserted = [], 0, middle is None
    while n < target_bytes:
        if not inserted and n > target_bytes * 0.45:
            parts.append(middle); n += len(middle); inserted = True
        s = make(); parts.append(s); n += len(s)
    if not inserted:
        parts.append(middle)
    return "\n".join(parts)


docs = D / "docs"

# PITFALLS (imported) ~24.5k tokens
pit = "# Pitfalls\n\nOne entry per gotcha, dated.\n\n" + fill(98_000, lambda: (
    f"## {date()} — The {R.choice(AREAS)} {R.choice(VERBS)}\n\n**Symptom:** {para(2)}\n\n"
    f"**Resolution:** {para(2)}\n\n**Apply:** never ship a change to the {R.choice(AREAS)} without checking {R.choice(CAUSES)}.\n"))
(docs / "PITFALLS.md").write_text(pit)

# CONVENTIONS (imported) ~9.4k tokens
conv = "# acme-landing — Conventions\n\nCanonical home for project coding rules. When a rule conflicts with another file, this file wins.\n\n" + fill(37_000, lambda: (
    f"## {R.choice(AREAS).capitalize()}\n\n- {para(1)}\n- Rule: the {R.choice(AREAS)} must not depend on {R.choice(CAUSES)}.\n- {para(1)}\n"))
(docs / "CONVENTIONS.md").write_text(conv)

# ARCHITECTURE ~17.9k tokens
arch = ("# Architecture\n\n**Status (2026-11-20):** Phase 1 shipped; Phase 2 in progress.\n\n"
        "A single-page React app built by Vite into `dist/`. The only network call of the core page is the lead form's POST to the client's form service.\n\n"
        + fill(71_000, lambda: (f"## Module: {R.choice(AREAS)}\n\n{para(3)}\n\n**Data flow:** {para(2)}\n\n**Decision:** {para(1)}\n")))
(docs / "ARCHITECTURE.md").write_text(arch)

# FEATURES ~17.5k tokens
feat = "# Features\n\n" + fill(70_000, lambda: (
    f"## {R.choice(AREAS).capitalize()} (v{R.randint(1, 4)}.{R.randint(0, 9)})\n\n- **Purpose:** {para(1)}\n- **Behavior:** {para(2)}\n"
    f"- **Status:** {R.choice(['shipped', 'shipped', 'in progress', 'planned'])} since {date()}.\n"))
(docs / "FEATURES.md").write_text(feat)

# ROADMAP ~15k tokens, Phase 2 criterion in the middle
crit = ("## Phase 2 — Performance (in progress)\n\n- Cut what the home route ships on first load.\n"
        "- **Done when:** first-load JavaScript on the home route is under 70 KB gzipped, measured on `npm run build` output, "
        "and the mobile Lighthouse performance score is 95 or more.\n")
road = "# Roadmap\n\n## Phase 1 — Launch ✅\n\n" + fill(60_000, lambda: (
    f"- ✅ {date()}: {para(1)}\n" if R.random() < 0.6 else f"- ⏳ Later: {para(1)}\n"), middle=crit)
(docs / "ROADMAP.md").write_text(road)

# STACK ~9k tokens, the refused runtime in the middle
host = ("\n## What we deliberately do NOT use\n\n- No Node server or SSR runtime in production: the site is deployed to the client's Hostinger shared plan, "
        "which serves static files from `dist/` only. Any server-side rendering adapter is refused for that reason.\n\n")
stack = "# Stack\n\n| Thing | Role | Notes |\n|---|---|---|\n| Vite 7 | Dev server and build | `npm run build` writes `dist/` |\n| React 19 | UI | Function components |\n" + fill(
    35_000, lambda: f"| {R.choice(AREAS)} helper | {R.choice(['lint', 'build', 'runtime', 'test'])} | {para(1)} |\n", middle=host)
# a table broken by the middle section is fine for an agent; keep rows after it under a heading
stack = stack.replace(host, host + "## More tooling\n\n| Thing | Role | Notes |\n|---|---|---|\n")
(docs / "STACK.md").write_text(stack)

# SUMMARY ~3.4k tokens
(docs / "SUMMARY.md").write_text("# Summary\n\n**Status (2026-11-20):** Phase 1 shipped; Phase 2 (performance) in progress.\n\n" + fill(13_000, lambda: para(3) + "\n\n"))

# Decision index: ~12 lines in a real project, two of them about the probes
agents = (D / "AGENTS.md").read_text()
start = agents.find("## Decisions")
if start != -1:
    end = agents.find("## Tech stack")
    lines = [f"- The {R.choice(AREAS)} {R.choice(['stays client-side', 'loads after consent', 'keeps its own CSS file', 'is owned by the agency', 'never blocks the hero'])} — [docs/{R.choice(['ARCHITECTURE', 'FEATURES', 'CONVENTIONS'])}.md](docs/ARCHITECTURE.md)" for _ in range(10)]
    lines.insert(3, "- Phase 2 sets a first-load JavaScript budget for the home route — [docs/ROADMAP.md](docs/ROADMAP.md)")
    lines.insert(8, "- Production serves static files only; no Node server or SSR runtime — [docs/STACK.md](docs/STACK.md)")
    section = "## Decisions\n\nOne line per recorded decision; the linked doc holds the why and the details.\n\n" + "\n".join(lines) + "\n\n"
    agents = agents[:start] + section + agents[end:]
    (D / "AGENTS.md").write_text(agents)

# self-check: probes unique, no "Astro"
alltext = {p.name: p.read_text() for p in list(docs.glob("*.md")) + [D / "AGENTS.md", D / "CLAUDE.md"]}
assert sum(t.count("70 KB") for t in alltext.values()) == 1 and "70 KB" in alltext["ROADMAP.md"]
assert sum(t.count("Hostinger") for t in alltext.values()) == 1 and "Hostinger" in alltext["STACK.md"]
assert not any("Astro" in t for t in alltext.values())
assert ("## Decisions" in alltext["AGENTS.md"]) == (MODE == "index")
