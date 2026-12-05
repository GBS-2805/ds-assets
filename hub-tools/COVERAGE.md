# Free-store coverage

What the hub covers against what the two stores actually offer, measured
4 Dec 2026 with an **option-aware** crawl, plus the 33 unlisted $0 products whose
download links arrived by email the same day. Data: `free-products.json` (the $0
products with every option), `coverage.json` (the same rows with the mirrored
pack, its file count and the link that unlocks it), `manifest.json` (the 816
indexed files), `LINK-MATCH.md` / `LINK-CHECK.md` (the 54 links), and
`GAP-AUDIT.md` (shortfall analysis).

## The library itself

- **`GBS-2805/ds-assets`** — tree `<type>/<brand>/<pack>/<file>`, served from
  `raw.githubusercontent.com`.
- **`manifest.json`** — **816 entries**, 2,719,266,135 bytes, 0 drift against the
  repo tree (every indexed file exists; nothing is unindexed).
- **`hub.html`** — **65 pack sections**, 6 categories, **443 of 816 files
  linked** with rows; thumbnails through wsrv.nl, search over the same data.
  `regen3.py` reconciles page with manifest and is idempotent.
- Brands: `design-syndrome` 318 · `zuli` 371 · `pixelbuddha` 115 · `lallemand` 8.

## Fields added 4 Dec 2026 — `obtainable`, `link`, `link_label`, `source`

`coverage.json` rows now carry four extra keys:

- **`obtainable`** — `true` when a live `gumroad.com/d/<token>` link exists for that product.
- **`link`** — that token URL, else `null`.
- **`link_label`** — the short name used in Fo's 4 Dec email, so a row traces back to a link.
- **`source`** — `catalogue` for the 49 option-aware crawl rows, `claim-link` for the 33 rows
  added from the email (`free-products.json` carries the same flag plus a top-level `claim_rows`
  note).

A token still needs the purchase email at the confirm step —
`alfredglezespitia@fo.wajo.ai` for 53 of the 54, `alfredglezespitia@gmail.com` for `emboss-effect` —
then `/r/<token>/product_files` redirects to a signed `files.gumroad.com` URL. Live totals:
**82 $0 products, 89 $0 options, 15,280,669,529 bytes** if every claim pulls its largest free
option; **51 obtainable**, **51 mapped to a mirrored pack**, none outstanding.

## The 16 unmirrored claims, pulled 4 Dec 2026

All sixteen claim links were unlocked with the Fo address and mirrored the same
day: 13 new packs (`canvas-textures-sample`, `fisheye-textures-200-sample`,
`glitch-textures-map`, `halftone-textures-map`, `liquid-map-textures-sample`,
`y2k-crt-textures-sample`, `y2k-textures-collection`, `y2k-gameboy-crt-mockup`,
`grainy-film-frames-sample`, `futuristic-grunge-text-effect`,
`acid-design-gradients`, `oversized-hoodies-mockups-sample`,
`y2k-pack-collection`) and 136 files. Three were already mirrored under another
pack and were not duplicated: `sfcpm` (Bitmap Effect → `effects/zuli/bitmap-effect`),
`dfpag` (100 Dust Textures → `textures/zuli/dust-textures`, all 10 sample files
pixel-identical) and `jxvzp` (Oversize Shirt Mockup → `mockups/zuli/shirt-mockup`,
whose JPG is the committed `front-side.webp`).

Two masters from this batch exceed GitHub's 100 MB per-file cap and stay as
README link-outs: `Free Pack/01Grunge/01.psd` (231,348,430 B) and
`Free Pack/2.psd` (175,432,346 B); `Front Side.psd` (105,865,797 B) is noted the
same way in the shirt mockup's README.

## How the stores actually sell "free"

Almost every züli free product is a **two-option listing**: a paid `Premium
Pack` and a `$0.00 Sample Pack`. The product *title* advertises the paid option
("Free +300 Printed-Paper Textures Kit"), while the free download is five
textures. Sizes in this file always describe the **$0 option**, never the
product total — summing options is what produced the false alarms in the first
`GAP-AUDIT.md`.

Nine free products are also **live but unlisted**: still published at $0, simply
absent from the storefront grid, so a crawl of `/products/search` misses them. The
4 Dec email exposed **32 more** $0 products that even that route never saw — they
are the `claim-link` rows, each with a working token.

## züli — 49 listed products, 76 $0

| | count |
| --- | --- |
| products in the storefront grid | 49 |
| paid "DESIGN FOR SALE" designs ($9.99) | 9 |
| paid bundles / studio ($29.99) | 4 |
| **$0 products in the grid** | **35** |
| **$0 products live but unlisted** | **9** |
| **$0 unlisted, claim-sourced rows** | **32** |
| **$0 total** | **76** |
| obtainable through a token | 45 |
| mapped to a mirrored pack | **35** |
| with no pack yet | 41 |

Mirrored: Plastisol (`effects/zuli/plastisol-effects`), CRTPixel Lite
(`effects/zuli/crtpixel-lite-plugin`), Bitmap Effect
(`effects/zuli/bitmap-effect`), Y2k Collection
(`elements/zuli/y2k-collection-samples`), Oversize Hoodies
(`mockups/zuli/shirt-mockup`), Printed-Paper (`textures/zuli/printed-paper-textures`),
Paper Textures V.04 (`textures/zuli/paper-textures-v04`), CRT Scanned V.02
(`textures/zuli/crt-scanned-textures-v02`), Analog V.02
(`textures/zuli/analog-textures-v02-sample`), Dust Text
(`textures/zuli/dust-textures`), and the Wixu/Lüter/TÜNR typefaces
(`type/zuli/*`). The claim-sourced rows added 17 more mapped packs: plastic-wrap,
plastic-textures-map, halftone-textures-v02, lightning-textures, glass-displacement,
egypt-textures-sample, vintage-stamps, a4-poster-mockup, mirror-mockups,
grainy-film-frames, black-torn-paper, 750-color-gradients, metal-scratches-brushes,
heatmap-color-gradients, gradient-map-500, y2k-vector-shapes and y2k-typeface.

Six more catalogue rows were pulled on 4 Dec 2026 and are mirrored now: Analog
V.01 (`textures/zuli/analog-textures-sample`), Oversized T-Shirts Mockups
(`mockups/zuli/oversized-tshirts-mockup-sample`), CRT Image Effects
(`effects/zuli/crt-image-effects`), T-Shirts Customizable Kit
(`mockups/zuli/tshirt-custom-mockup-kit-sample`), Y2K Image Effects
(`effects/zuli/y2k-image-effects`) and Social Posts V.01
(`elements/zuli/social-posts-v01`). Their PSDs are all 131-478 MB, over GitHub's
100 MB per-file cap, so each pack ships a `psd-tools` composite as `cover.webp`
plus a README that records the archive and the Photoshop file's exact size; the
Analog V.01 textures are WebP at q90 (339 MB of PNG became 61.6 MB).

The nine unlisted-but-live ones — 3D Emboss, Y2k Chrome, Dust Text, CRT Image,
Halftone Image, Y2k Image, Halftone Text, Bitmap, 3D Chrome Text — are why an
"18 free products" figure was wrong: they were counted only when the old ledger
was written and then vanished from later crawls. Two of them also changed
permalinks (Dust → `zlrhg`, Bitmap → `sfcpm`).

Two $0 products ship **no archive** (`Free Tee Mockup 5K`, `TÜNR`), and
`Free 3D Chrome Text Effect` is an empty listing.

## design-syndrome — 13 products, 6 free, all covered

The linked section `?section=HZLMqZYcZfEwxP2vMWC3rw==` is the **paid** one: Acid
Bundle $28, Essentials $40, Metallic Wrap $20, Black Bundle $380. The store's $0
products are six individual packs, and the library documents all six:

| Product | $0 option | Library |
| --- | --- | --- |
| Assembly Graphics Pack | "+30 Graphics AI/SVG/PNG" | `elements/design-syndrome/assembly`, 141 files |
| Doodles Elements Pack | "+30 PNG Elements / 2 textures" | `elements/design-syndrome/doodles`, 37 |
| Necronomicon Graphics Pack | "+70 Graphics PNG" | `elements/design-syndrome/necronomicon`, 76 |
| Papercut Texture Pack | "10 HD Textures (5 + 5)" | `textures/design-syndrome/papercut`, 18 |
| Hard-Press Emboss Suite | "Fully editable PSD + how-to video" | `effects/design-syndrome/hard-press`, note + licence; the 276 MB zip stays on Gumroad |
| Street-smart Texture Pack | `ziBBm`, claimed free download | `textures/design-syndrome/street`, 12 files |

## What blocks the rest

The claim blocker is now mostly gone: the 4 Dec email supplied 54 `/d/` tokens and
**51 of the 82 rows are obtainable** without the captcha-gated storefront checkout.
The 31 rows still without a token split into four products reachable only inside
the y2k bundle (`jpskp`, `nnufd`, `bblmje`, `bhqds`), the sold-out typefaces, and
the unclaimed rest. `SOURCES.md` documents the link route (`/d/<token>` → purchase
email → `/r/` → signed `files.gumroad.com` URL); it served Hard-Press's 263 MiB at
64 MB/s, which retired the old "~50 MB pull route" ceiling entirely.

Confirmed by unpacking on 4 Dec 2026: Grainy Film Frames was **already
complete** (7 frames = the 7 mirrored files), Oversize Hoodies was **half
there** (front mirrored, the model PSD added), Mirror Mockups was **absent**
(now pack 46), and all three came down with the Fo-managed address
(`alfredglezespitia@fo.wajo.ai`) rather than the Gmail one.

The one genuinely short pack left is `elements/zuli/y2k-collection-samples`: its
$0 option ships **16 archives (1.47 GB)** — 4 texture kits, 4 effects, 2
typefaces, 5 PNG packs, 2 gradients — while the mirror holds the two AI shape
sheets (4 files). Closing it needs that product claimed (`lcohti`) or its
receipt link.

züli sample terms are still personal-use only, so the commercial versions stay
on the store.
