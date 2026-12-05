# Link ↔ coverage match (4 Dec 2026)

> **Update 4 Dec 2026:** the 33 products below were subsequently added to `free-products.json` and
> `coverage.json` as `source: "claim-link"` rows (18 of them mapped to existing packs). Counts in
> this document describe the match as first computed.

Every one of the 54 links in Fo's email was resolved to its **exact product** — the
`purchase.product_permalink` returned by the token page itself, not guessed from the label — and
matched against `coverage.json`. Each row now carries three extra fields: `obtainable`, `link`,
`link_label`.

- 54 links → **51 distinct products**; 3 links are the same purchase (`emboss-effect` = `hrdprss`,
  `plastic-wrap` = `plastic`, `hoodies-kit` = `hoodiemockupskit`).
- **18 of the 49 catalogue rows** are now obtainable through a link.
- **33 links point at products with no catalogue row** — unlisted store items the catalogue scrape
  never saw (listed at the bottom).
- **32 rows remain unmapped**: 7 now have a link, 4 are reachable only inside the y2k bundle, 21
  have no route at all.

## The 49 catalogue rows

| brand | catalogue row | permalink | link that unlocks it | mirrored pack |
|---|---|---|---|---|
| zuli | +8 Realistic Mockups Sets V.02 | `rxctv` | — | — |
| zuli | Aley - Free Plastisol Typeface | `lcvhlw` | — | — |
| zuli | Aürix - Free Y2k Typeface | `pcetci` | — | — |
| zuli | Bitmap Effect - Convert Image into Bitmap | `sfcpm` | `bitmap-effect` | — |
| zuli | Ciux - Free Typeface | `owchm` | — | — |
| zuli | CRTPixel - Free +50 CRT Effects Plugin | `sreczg` | — | `effects/zuli/crtpixel-lite-plugin` |
| zuli | Free +10 Scanned-Printer Effects | `txbsoo` | — | — |
| zuli | Free +15 Hoodies & T-Shirts Modeled Mockups \| + Bonus | `dnmxo` | — | — |
| zuli | Free +300 Printed-Paper Textures Kit | `hcjjcc` | `printed-textures` | `textures/zuli/printed-paper-textures` |
| zuli | Free 10 Oversized T-Shirts Mockups + Bonus | `wyaijks` | `10tshirtsmockups` | — |
| zuli | Free 10 Social Media Posts Templates Vol.02 | `ummrj` | — | — |
| zuli | Free 100 Analog Textures Pack V.02 | `tsshp` | `analogtexturesv2` | `textures/zuli/analog-textures-v02-sample` |
| zuli | Free 100 CRT Scanned Textures V.02 | `acklea` | — | `textures/zuli/crt-scanned-textures-v02` |
| zuli | Free 140 Soft Textures Pack V.01 | `dudnnf` | — | — |
| zuli | Free 20+ Designs Effects Toolkit™ | `hmoehy` | — | — |
| zuli | Free 3D Chrome Text Effect | `lsnto` | — | — |
| zuli | Free 6 Oversize Hoodies Mockups Kit 4K | `cpmozf` | `hoodiemockupskit` | `mockups/zuli/shirt-mockup` |
| zuli | Free Analog Textures Pack | `uhcim` | `analog-textures` | — |
| zuli | Free CRT Image Effects Pack | `xiiho` | `crtimgeffect` | — |
| zuli | Free Dither Effects Pack | `bblmje` | — | — |
| zuli | Free Dust Text Effects | `zlrhg` | — | `textures/zuli/dust-textures` |
| zuli | Free Halftone Image Effects Pack | `nnufd` | — | — |
| zuli | Free Halftone Text Effect | `xbqyd` | — | — |
| zuli | Free Oversized T-Shirt Mockup 5K (Customized Version) | `urofm` | — | — |
| zuli | Free Paper Cut-out Effects Pack | `tjwqv` | — | — |
| zuli | Free Paper Textures Toolkit V.04 | `zselfp` | — | `textures/zuli/paper-textures-v04` |
| zuli | Free Plastisol Effects Pack | `cvnen` | `plastisoleffects` | `effects/zuli/plastisol-effects` |
| zuli | Free Realistic 3D Emboss Effect | `szqgud` | — | — |
| zuli | Free Realistic Oversized Hoodie Mockup 5K | `dssmzd` | — | — |
| zuli | Free Realistic T-Shirts Customizable Mockups Kit V.02 | `uufmbf` | `tshirtcustommockup` | — |
| zuli | Free Social Posts Pack Vol.01 | `mkpee` | `socialposts` | — |
| zuli | Free Tee Mockup 5K | `npxfqh` | — | — |
| zuli | Free Ultimate 8X1 Hoodie & Apparel Mockups | `ejowy` | — | — |
| zuli | Free VHS Package Textures&Effects | `bhqds` | — | — |
| zuli | Free Y2k Chrome Effect Pack Collection (Text-Icon-Shape) | `jpskp` | — | — |
| zuli | Free Y2k Image Effects Pack | `nycjil` | `y2keffect` | — |
| zuli | Free Y2k Pack Collection Vol.02 | `lcohti` | `y2kcollection` | `elements/zuli/y2k-collection-samples` |
| zuli | ink©t - Free Y2k Typeface | `xkdfw` | — | — |
| zuli | INKÜ - Free +20 INK-Bleed Effects Kit | `cweub` | — | — |
| zuli | Lüter - Free Y2k Typeface | `rxmgzb` | — | `type/zuli/luter` |
| zuli | TÜNR - Free Y2k Typeface | `jzqdnq` | `halftone-typeface` | `type/zuli/tunr` |
| zuli | Wixu - Free Y2k Typeface | `eybzhp` | — | `type/zuli/wixu` |
| zuli | Zübis - Free Y2k Typeface | `qjmjn` | — | — |
| zuli | zünk - Free Y2k Hand-Drawn Typeface | `xkxwc` | — | — |
| design-syndrome | Assembly Graphics Pack | `cwdil` | `assembly` | `elements/design-syndrome/assembly` |
| design-syndrome | Doodles Elements Pack | `lsmsq` | `doodles` | `elements/design-syndrome/doodles` |
| design-syndrome | Hard-Press Realistic Emboss Effect Suite. | `dmnrog` | `hrdprss` | `effects/design-syndrome/hard-press` |
| design-syndrome | Necronomicon Graphics Pack | `jzofm` | `necronomicon` | `elements/design-syndrome/necronomicon` |
| design-syndrome | Papercut Texture Pack | `gqmtrk` | `papercut` | `textures/design-syndrome/papercut` |


## Rows that gained a route

| permalink | product | link | archive |
|---|---|---|---|
| `uhcim` | Free Analog Textures Pack | `analog-textures` | 323.4 MB |
| `wyaijks` | Free 10 Oversized T-Shirts Mockups + Bonus | `10tshirtsmockups` | 139.6 MB |
| `xiiho` | Free CRT Image Effects Pack | `crtimgeffect` | 110.1 MB |
| `uufmbf` | Free Realistic T-Shirts Customizable Mockups Kit V.02 | `tshirtcustommockup` | 114.7 MB |
| `nycjil` | Free Y2k Image Effects Pack | `y2keffect` | 233.4 MB |
| `mkpee` | Free Social Posts Pack Vol.01 | `socialposts` | 79.0 MB |
| `sfcpm` | Bitmap Effect - Convert Image into Bitmap | `bitmap-effect` | 3.4 MB (already mirrored) |

## Still unmapped — 32 rows

**7 have a link** (above; six are new content, `bitmap-effect` is already mirrored).

**4 are reachable only through the y2k bundle** — no standalone token exists in the email:

| permalink | product | bundle member |
|---|---|---|
| `jpskp` | Free Y2k Chrome Effect Pack Collection | 46,865,747 B |
| `nnufd` | Free Halftone Image Effects Pack | 146,419,891 B |
| `bblmje` | Free Dither Effects Pack | 244,286,463 B |
| `bhqds` | Free VHS Package Textures&Effects | 281,247,912 B |

**21 have no route at all** — no link, not in the bundle:

`rxctv` +8 Realistic Mockups Sets V.02 · `lcvhlw` Aley · `pcetci` Aürix · `owchm` Ciux ·
`txbsoo` +10 Scanned-Printer Effects · `dnmxo` +15 Hoodies & T-Shirts Modeled Mockups ·
`ummrj` 10 Social Media Posts Vol.02 · `dudnnf` 140 Soft Textures V.01 · `hmoehy` 20+ Designs
Effects Toolkit · `lsnto` 3D Chrome Text Effect · `xbqyd` Halftone Text Effect ·
`urofm` Oversized T-Shirt Mockup 5K · `tjwqv` Paper Cut-out Effects · `szqgud` 3D Emboss Effect ·
`dssmzd` Oversized Hoodie Mockup 5K · `npxfqh` Tee Mockup 5K · `ejowy` Ultimate 8X1 Hoodie &
Apparel Mockups · `xkdfw` ink©t · `cweub` INKÜ · `qjmjn` Zübis · `xkxwc` zünk

Four of these (`lcvhlw`, `pcetci`, `owchm`, `xkxwc`) are among the sold-out packs Fo says are gone.
`npxfqh` and `lsnto` hold no archive in the catalogue at all (0 files, 0 bytes), so they may not be
obtainable even in principle.

## What the y2k bundle actually contains

Measured, not assumed: each of the 16 members was range-fetched (zip central directory only) and
matched by attachment ID / exact byte count against the catalogue and the 54 links.

| # | member (label / zip) | bytes | identified as |
|---|---|---|---|
| 0 | Luter Typeface | 29,603 | Lüter **Premium** pack (`Luter.otf`/`.ttf`) — the free-licence row already mirrored is 15,440 B |
| 1 | Wixu - Full Typeface | 34,161 | Wixu **Full** (Advanced + Default OTF) — free-licence row is 21,075 B |
| 2 | Free Pack | 1,600 | `20 Y2k Color Gradients.grd` |
| 3 | Free Pack | 157,737 | `heatmap-color-gradients` (cfwth) — same attachment `669fc48…` |
| 4 | Free Pack | 943,895 | PNG/JPG pack, not in catalogue |
| 5 | DEMO Y2k PACK | 373,923 | AI + PNG demo |
| 6 | Free Pack | 655,226 | AI + PNG pack |
| 7 | Free Pack | 96,505,910 | `pngstamps` (idjsp) — same attachment `3bccc12…` |
| 8 | Free Pack | 115,484,727 | `crtimgeffect` (xiiho) — byte-identical to its catalogue option |
| 9 | Y2k Chrome Effects Pack - Free Pack | 46,865,747 | row `jpskp` (exact) |
| 10 | Halftone Image Effect - Free Pack | 146,419,891 | row `nnufd` (exact) |
| 11 | Dither Effect - Demo Product | 244,286,463 | row `bblmje` (exact) |
| 12 | Paper Textures Pack - Free Pack | 291,881,018 | paper-print textures, **not** `zselfp` (473 MB) — no catalogue row |
| 13 | VHS Free Package | 281,247,912 | row `bhqds` (exact) |
| 14 | Free Product | 110,920,751 | PNG pack — no catalogue row |
| 15 | Free Pack | 134,376,590 | `halftonev2` (bcofj) — same attachment `c4bd5ee…` |

Consequence: the bundle **does not** contain the y2k singles (`y2kcrt`, `y2kpack`,
`y2ktexturespack`, `y2keffect`) — all four are separate attachments. What it does contain is 4
catalogue products with no other route, 4 of the linked archives (`pngstamps`, `halftonev2`,
`crtimgeffect`, `heatmap-color-gradients`), and **premium/full versions of Lüter and Wixu** rather
than the free licences already mirrored.

## Pull cost

| stage | MB |
|---|---|
| all 54 links as listed | 7,699.4 |
| − 3 duplicate tokens (`emboss-effect`, `plastic-wrap`, `hoodies-kit`) | −726.2 |
| − 4 links already inside the y2k bundle | −330.5 |
| **after the two dedupes you asked for** | **6,642.8** |
| − 11 links Fo flags as already in the repo | −575.6 |
| **new bytes only** | **6,067.2** |

≈ 6.49 GB with your two rules, or ≈ 5.93 GB if the
already-mirrored links are skipped too. The y2k bundle is 1,402 MB of that and is the only source
for `jpskp`, `nnufd`, `bblmje`, `bhqds`.

## Links with no catalogue row — 33 products, 3,312.2 MB

Unlisted züli products (absent from the public store grid, which is why the catalogue scrape missed
them). None are mirrored yet.

| label | permalink | MB |
|---|---|---|
| `advhoodiemockup` | `odfzx` | 110.5 |
| `canvastextures` | `hryrd` | 143.1 |
| `crtpack` | `cxlyg` | 45.7 |
| `dusttexturespack` | `dfpag` | 209.0 |
| `egypt-textures` | `psslad` | 134.6 |
| `filmtextures` | `izcof` | 79.3 |
| `fisheye-textures` | `mdxho` | 93.7 |
| `glassdisplacement` | `zfsry` | 96.6 |
| `grmap` | `zjxss` | 0.0 |
| `grungetexteffect` | `hrgtq` | 195.9 |
| `halftonev2` | `bcofj` | 128.2 |
| `lightningtextures` | `vsowb` | 196.2 |
| `liquidmap` | `nvqsq` | 198.4 |
| `freey2ktypeface` | `ttsuw` | 0.1 |
| `plastic` | `zabyz` | 51.8 |
| `plastictexmap` | `vrjhj` | 174.8 |
| `pngstamps` | `idjsp` | 92.0 |
| `postermockup` | `whhfc` | 54.1 |
| `shirtmockup` | `jxvzp` | 66.6 |
| `y2kcrt` | `vjlfrb` | 184.8 |
| `y2kpack` | `ywwpo` | 192.7 |
| `y2ktexturespack` | `rxegi` | 240.0 |
| `plastic-wrap` | `zabyz` | 51.8 |
| `heatmap-color-gradients` | `cfwth` | 0.2 |
| `y2k-vector-shapes` | `jgucb` | 0.7 |
| `black-torn-paper` | `hunjq` | 13.6 |
| `mirror-mockups` | `puoirx` | 117.4 |
| `grainy-film-frames` | `pkhtak` | 230.9 |
| `street-texture` | `ziBBm` | 146.3 |
| `halftonemap` | `zyjcj` | 44.8 |
| `750colorgradients` | `oruaa` | 8.5 |
| `metalbrush` | `cifpl` | 0.6 |
| `glitchtexmap` | `uaenq` | 9.4 |
| `heatmaps-lallemand` | `PCewHJ` | 0.0 |

`34` links / `33` products — the extra entries are the duplicate
tokens, whose products also appear on the catalogue-linked side.
