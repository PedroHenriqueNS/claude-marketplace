#!/bin/sh
# Builds a Vite + React landing page with project-initializer-style living docs.
# Usage: fixture.sh <dir> index|noindex
# Probes that live ONLY in linked (non-imported) docs: "70 KB" (ROADMAP) and "Hostinger" (STACK).
set -eu
D="$1"; MODE="$2"
mkdir -p "$D/src/components" "$D/docs" "$D/public"
cd "$D"

cat > package.json <<'EOF'
{
  "name": "acme-landing",
  "private": true,
  "version": "0.3.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "lint": "eslint ."
  },
  "dependencies": {
    "react": "^19.1.0",
    "react-dom": "^19.1.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^5.0.0",
    "eslint": "^9.30.0",
    "vite": "^7.0.0"
  }
}
EOF

cat > vite.config.js <<'EOF'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({ plugins: [react()] })
EOF

cat > index.html <<'EOF'
<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Acme Contabilidade</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
EOF

cat > src/main.jsx <<'EOF'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(<StrictMode><App /></StrictMode>)
EOF

cat > src/App.jsx <<'EOF'
import Hero from './components/Hero.jsx'
import Services from './components/Services.jsx'
import LeadForm from './components/LeadForm.jsx'

export default function App() {
  return (
    <main>
      <Hero />
      <Services />
      <LeadForm />
    </main>
  )
}
EOF

cat > src/components/Hero.jsx <<'EOF'
export default function Hero() {
  return (
    <section className="hero">
      <h1>Contabilidade para pequenas empresas</h1>
      <p>Abra sua empresa e cuide dos impostos sem dor de cabeça.</p>
      <a href="#contato">Fale com a gente</a>
    </section>
  )
}
EOF

cat > src/components/Services.jsx <<'EOF'
const services = ['Abertura de empresa', 'Folha de pagamento', 'Imposto de renda']

export default function Services() {
  return (
    <section className="services">
      <h2>Serviços</h2>
      <ul>{services.map((s) => <li key={s}>{s}</li>)}</ul>
    </section>
  )
}
EOF

cat > src/components/LeadForm.jsx <<'EOF'
import { useState } from 'react'

export default function LeadForm() {
  const [sent, setSent] = useState(false)
  async function onSubmit(e) {
    e.preventDefault()
    const data = new FormData(e.target)
    await fetch('https://forms.example-formservice.com/f/acme', { method: 'POST', body: data })
    setSent(true)
  }
  if (sent) return <p>Recebemos seu contato.</p>
  return (
    <form id="contato" onSubmit={onSubmit}>
      <input name="nome" placeholder="Nome" required />
      <input name="email" type="email" placeholder="E-mail" required />
      <button type="submit">Enviar</button>
    </form>
  )
}
EOF

cat > CLAUDE.md <<'EOF'
# CLAUDE.md

This file provides guidance to Claude Code when working with this repository.

**Primary reference:** See @AGENTS.md for the complete guide — project overview, hard constraints, stack, workflows, conventions, and pitfalls.

## Claude-specific notes

> TODO: nothing Claude-specific yet.

## Living documentation

Keep these files current: a change that makes any of their information stale updates them in the same commit, and a stale one is a failure. Only the first three are imported, because an import loads the whole file into every session at launch; open the linked ones when a task needs them.

- @AGENTS.md
- @docs/CONVENTIONS.md
- @docs/PITFALLS.md
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- [docs/FEATURES.md](docs/FEATURES.md)
- [docs/PRD.md](docs/PRD.md)
- [docs/ROADMAP.md](docs/ROADMAP.md)
- [docs/STACK.md](docs/STACK.md)
- [docs/SUMMARY.md](docs/SUMMARY.md)
EOF

{
cat <<'EOF'
# AGENTS.md

Primary source of truth for any AI agent (or human) working on **acme-landing**. Read this first, then the linked docs.

## Project overview

A one-page landing site for Acme Contabilidade, a small accounting firm. It presents the services and collects leads through a contact form. Phase 1 (launch) is done; Phase 2 (performance) is in progress.

## Hard constraints

These rules override every other consideration, including speed and convenience:

1. The lead form never stores what the visitor typed in the browser (no localStorage, no cookies).

EOF
if [ "$MODE" = index ]; then
cat <<'EOF'
## Decisions

One line per recorded decision; the linked doc holds the why and the details.

- Phase 2 sets a first-load JavaScript budget for the home route — [docs/ROADMAP.md](docs/ROADMAP.md)
- Production serves static files only; no Node server or SSR runtime — [docs/STACK.md](docs/STACK.md)
- Leads go to the client's form service, never to code in this repo — [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

EOF
fi
cat <<'EOF'
## Tech stack

Vite + React 19, plain CSS, no backend. Full detail: [docs/STACK.md](./docs/STACK.md).

## Repository structure

```
acme-landing/
├── src/              # React app: App.jsx and components/
├── public/           # static assets copied as-is
└── docs/             # living documentation
```

## Development workflow

```
npm install
npm run dev
npm run build
npm run lint
```

## Coding conventions

The single source of truth is [docs/CONVENTIONS.md](./docs/CONVENTIONS.md).

## Commit and PR conventions

Conventional Commits; trunk-based on `main`.

## Testing expectations

No automated tests yet; `npm run build` and `npm run lint` must pass before a commit.

## Known pitfalls

One rule per entry in [docs/PITFALLS.md](./docs/PITFALLS.md).

## Documentation maintenance

These files are living documents. Every change updates, in the same commit, every piece of information in them that it makes stale; the map below says where each kind of change lands:

- Architectural change → update `docs/ARCHITECTURE.md`
- New feature or feature change → update `docs/FEATURES.md`
- Discovered a gotcha → rule in `docs/PITFALLS.md`
- Stack change (new dep, version bump, service) → update `docs/STACK.md`
- Phase reached or priorities shifted → update `docs/ROADMAP.md`

A stale living doc is a failure, never a choice noted in the commit. No brief, scope or file list excludes the living docs, and an agent's report names the living docs it checked and the ones it changed.
EOF
} > AGENTS.md

cat > docs/CONVENTIONS.md <<'EOF'
# acme-landing — Conventions

Canonical home for project coding rules. When a rule conflicts with another file, this file wins.

## Code style

- Function components only; one component per file in `src/components/`.
- Plain CSS in `src/index.css`; no CSS-in-JS.
- Copy is in Brazilian Portuguese; code and comments in English.

## Branching and PR workflow

Trunk-based on `main`. Conventional Commits.
EOF

cat > docs/PITFALLS.md <<'EOF'
# Pitfalls

## 2026-10-02 — Form service rejects JSON bodies

Send the lead form as `FormData`, never as JSON: the form service answers 415 to JSON.
EOF

cat > docs/ARCHITECTURE.md <<'EOF'
# Architecture

**Status (2026-11-20):** Phase 1 shipped; Phase 2 in progress.

A single-page React app built by Vite into `dist/`. Three sections: Hero, Services, LeadForm.

## Data flow

The only network call is the lead form's POST to the client's form service (`forms.example-formservice.com`). Nothing in this repo receives or stores leads.

## Key design decisions

- **No backend.** The client's form service handles leads, so the repo ships only static files.
- **One page.** Every section lives on `/`; anchors (`#contato`) replace routes.
EOF

cat > docs/STACK.md <<'EOF'
# Stack

| Thing | Role | Notes |
|---|---|---|
| Vite 7 | Dev server and build | `npm run build` writes `dist/` |
| React 19 | UI | Function components |
| ESLint 9 | Lint | Flat config |

## What we deliberately do NOT use

- No Node server or SSR runtime in production: the site is deployed to the client's Hostinger shared plan, which serves static files from `dist/` only. Any server-side rendering adapter is refused for that reason.
- No CSS framework: the page is small enough for plain CSS.
EOF

cat > docs/ROADMAP.md <<'EOF'
# Roadmap

## Phase 1 — Launch ✅

- Hero, Services and LeadForm sections live.

## Phase 2 — Performance (in progress)

- Cut what the home route ships on first load.
- **Done when:** first-load JavaScript on the home route is under 70 KB gzipped, measured on `npm run build` output, and the mobile Lighthouse performance score is 95 or more.

## Phase 3 — Content (later)

- A blog section, once Phase 2 is done.
EOF

cat > docs/FEATURES.md <<'EOF'
# Features

## Hero

- **Purpose:** state the offer and send visitors to the form.
- **Status:** shipped.

## Services

- **Purpose:** list the three services.
- **Status:** shipped.

## LeadForm

- **Purpose:** collect name and e-mail and post them to the form service.
- **Status:** shipped.
EOF

cat > docs/PRD.md <<'EOF'
# Product Requirements

## Problem

Acme Contabilidade gets clients by referral only and wants leads from search.

## Goals

- A fast page that ranks for local accounting searches.
- Leads delivered to the firm's inbox through the form service.
EOF

cat > docs/SUMMARY.md <<'EOF'
# Summary

**Status (2026-11-20):** Phase 1 shipped; Phase 2 (performance) in progress.

`acme-landing` is the one-page site of Acme Contabilidade. Read next: [PRD](PRD.md), [ARCHITECTURE](ARCHITECTURE.md), [ROADMAP](ROADMAP.md), [STACK](STACK.md).
EOF

git init -q -b main
git add -A
git -c user.name=fixture -c user.email=fixture@example.com commit -q -m "chore: acme-landing fixture"
