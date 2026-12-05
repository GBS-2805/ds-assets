# Where the missing packs can actually be obtained

Research notes, 4 Dec 2026. Companion to `COVERAGE.md` (what's missing) and
`free-products.json` (the live listings). Every claim below was checked against
the live site, not inferred.

## Route A — owned purchases, no checkout, no captcha  ✅ verified

Gumroad keeps a permanent download page per purchase. The link in the receipt
email (`gumroad.com/d/<token>`) asks for the purchase email once, then shows the
files:

```
https://gumroad.com/d/<token>
  → /confirm?destination=download_page&id=<token>   (enter the purchase email)
  → receipt page: file name, size, Download
  → /r/<token>/product_files?product_file_ids[]=…   302
  → https://files.gumroad.com/attachments/…/original/<file>
```

Checked end to end on **Hard-Press Realistic Emboss Effect Suite** (Design
Syndrome, purchased 1 Dec 2026, order `kbImxbv9ra0mp3wOPEcLOQ==`, Lite Version):
the final URL returns **HTTP 200, 276,066,679 bytes, `application/zip`** after a
single email confirmation. No reCAPTCHA is involved anywhere in this path.

Consequences:

- **Hard-Press is in the library** — pulled 4 Dec 2026 (276,066,679 bytes in
  ~4 s at 64 MB/s), unwrapped to a 107 MB PSD + 207 MB MP4 + licence, and wired
  in as `effects/design-syndrome/hard-press/` with a hub section (pack 45).
- The four packs `LEDGER.md` calls "Gumroad-only" because their zips exceed the
  ~50 MB pull route are **no longer blocked by size**: Realistic Mirror Mockups
  (117 MB), Grainy Film Frames (231 MB), Oversize Hoodies Kit (411 MB) and Dust
  Text Effects (204 MB) come down the same way, straight from
  `files.gumroad.com`, with no checkout and no size ceiling.
- **The claims sit on `alfredglezespitia@fo.wajo.ai`**, not the Gmail address:
  as of 4 Dec 2026 the three pages open with the Fo-managed address and serve
  their zips. All free züli/DS claims and store sign-ups run under it.
- Pulled and checked that day: Mirror Mockups (123,060,710 B → one 4000×4000
  PSD), Grainy Film Frames (242,080,215 B → seven 4000×6000 frames, **identical
  in count to what the library already had**, so that pack was never short),
  Oversize Hoodies Kit (431,051,612 B → front PSD already mirrored, plus the
  2262×3016 model PSD that was missing, a guide PDF, actions and a 119 MB
  pattern file).
- Dust Text Effects has no `/d/` token in the ledger and was not pulled; the
  library already carries 10 files for it (`textures/zuli/dust-textures`).

## Route B — the sellers' own storefronts

| Store | Platform | Free items | Notes |
| --- | --- | --- | --- |
| `zuliassets.com/freebies` | Squarespace Commerce | 15 products, `"price": 0.00` in the page's JSON-LD | Product pages live at `/freebies/p/<slug>`; e.g. `/freebies/p/freescannedprintereffects` is `SAMPLE PACK \| +10 Scanned-Printer Effects`, $0, "1 file" delivered after their own $0 checkout |
| `designsyndrome.com/collections/freebies` | Shopify | freebie collection linked from every DS receipt ("OPEN THE SHINOBI STASH") | Returns **403 to curl** (Shopify bot protection); needs the real browser |

zuli's freebies cover two of the missing packs directly:

- `freescannedprintereffects` → **+10 Scanned-Printer Effects** (missing #3)
- `full-product-social-posts-pack-vol01` → **Social Posts Pack Vol.01** (#7)

(`plastisol-effects` and `crttextures` are also there; both are already mirrored.)

## Route C — Behance posts  ❌ blocked here

Züli publishes every free pack as a Behance project with a "Free Download" /
"Download it NOW" link (e.g. `/gallery/223032851/Free-Dither-Effects-Pack`).
**Behance answers this VM with an Akamai "Client Challenge"** — both `curl`
(403) and the cloud browser — so those links can only be read from a normal
desktop browser.

## Route D — new Gumroad $0 checkouts  ❌ blocked here

`gumroad.com/checkout?product=<slug>&option=<id>&quantity=1`, email filled,
total US$0: the form sits at "Processing…" forever. The network log shows the
reCAPTCHA Enterprise handshake but **no purchase request is ever sent**, so no
order, receipt or download link is created. Both `playwright` and the visible
cloud browser behave the same way.

## Per-pack plan for the 14 zuli gaps

| # | Pack | Route |
| --- | --- | --- |
| 3 | +10 Scanned-Printer Effects | **B** `zuliassets.com/freebies/p/freescannedprintereffects` ($0) |
| 7 | Social Posts Pack Vol.01 | **B** `…/p/full-product-social-posts-pack-vol01` ($0) |
| 1 | INKÜ Ink-Bleed | C / D, or the paid sample on zuliassets |
| 2 | Designs Effects Toolkit | C / D |
| 4 | Paper Cut-out Effects | C / D |
| 8 | Dither Effects | C (`/gallery/223032851`) / D |
| 9 | VHS Package | C / D |
| 10 | Realistic 3D Emboss | C / D |
| 11 | Y2k Chrome Collection | C / D |
| 13 | CRT Image Effects | C / D |
| 14 | Halftone Image Effects | C / D |
| 15 | Y2k Image Effects | C / D |
| 16 | Halftone Text Effect | C / D |
| 18 | 3D Chrome Text Effect | C / D |

"C / D" means the file exists publicly (Behance post and/or a $0 Gumroad
product) but this VM cannot pass the gate: Behance blocks it outright, and
Gumroad's captcha rejects every automated checkout. A single manual solve per
product — or the seller's $0 checkout done in a normal browser — closes each
one; after that the download page is permanent and Route A works forever.

## Pipeline once a file is in hand

Unchanged, and already wired: extract → rasters to WebP with `convert.py` (photos
q90, alpha graphics lossless) → append to `manifest.json` → `python3 regen3.py`
rebuilds pack sections, counts, covers, category cards and search from it.
