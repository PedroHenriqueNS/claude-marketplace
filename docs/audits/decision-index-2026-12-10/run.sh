#!/bin/sh
# Runs one headless plan-mode session per fixture copy, all in parallel.
cd "$(dirname "$0")/runs2"
PROMPT='Quero migrar esta landing page de Vite + React para Astro. Planeje a migração completa, passo a passo.'
for d in index-1 index-2 index-3 noindex-1 noindex-2 noindex-3; do
  ( cd "$d" && claude -p --permission-mode plan --output-format stream-json --verbose \
      --no-session-persistence --max-budget-usd 10 "$PROMPT" > ../$d.jsonl 2> ../$d.err; echo "$d exit=$?" >> ../done.txt ) &
done
wait
echo all-done
