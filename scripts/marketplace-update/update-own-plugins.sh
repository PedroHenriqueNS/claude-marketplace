#!/bin/sh
# SessionStart hook (async): updates the installed plugins of one marketplace and leaves all others alone.
# Desktop sessions run with DISABLE_AUTOUPDATER=1, which stops plugin auto-update, and its only override,
# FORCE_AUTOUPDATE_PLUGINS, is not limited to one marketplace (PedroHenriqueNS/claude-marketplace#47).
# Source: scripts/marketplace-update/ in that repo; the hook runs the copy in ~/.claude/marketplace-update/ (README.md).
marketplace=pedrohenriquens
# claude -p and Agent SDK sessions start in batches and are often tests; an update mid-batch would mix versions.
case $CLAUDE_CODE_ENTRYPOINT in sdk-*) exit 0 ;; esac
config="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
dir="$config/marketplace-update"
log="$dir/update.log"
mkdir -p "$dir" || exit 1
say() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" >> "$log"; }

# The system frees this lock when its holder ends, even if killed, so it cannot go stale.
# shortcut: lockf comes with macOS; use flock if this ever runs on Linux.
if [ "$1" != --locked ]; then
  lockf -k -s -t 0 "$dir/lock" sh "$0" --locked </dev/null
  code=$?
  [ "$code" = 75 ] || exit "$code"
  say "skipped: another run holds the lock"
  exit 0
fi

# Rewriting the log can lose a "skipped" line appended meanwhile, so it is rewritten only when long.
[ ! -f "$log" ] || [ "$(wc -l < "$log" | tr -d ' ')" -le 500 ] || { tail -n 500 "$log" > "$log.tmp" && mv "$log.tmp" "$log"; }
news= failed=0
add() { news="$news${news:+; }$1"; }
fail() { say "FAILED $1: $2"; add "FAILED $1"; failed=1; }
# An async hook's output reaches Claude, not the screen, so Claude is asked to pass it on.
finish() {
  [ -z "$news" ] || jq -nc --arg text "Automatic update of the $marketplace plugins: $news. Tell the user in one line. An updated plugin loads in the next session, or in this one after /reload-plugins. Log: $log" \
    '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $text}}'
  exit "$failed"
}

[ -e "$config/plugins/installed_plugins.json" ] || { say "up to date: nothing installed"; exit 0; }
plugins=$(jq -r --arg end "@$marketplace" \
  '.plugins | to_entries[] | select((.key | endswith($end)) and any(.value[]; .scope == "user")) | .key' \
  "$config/plugins/installed_plugins.json" 2>&1) || { fail "reading installed_plugins.json" "$plugins"; finish; }

output=$(claude plugin marketplace update "$marketplace" </dev/null 2>&1) ||
  { fail "marketplace update" "$output"; finish; }

for plugin in $plugins; do
  result=$(claude plugin update "$plugin" --json </dev/null 2>>"$log")
  case $(printf '%s' "$result" | jq -r '.updateOutcome' 2>/dev/null) in
    up_to_date) ;;
    updated)
      change="$plugin $(printf '%s' "$result" | jq -r '"\(.oldVersion) -> \(.newVersion)"')"
      say "updated $change"
      add "$change" ;;
    *) fail "$plugin" "$result" ;;
  esac
done
[ -n "$news" ] || say "up to date"
finish
