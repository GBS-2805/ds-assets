# ds-assets
Multi-brand asset library, hosted raw for the editor app. Layout is type-first: `<type>/<brand>/<pack>/<file>` (effects, elements, mockups, overlays, textures, type). Most files are the working WebP copy, with the source PNG/JPG kept beside it in five packs — the assembly icons, the grain patterns, two pack covers, and the papercut `ORIGINALS/` masters. Converted assets follow `convert.py`: photo textures q90 (q95 for papercut), alpha graphics lossless WebP (pixel-identical). Packs that arrived already exported keep the seller's encoding instead — the pixelbuddha icons and several zuli samples are lossy VP8 with a separate alpha channel. Lossless masters for the grain patterns and papercut textures ship in their `ORIGINALS/` folders, because their WebPs are q90/q95 derivatives rather than conversions; the remaining originals live in the user's local zip archive.

Load by URL: `https://raw.githubusercontent.com/GBS-2805/ds-assets/main/<path>` (CORS is open).
Percent-encode each segment first: 307 filenames contain spaces, and the `tunr` fonts carry a mis-encoded `®` (`TUN┬«-Bold.otf`), so a raw `base + path` concatenation 404s. All paths resolve once encoded.
Index every file: [`manifest.json`](manifest.json) — 797 entries, generated from the tree at `generated_from_commit` by [`mkmanifest.py`](mkmanifest.py).

- `entries` — one object per file: `path`, `bytes`, `width`, `height`. `width`/`height` are pixels for raster images and PSDs, `viewBox` units for SVG, and `null` for text, fonts, gradients, PDF/AI/EPS and the single MP4, so the app can filter and lay out a shelf without downloading anything.
- `files` — the same paths as a flat array, for `base + path` use.
- `totals`, `types`, `brands` — file/byte totals and per-type, per-brand counts, so the app does not have to walk the list. Any file's `type`, `brand` and `pack` are its first three path segments.

`manifest.json` does not index itself, and the non-asset directories are deliberately left out: `_pull-gallery/` (candidate cover thumbs), `draft/`, `assets/`, `node_modules/` and `hub-tools/`.

Brands: `design-syndrome` (320 files), `zuli` (347), `pixelbuddha` (115), `lallemand` (9).

Brand `zuli`: packs claimed from the free/sample listings on [zuli.gumroad.com](https://zuli.gumroad.com). Sample zips are the seller's free tiers and are personal-use-only per zuli's sample terms; full commercial versions live on the store. Oversized packs that exceed the download route stay Gumroad-only and are listed in the ledger with their gumroad.com/d links.
