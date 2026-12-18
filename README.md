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

## Refresh ("parse my downloaded songs and update the website")

1. On Benson's Mac (device shell, which has ffprobe), scan the folder:
   `python3 scan.py "$HOME/mnt/Music/High Quality Downloaded Songs" "$HOME/mnt/Music/bensongs-data/scan.json"`
   (copy `tools/scan.py` over first). It also lists files over 20 minutes, which are probably DJ sets.
2. Copy `~/Music/bensongs-data/scan.json` into the container (device_stage_files).
3. Run `BS_PASSWORD=<site password> tools/refresh.sh <scan.json>`. It sorts the songs, prints any song whose artist
   has no rule yet, builds and locks the page, checks no title leaks, re-encrypts the rules, writes
   `build/bensongs-rekordbox.xml`, and pushes to `main`. Add `--no-push` to try it first.
4. If songs were listed with no artist rule, add the artist to `data/artists.tsv` (or a line to `data/overrides.tsv`)
   and run step 3 again.
5. Copy `build/bensongs-rekordbox.xml` to `~/Music/bensongs-data/` and tell Benson to re-import the "bensongs"
   playlists in Rekordbox.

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
