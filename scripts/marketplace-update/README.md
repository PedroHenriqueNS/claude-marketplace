# marketplace-update

A `SessionStart` hook that keeps this marketplace's installed plugins current on the owner's machine ([#47](https://github.com/PedroHenriqueNS/claude-marketplace/issues/47)). The cause is in [PITFALLS.md](../../docs/PITFALLS.md).

Each new session runs `claude plugin marketplace update pedrohenriquens`, then `claude plugin update <name>@pedrohenriquens` for each plugin already installed at user scope. It installs nothing new and leaves other marketplaces alone. Sessions started by `claude -p` or the Agent SDK (`CLAUDE_CODE_ENTRYPOINT=sdk-*`) are skipped. The script records each run in `update.log` beside the installed copy. When it updates a plugin or a run fails, it asks Claude to tell the user. A new version loads in the next session, or in the current one after `/reload-plugins`. This hook doesn't replace installing right after a merge ([CONVENTIONS.md](../../docs/CONVENTIONS.md#branching-and-pr-workflow)).

## Install

The hook runs a copy outside the checkout, so switching branches here can't break it. After changing either file here, copy both from the repo root and run the test:

```bash
mkdir -p ~/.claude/marketplace-update && cp scripts/marketplace-update/*.sh ~/.claude/marketplace-update/
```

```bash
sh ~/.claude/marketplace-update/test-update-own-plugins.sh
```

Only the owner edits `~/.claude/settings.json`. The hook entry goes in its `hooks` block:

```json
"SessionStart": [
  {
    "matcher": "startup",
    "hooks": [
      { "type": "command", "command": "sh \"$HOME/.claude/marketplace-update/update-own-plugins.sh\"", "async": true }
    ]
  }
]
```

## Requirements and limits

- macOS: the lock uses `lockf`. It also needs `jq` and the `claude` CLI on the `PATH`. CI runs on Linux, so the test isn't part of it.
- The test calls the real `claude` CLI against local git marketplaces in a throwaway config folder. It needs no internet and uses no model calls.
- With `"matcher": "startup"`, a resumed session doesn't run the hook.
- A run that hangs, such as on a git fetch that never returns, keeps the lock until its session ends. Until then, later runs only log `skipped`.
