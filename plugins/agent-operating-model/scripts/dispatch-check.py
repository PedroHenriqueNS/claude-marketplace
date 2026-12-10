#!/usr/bin/env python3
"""Count main-session dispatches (Agent calls) with no dispatch line, no model/effort, or an effort above the cap.
Usage: dispatch-check.py [-v] [--cap LEVEL] [--effort-words low=x,medium=y,high=z] <session.jsonl>... | --selftest
A dispatch line is a line with an arrow ("→") that names the agent type, model and effort of the call, in the
message before the call or as the first line of its brief. --cap is the highest effort allowed (default high);
--effort-words maps an effort to its word in the owner's language. Prints counts and descriptions only."""
import json, re, sys

LEVELS = ["low", "medium", "high", "xhigh", "max"]
ABOVE = set(LEVELS[LEVELS.index("high") + 1:])  # set by --cap
WORDS = {}  # effort -> word in another language, set by --effort-words

def cap_above(lv):
    if lv not in LEVELS: sys.exit(f"--cap: unknown level {lv!r}, use one of {', '.join(LEVELS)}")
    return set(LEVELS[LEVELS.index(lv) + 1:])

def is_human_turn(msg):  # a real prompt resets the window; a tool_result-only user message does not
    c = msg.get("content")
    return isinstance(c, str) or any(b.get("type") == "text" for b in c or [] if isinstance(b, dict))

def named(word, line):
    w = WORDS.get(word, word)
    has = lambda x: re.search(rf"(?<![a-z0-9]){re.escape(x.lower())}(?![a-z0-9])", line)  # whole token: "high" never matches "xhigh"
    return has(word) or has(w) or has(w.replace("é", "e"))

def check(lines):
    text, out, seen = [], [], set()
    for raw in lines:
        try: entry = json.loads(raw)
        except ValueError: continue
        msg = entry.get("message") or {}
        if entry.get("type") != msg.get("role"): continue  # skips api-request-blob and other copies
        if msg.get("role") == "user" and is_human_turn(msg): text = []; continue
        if msg.get("role") != "assistant" or not isinstance(msg.get("content"), list): continue
        for b in msg["content"]:
            if b.get("type") == "text": text += b.get("text", "").splitlines()
            elif b.get("type") == "tool_use" and b.get("name") == "Agent" and b.get("id") not in seen:
                seen.add(b.get("id")); i = b.get("input") or {}
                need = [i.get("subagent_type") or "general-purpose"] + [i[k] for k in ("model", "effort") if i.get(k)]
                out.append({"desc": i.get("description", "?"),
                            "no_line": not any("→" in l and all(named(n, l.lower()) for n in need)
                                               for l in text + (i.get("prompt") or "").splitlines()[:1]),
                            "no_me": not (i.get("model") and i.get("effort")),
                            "cap": i.get("effort") in ABOVE})
    return out

def summary(name, res, verbose):
    k = lambda f: [r["desc"] for r in res if r[f]]
    print(f"{name}: {len(res)} dispatches, {len(k('no_line'))} without a line, {len(k('no_me'))} without model/effort, {len(k('cap'))} above the cap")
    if verbose:
        for f, label in (("no_line", "no line"), ("no_me", "no model/effort"), ("cap", "above the cap")):
            for d in k(f): print(f"  {label}: {d}")

def selftest():
    j = lambda role, c: json.dumps({"type": role, "message": {"role": role, "content": c}}, ensure_ascii=False)
    call = lambda d, **kw: {"type": "tool_use", "id": d, "name": "Agent", "input": {"description": d, "subagent_type": "lead-infra", **kw}}
    good = j("assistant", [{"type": "text", "text": "**Task** → lead-infra · opus · medium"}, call("A", model="opus", effort="medium")])
    bad = j("assistant", [{"type": "text", "text": "ok"}, call("B", effort="xhigh")])
    r = check([good, j("user", "next"), bad])
    assert r == [{"desc": "A", "no_line": False, "no_me": False, "cap": False},
                 {"desc": "B", "no_line": True, "no_me": True, "cap": True}], r
    assert check([good.replace('"medium"', '"high"')])[0]["no_line"]  # line names medium, call says high
    WORDS["medium"] = "médio"
    assert not check([good.replace("opus · medium", "Opus/médio")])[0]["no_line"]  # translated effort, any case
    WORDS.clear()
    assert check([good.replace('"medium"', '"high"')])[0]["cap"] is False  # "high" is not above the default cap
    assert check([good.replace("opus · medium", "opus · xhigh").replace('"medium"', '"high"')])[0]["no_line"]  # a line naming xhigh does not name high
    assert cap_above("medium") == {"high", "xhigh", "max"}
    try: cap_above("huge")
    except SystemExit as e: assert "unknown level" in str(e)
    else: raise AssertionError("unknown --cap level accepted")
    assert len(check([good, good])) == 1  # the same tool_use id written twice counts once
    assert check([good.replace('"type": "assistant"', '"type": "api-request-blob"', 1)]) == []  # copies skipped
    print("selftest ok")

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--selftest" in args: selftest(); sys.exit()
    files = []
    it = iter(args)
    for a in it:
        if a == "--cap": ABOVE = cap_above(next(it, None))
        elif a == "--effort-words": WORDS = dict(p.split("=", 1) for p in next(it).split(","))
        elif a != "-v": files.append(a)
    for p in files:
        with open(p) as f: summary(p.rsplit("/", 1)[-1], check(f), "-v" in args)
