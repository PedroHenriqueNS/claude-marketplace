# Practice notes

Notes from running a generated model day to day. They depend on the host app or on the project's pull-request flow, so they are not written into the protocol's rules; add the ones that fit to the closing report's next steps. The one exception is the hand-back script, which Step 5 copies into the protocol.

## A lead hands back while a resumed child still runs

Claude Code documents that a child resumed with `SendMessage` runs in the background, and that in an interactive session the agent that resumed it waits for its result. In practice, a host app can remind a lead to hand back while such a child still runs, and leads then handed back early, leaving the child working alone (observed in one project's agent review: most early hand-backs followed that reminder, and almost all of them involved a resumed child). The protocol's `BLOCKED: waiting for <child id>` status and the "one blocking command, no polling" rule are the answer; this note is the evidence.

## Main-session rotation in a desktop app

Some apps start a new session from a card that can end up nested under the session that created it. The protocol's rotation checklist covers it from both sides (S4 detaches the new session, E1 checks where it sits); the incoming half carries the rotation, since the outgoing session cannot see where the app placed the new one.

## The hand-back script

The protocol's § Session hygiene holds this script (Step 5 writes it there, with the project's folder filled in): the main session runs it at every lead hand-back. It depends on Claude Code's transcript layout (`~/.claude/projects/<project-dir>/<session>.jsonl`, the session's subagents under `<session>/subagents/` with a `.meta.json` naming `parentAgentId`), checked in one project; re-check it after a Claude Code update. `<project-dir>` is the folder Claude Code uses for the repo there (its absolute path with `/` replaced by `-`). Size counts only the `user` and `assistant` records, image data stripped: the app's own records add megabytes to every session whatever its length. Tokens are each turn's input (cache reads included) plus its output, counted once per turn: the unit a plan's budget per task is estimated in. A child that wrote in the last 5 minutes still runs (longer than the 270 s capped wait, during which a waiting agent writes nothing); with no lead id the script lists only such children, the check of the rotation checklist's S1.

```sh
python3 - <project-dir> <session> [<lead-agent-id>] <<'EOF'
import json,glob,os,re,sys,time
LIMIT=5e6  # rotation threshold in bytes of conversation (default — tune)
base=os.path.expanduser(f'~/.claude/projects/{sys.argv[1]}/{sys.argv[2]}')
lead=sys.argv[3] if len(sys.argv)>3 else None
def size(p):
    b=0;use={}
    for l in open(p):
        try: d=json.loads(l)
        except ValueError: continue
        if d.get('type') in ('user','assistant'): b+=len(re.sub(r'"data":"[A-Za-z0-9+/=]{200,}"','',l).encode())
        m=d.get('message') or {}
        if m.get('role')=='assistant' and m.get('id'): use[m['id']]=m.get('usage') or {}
    t=sum(u.get(k) or 0 for u in use.values() for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens'))
    return f'{b/1e6:.1f} MB of conversation, {len(use)} turns, {t/1e3:.0f}k tokens'+(' -> rotate at the next clean point' if b>LIMIT else '')
for m in glob.glob(f'{base}/subagents/*.meta.json'):
    if lead and json.load(open(m)).get('parentAgentId')!=lead: continue
    j=m.replace('.meta.json','.jsonl'); age=time.time()-os.path.getmtime(j)
    if lead or age<300: print(('WRITING ' if age<300 else 'idle ')+os.path.basename(m)[6:-10], int(age),'s,', size(j))
if lead: print('lead:', size(f'{base}/subagents/agent-{lead}.jsonl'))
print('main session:', size(f'{base}.jsonl'))
EOF
```

## A hook that keeps the main session from browsing (owner step)

Offer this in the closing report as an owner step, never written by the skill: `.claude/settings.json` is the owner's. It denies browser and web tools to the session whose hook input has no `agent_id`, so the main session hands that work to an agent. **Not verified** that it blocks only the main session; the owner tries one browser call from the main session and one from an agent after adding it. It needs `jq`; adjust the matcher to the browser tools the project has.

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
