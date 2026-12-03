# ds-assets
Multi-brand asset library, hosted raw for the editor app. Layout is type-first: `<type>/<brand>/<pack>/<file>` (elements, textures, overlays, effects so far). Photo textures are q90/q95 visually-lossless WebP, alpha graphics are lossless WebP (pixel-identical); originals live in the user's local zip archive.

Load by URL: `https://raw.githubusercontent.com/GBS-2805/ds-assets/main/<path>` (CORS is open).
Index every file: [`manifest.json`](manifest.json) — each entry carries brand, type, pack, path, bytes and image dimensions, so the app can filter instead of browsing folders.

Brand `zuli`: packs claimed from the free/sample listings on [zuli.gumroad.com](https://zuli.gumroad.com). Sample zips are the seller's free tiers and are personal-use-only per zuli's sample terms; full commercial versions live on the store. Oversized packs that exceed the download route stay Gumroad-only and are listed in the ledger with their gumroad.com/d links.
