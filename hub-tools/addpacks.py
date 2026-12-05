#!/usr/bin/env python3
"""Insert the 13 catalogue packs pulled on 4 Dec 2026 into the hub.

  cd hub-tools && python3 addpacks.py     # rewrites hub.html in place

Adds, for each pack: a <section id="pN"> page with one row per file, a category
card, the category "N packs" count, and a search array entry. Run regen3.py
afterwards for the design pass (heroes, tiles, header).
"""
import json, os, re, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
LIVE = [e['path'] for e in M['entries']]
BASE = 'https://raw.githubusercontent.com/GBS-2805/ds-assets/main/'
TREE = 'https://github.com/GBS-2805/ds-assets/tree/main/'

RAST = ('.webp', '.png', '.jpg', '.jpeg')
BADCGE = {'.pdf': 'PDF', '.md': 'MD', '.psd': 'PSD', '.grd': 'GRD',
          '.atn': 'ATN', '.otf': 'OTF', '.ai': 'AI', '.txt': 'TXT', '.pat': 'PAT'}

# id, pack path, title, category, hero path
PACKS = [
    ('p52', 'textures/zuli/canvas-textures-sample', 'Canvas textures', 'c2',
     'textures/zuli/canvas-textures-sample/01.webp'),
    ('p53', 'textures/zuli/fisheye-textures-200-sample', 'Fisheye textures v.01', 'c2',
     'textures/zuli/fisheye-textures-200-sample/01.webp'),
    ('p54', 'textures/zuli/glitch-textures-map', 'Glitch textures map', 'c2',
     'textures/zuli/glitch-textures-map/cover.webp'),
    ('p55', 'textures/zuli/halftone-textures-map', 'Halftone textures map', 'c2',
     'textures/zuli/halftone-textures-map/cover.webp'),
    ('p56', 'textures/zuli/liquid-map-textures-sample', 'Liquid map textures', 'c2',
     'textures/zuli/liquid-map-textures-sample/cover.webp'),
    ('p57', 'textures/zuli/y2k-crt-textures-sample', 'Y2K CRT textures', 'c2',
     'textures/zuli/y2k-crt-textures-sample/1.webp'),
    ('p58', 'textures/zuli/y2k-textures-collection', 'Y2K textures collection', 'c2',
     'textures/zuli/y2k-textures-collection/Glass Textures/001.webp'),
    ('p59', 'mockups/zuli/y2k-gameboy-crt-mockup', 'Y2K Gameboy mockup', 'c4',
     'mockups/zuli/y2k-gameboy-crt-mockup/1.webp'),
    ('p60', 'overlays/zuli/grainy-film-frames-sample', 'Grainy film frames', 'c2',
     'overlays/zuli/grainy-film-frames-sample/01.webp'),
    ('p61', 'effects/zuli/futuristic-grunge-text-effect', 'Futuristic grunge text effect', 'c3',
     'effects/zuli/futuristic-grunge-text-effect/01.webp'),
    ('p62', 'effects/lallemand/acid-design-gradients', 'Acid design gradients', 'c3', None),
    ('p63', 'mockups/zuli/oversized-hoodies-mockups-sample', 'Oversized hoodie mockups', 'c4',
     'mockups/zuli/oversized-hoodies-mockups-sample/cover.webp'),
    ('p64', 'elements/zuli/y2k-pack-collection', 'Y2K pack collection', 'c2',
     'elements/zuli/y2k-pack-collection/Stickers/1.webp'),
]
BRAND = {'zuli': 'züli', 'design-syndrome': 'design syndrome',
         'pixelbuddha': 'pixelbuddha', 'lallemand': 'lallemand'}


def q2(p):
    return urllib.parse.quote(BASE + urllib.parse.quote(p, safe='/'), safe='')


def wurl(p, w, q=80):
    u = f'https://wsrv.nl/?url={q2(p)}&amp;w={w}&amp;output=webp&amp;q={q}'
    if p.lower().endswith('.png'):
        u += '&amp;bg=e9e6e0'
    return u


def thumb(p):
    return (f'https://wsrv.nl/?url={q2(p)}&amp;w=200&amp;h=200&amp;fit=cover'
            f'&amp;output=webp&amp;q=55' + ('&amp;bg=e9e6e0' if p.lower().endswith('.png') else ''))


def row(p):
    name = p.rsplit('/', 1)[-1]
    if p.lower().endswith(RAST):
        return (f'<div class="frow"><img class="fthumb" loading="lazy" alt="" src="{thumb(p)}" '
                f"onerror=\"this.onerror=null;this.src='{BASE}{urllib.parse.quote(p, safe='/')}'\">"
                f'<a href="{BASE}{urllib.parse.quote(p, safe="/")}">{name}</a></div>')
    ext = os.path.splitext(name)[1].lower()
    badge = BADCGE.get(ext, ext.lstrip('.').upper()[:5])
    return (f'<div class="frow"><span class="fbadge">{badge}</span>'
            f'<a href="{BASE}{urllib.parse.quote(p, safe="/")}">{name}</a></div>')


def section(pid, pack, title, cat, hero):
    files = sorted(p for p in LIVE if p.startswith(pack + '/'))
    if not files:
        sys.exit(f'no manifest files for {pack}')
    root = [p for p in files if p.rsplit('/', 1)[0] == pack]
    subs = {}
    for p in files:
        d = p.rsplit('/', 1)[0]
        if d != pack:
            subs.setdefault(d, []).append(p)
    brand = BRAND[pack.split('/')[1]]
    exts = sorted({os.path.splitext(p)[1].lstrip('.').lower() for p in files})
    hero_html = (f'<img class="hero" src="{wurl(hero, 720)}" alt="">' if hero
                 else '<div class="heroalt">GRD</div>')
    body = ['<div class="files">']
    if root:
        body.append('<div class="fgroup"><div class="frows">' +
                    ''.join(row(p) for p in root) + '</div></div>')
    for d in sorted(subs):
        label = d[len(pack) + 1:]
        body.append(f'<div class="fgroup"><div class="fhead">'
                    f'<a href="{TREE}{urllib.parse.quote(d, safe="/")}">{label}/</a>'
                    f'<span>{len(subs[d])} files</span></div><div class="frows">' +
                    ''.join(row(p) for p in subs[d]) + '</div></div>')
    body.append('</div>')
    return (f'<section class="view" id="{pid}"><header class="tb"><a class="bk" href="#{cat}">&#8249;</a>'
            f'<div><b>{title}</b><span>'
            f'{"Textures and overlays" if cat == "c2" else ("Effects" if cat == "c3" else "Mockups")}'
            f'</span></div></header><div class="phead">{hero_html}'
            f'<div class="pmeta"><b>{title}</b><span>{brand} &middot; {len(files)} files &middot; '
            f'{" · ".join(exts)}</span></div></div>' + ''.join(body) + '</section>')


def card(pid, pack, title, hero):
    brand = BRAND[pack.split('/')[1]]
    n = sum(1 for p in LIVE if p.startswith(pack + '/'))
    img = (f'<img src="{wurl(hero, 480)}" alt="" loading="lazy">' if hero
           else '<div class="noimg">GRD</div>')
    return (f'<a class="pc" href="#{pid}">{img}<div class="pb"><b>{title}</b>'
            f'<span>{brand} &middot; {n} files</span></div></a>')


h = open(os.path.join(HERE, 'hub.html'), encoding='utf-8').read()

# already patched?
if '<section class="view" id="p52">' in h:
    sys.exit('hub.html already has p52 - nothing to do')

# 1. sections, appended after the last existing one
last = h.rindex('</section>') + len('</section>')
secs = ''.join(section(*p) for p in PACKS)
h = h[:last] + secs + h[last:]

# 2. cards at the end of each category grid
for pid, pack, title, cat, hero in PACKS:
    i = h.index(f'<section class="view" id="{cat}">')
    j = h.index('</section>', i)
    seg = h[i:j]
    k = seg.rindex('</div>')
    h = h[:i] + seg[:k] + card(pid, pack, title, hero) + seg[k:] + h[j:]

# 3. category "N packs"
def fix_count(m):
    cid = m.group(1)
    i = h.index(f'<section class="view" id="{cid}">')
    j = h.index('</section>', i)
    n = h[i:j].count('<a class="pc" href="#p')
    return f'<section class="view" id="{cid}"><header class="tb"><a class="bk" href="#home">&#8249;</a><div><b>{m.group(2)}</b><span>{n} packs</span></div></header>'


h = re.sub(r'<section class="view" id="(c\d+)"><header class="tb"><a class="bk" href="#home">&#8249;</a><div><b>([^<]*)</b><span>\d+ packs</span></div></header>',
           fix_count, h)

# 4. search array
i, j = h.index('var packs='), h.index('];', h.index('var packs='))
arr = json.loads(h[i + len('var packs='):j + 1])
for pid, pack, title, cat, hero in PACKS:
    n = sum(1 for p in LIVE if p.startswith(pack + '/'))
    arr.append({'g': int(pid[1:]), 'name': title, 'brand': BRAND[pack.split('/')[1]],
                'files': n,
                'cov': wurl(hero, 480).replace('&amp;', '&') if hero else ''})
h = h[:i] + 'var packs=' + json.dumps(arr, ensure_ascii=False) + h[j + 1:]

open(os.path.join(HERE, 'hub.html'), 'w', encoding='utf-8').write(h)
print('inserted', len(PACKS), 'packs; hub now', len(h), 'chars,',
      len(re.findall(r'<section class="view" id="p\d+">', h)), 'pack sections')
