#!/usr/bin/env python3
"""Write a rekordbox XML file with playlists by genre, crew and version type.

Usage: python3 -I tools/rekordbox_xml.py [songs.json] [out.xml]

Playlists only point at the files in the songs folder; nothing is copied.
Import it in Rekordbox: Preferences > Advanced > Database > rekordbox xml > Imported Library = this file,
then in the browser open "rekordbox xml", right-click the "bensongs" folder and choose "Import Playlist".
"""
import json, os, sys
from collections import OrderedDict
from urllib.parse import quote
from xml.sax.saxutils import quoteattr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUSIC_DIR = "/Users/bensonbudiman/Music/High Quality Downloaded Songs"

GENRE_ORDER = ["Bass House", "Trap / Wave", "Dubstep", "Bass / Club", "Hyperpop", "Tech House", "House",
               "Mainstage", "Drum & Bass", "Hard Dance / Hardcore", "Electronica",
               "Pop", "K-Pop", "J-Pop / Anime", "C-Pop", "Hip-Hop", "R&B", "Latin", "Rock",
               "Alternative / Indie", "Soundtrack & Game", "Jazz", "Kids & Novelty"]
CREW_ORDER = [c["name"] for c in json.load(open(os.path.join(ROOT, "data", "crews.json"), encoding="utf-8"))]
VERSION_GROUPS = OrderedDict([
    ("Remixes", ["Remix"]),
    ("Edits and flips", ["Edit / Flip"]),
    ("Mashups", ["Mashup"]),
    ("Bootlegs and VIPs", ["Bootleg", "VIP"]),
    ("Extended, live and IDs", ["Extended", "Live / ID"]),
])
KIND = {"M4A": "M4A File", "MP3": "MP3 File", "WAV": "WAV File", "FLAC": "FLAC File", "AIFF": "AIFF File"}

def location(rel):
    path = MUSIC_DIR + "/" + rel
    return "file://localhost" + quote(path, safe="/")

def playlist(name, ids):
    rows = "".join(f'<TRACK Key="{i}"/>' for i in ids)
    return f'<NODE Name={quoteattr(name)} Type="1" KeyType="0" Entries="{len(ids)}">{rows}</NODE>'

def folder(name, children):
    return f'<NODE Type="0" Name={quoteattr(name)} Count="{len(children)}">{"".join(children)}</NODE>'

def main():
    songs = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "songs.json"), encoding="utf-8"))
    out = sys.argv[2] if len(sys.argv) > 2 else "bensongs-rekordbox.xml"
    by_title = lambda s: (s["artist"].lower(), s["title"].lower())
    songs = sorted(songs, key=by_title)
    tracks = []
    for s in songs:
        tracks.append(
            f'<TRACK TrackID="{s["id"]}" Name={quoteattr(s["title"])} Artist={quoteattr(s["artist"])} '
            f'Genre={quoteattr(s["genre"])} Kind={quoteattr(KIND.get(s["ext"], s["ext"] + " File"))} '
            f'TotalTime="{s["seconds"]}" Location={quoteattr(location(s["file"]))}/>')
    genres = [playlist(g, [s["id"] for s in songs if s["genre"] == g]) for g in GENRE_ORDER
              if any(s["genre"] == g for s in songs)]
    crews = [playlist(c, [s["id"] for s in songs if c in s["scenes"]]) for c in CREW_ORDER]
    versions = [playlist(n, [s["id"] for s in songs if s["version"] in v]) for n, v in VERSION_GROUPS.items()]
    lossless = playlist("Lossless files (WAV, FLAC)", [s["id"] for s in songs if s["tier"] == "Lossless"])
    top = folder("bensongs", [folder("Genres", genres), folder("Crews and vibes", crews),
                              folder("Versions", versions), lossless])
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<DJ_PLAYLISTS Version="1.0.0">\n'
           '<PRODUCT Name="bensongs" Version="1.0" Company="bensongs"/>\n'
           f'<COLLECTION Entries="{len(tracks)}">\n' + "\n".join(tracks) + '\n</COLLECTION>\n'
           f'<PLAYLISTS><NODE Type="0" Name="ROOT" Count="1">{top}</NODE></PLAYLISTS>\n</DJ_PLAYLISTS>\n')
    open(out, "w", encoding="utf-8").write(xml)
    print("wrote", out, len(tracks), "tracks,", len(genres), "genre playlists")

if __name__ == "__main__":
    main()
