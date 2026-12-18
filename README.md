# bensongs

A password-locked list of the songs in Benson's "High Quality Downloaded Songs" folder, with search, filters
(genre, crew, version, quality), sorting, and views grouped by genre or crew.

The page is encrypted with StatiCrypt (AES-256). This repo is public, but it only holds scrambled data:
`index.html` is the locked page, and the genre and crew rules in `rules/` are encrypted with the same password.
Never commit `data/` (the plain song list and rules); `.gitignore` keeps it out.

## What the password does and doesn't protect

- Without the password, nobody can read the song list, not even from this repo's code.
- Anyone you give the password to can pass it on. To cut everyone off, pick a new password and refresh.
- The site's address and the fact that it exists are public. Fonts and code are public; the song list is not.
- "Remember me" saves a key in that browser until you clear site data.

## Refresh ("update my Rekordbox" / "parse my downloaded songs and update the website")

Benson's part, before:
1. Download songs with the scripts. They land in `~/Music/High Quality Downloaded Songs`.
2. In Rekordbox, drag that folder into Collection, let it analyze, then File > Export Collection in xml format
   as `~/Music/bensongs-data/rekordbox-collection.xml`.

Claude's part:
1. On Benson's Mac (device shell, which has ffprobe), scan the folder:
   `python3 "$HOME/mnt/Music/bensongs-data/tools/scan.py" "$HOME/mnt/Music/High Quality Downloaded Songs" "$HOME/mnt/Music/bensongs-data/scan.json"`
   (a copy of `tools/scan.py` lives there). Show Benson anything that looks like junk (files over 20 minutes, subfolders,
   non-songs). Move nothing without his OK, and never delete.
2. Find the newest collection export (check `<COLLECTION Entries=...>` and file times; it has been saved under the
   wrong name once). Copy it and `scan.json` into the container (device_stage_files).
3. Run `BS_PASSWORD=<site password> COLLECTION=<collection xml> tools/refresh.sh <scan.json>`. It sorts the songs,
   reads BPM and key from the collection, prints any song whose artist has no rule yet, builds and locks the page,
   checks no title leaks, re-encrypts the rules, writes `build/bensongs-rekordbox.xml`, and pushes to `main`.
   Add `--no-push` to try it first. If songs were listed with no artist rule, add them to `data/artists.tsv`
   (or `data/overrides.tsv`) and run it again.
4. Copy `build/bensongs-rekordbox.xml` to `~/Music/bensongs-data/bensongs-rekordbox.xml` (the fixed name Rekordbox's
   settings point at) and check every Location in it exists on the Mac.
5. Keep dated copies in `~/Music/bensongs-data/history/`: `bensongs-rekordbox-YYYY-MM-DD.xml` and
   `rekordbox-collection-YYYY-MM-DD.xml`. Never delete old ones.

Benson's part, after: in Rekordbox, under rekordbox xml, right-click the bensongs folder and choose Import Playlist.
If a second bensongs folder appears, delete the old one (that removes playlists only, never songs).

## How songs are sorted

- **Genre** (one per song): Beatport's genre names for electronic music (Bass House, Trap / Wave, Dubstep,
  Bass / Club, Tech House, House, Mainstage, Drum & Bass, Hard Dance / Hardcore, Electronica) plus Hyperpop,
  and store genres for the rest (Pop, K-Pop, J-Pop / Anime, Hip-Hop, R&B, Rock, Alternative / Indie, and so on).
  A remixer named in brackets decides the genre over the original artist.
- **Crew** (any number): artist groups for set planning, defined in `data/crews.json` (kept encrypted).
- **Version**: read from the title (Remix, Edit / Flip, Mashup, Bootleg, VIP, Extended, Live / ID, Instrumental, Cover).
- **Quality**: Lossless (WAV, FLAC), High (240 kbps and up), Standard, Low (under 160 kbps).

## Files

- `src/app.html` the page template (no data). `tools/build.py` fills in the songs; `tools/encrypt.js` locks it
  with `tools/lock.html` as the password screen.
- `tools/classify.py` sorts songs using `data/artists.tsv`, `data/overrides.tsv` and `data/crews.json`.
- `tools/rekordbox_xml.py` writes the Rekordbox playlists file.
- `tools/private.js` encrypts and decrypts the rules (`rules/*.enc`).
- Keep the salt in `.staticrypt.json` as it is: changing it logs everyone out.
