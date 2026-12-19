#!/usr/bin/env bash
# Scaffold a new note from templates/. Optional: you can always copy templates by hand.
#
#   scripts/new.sh path    <domain> <slug> "Title" [PREFIX]   -> domains/<domain>/paths/<slug>/
#   scripts/new.sh domain  <slug> "Title"                     -> domains/<slug>/README.md
#   scripts/new.sh venture <slug> "Title"                     -> ventures/<slug>.md
#   scripts/new.sh idea    "text"                             -> appends to inbox/README.md
#
# Afterwards, add a row to the matching index (domain README, TRACKER.md, ventures/README.md).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
T="$ROOT/templates"
DATE="$(date +%F)"

fill() {  # fill <src> <dst> <title> <domain> <prefix>
  [ -e "$2" ] && { echo "exists: $2" >&2; exit 1; }
  sed -e "s|{{TITLE}}|$3|g" -e "s|{{DATE}}|$DATE|g" -e "s|{{DOMAIN}}|$4|g" -e "s|{{PREFIX}}|$5|g" "$1" > "$2"
  echo "created ${2#$ROOT/}"
}

slug_ok() { [[ "$1" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || { echo "slug must be kebab-case: $1" >&2; exit 1; }; }

case "${1:-}" in
  path)
    [ $# -ge 4 ] || { echo 'usage: new.sh path <domain> <slug> "Title" [PREFIX]' >&2; exit 1; }
    dom=$2; slug=$3; title=$4; slug_ok "$slug"
    prefix=${5:-$(echo "$slug" | awk -F- '{for(i=1;i<=NF&&i<=3;i++) printf toupper(substr($i,1,1))}')}
    [ -d "$ROOT/domains/$dom" ] || { echo "no such domain: $dom (create it with: new.sh domain $dom \"Title\")" >&2; exit 1; }
    d="$ROOT/domains/$dom/paths/$slug"; [ -e "$d" ] && { echo "exists: $d" >&2; exit 1; }
    mkdir -p "$d"
    for f in README.md dossier.md notes.md; do fill "$T/path/$f" "$d/$f" "$title" "$dom" "$prefix"; done
    echo "next: add a row to domains/$dom/README.md and TRACKER.md" ;;
  domain)
    [ $# -ge 3 ] || { echo 'usage: new.sh domain <slug> "Title"' >&2; exit 1; }
    slug_ok "$2"; mkdir -p "$ROOT/domains/$2/paths"
    fill "$T/domain-README.md" "$ROOT/domains/$2/README.md" "$3" "$2" ""
    echo "next: add the domain to the table in README.md" ;;
  venture)
    [ $# -ge 3 ] || { echo 'usage: new.sh venture <slug> "Title"' >&2; exit 1; }
    slug_ok "$2"; fill "$T/venture.md" "$ROOT/ventures/$2.md" "$3" "" ""
    echo "next: add a row to ventures/README.md" ;;
  idea)
    [ $# -ge 2 ] || { echo 'usage: new.sh idea "text"' >&2; exit 1; }
    echo "- **$DATE:** $2" >> "$ROOT/inbox/README.md"; echo "added to inbox/README.md" ;;
  *) sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
