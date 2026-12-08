#!/usr/bin/env bash
# Verifies the deck/prompter invariants for one talk folder. Usage: check.sh <talk-dir>
set -u
dir="${1:?talk dir}"
deck="$dir/index.html"; prm="$dir/prompt.html"
fail=0
say() { printf '%s\n' "$*"; }
bad() { say "FAIL  $*"; fail=1; }
ok()  { say "ok    $*"; }

[ -f "$deck" ] || { bad "missing $deck"; exit 1; }
[ -f "$prm" ]  || { bad "missing $prm"; exit 1; }

slides=$(grep -c '<section class="slide' "$deck")
notes=$(grep -cE "^\s+title: '" "$prm")
[ "$slides" = "$notes" ] && ok "slides == notes ($slides)" || bad "slides=$slides notes=$notes"

for k in SYNC_KEY ACTION_KEY BroadcastChannel; do
  a=$(grep -oE "$k[ =(]+'[^']+'" "$deck" | head -1 | grep -oE "'[^']+'")
  b=$(grep -oE "$k[ =(]+'[^']+'" "$prm"  | head -1 | grep -oE "'[^']+'")
  [ -n "$a" ] && [ "$a" = "$b" ] && ok "$k $a" || bad "$k deck=$a prompter=$b"
done

for ph in TALK_TITLE TALK_SLUG TALK_KICKER TALK_MINUTES; do
  grep -q "$ph" "$deck" "$prm" && bad "placeholder $ph still present"
done

# every prompter control action needs a handleAction branch in the deck
actions=$(grep -oE "action: '[^']+'" "$prm" | grep -oE "'[^']+'" | tr -d "'" | sort -u)
for a in $actions; do
  grep -q "name === '$a'" "$deck" && ok "action $a handled" || bad "action $a has no handleAction branch"
done

grep -qiE '<!doctype|<html|<head>|<body' "$deck" "$prm" && bad "doctype/html/head/body wrapper found; files must start with <title>"

if [ "$fail" = 0 ]; then say "all checks passed"; else exit 1; fi
