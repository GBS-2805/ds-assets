# Which mirrored packs are actually short — corrected

Second pass, 4 Dec 2026. The first version of this file compared the mirror
against `file_summaries` **summed across every option of a listing**, and read
the quantity out of the product title. Both are wrong, and they produced four
false alarms. This version reads the options individually.

## The trap that broke v1

züli sells almost every "free" product as a two-option listing:

```
Free +300 Printed-Paper Textures Kit        (product price $0)
  ├─ Premium Pack   $4.99   4,545.6 MB   Full +300 Textures (PNG + Patterns) …
  └─ Sample Pack    $0.00     149.1 MB   Only 5 Printed-Paper Textures (PNG + Patterns)
```

The title advertises the paid option; the $0 option is the sample. Summing the
options (4.69 GB) and comparing it to six mirrored files looked like a 300× gap
that does not exist. The free download contains **five textures**, and the
library holds exactly those five plus the guidelines PDF.

## The four named as worst gaps — all complete

| Pack | $0 option says | Mirrored | Verdict |
| --- | --- | --- | --- |
| `textures/zuli/printed-paper-textures` | "Only 5 Printed-Paper Textures (PNG + Patterns)", 149.1 MB | `01`–`05.webp` + `Guidelines.pdf` | **complete** |
| `textures/zuli/crt-scanned-textures-v02` | "Only 5 CRT Scanned Textures", 55.4 MB | `01`–`05.webp` | **complete** |
| `textures/zuli/analog-textures-v02-sample` | "Only 5 Analog Textures Pack", 54.6 MB | `01`–`06.webp` (one more than promised) | **complete** |
| `textures/zuli/paper-textures-v04` | "16 Paper Textures Pack", 473.2 MB | 16 `*.webp` | **complete, exact** |

None of them needs a pull, and none can be pulled anyway: they are not among the
ten claimed products, so no `/d/<token>` exists, and the $0 checkout is still
captcha-gated. Mirroring "what's actually inside" them would add nothing —
those four free samples are 5 / 5 / 5 / 16 files and the library already matches
each count.

## Same correction, other packs

| Pack | $0 option says | Mirrored | Verdict |
| --- | --- | --- | --- |
| `effects/zuli/plastisol-effects` | "2 Plastisol Effects Actions" | `.atn`, `.pat`, `.grd`, 2 PDFs | **complete** |
| `effects/zuli/crtpixel-lite-plugin` | "Only 4 CRT Effects" (Lite) | `CRTPixel Lite Plugin.ccx` + guidelines + licence | **complete** (the 4 effects live inside the `.ccx`) |
| `elements/design-syndrome/doodles` | "+30 PNG Elements and Brushes / 2 paper textures" | 37 files | **complete** |
| `elements/design-syndrome/necronomicon` | "+70 Graphics PNG" | 76 files | **complete** |
| `textures/design-syndrome/papercut` | "10 HD Textures (5 original / 5 transparent)" | 18 files | **complete** |
| `mockups/zuli/shirt-mockup` | "1 Hoodie Mockup (Front), 1 Design Effects, 1 Model Mockup File" | front, model, `Plastisol Actions.atn`, `Guidlines.pdf` | **complete except the 119 MB** `Textures Pattern.pat`, which GitHub refuses as a single file (limit 100 MB) — the actionable part of the design-effects bundle is in |

## Genuinely short — one pack, badly

`elements/zuli/y2k-collection-samples`

- $0 option: **16 archives, 1.47 GB** — "Free 4 Textures Kits, Free 4 Effects,
  Free 2 Typefaces, Free 5 PNGs Packs, Free 2 Color Gradients".
- Mirrored: **4 files, 1.8 MB** — `shapes-sheet-1.ai/.webp`, `shapes-sheet-2.ai/.webp`.

That is 4 of the sample's 16 archives, and only the two AI shape sheets. The
name "samples" is honest, but it is a sample of a sample: the free collection
itself is supposed to carry four texture kits, four effects, two typefaces, five
PNG packs and two gradient sets. Pulling it needs the purchase (`lcohti`) or its
receipt link.

## Never mirrored at all (unchanged from COVERAGE.md)

The 14 free züli products still absent — INKÜ, Designs Effects Toolkit,
Scanned-Printer, Paper Cut-out, Social Posts, Dither, VHS, 3D Emboss, Y2k
Chrome, CRT Image, Halftone Image, Y2k Image, Halftone Text, 3D Chrome Text —
plus the free mockup kits (`+8 Realistic Mockups Sets`, Tee/oversized-shirt
sets, Realistic Hoodie 5K) and several free typefaces. These are missing
outright, not short, so they are outside a "short against the listing" audit.

## Method notes for the next pass

- Read `product.options[]` and `file_summaries.options[<option id>]` — never the
  product-level totals and never the title.
- A free product with a `$0.00` option whose name contains "Sample", "Lite",
  "Basic" or "Only N …" is a sample; its description is the spec to audit against.
- Byte totals are still not comparable (WebP mirror vs ZIP of PNG/PSD sources);
  file counts and the option description are.
