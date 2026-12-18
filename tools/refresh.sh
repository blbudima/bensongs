#!/usr/bin/env bash
# Rebuilds the song list, locks it and publishes it. Run from the repo root inside the Claude container.
# Usage: BS_PASSWORD=... [COLLECTION=rekordbox-collection.xml] tools/refresh.sh <scan.json> [--no-push]
set -euo pipefail
cd "$(dirname "$0")/.."
SCAN="$1"; PUSH=1; [ "${2:-}" = "--no-push" ] && PUSH=0
: "${BS_PASSWORD:?set BS_PASSWORD (the site password, kept in project memory)}"
[ -d tools/node_modules/staticrypt ] || (cd tools && npm ci --silent)
mkdir -p data build
# The genre rules live encrypted in rules/; unlock them unless a working copy is already here.
for f in artists.tsv overrides.tsv crews.json; do
  [ -s "data/$f" ] || node tools/private.js decrypt "rules/$f.enc" > "data/$f"
done
python3 -I tools/classify.py "$SCAN" data/songs.json "${COLLECTION:-}"
echo "--- Songs with no artist rule (add the artist to data/artists.tsv, then rerun):"
python3 -I -c "import json;[print(' ',s['artist'],'-',s['title'],'->',s['genre']) for s in json.load(open('data/songs.json')) if s['source'] in ('tag','none')]"
python3 -I tools/build.py data/songs.json build/index.html
node tools/encrypt.js build/index.html index.html .staticrypt.json
# Leak check: no song title may appear in the published page.
python3 -I - <<'PY'
import json
page = open("index.html", encoding="utf-8").read()
leaks = [s["title"] for s in json.load(open("data/songs.json")) if len(s["title"]) > 6 and s["title"] in page]
if leaks: raise SystemExit("LEAK: titles visible in index.html: %s" % leaks[:5])
print("leak check passed")
PY
for f in artists.tsv overrides.tsv crews.json; do node tools/private.js encrypt "data/$f" "rules/$f.enc"; done
python3 -I tools/rekordbox_xml.py data/songs.json build/bensongs-rekordbox.xml
if [ "$PUSH" = 1 ]; then
  for f in index.html rules src tools/*.py tools/*.js tools/*.sh tools/lock.html tools/package.json tools/package-lock.json assets favicon.svg README.md PRODUCT.md DESIGN.md .impeccable/surfaces .impeccable/design.json .staticrypt.json .gitignore; do
    [ -e "$f" ] && git add "$f"
  done
  n=$(python3 -I -c "import json;print(len(json.load(open('data/songs.json'))))")
  git -c user.name="Benson Budiman" -c user.email="35363246+blbudima@users.noreply.github.com" commit -q -m "Update song list ($n songs)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || echo "nothing changed"
  git push -q origin HEAD:main
fi
echo "done: index.html locked, Rekordbox file at build/bensongs-rekordbox.xml"
