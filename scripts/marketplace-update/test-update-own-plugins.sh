#!/bin/sh
# Tests update-own-plugins.sh with the real claude CLI in a throwaway config folder, no internet.
# Run: sh scripts/marketplace-update/test-update-own-plugins.sh (macOS only: the script needs lockf).
script="$(cd "$(dirname "$0")" && pwd)/update-own-plugins.sh"
T=$(mktemp -d) || exit 1
trap 'rm -rf "$T"' EXIT
export DISABLE_AUTOUPDATER=1 GIT_CONFIG_GLOBAL="$T/gitconfig"
unset FORCE_AUTOUPDATE_PLUGINS
export CLAUDE_CODE_ENTRYPOINT=claude-desktop   # what a Desktop session hands its hooks
# The CLI refuses file:// marketplaces, so git maps a made-up HTTPS address to local repositories.
cat > "$GIT_CONFIG_GLOBAL" <<EOF
[user]
  name = t
  email = t@example.invalid
[protocol "file"]
  allow = always
[url "file://$T/"]
  insteadOf = https://repro.invalid/
EOF

failed=0
check() { # check <name> <expected> <actual>
  if [ "$2" = "$3" ]; then echo "ok    $1"; else echo "FAIL  $1: expected [$2], got [$3]"; failed=1; fi
}
has() { case "$2" in *"$1"*) echo yes ;; *) echo no ;; esac; }

# publish <marketplace> <version> <plugin>...: the marketplace offers exactly these plugins
publish() {
  m=$1 v=$2; shift 2
  src="$T/$m-src"
  [ -d "$src" ] || git init -q -b main "$src"
  rm -rf "$src/plugins"; mkdir -p "$src/.claude-plugin"
  entries=
  for p in "$@"; do
    mkdir -p "$src/plugins/$p/.claude-plugin" "$src/plugins/$p/skills/$p"
    echo "{\"name\":\"$p\",\"version\":\"$v\",\"description\":\"d\"}" > "$src/plugins/$p/.claude-plugin/plugin.json"
    printf -- '---\nname: %s\ndescription: d\n---\n%s\n' "$p" "$v" > "$src/plugins/$p/skills/$p/SKILL.md"
    entries="$entries${entries:+,}{\"name\":\"$p\",\"source\":\"./plugins/$p\",\"version\":\"$v\",\"description\":\"d\"}"
  done
  echo "{\"name\":\"$m\",\"owner\":{\"name\":\"t\"},\"plugins\":[$entries]}" > "$src/.claude-plugin/marketplace.json"
  git -C "$src" add -A && git -C "$src" commit -qm "$v"
  [ -d "$T/$m.git" ] || git init -q --bare -b main "$T/$m.git"
  git -C "$src" push -q "$T/$m.git" main
}
version() { jq -r --arg k "$1" '.plugins[$k][0].version // "none"' "$CLAUDE_CONFIG_DIR/plugins/installed_plugins.json"; }
log() { cat "$CLAUDE_CONFIG_DIR/marketplace-update/update.log" 2>/dev/null; }
run() { out=$(echo '{"hook_event_name":"SessionStart","source":"startup"}' | sh "$script"); code=$?; }

# setup: a and b installed from ours at 0.1.0, c offered but not installed, x installed from another
# marketplace, and 0.2.0 published everywhere
setup() {
  rm -rf "$T"/*-src "$T"/*.git "$T/cfg"
  export CLAUDE_CONFIG_DIR="$T/cfg"; mkdir -p "$CLAUDE_CONFIG_DIR"
  publish pedrohenriquens 0.1.0 a b c; publish other 0.1.0 x
  for m in pedrohenriquens other; do claude plugin marketplace add "https://repro.invalid/$m.git" </dev/null >/dev/null 2>&1; done
  for p in a@pedrohenriquens b@pedrohenriquens x@other; do claude plugin install "$p" </dev/null >/dev/null 2>&1; done
  publish pedrohenriquens 0.2.0 a b c; publish other 0.2.0 x
  # Without this, x has no update to pick up and the test cannot see a script that updates every marketplace.
  claude plugin marketplace update other </dev/null >/dev/null 2>&1
}

setup
check "setup starts at the old version" "0.1.0 0.1.0" "$(version a@pedrohenriquens) $(version x@other)"
run
check "updates every installed plugin of ours" "0.2.0 0.2.0" "$(version a@pedrohenriquens) $(version b@pedrohenriquens)"
check "leaves the other marketplace alone" "0.1.0" "$(version x@other)"
check "does not install a plugin that was not installed" "none" "$(version c@pedrohenriquens)"
check "exits 0 after an update" 0 "$code"
check "tells Claude what changed" yes "$(has 'a@pedrohenriquens 0.1.0 -> 0.2.0' "$(echo "$out" | jq -r 'select(.hookSpecificOutput.hookEventName == "SessionStart") | .hookSpecificOutput.additionalContext')")"
check "logs the update" yes "$(has 'a@pedrohenriquens 0.1.0 -> 0.2.0' "$(log)")"
run
check "says nothing when all is current" "0:" "$code:$out"
check "still logs a run with nothing to do" yes "$(has 'up to date' "$(log)")"

setup
mv "$T/pedrohenriquens.git" "$T/gone"
run
check "fails when the marketplace cannot be read" 1 "$code"
check "tells Claude about that failure" yes "$(has 'FAILED' "$(echo "$out" | jq -r .hookSpecificOutput.additionalContext)")"
check "logs that failure" yes "$(has 'FAILED marketplace update' "$(log)")"
check "keeps the installed version after that failure" "0.1.0" "$(version a@pedrohenriquens)"
rm -rf "$T/gone"

setup
publish pedrohenriquens 0.2.0 b c   # a, the first one updated, is gone from the marketplace
run
check "one failed plugin does not stop the others" "1 0.2.0" "$code $(version b@pedrohenriquens)"
check "logs which plugin failed" yes "$(has 'FAILED a@pedrohenriquens' "$(log)")"
check "reports both the failure and the update" "yes yes" "$(has 'FAILED a@pedrohenriquens' "$out") $(has 'b@pedrohenriquens 0.1.0 -> 0.2.0' "$out")"

setup
mkdir -p "$CLAUDE_CONFIG_DIR/marketplace-update"
lockf -k "$CLAUDE_CONFIG_DIR/marketplace-update/lock" sleep 20 & holder=$!
sleep 1
run
check "skips while another run holds the lock" "0: 0.1.0" "$code:$out $(version a@pedrohenriquens)"
check "logs the skip" yes "$(has 'skipped' "$(log)")"
pkill -P "$holder" 2>/dev/null; kill "$holder" 2>/dev/null; wait "$holder" 2>/dev/null
run
check "works again once the holder is gone" "0.2.0" "$(version a@pedrohenriquens)"

setup
pids=
for i in 1 2 3 4; do echo '{}' | sh "$script" >/dev/null & pids="$pids $!"; done
# shellcheck disable=SC2086
wait $pids
check "four sessions at once leave a valid record" "0.2.0 0.2.0 0.1.0" "$(version a@pedrohenriquens) $(version b@pedrohenriquens) $(version x@other)"

setup
echo '{broken' > "$CLAUDE_CONFIG_DIR/plugins/installed_plugins.json"
run
check "fails on an unreadable install record" "1 yes" "$code $(has 'FAILED' "$(log)")"

setup
mkdir "$T/bin"; ln -s "$(command -v jq)" "$T/bin/jq"
out=$(echo '{}' | PATH="$T/bin:/usr/bin:/bin" sh "$script"); code=$?
check "fails when claude is not on the PATH" "1 yes yes" "$code $(has 'FAILED' "$(log)") $(has 'FAILED' "$out")"

setup
out=$(echo '{}' | CLAUDE_CODE_ENTRYPOINT=sdk-cli sh "$script"); code=$?
check "leaves claude -p sessions alone" "0: 0.1.0 none" "$code:$out $(version a@pedrohenriquens) $(log | wc -l | tr -d ' ' | sed 's/^0$/none/')"

setup
mkdir -p "$CLAUDE_CONFIG_DIR/marketplace-update"
seq 1 10 > "$CLAUDE_CONFIG_DIR/marketplace-update/update.log"
inode=$(ls -i "$CLAUDE_CONFIG_DIR/marketplace-update/update.log" | awk '{print $1}')
run
check "does not rewrite a short log" "$inode 12" "$(ls -i "$CLAUDE_CONFIG_DIR/marketplace-update/update.log" | awk '{print $1}') $(log | wc -l | tr -d ' ')"
seq 1 600 > "$CLAUDE_CONFIG_DIR/marketplace-update/update.log"
run
check "cuts a long log to its last 500 lines" "501 101" "$(log | wc -l | tr -d ' ') $(log | head -1)"

setup
rm "$CLAUDE_CONFIG_DIR/plugins/installed_plugins.json"
run
check "a config with nothing installed is not a failure" "0:" "$code:$out"

[ "$failed" = 0 ] && echo "all passed"
exit "$failed"
