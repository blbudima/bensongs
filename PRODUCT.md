# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack
delegated: static HTML/CSS/JS, one self-contained page, hosted on GitHub Pages and locked with StatiCrypt (same setup as Benson's home hunt site). Chosen because it needs no server and the whole page can be encrypted.

## Users
Benson, a hobby DJ, and the friends he sends the link to. Friends open it (often on a phone, from a chat link) to check "does Benson already have this song?" before sending him a track or asking for one. Benson uses it to browse his own crate by genre and scene while planning a set.

## Product Purpose
A private, password-locked index of every song in Benson's "High Quality Downloaded Songs" folder on his laptop (about 750 tracks). Success: anyone with the password can find out in seconds whether a song is there, and browse by genre, scene and vibe.

## Positioning
It is Benson's actual crate, not a streaming catalog: originals sit next to the bootlegs, flips, VIPs, mashups and Ultra IDs he hunted down from SoundCloud and YouTube. Each entry shows the file format and quality, which streaming apps never show.

## Operating Context
Songs are downloaded with yt-dlp scripts, then played in Rekordbox. The site is rebuilt whenever Benson says "parse my downloaded songs and update the website". Data comes from file names ("Artist - Title.ext") and audio tags, plus genre/scene labels assigned by Claude.

## Capabilities and Constraints
- Search by artist or title; filter by genre, scene, version type (original, remix, edit/flip, mashup, bootleg, VIP), and file format; sort by artist, title, length, date added, quality.
- Inferred (not confirmed): no audio playback, no downloads; the page lists songs only.
- Must work with no server. Everything ships encrypted in one HTML file.
- Library is very eclectic: bass house and trap, hyperpop, festival EDM, K-pop, J-pop and anime, 2010s party hits, hip-hop, rock, soundtracks, Halloween songs.
- Titles include Japanese, Korean and Chinese characters.

## Brand Commitments
Name: "bensongs" (the repo name Benson chose). Commits authored as Benson.

## Evidence on Hand
The real song list from the folder scan. No album art is downloaded; do not fabricate artwork or play counts.

## Product Principles
- Answer "do you have this?" fastest of all.
- Show the DJ truth of a file: version type and quality.
- One file, one source of truth; refreshing must be a repeatable script, not hand edits.

## Accessibility & Inclusion
Readable on a phone in a dark room or in daylight; full keyboard use; respects reduced motion.
