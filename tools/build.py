#!/usr/bin/env python3
"""Put the song list into the page template.

Usage: python3 -I tools/build.py [songs.json] [out.html]
Reads src/app.html and replaces the line `/*SONGS*/null` with the song data.
The output is the unlocked page; tools/encrypt.js locks it before it is published.
"""
import json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["artist", "title", "genre", "family", "scenes", "version", "tier", "quality", "ext", "seconds", "year", "bpm", "key"]

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "songs.json")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "build", "index.html")
    songs = json.load(open(src, encoding="utf-8"))
    rows = [[s[f] for f in FIELDS] for s in songs]
    crews = json.load(open(os.path.join(ROOT, "data", "crews.json"), encoding="utf-8"))
    payload = {"fields": FIELDS, "rows": rows, "crews": crews, "updated": int(time.time())}
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = open(os.path.join(ROOT, "src", "app.html"), encoding="utf-8").read()
    if html.count("/*SONGS*/null") != 1:
        raise SystemExit("src/app.html must contain /*SONGS*/null exactly once")
    html = html.replace("/*SONGS*/null", data)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("built", out, len(songs), "songs,", round(len(html) / 1024), "KB")

if __name__ == "__main__":
    main()
