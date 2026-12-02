# ds-assets
Multi-brand asset library, hosted raw for the editor app. Layout is type-first: `<type>/<brand>/<pack>/<file>` (elements, textures, overlays so far). Photo textures are q90/q95 visually-lossless WebP, alpha graphics are lossless WebP (pixel-identical); originals live in the user's local zip archive.

Load by URL: `https://raw.githubusercontent.com/GBS-2805/ds-assets/main/<path>` (CORS is open).
Index every file: [`manifest.json`](manifest.json) — each entry carries brand, type, pack, path, bytes and image dimensions, so the app can filter instead of browsing folders.
