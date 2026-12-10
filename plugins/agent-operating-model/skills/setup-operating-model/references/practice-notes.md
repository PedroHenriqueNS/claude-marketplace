# Practice notes

Notes from running a generated model day to day. They depend on the host app or on the project's pull-request flow, so they are not written into the protocol's rules; add the ones that fit to the closing report's next steps. The one exception is the hand-back script, which Step 5 copies into the protocol.

## A lead hands back while a resumed child still runs

Claude Code documents that a child resumed with `SendMessage` runs in the background, and that in an interactive session the agent that resumed it waits for its result. In practice, a host app can remind a lead to hand back while such a child still runs, and leads then handed back early, leaving the child working alone (observed in one project's agent review: most early hand-backs followed that reminder, and almost all of them involved a resumed child). The protocol's `BLOCKED: waiting for <child id>` status and the "one blocking command, no polling" rule are the answer; this note is the evidence.

## Main-session rotation in a desktop app

Some apps start a new session from a card that can end up nested under the session that created it. The protocol's rotation checklist covers it from both sides (S4 detaches the new session, E1 checks where it sits); the incoming half carries the rotation, since the outgoing session cannot see where the app placed the new one.

## The hand-back script

The protocol's § Session hygiene holds this script (Step 5 writes it there, with the project's folder filled in): the main session runs it at every lead hand-back. It depends on Claude Code's transcript layout (`~/.claude/projects/<project-dir>/<session>.jsonl`, the session's subagents under `<session>/subagents/` with a `.meta.json` naming `parentAgentId`), checked in one project; re-check it after a Claude Code update. `<project-dir>` is the folder Claude Code uses for the repo there (its absolute path with `/` replaced by `-`). With a lead id it counts the lead's whole tree, not only its children: an agent counts when climbing its `parentAgentId` chain reaches the lead. Turns are the unique `assistant` message ids with a `usage`; input is `input_tokens` plus cache reads plus cache writes, counted once per turn; output is counted apart; the cost per turn is the unit a plan's budget is built from. The context of a session's last turn (the same input sum of its last `usage`) is what triggers a rotation, at about half of the model's window; the MB figure counts only `user` and `assistant` records with image data stripped, and is printed as data. An agent that wrote in the last 5 minutes still runs (longer than the 170 s capped wait, during which a waiting agent writes nothing); with no lead id the script lists every such agent, the check of the rotation checklist's S1.

```sh
python3 - <project-dir> <session> [<lead-agent-id>] <<'EOF'
import json,glob,os,re,sys,time
HALF=500e3  # half of the model's context window, in tokens (default — tune)
base=os.path.expanduser(f'~/.claude/projects/{sys.argv[1]}/{sys.argv[2]}')
lead=sys.argv[3] if len(sys.argv)>3 else None
par={os.path.basename(m)[6:-10]:json.load(open(m)).get('parentAgentId') for m in glob.glob(f'{base}/subagents/*.meta.json')}
def under(a):  # climb parentAgentId until the lead
    while a:
        if a==lead: return True
        a=par.get(a)
    return False
tok=lambda u:sum(u.get(k) or 0 for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens'))
def stats(p):
    b=0;use={};last={}
    for l in open(p):
        try: d=json.loads(l)
        except ValueError: continue
        if d.get('type') in ('user','assistant'): b+=len(re.sub(r'"data":"[A-Za-z0-9+/=]{200,}"','',l).encode())
        m=d.get('message') or {}
        if m.get('role')=='assistant' and m.get('id') and m.get('usage'): use[m['id']]=last=m['usage']
    return b,use,tok(last)
def line(p):
    b,use,ctx=stats(p)
    return f'{b/1e6:.1f} MB, {len(use)} turns, context {ctx/1e3:.0f}k'+(' -> prepare rotation, rotate at the next clean point' if ctx>HALF else '')
n=t=i=o=0
for j in glob.glob(f'{base}/subagents/agent-*.jsonl'):
    a=os.path.basename(j)[6:-6]; age=time.time()-os.path.getmtime(j)
    if age<300 and (not lead or under(a)): print('WRITING',a,int(age),'s')
    if lead and under(a):
        _,use,_=stats(j); n+=1; t+=len(use)
        i+=sum(tok(u) for u in use.values()); o+=sum(u.get('output_tokens',0) for u in use.values())
if lead:
    print(f'lead tree: {n} agents, {t} turns, {i/1e6:.1f} M input, {o/1e6:.2f} M output, {(i+o)/max(t,1)/1e6:.2f} M per turn')
    print('lead:',line(f'{base}/subagents/agent-{lead}.jsonl'))
print('main session:',line(f'{base}.jsonl'))
EOF
```

## Loading the protocol every session

The pointer section imports `@docs/OPERATING-MODEL.md` on its own line by default, and the agent files then leave it out of **Read first**. Measured in one project: loading the protocol every session raised rule compliance by 15 to 28 points for about 6% more cost. An `@` stuck to punctuation did not load, so every import (this one and `@docs/decisions/INDEX.md`) sits alone on its line. Turn it off in the proposal if the protocol is too long to carry every turn.

## A hook that keeps the main session from browsing (owner step)

Offer this in the closing report as an owner step, never written by the skill, and only when neither the environment's `CLAUDE.md` files nor owner working style item 30 record a refusal of hooks that enforce a preference: `.claude/settings.json` is the owner's. It denies browser and web tools to the session whose hook input has no `agent_id`, so the main session hands that work to an agent. **Not verified** that it blocks only the main session; the owner tries one browser call from the main session and one from an agent after adding it. It needs `jq`; adjust the matcher to the browser tools the project has.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__claude-in-chrome__.*|mcp__computer-use__.*|WebSearch|WebFetch",
        "hooks": [
          {
            "type": "command",
            "command": "jq -e 'has(\"agent_id\")' >/dev/null && exit 0; printf '%s' '{\"hookSpecificOutput\":{\"hookEventName\":\"PreToolUse\",\"permissionDecision\":\"deny\",\"permissionDecisionReason\":\"Main session: delegate this to an agent (docs/OPERATING-MODEL.md).\"}}'"
          }
        ]
      }
    ]
  }
}
```

## Watch a ready pull request until it merges

For projects where the owner merges pull requests: when a PR becomes ready for the owner, the session that made it ready arms a watch that ends on the merge. A new or resumed session lists the open PRs and re-arms their watches, since a watch dies with its session.
