#!/usr/bin/env python3
"""Turn the folder scan (scan.json from tools/scan.py) into data/songs.json.

Usage: python3 -I tools/classify.py <scan.json> [out=data/songs.json]

Each song gets: artist, title, genre (one), scenes (zero or more), version type,
format and quality, length, and release year (from the tags; the file dates are not reliable).
Rules live in data/artists.tsv (per artist) and data/overrides.tsv (per song).
"""
import json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ELECTRONIC = {"Bass House", "House", "Tech House", "Mainstage", "Trap / Wave", "Dubstep",
              "Drum & Bass", "Hard Dance / Hardcore", "Bass / Club", "Electronica", "Hyperpop"}

# Fallback when no artist rule matches: map the store's genre tag.
TAG_GENRE = {
    "pop": "Pop", "k-pop": "K-Pop", "j-pop": "J-Pop / Anime", "anime": "J-Pop / Anime", "mandopop": "C-Pop",
    "hip-hop/rap": "Hip-Hop", "rap": "Hip-Hop", "trap": "Trap / Wave", "r&b/soul": "R&B",
    "rock": "Rock", "hard rock": "Rock", "alternative": "Alternative / Indie", "indie pop": "Alternative / Indie",
    "singer/songwriter": "Alternative / Indie", "korean indie": "Alternative / Indie",
    "soundtrack": "Soundtrack & Game", "video game": "Soundtrack & Game", "original score": "Soundtrack & Game",
    "dance": "House", "house": "House", "electronic": "Electronica", "electronica": "Electronica",
    "dance & edm": "House", "dubstep": "Dubstep", "bass house": "Bass House", "jersey club": "Bass / Club",
    "future bass": "Trap / Wave", "jungle/drum'n'bass": "Drum & Bass", "hardcore": "Hard Dance / Hardcore",
    "trance": "Hard Dance / Hardcore", "latin": "Latin", "urbano latino": "Latin", "jazz": "Jazz",
    "children's music": "Kids & Novelty", "lullabies": "Alternative / Indie", "instrumental": "Soundtrack & Game",
}

VERSION_RULES = [  # first match wins; tested on the title part
    ("Mashup", r"mash ?up|\bvs\.?\b| x |＋"),
    ("Bootleg", r"bootleg"),
    ("VIP", r"\bvip\b"),
    ("Edit / Flip", r"\bflip\b|\bedit\b|re-?edit|\bremake\b|\brework\b"),
    ("Remix", r"remix|\brmx\b|\bmix\)|club mix|nolimit\.live"),
    ("Extended", r"extended|full length"),
    ("Instrumental", r"instrumental|piano cover"),
    ("Cover", r"\bcover\b|japanese version"),
    ("Live / ID", r"\blive @|\(live|ultra id|\bid\)"),
]

def norm(s):
    s = unicodedata.normalize("NFKC", s).lower().strip()
    return re.sub(r"\s+", " ", s)

def load_artists():
    rules = {}
    for line in open(os.path.join(ROOT, "data", "artists.tsv"), encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.rstrip("\n").split("\t") + ["", ""]
        name, genre, scenes = norm(parts[0]), parts[1].strip(), parts[2].strip()
        rules[name] = (genre, [s.strip() for s in scenes.split(",") if s.strip()])
    return rules

def load_overrides():
    out = []
    for line in open(os.path.join(ROOT, "data", "overrides.tsv"), encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.rstrip("\n").split("\t") + ["", ""]
        out.append((re.compile(parts[0], re.I), parts[1].strip(), parts[2].strip()))
    return out

def split_artists(s):
    s = unicodedata.normalize("NFKC", s)
    whole = [norm(s)] + [norm(a) for a in s.split(",") if a.strip()]
    s = re.sub(r"\s+(feat\.?|ft\.?|featuring|vs\.?|x|X|&)\s+", ",", s)
    parts = [norm(a) for a in re.split(r"[,(]", s) if a.strip(" )")]
    return list(dict.fromkeys(whole + parts))

def version_type(title):
    t = re.sub(r"original (mix|version)|radio edit|\(avicii vs\. nicky romero\)", "", norm(title))
    for name, pat in VERSION_RULES:
        if re.search(pat, t):
            return name
    return "Original"

def clean_title(t):
    t = re.sub(r"\s*[\(\[](official (music )?video|official audio|audio|official lyric video|official visuali[sz]er)[\)\]]", "", t, flags=re.I)
    t = re.sub(r"\s*-\s*OFFICIAL$", "", t)
    t = re.sub(r"\s*\(♫\)|\s*‎", "", t)
    return t.replace("⧸", "/").replace("＂", '"').strip()

def quality(x):
    c = (x.get("codec") or "").lower()
    if c.startswith("pcm") or c in ("flac", "alac"):
        bits = str(x.get("bits") or "")
        sr = int(x.get("sr") or 0)
        return "Lossless", f"{'WAV' if c.startswith('pcm') else c.upper()} {bits + '-bit ' if bits and bits != '0' else ''}{sr/1000:g} kHz".strip()
    kbps = round((x.get("br") or 0) / 1000)
    fmt = "MP3" if c == "mp3" else "AAC"
    tier = "High" if kbps >= 240 else ("Standard" if kbps >= 160 else "Low")
    return tier, f"{fmt} {kbps} kbps"

def classify(scan):
    artists, overrides = load_artists(), load_overrides()
    long_names = sorted([a for a, (g, _) in artists.items() if len(a) >= 5 and g in ELECTRONIC], key=len, reverse=True)
    songs = []
    for x in scan:
        rel = x["path"]
        base = os.path.splitext(os.path.basename(rel))[0]
        if " - " in base:
            artist_part, title = base.split(" - ", 1)
        else:
            artist_part, title = "", base
        if not artist_part and x.get("artist"):
            artist_part = x["artist"]
        title = re.sub(r"^" + re.escape(artist_part) + r"\s*[-–—]\s*", "", title) if artist_part else title
        credited = split_artists(artist_part) if artist_part else []
        # Remixers or flippers named in brackets of the title win the genre.
        bracket = " ".join(re.findall(r"[\(\[]([^\)\]]*)[\)\]]", title))
        remixers = [a for a in long_names if re.search(r"(?<![\w])" + re.escape(a) + r"(?![\w])", norm(bracket))]
        remixers += [a for a in long_names if a not in remixers and re.search(r"(?<![\w])" + re.escape(a) + r"'?s?\s+(remix|rmx|flip|edit|bootleg|vip|re-edit)", norm(title))]
        in_title = [a for a in long_names if re.search(r"(?<![\w])" + re.escape(a) + r"(?![\w])", norm(title))]
        genre, scenes, source = None, [], "tag"
        for a in remixers:
            genre, source = artists[a][0], "remixer"
            break
        for a in credited:
            if a in artists:
                if genre is None:
                    genre, source = artists[a][0], "artist"
        for a in credited + remixers + in_title:
            if a in artists:
                for s in artists[a][1]:
                    if s not in scenes:
                        scenes.append(s)
        if genre is None:
            tag = norm(x.get("genre") or "")
            genre = TAG_GENRE.get(tag)
            source = "tag" if genre else "none"
        for pat, g, sc in overrides:
            if pat.search(base):
                if g:
                    genre, source = g, "override"
                for item in [s.strip() for s in sc.split(",") if s.strip()]:
                    name = item[1:].strip()
                    if item[0] == "+" and name not in scenes:
                        scenes.append(name)
                    elif item[0] == "-" and name in scenes:
                        scenes.remove(name)
        tier, qual = quality(x)
        display_artist = unicodedata.normalize("NFKC", artist_part).replace("⧸", "/").strip() or "Unknown artist"
        songs.append({
            "id": len(songs) + 1,
            "file": rel,
            "artist": display_artist,
            "title": clean_title(unicodedata.normalize("NFKC", title)),
            "genre": genre or "Unsorted",
            "family": "Electronic" if (genre in ELECTRONIC) else "Songs",
            "scenes": scenes,
            "version": version_type(title),
            "tier": tier,
            "quality": qual,
            "ext": os.path.splitext(rel)[1][1:].upper(),
            "seconds": round(x.get("dur") or 0),
            "year": int((x.get("date") or "0")[:4] or 0) if (x.get("date") or "")[:4].isdigit() else 0,
            "source": source,
        })
    return songs

if __name__ == "__main__":
    scan = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "data", "songs.json")
    songs = classify(scan)
    json.dump(songs, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    from collections import Counter
    print(len(songs), "songs")
    print(Counter(s["genre"] for s in songs).most_common())
    print(Counter(sc for s in songs for sc in s["scenes"]).most_common())
    print(Counter(s["version"] for s in songs).most_common())
    print("from tags:", sum(s["source"] == "tag" for s in songs), "unsorted:", sum(s["genre"] == "Unsorted" for s in songs))
