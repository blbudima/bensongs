---
name: bensongs
description: A password-locked index of a DJ's crate, worn as festival wristbands.
colors:
  tyvek-ground: "#F5F6F2"
  fibre-panel: "#ECEEE8"
  hairline: "#D5D8D0"
  deep-ink: "#1D1A33"
  ink-muted: "#4E4B63"
  ink-faint: "#6E6B80"
  shell-orange: "#FF5B1F"
  shell-meta-ink: "#3A1A10"
  field-white: "#FFFDFB"
  band-bass-lime: "#B6F03C"
  band-house-amber: "#FFB01F"
  band-club-magenta: "#FF4FA3"
  band-electronica-cyan: "#34CBEF"
  band-pop-yellow: "#FFE341"
  band-hiphop-violet: "#A98CFF"
  band-other-steel: "#C7CCD3"
  low-quality-rust: "#A33A12"
typography:
  wordmark:
    fontFamily: "Archivo, Hiragino Sans, Apple SD Gothic Neo, PingFang SC, Noto Sans JP, Noto Sans KR, system-ui, sans-serif"
    fontSize: "34px"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "-0.01em"
    fontVariation: "'wdth' 70"
  headline:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 900
    lineHeight: 1.1
    fontVariation: "'wdth' 72"
  count:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 800
    fontVariation: "'wdth' 85"
  search:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 500
  body:
    fontFamily: "Archivo, Hiragino Sans, Apple SD Gothic Neo, PingFang SC, Noto Sans JP, Noto Sans KR, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.4
    fontFeature: "'tnum' 1"
  band-label:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    fontVariation: "'wdth' 80"
  column-label:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 800
  tag:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 700
    fontVariation: "'wdth' 85"
rounded:
  tag: "3px"
  band: "4px"
  control: "6px"
  card: "8px"
  sheet: "12px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "24px"
  xl: "32px"
components:
  search-field:
    backgroundColor: "{colors.field-white}"
    textColor: "{colors.deep-ink}"
    typography: "{typography.search}"
    rounded: "{rounded.control}"
    height: "56px"
    padding: "0 52px 0 48px"
  family-band:
    textColor: "{colors.deep-ink}"
    typography: "{typography.band-label}"
    rounded: "{rounded.band}"
    height: "34px"
    padding: "0 12px 0 16px"
  worn-band:
    textColor: "{colors.deep-ink}"
    rounded: "{rounded.band}"
    height: "30px"
    padding: "0 4px 0 14px"
  genre-tag:
    textColor: "{colors.deep-ink}"
    typography: "{typography.tag}"
    rounded: "{rounded.tag}"
    height: "22px"
    padding: "0 8px 0 11px"
  button:
    backgroundColor: "#FFFFFF"
    textColor: "{colors.deep-ink}"
    rounded: "{rounded.control}"
    height: "36px"
    padding: "0 14px"
  button-hover:
    backgroundColor: "{colors.fibre-panel}"
  button-solid:
    backgroundColor: "{colors.deep-ink}"
    textColor: "#FFFFFF"
    rounded: "{rounded.control}"
    height: "46px"
  view-tab-selected:
    backgroundColor: "{colors.deep-ink}"
    textColor: "#FFFFFF"
    height: "36px"
    padding: "0 14px"
  group-head:
    textColor: "{colors.deep-ink}"
    typography: "{typography.headline}"
    rounded: "5px"
    padding: "10px 14px 10px 22px"
  lossless-badge:
    backgroundColor: "{colors.deep-ink}"
    textColor: "#FFFFFF"
    rounded: "{rounded.tag}"
    padding: "1px 6px"
---

# Design System: bensongs

## Overview

**Creative North Star: "The Wristband Fistful"**

The crate is a fistful of festival wristbands on a white Tyvek ground. Every genre family wears its own band colour, and filtering means putting bands on: the family strip under the search is a row of bands to pick up, the filters you have applied are bands you are wearing, and each grouped view opens with its full-width band. Everything else stays quiet ink on near-white so the bands are the only loud thing on the page apart from the orange shell band across the top.

It is a lookup tool first. The big search on the orange shell takes focus on load, the match count answers "is it there?" at once, and the table below is a plain, dense, tabular list. The page shows no album art and invents none; colour comes from the bands, never from imagery. It rejects the dark streaming-app look: no black grid of album tiles, no single neon accent on charcoal.

The password screen is the same world in miniature: the orange shell fills the whole viewport, and a Tyvek card carries a lime band with a punched notch at its left end.

**Key Characteristics:**
- Light Tyvek ground, deep violet-black ink, one fluoro orange shell band.
- Seven genre-family band colours, used only on band-shaped things.
- Every band has a perforated tear notch cut into its left end.
- Archivo variable: condensed heavy for band text and headings, normal width for rows, tabular numerals everywhere.
- 2px ink borders do the structural work; the surfaces are flat.

## Colors

A flat light system: fibre-white ground and ink carry everything, the shell is fluoro orange, and seven saturated band colours code the genre families.

### Primary
- **Shell Orange** (#FF5B1F): the wristband across the top of the page, the whole background of the password screen, the browser theme colour and the text caret. Nowhere else.
- **Shell Meta Ink** (#3A1A10): the small song-count and updated-date line set on the orange shell.

### Band Colours (genre families)
- **Bass Lime** (#B6F03C): bass house, trap and wave, dubstep, drum and bass, hard dance. Also the password screen's band and the text selection colour there.
- **House Amber** (#FFB01F): tech house, house, mainstage.
- **Club Magenta** (#FF4FA3): hyperpop and bass club.
- **Electronica Cyan** (#34CBEF): electronica.
- **Pop Yellow** (#FFE341): pop, K-pop, J-pop and anime, C-pop, Latin. Also the text selection colour on the song page.
- **Hip-hop Violet** (#A98CFF): hip-hop and R&B.
- **Other Steel** (#C7CCD3): rock, alternative, soundtrack and game, jazz, kids and novelty.

Artist crews reuse the family band of their scene; a crew group with no band falls back to plain white.

### Neutral
- **Tyvek Ground** (#F5F6F2): the page, sticky table headers, the filter sheet.
- **Fibre Panel** (#ECEEE8): hover fill for options, buttons and unselected tabs.
- **Hairline** (#D5D8D0): 1px row dividers and the sheet footer rule.
- **Field White** (#FFFDFB): the search field on the shell; plain white (#FFFFFF) for buttons, selects and checkboxes on the ground.
- **Deep Ink** (#1D1A33): all primary text, every 2px border, focus rings, selected tabs, the solid button and the lossless badge.
- **Ink Muted** (#4E4B63): artist column, numbers, quality, filter headings, secondary copy.
- **Ink Faint** (#6E6B80): counts in the filter rail, "Original" versions, zero-count options, the footer.
- **Low-quality Rust** (#A33A12): the quality text of files under 160 kbps.

### Named Rules
**The Bands Are the Colour Rule.** A band colour appears only on a band-shaped element (family band, worn band, genre tag, filter swatch, group head). Never as text colour, page fill or a decorative accent.

**The One Shell Rule.** Shell Orange is the top band and the lock screen's ground. It is never used for buttons, links or status; the house family uses amber precisely so the shell stays alone.

**The Empty Band Rule.** A family with zero matches keeps its band shape but fades: band mixed 35% into the ground, border and text in Ink Faint.

## Typography

**Font:** Archivo variable (self-hosted woff2, weights 100 to 900, width 62% to 125%), falling back to Hiragino Sans, Apple SD Gothic Neo, PingFang SC and Noto Sans JP/KR for Japanese, Korean and Chinese titles, then system-ui. One family does everything; character comes from the width axis, squeezed to 70-85% for anything printed on a band and left at normal width for reading rows. Tabular numerals are on for the whole page so lengths, years and counts line up.

### Hierarchy
- **Wordmark** (900, 34px, line-height 1, width 70%, -0.01em; 28px under 900px): "bensongs" on the shell, and 26px on the lock screen band.
- **Headline** (900, 22px, line-height 1.1, width 72-75%; 19px on mobile): group heads, the empty-state question, the lock screen title (24px), the filter sheet title (20px).
- **Count** (800, 18px, width 85%): the "N of M songs" result line.
- **Search** (500, 19px): the search field's text and placeholder.
- **Body** (400, 15px, line-height 1.4): the page default. Song titles are 700 at this size (16px on mobile); artists sit in Ink Muted.
- **Band label** (700, 14px, width 80%): family bands; worn bands at 13px, width 85%.
- **Column and rail labels** (800, 12-13px; rail headings width 80%): table headers and filter group headings, in Ink Muted.
- **Tag** (700, 12px, width 85%): genre tags in rows; the lossless badge at 11px.

### Named Rules
**The Squeeze Rule.** Text printed on a band or used as a heading is condensed (width 70-85%) and heavy (700-900). Reading text (titles, artists, descriptions) stays at normal width.

## Layout

A centred container, max-width 1320px, with 24px side padding (14px under 900px). On desktop the body is a two-column grid: a 240px sticky filter rail and the song list, 32px apart. Under 900px the rail disappears, a Filters button opens a bottom sheet, and each table row reflows into a stacked card: title and length on one line, artist below at full width, then the genre tag, version and quality in a wrap row; year is hidden.

Spacing runs on a 4px base with 8, 12, 14, 18, 24 and 32px as the working steps. The shell is padded 18px 24px 26px with 14px gaps between wordmark, search and family strip. Table cells pad 9px 10px. Touch targets grow to 44px under 900px (tabs, buttons, select, filter options); family bands grow to 40px and worn bands to 36px.

The single breakpoint is 900px. Hover-only row highlighting is limited to `(hover: hover) and (min-width: 901px)`.

## Elevation & Depth

Flat. No drop shadows anywhere. Depth comes from 2px Deep Ink borders and the band colours against the Tyvek ground. The only shadow-like values are an inset 2px ink ring on a pressed family band and the filter sheet's backdrop (Deep Ink at 45%).

### Named Rules
**The Flat Fibre Rule.** Surfaces sit on the page, not above it. Structure is drawn with ink borders, never with shadows or blur.

## Shapes

Small, tight radii: 3px for tags, the lossless badge and checkboxes; 4px for bands; 5px for group heads; 6px for controls (search, buttons, select, tab group); 8px for the lock card; 12px on the top corners of the mobile filter sheet.

The signature form is the **tear notch**: every band carries a semicircular cut at the centre of its left edge, made with a radial-gradient mask so the ground shows through. The notch scales with the band: 3.5px radius on genre tags, 4.5px on worn bands, 5px on family bands, 7px on group heads. On the lock screen it is drawn as a filled orange circle with an ink outline. The shell band ends in a perforation line of ground-coloured dots (3.2px dots on a 10px repeat) along its bottom edge.

Borders: 2px Deep Ink on bands, controls and structural dividers (table header rule, sheet header); 1.5px on genre tags and filter swatches; 1px Hairline between rows.

## Components

### Search Field
The first thing in the viewport and the fastest path to an answer. Field White, 2px ink border, 6px radius, 56px tall, 19px medium text, a 20px search icon inset left and a 40px clear button inset right that appears only when there is a query. Focus on load. Focus-visible: a 3px ink outline offset 2px.

### Family Band
A genre family you can put on. 34px tall (40px mobile), band colour fill, 2px ink border, 4px radius, tear notch on the left, condensed 700 label with its count in a smaller 600 weight. Hover lifts 1px (no lift under reduced motion). Pressed (`aria-pressed="true"`): an inset 2px ink ring plus a white outline 6px inside the edge. Zero count: faded per the Empty Band Rule. The strip scrolls sideways without a scrollbar.

### Worn Band
A filter you have on, shown beside the result count. 30px (36px mobile), band colour or white, notch, condensed label, a 22px close target with a 14px x icon that darkens on hover. It snaps on with a 260ms left-to-right clip reveal; reduced motion replaces this with a 160ms fade. With two or more worn, an underlined "Take all off" text link follows.

### Genre Tag
The band in each row. 22px tall, 1.5px ink border, 3px radius, 3.5px notch, 12px condensed 700 label.

### Song Table
Full width, collapsed borders. Sticky header on the ground with a 2px ink bottom rule; header buttons are 12px 800 in Ink Muted, turning Deep Ink when sorted, with an up arrow that flips for descending. Rows divide with 1px hairlines; titles 700 in ink, artists in Ink Muted, both clamped to two lines. Length and year are right-aligned tabular numbers. "Original" versions recede to Ink Faint at weight 500; other versions sit at 600. Lossless files get a small Deep Ink badge after the quality; low-quality files show their quality in Low-quality Rust.

### Group Head
A grouped view's full wristband: band colour fill, 2px ink border, 5px radius, 7px notch, 22px condensed 900 name, count beside it and an optional short note pushed right (hidden on mobile).

### Buttons and Tabs
Buttons are 36px (44px mobile), white with a 2px ink border and 6px radius, 700 14px text, hovering to Fibre Panel. The solid variant (filter sheet "Show songs", lock screen submit) is Deep Ink with white text. View tabs are a joined 2px ink-bordered group; the selected tab fills Deep Ink with white text.

### Filter Options
Rows of 32px (44px mobile) with a custom 18px checkbox (2px ink border, 3px radius, white, filled ink with a white tick when checked), an optional 10x18px band swatch, the label and a right-aligned count in Ink Faint. Zero-count options dim to Ink Faint.

### Filter Sheet (mobile)
A bottom `dialog`, max 88vh, Tyvek ground, 12px top corners, sticky header with a 2px ink rule and a sticky footer holding the full-width solid button. It rises 40px with a 260ms ease-out (fade only under reduced motion).

### Password Card
Centred on a full orange viewport, max 400px, Tyvek card with a 2px ink border and 8px radius. A lime band runs across its top with the notch circle and the wordmark. The password field joins its Show toggle inside one ink-bordered box; errors print below in red-brown 700 text.

## Do's and Don'ts

### Do:
- **Do** keep every band colour on a band shape with a 2px (1.5px on tags) Deep Ink border and a left tear notch.
- **Do** set band text and headings in Archivo at width 70-85% and weight 700-900; keep row text at normal width.
- **Do** keep tabular numerals on for lengths, years and counts.
- **Do** keep Shell Orange (#FF5B1F) to the top band and the lock screen ground.
- **Do** grow touch targets to 44px under the 900px breakpoint.
- **Do** give every motion a reduced-motion fallback (fade or none).

### Don't:
- **Don't** add album art, artist photos or any invented imagery; colour comes from the bands.
- **Don't** add drop shadows, glows or blur; the system is flat with ink borders.
- **Don't** build a dark streaming-app grid of tiles with a single neon accent.
- **Don't** use a band colour as text colour, a page fill or a decorative accent.
- **Don't** introduce a new band colour for a crew; crews reuse their family's band.
- **Don't** put small labels or kickers above headings; the band and the heading carry the meaning.
