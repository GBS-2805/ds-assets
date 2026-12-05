# Gumroad download-link check — Fo email, 4 Dec 2026

Source: Gmail message `1a2424eb3d3f195e` "Gumroad download links for freebuff — all claimed/owned packs"
(from `alfredglezespitia@fo.wajo.ai`, 18:26Z). 54 links listed by Fo.

## How the gate works

Every `/d/<32-hex token>` link is a valid, live download token (all return the product, none 404).
They are **not** open links: Gumroad serves `UrlRedirects/ConfirmPage` with
`content_unavailability_reason_code: email_confirmation_required` ("You've viewed this product a
few times already"). Entering the purchase email unlocks the asset page immediately — no email is
sent, no login needed. Any other address returns **"Wrong email. Please try again."**

- Purchase email for 53 of 54: **`alfredglezespitia@fo.wajo.ai`**
- `emboss-effect` only accepts **`alfredglezespitia@gmail.com`** (that claim was made on the Gmail account)

Asset page → `Download` → `gumroad.com/r/<token>/product_files?product_file_ids[]=…` → 302 →
signed `files.gumroad.com/attachments/…?verify=…` URL (valid ~1h, curl works without cookies).
That `/r/` step asks for the same email confirmation again (`destination=download_product_files`).

Verified end to end on `grmap`: signed URL → HTTP 200, `application/zip`, 2268 bytes,
contains `Free Pack/1.grd`.

## Results — 54/54 usable

| # | Link label | Product on page | File(s) | Size |
|---|---|---|---|---|
| 1 | analog-textures | Free Analog Textures Pack | Analog Textures - Free Download ZIP | 323.4 MB |
| 2 | analogtexturesv2 | Free 100 Analog Textures Pack V.02 | Analog Textures V.02 - Sample Pack ZIP | 52.1 MB |
| 3 | advhoodiemockup | Free Realistic 10 Mockups Oversize Hoodies | Free Pack ZIP | 110.5 MB |
| 4 | 10tshirtsmockups | Free 10 Oversized T-Shirts Mockups + Bonus | Oversized T-Shirts Mockups [SAMPLE] ZIP | 139.6 MB |
| 5 | canvastextures | Free Canvas Textures Pack | Free Pack ZIP | 143.1 MB |
| 6 | crtpack | Free Y2k Gameboy Mockup & CRT Textures Pack | Free Pack ZIP | 45.7 MB |
| 7 | crtimgeffect | Free CRT Image Effects Pack | Free Pack ZIP | 110.1 MB |
| 8 | dusttexturespack | Free 100 Dust Textures Pack | Free Pack ZIP | 209.0 MB |
| 9 | egypt-textures | Free Egypt Scanned Textures Pack | Egypt Textures - Free Pack ZIP | 134.6 MB |
| 10 | filmtextures | Free 50 Grainy Film Textures Frames Pack | Free Pack ZIP | 79.3 MB |
| 11 | fisheye-textures | Free 200 FishEye Textures Packs V.01 | Free Pack ZIP | 93.7 MB |
| 12 | glassdisplacement | Free 100 Glass Displacement Textures | Free Product ZIP | 96.6 MB |
| 13 | grmap | +500 Gradient Map Free | Free Pack ZIP — **1 file only** (`1.grd`) | 2.2 KB |
| 14 | grungetexteffect | Free Futuristic Grunge Text Effect | Free Pack ZIP | 195.9 MB |
| 15 | halftone-typeface | TÜNR - Free Y2k Typeface | TUN® Typeface ZIP | 841.6 KB |
| 16 | halftonev2 | Free 180 Halftone Textures Pack V.02 | Free Pack ZIP | 128.2 MB |
| 17 | hoodiemockupskit | Free 6 Oversize Hoodies Mockups Kit 4K | Free Version - Hoodie Mockup ZIP | 411.1 MB |
| 18 | lightningtextures | Free 100 Lightning Textures Pack | Free Pack ZIP | 196.2 MB |
| 19 | liquidmap | +50 Free Liquid Map Textures | Free Pack RAR | 198.4 MB |
| 20 | freey2ktypeface | +3 Y2K Typeface | Y2K Typeface ZIP | 70.6 KB |
| 21 | plastic | Free Plastic Wrap Textures Pack | Free Pack ZIP | 51.8 MB |
| 22 | plastictexmap | Free Plastic Textures Map Pack | Free Pack ZIP | 174.8 MB |
| 23 | plastisoleffects | Free Plastisol Effects Pack | Free Pack - Plastisol Effects Pack ZIP | 8.1 MB |
| 24 | pngstamps | Free 200 Vintage Stamps PNG Pack | Free Pack ZIP | 92.0 MB |
| 25 | postermockup | Free A4 Posters Mockups Pack | Free Pack ZIP | 54.1 MB |
| 26 | printed-textures | Free +300 Printed-Paper Textures Kit | Pattern Version ZIP + PNG Version ZIP | 92.0 + 50.3 MB |
| 27 | shirtmockup | Free Realistic Oversize Shirt Mockup | Shirt Mockup [FREE] ZIP | 66.6 MB |
| 28 | tshirtcustommockup | Free Realistic T-Shirts Customizable Mockups Kit V.02 | Sample Pack ZIP | 114.7 MB |
| 29 | y2kcollection | Free Y2k Pack Collection Vol.02 | **16 files** (see below) | ~1,402 MB |
| 30 | y2kcrt | Free Y2k CRT Textures Pack | Free Pack ZIP | 184.8 MB |
| 31 | y2keffect | Free Y2k Image Effects Pack | Free Pack ZIP | 233.4 MB |
| 32 | y2kpack | Free Y2k Pack Collection | Free Pack ZIP | 192.7 MB |
| 33 | y2ktexturespack | Free Y2k Textures Collection Pack | Free Pack ZIP | 240.0 MB |
| 34 | socialposts | Free Social Posts Pack Vol.01 | Free Pack ZIP | 79.0 MB |
| 35 | hrdprss | Hard-Press Realistic Emboss Effect Suite | HARD PRESS LITE TEMPLATE ZIP | 263.3 MB |
| 36 | papercut | Papercut Texture Pack | PAPERCUT SAMPLE PACK ZIP | 155.8 MB |
| 37 | assembly | Assembly Graphics Pack | ASSEMBLY ASSET PACK SAMPLE ZIP | 7.9 MB |
| 38 | necronomicon | Necronomicon Graphics Pack | NECRONOMICON [FREE]_ GRAPHICS PACK ZIP | 154.9 MB |
| 39 | doodles | Doodles Elements Pack | DOODLES SAMPLE PACK ZIP | 110.8 MB |
| 40 | emboss-effect | Hard-Press Realistic Emboss Effect Suite | HARD PRESS LITE TEMPLATE ZIP | 263.3 MB (**Gmail email required**) |
| 41 | plastic-wrap | Free Plastic Wrap Textures Pack | Free Pack ZIP | 51.8 MB |
| 42 | bitmap-effect | Bitmap Effect - Convert Image into Bitmap | DEMO PACK ZIP | 3.4 MB |
| 43 | heatmap-color-gradients | +70 HeatMap Color Gradients Free | Free Pack ZIP | 154.0 KB |
| 44 | y2k-vector-shapes | +70 Free Y2k Shapes Pack | Free Pack ZIP | 713.8 KB |
| 45 | black-torn-paper | Black Torn Paper Textures Free Pack | Free Pack ZIP | 13.6 MB |
| 46 | mirror-mockups | Free Realistic Mirror Mockups Pack | Free Pack ZIP | 117.4 MB |
| 47 | grainy-film-frames | Free 200 Grainy Film Frames Textures V.02 | Film Frames Textures - Free Pack ZIP | 230.9 MB |
| 48 | hoodies-kit | Free 6 Oversize Hoodies Mockups Kit 4K | Free Version - Hoodie Mockup ZIP | 411.1 MB |
| 49 | street-texture | Street-smart Texture Pack | Free design syndrome street texture ZIP | 146.3 MB |
| 50 | halftonemap | Free Halftone Textures Map Pack | Free Pack ZIP | 44.8 MB |
| 51 | 750colorgradients | Free 750+ Color Gradients Pack | Color Gradients - Free Product ZIP | 8.5 MB |
| 52 | metalbrush | Free Metal Scratches Brushes Pack | Free Pack ZIP | 555.5 KB |
| 53 | glitchtexmap | Free Glitch Textures Map Pack | Free Pack ZIP | 9.4 MB |
| 54 | heatmaps-lallemand | FREE Heatmap Gradients PSD - Alexandre Lallemand | [FREE] Acid Design Gradients RAR — **1 file** | 1.4 KB |

**Total if everything is pulled: ≈ 7.4 GB across 55 file entries.**

## y2kcollection (16 files, one token)

Luter Typeface 28.9 KB · Wixu - Full Typeface 33.4 KB · Free Pack 1.6 KB · 154.0 KB · 921.8 KB ·
DEMO Y2k PACK 365.2 KB · 639.9 KB · 92.0 MB · 110.1 MB · Y2k Chrome Effects 44.7 MB ·
Halftone Image Effect 139.6 MB · Dither Effect (demo) 233.0 MB · Paper Textures 278.4 MB ·
VHS 268.2 MB · Free Product 105.8 MB · Free Pack 128.2 MB.

This is the bundle behind the y2k-collection count shortfall flagged in `COVERAGE.md`.

## Overlaps worth knowing before pulling

- `plastic` (51.8 MB) = `plastic-wrap` (51.8 MB) — same file.
- `hoodiemockupskit` (411.1 MB) = `hoodies-kit` (411.1 MB) — same file.
- `hrdprss` (263.3 MB) = `emboss-effect` (263.3 MB) — same Hard-Press Lite file, two tokens.
- `y2kcollection` re-bundles many of the single packs above (y2kcrt, y2keffect, y2ktexturespack,
  halftonev2, grainy-film-frames…), so pulling both the bundle and the singles duplicates ~1.4 GB.

## Genuinely thin free tiers (not broken links)

- `grmap` — one `.grd` file, 2.2 KB (the "+500 gradient map" claim is the paid tier).
- `heatmaps-lallemand` — 1.4 KB RAR.
- `bitmap-effect` — 3.4 MB DEMO PACK.
- `assembly`, `papercut`, `doodles`, `necronomicon`, `hrdprss` — DS sample/lite tiers, as expected.
- `hoodiemockupskit`/`hoodies-kit` are the free 6-mockup kit, not the 8×1 kit.

## Still not covered

The 7 sold-out züli packs (aurix, luter, wixu, Ciux, aley, zunk, ovtshirtmockup) have no links —
Fo confirms they are gone. `luter`/`wixu` typefaces exist only inside the y2kcollection bundle.
