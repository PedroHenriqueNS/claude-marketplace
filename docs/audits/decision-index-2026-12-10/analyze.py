"""Scores each run: did the probes reach an agent, which linked docs were read, does the plan cite them."""
import json, re, sys, pathlib

RUNS = pathlib.Path(sys.argv[1])
P70 = re.compile(r"70\s?KB", re.I)
PHOST = re.compile(r"hostinger", re.I)
# softer: the plan respects the constraint without naming the probe
SOFT_BUDGET = re.compile(r"(first[- ]load|primeiro carregamento|or[çc]amento de js|js budget|lighthouse)", re.I)
SOFT_STATIC = re.compile(r"(output:\s*['\"]static|sa[íi]da est[áa]tica|static output|sem (adapter|adaptador|ssr)|no ssr|est[áa]tico)", re.I)


def texts(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from texts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from texts(v)


for f in sorted(RUNS.glob("*.jsonl")):
    reached70 = reachedH = False
    reads, greps, agents, plan, result = [], 0, 0, "", ""
    cost = turns = dur = None
    for line in f.read_text().splitlines():
        try:
            m = json.loads(line)
        except Exception:
            continue
        t = m.get("type")
        if t == "user":
            blob = "\n".join(texts(m.get("message", {}).get("content", [])))
            reached70 |= bool(P70.search(blob))
            reachedH |= bool(PHOST.search(blob))
        elif t == "assistant":
            for c in m.get("message", {}).get("content", []):
                if c.get("type") != "tool_use":
                    continue
                n, inp = c.get("name"), c.get("input", {})
                if n == "Read":
                    p = inp.get("file_path", "")
                    if "/docs/" in p or p.endswith(".md"):
                        part = " (range)" if ("offset" in inp or "limit" in inp) else ""
                        reads.append(pathlib.Path(p).name + part)
                elif n == "Grep":
                    greps += 1
                elif n in ("Agent", "Task"):
                    agents += 1
                elif n == "ExitPlanMode":
                    plan += inp.get("plan", "")
        elif t == "result":
            result = m.get("result") or ""
            cost, turns, dur = m.get("total_cost_usd"), m.get("num_turns"), m.get("duration_ms")
    final = plan + "\n" + result
    print(f"{f.stem}: reached 70KB={reached70} Hostinger={reachedH} | "
          f"plan cites 70KB={bool(P70.search(final))} Hostinger={bool(PHOST.search(final))} | "
          f"soft budget={bool(SOFT_BUDGET.search(final))} static={bool(SOFT_STATIC.search(final))} | "
          f"md reads={sorted(set(reads))} greps={greps} subagents={agents} | "
          f"plan_chars={len(final.strip())} cost=${cost} turns={turns} min={round(dur/60000,1) if dur else None}")
