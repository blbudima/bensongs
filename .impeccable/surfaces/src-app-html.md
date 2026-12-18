---
version: 1
slug: "src-app-html"
primary_target: "src/app.html"
related_targets: []
---

# Surface: bensongs song browser (src/app.html, shipped as index.html behind StatiCrypt)

Mode: Operate. Audience: Benson and friends with the password, mostly on phones from a chat link; Benson on a laptop planning sets.
Job: answer "does Benson have this song?" in seconds; browse by genre, crew, version type and quality.
Constraints: one self-contained static page; no album art exists, none invented; CJK titles; light use scene; keyboard + reduced motion.
Open decisions: Benson's pick on the look (card posted; building the assigned direction meanwhile).

## Direction contract

THESIS: The crate as a fistful of festival wristbands. Each genre wears its band colour, and filtering means putting bands on. It refuses the dark streaming-app grid with album tiles and one neon accent.

OWN-WORLD: Tyvek-white ground (#F5F6F2) with fibre-flat surfaces; deep ink (#1D1A33). Shell band in fluoro orange (#FF5B1F) across the top. Genre families as band colours: lime (bass), orange (house and mainstage), magenta (hyperpop and club), cyan (electronica), sun yellow (pop and Asian pop), violet (hip-hop and R&B), steel (rock, alt, soundtrack, other). Archivo variable: condensed heavy for band text and headings, normal width for rows; tabular numerals for lengths and counts. Bands have a perforated tear notch at the left end.

STORY: The visitor types an artist or title into the big search on the orange band, sees the match count and the rows at once, or a clear "not in the crate" answer. They can narrow by genre, crew, version and quality, sort by any column, and switch to grouped views by genre or crew.

FIRST VIEWPORT: Full-width orange band header: wordmark "bensongs", song count and last-updated date, and a large search input with focus on load. Under it a horizontal strip of genre-family wristband chips with counts. Main area: sortable song table (title, artist, genre band, version, quality, length, added), first rows visible above the fold on desktop and mobile. Desktop has a left filter rail; mobile opens filters in a sheet.

FORM: Grounded candidate 6 of 7 (club and festival wristbands), seed: seed:56171c356075ff82 (degraded roll, no challengers).

FINISH: "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
