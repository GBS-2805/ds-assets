# Hard-Press - Realistic Emboss Effect Suite (Lite)

Design Syndrome, $0 on Gumroad. Already in the account from 1 Dec 2026; pulled
through the purchase's own download page instead of the storefront checkout.

## The archive

`HARD PRESS LITE TEMPLATE DESIGN SYNDROME LOCAL.zip`, 276,066,679 bytes
(263.3 MiB). It is not in this repo: GitHub refuses single files over 100 MB and
the archive is a 107.4 MB PSD plus a 207.2 MB screen recording, neither of which
is web-usable anyway.

| File | Bytes | What it is |
| --- | --- | --- |
| HARD PRESS LITE TEMPLATE DESIGN SYNDROME LOCAL.psd | 107,451,503 | 4500x5500, 9 layers, the emboss template |
| HOW TO USE .mp4 | 207,221,776 | the walkthrough recording |
| License Agreement.txt | 1,858 | Design Ethos LLC licence |

## Getting it

<https://gumroad.com/d/545c30f11fc8a61e78f93acba08ff277> - asks for the purchase
email once, then serves the zip directly from files.gumroad.com. No captcha, no
checkout; the page stays valid for the life of the purchase. Order
`kbImxbv9ra0mp3wOPEcLOQ==`, licence key `2B3B854A-EEE64FBC-B29DABBE-9887E0BA`.

## Preview

The PSD's composite renders cleanly with `psd-tools` (4500x5500), so a cover can
be regenerated at any time:

```python
from psd_tools import PSDImage
PSDImage.open(psd).composite().convert('RGB').save('cover.png')
```

This folder ships the licence text and this note; the pack tile uses the PSD type
tile, the same treatment the Gradient map pack gets for its .grd.
