#!/usr/bin/env python3
"""Regenerate the ds-assets hub.

One pass does both jobs:
  1. data sync  - every row, folder count, pack count and the header are
                  reconciled with manifest.json (dead rows are repointed to a
                  .webp twin when one exists, otherwise dropped);
  2. presentation - the gallery design (design.css), pack header, folder cards,
                  cover choices (covers_map.py), search template;
  3. licence tiles - row thumbnails whose file is a licence/ad card show a
                  sibling preview instead of the card.

  cd hub-tools && python3 regen3.py [base.html] [out.html]

Everything resolves in this folder; the manifest and PSD index originals sit one
directory up and are compared with these copies before a build (check_copies.py):
  hub.html       base (default: the hub committed here)
  hub_new.html   output (default)
  manifest.json  the data to reconcile against (override with $HUB_MANIFEST)
                 and psd-index.json, the PSD masters held in the release (override
                 with $HUB_PSD_INDEX). Both are copies of the ds-assets files, and
                 regen refuses to run when a copy has drifted or when the manifest
                 no longer matches the ds-assets file tree (check_copies.py runs
                 the same comparisons).
  design.css, covers_map.py

Idempotent: run with no arguments on the included hub.html, the output is
byte-identical to it.
"""
import json, os, re, sys, html, urllib.parse, collections

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
from covers_map import COVERS
from check_copies import check as check_copy, check_tree

P    = 'https://raw.githubusercontent.com/GBS-2805/ds-assets/main/'
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'hub.html')
OUT  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'hub_new.html')
MAN  = os.environ.get('HUB_MANIFEST') or os.path.join(HERE, 'manifest.json')
PSDI = os.environ.get('HUB_PSD_INDEX') or os.path.join(HERE, 'psd-index.json')
MANSRC = os.environ.get('HUB_MANIFEST_SOURCE') or os.path.join(os.path.dirname(HERE), 'manifest.json')
PSDSRC = os.environ.get('HUB_PSD_SOURCE') or os.path.join(os.path.dirname(HERE), 'psd-index.json')
CSS  = open(os.path.join(HERE, 'design.css'), encoding='utf-8').read().strip()

# the hub is built from local copies; never build it from one that has drifted
for _name, _local, _source in (('manifest.json', MAN, MANSRC),
                               ('psd-index.json', PSDI, PSDSRC)):
    if not os.path.exists(_source):
        print(f'{_name}: no source at {_source} - using the local copy')
        continue
    _status, _why = check_copy(_local, _source)
    if _status:
        sys.exit(f'refusing to regenerate: {_name}: {_why}')

if os.path.exists(MANSRC):
    _status, _why = check_tree(MAN, os.path.dirname(MANSRC))
    if _status:
        sys.exit(f'refusing to regenerate: ds-assets tree: {_why}')
else:
    print('ds-assets: no source at', MANSRC, '- skipping the file-tree check')

M       = json.load(open(MAN))
PSD     = json.load(open(PSDI)) if os.path.exists(PSDI) else {'files': [], 'release_url': ''}
psd_of  = collections.defaultdict(int)
for f in PSD.get('files', []):
    psd_of['/'.join(f['path'].split('/')[:3])] += 1
CARDS   = {}   # pack section id -> card meta, so a card cannot drift from its pack
live    = [e['path'] for e in M['entries']]
liveset = set(live)
bypack, dirfiles = collections.defaultdict(list), collections.defaultdict(list)
for e in M['entries']:
    seg = e['path'].split('/')
    if len(seg) >= 4:
        bypack['/'.join(seg[:3])].append(e['path'])
    dirfiles[e['path'].rsplit('/', 1)[0]].append(e['path'])

RAST = ('.webp', '.png', '.jpg', '.jpeg')
LICENCE = re.compile(r'license|readme|open[\s_-]*first|guidelines|terms|'
                     r'design-syndrome\.\.|/cover\.(jpg|png|webp)', re.I)


def q1(p): return urllib.parse.quote(p, safe='/')
def q2(p): return urllib.parse.quote(P + q1(p), safe='')


def wurl(p, w, q=80, box=None):
    """wsrv preview URL; PNGs get a paper mat so black line art stays visible."""
    u = 'https://wsrv.nl/?url=' + q2(p) + f'&amp;w={w}'
    if box:
        u += f'&amp;h={box}&amp;fit=cover'
    u += f'&amp;output=webp&amp;q={q}'
    if p.lower().endswith('.png'):
        u += '&amp;bg=e9e6e0'
    return u


def thumb_url(p): return wurl(p, 200, 55, box=200)


def cover_path(u):
    v = u.split('url=', 1)[1] if 'url=' in u else u
    v = v.split('&', 1)[0]
    while '%' in v:
        w = urllib.parse.unquote(v)
        if w == v:
            break
        v = w
    return v.split('/main/', 1)[1]


SECT = re.compile(r'<section class="view" id="p(\d+)">')
ROW  = re.compile(r'<div class="frow">.*?</div>', re.S)
LINK = re.compile(r'<a href="' + re.escape(P) + r'([^"]+)">([^<]*)</a>')
FHEAD = re.compile(r'<div class="fhead"><a href="([^"]*)">([^<]*)</a><span>([^<]*)</span></div>')


def map_sections(s, fn):
    ms, out, pos = list(SECT.finditer(s)), [], 0
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(s)
        out.append(s[pos:m.start()])
        out.append(fn(m.group(1), s[m.start():end]))
        pos = end
    out.append(s[pos:])
    return ''.join(out)


# ---------------------------------------------------------------- 1. data sync
def sync_data(n, sec):
    first = LINK.search(sec)
    pack = '/'.join(urllib.parse.unquote(first.group(1)).split('/')[:3]) if first else None
    if not pack:
        return sec
    dropped = []

    def one(m):
        row = m.group(0)
        a = LINK.search(row)
        if not a:
            return row
        path = urllib.parse.unquote(a.group(1))
        if path in liveset:
            return row
        twin = path.rsplit('.', 1)[0] + '.webp'
        if twin in liveset:
            new = row.replace(P + a.group(1), P + q1(twin))
            new = re.sub(r'(<img[^>]+src=")[^"]*(")', lambda mm: mm.group(1) + thumb_url(twin) + mm.group(2), new, count=1)
            new = new.replace('>' + a.group(2) + '</a>', '>' + html.escape(twin.rsplit('/', 1)[-1]) + '</a>')
            return new
        dropped.append(path)
        return ''

    sec = ROW.sub(one, sec)
    # a folder whose only row was dropped loses its card
    sec = re.sub(r'<div class="fgroup"><div class="fhead">.*?</div><div class="frows">\s*</div></div>', '', sec, flags=re.S)

    def fix_head(m):
        d = urllib.parse.unquote(m.group(1).split('/tree/main/', 1)[1])
        want = sum(1 for p in live if p.rsplit('/', 1)[0] == d)
        return f'<div class="fhead"><a href="{m.group(1)}">{m.group(2)}</a><span>{want} {"file" if want == 1 else "files"}</span></div>'
    sec = FHEAD.sub(fix_head, sec)

    # meta: git files from the manifest, PSD masters from psd-index.json
    total = len(bypack[pack])
    exts  = sorted({os.path.splitext(p)[1].lower().lstrip('.') for p in bypack[pack]} - {''})[:6]
    psd   = psd_of.get(pack, 0)
    pm    = re.search(r'<div class="pmeta"><b>([^<]*)</b><span>([^<]*)</span>', sec)
    if pm:
        producer = pm.group(2).split('&middot;')[0].strip()
        files    = f'{total} file' if total == 1 else f'{total} files'
        bits     = [producer, files] + ([' · '.join(exts)] if exts else [])
        if psd:
            bits.append(f'+{psd} psd (release)')
        sec = sec[:pm.start(2)] + ' &middot; '.join(bits) + sec[pm.end(2):]
        CARDS[n] = producer + ' &middot; ' + files + (f' &middot; +{psd} psd' if psd else '')

    if psd:   # the PSD batch row carries its own count, taken from the index
        label = f'PSD masters &middot; {psd} files (Release)'
        sec = re.sub(r'(<span class="fbadge">PSD</span><a href=")[^"]*(">)[^<]*(</a>)',
                     lambda mm: mm.group(1) + html.escape(PSD['release_url']) + mm.group(2)
                                + label + mm.group(3), sec, count=1)
    if dropped:
        print(f'  p{n}: dropped {len(dropped)} dead row(s)')
    return sec


def sync_cards(s):
    """Each category card repeats its pack's meta; rebuild that line from the
    pack section so a card can never disagree with the page it opens."""
    def one(m):
        txt = CARDS.get(m.group(1))
        if not txt:
            return m.group(0)
        return re.sub(r'(<div class="pb">\s*<b>[^<]*</b><span>)[^<]*(</span>)',
                      lambda mm: mm.group(1) + txt + mm.group(2), m.group(0), count=1)
    return re.sub(r'<a class="pc" href="#p(\d+)">.*?</a>', one, s, flags=re.S)


def sync_header(s):
    """Header counts come from the page itself: one section per pack, one
    section per category, one .frow per linked file."""
    rows  = s.count('<div class="frow">')
    packs = len(SECT.findall(s))
    cats  = len(set(re.findall(r'<section class="view" id="(c\d+)">', s)))
    total = len(M['entries'])
    return re.sub(r'<p>\d+ packs &middot; \d+ categories &middot; [^<]*</p>',
                  f'<p>{packs} packs &middot; {cats} categories &middot; {rows} of {total} files linked</p>', s, count=1)


# ---------------------------------------------------------------- 2. design
PRIORITY = ('psd', 'csh', 'asl', 'abr', 'pat', 'atn', 'ccx', 'otf', 'ttf',
            'woff', 'grd', 'ai', 'eps', 'svg', 'pdf', 'png', 'jpg', 'webp')


def cover_label(sec, fallback):
    """Label for a pack that ships no raster artwork: 'Aa' for a typeface,
    otherwise the most characteristic extension it does ship (PSD, GRD, ABR...),
    so a card never reads the bare word FILES."""
    pm = re.search(r'<div class="pmeta"><b>[^<]*</b><span>([^<]*)</span>', sec)
    raw = re.sub(r'&[a-z]+;', ' ', pm.group(1).lower()) if pm else ''
    toks = set(re.findall(r'[a-z0-9]{2,5}', raw))
    if toks & {'otf', 'ttf', 'woff'}:
        return 'Aa'
    for e in PRIORITY:
        if e in toks:
            return e.upper()
    return fallback or 'FILES'


def resolve_cover(n, sec):
    d = COVERS.get(n)
    if d and d[0] == 'img':
        return d[1]
    if d and d[0] == 'type':
        return None
    m = re.search(r'<img class="hero" src="([^"]+)"', sec)
    return cover_path(m.group(1)) if m else None


def apply_design(n, sec, covers):
    pm = re.search(r'<div class="pmeta"><b>[^<]*</b><span>([^<]*)</span>', sec)
    segs = [x.strip() for x in pm.group(1).split('&middot;')] if pm else []
    types = [t.strip().upper() for seg in segs[2:] for t in seg.split('·')
             if re.fullmatch(r'[a-z0-9]{2,5}', t.strip().lower())]
    typetext = types[0] if types else 'FILES'
    path = resolve_cover(n, sec)
    if not path:                      # a pack-level cover.webp is a real preview
        first = LINK.search(sec)
        pk = '/'.join(urllib.parse.unquote(first.group(1)).split('/')[:3]) if first else None
        if pk and pk + '/cover.webp' in liveset:
            path = pk + '/cover.webp'

    if path:
        if '<img class="hero" src="' in sec:
            sec = re.sub(r'(<img class="hero" src=")[^"]*(")', lambda mm: mm.group(1) + wurl(path, 720) + mm.group(2), sec, count=1)
        else:   # section carried a text tile: promote it to a real hero image
            sec = re.sub(r'<div class="heroalt">[^<]*</div>',
                         '<img class="hero" src="' + wurl(path, 720) + '" alt="">', sec, count=1)
        covers[n] = path
    else:
        pin = COVERS.get(n)
        typetext = (pin[1] if pin and pin[0] == 'type' and pin[1] else None) \
            or cover_label(sec, typetext)
        if '<div class="heroalt">' in sec:
            sec = re.sub(r'(<div class="heroalt">)[^<]*(</div>)',
                         lambda mm: mm.group(1) + typetext + mm.group(2), sec, count=1)
        else:
            sec = re.sub(r'<img class="hero" src="[^"]*" alt="">',
                         f'<div class="heroalt">{typetext}</div>', sec, count=1)

    sec = sec.replace('<header class="tb">', '<header class="tb pack">', 1)
    if '<div class="phead">' not in sec:
        sec = re.sub(r'(<img class="hero" src="[^"]*" alt="">|<div class="heroalt">[^<]*</div>)(<div class="pmeta">.*?</div>)',
                     r'<div class="phead">\1\2</div>', sec, count=1, flags=re.S)

    if '<div class="fgroup">' not in sec:
        def regroup(m):
            inner = m.group(1)
            nrow = inner.count('<div class="frow">')
            lk = LINK.search(inner)
            pk = '/'.join(urllib.parse.unquote(lk.group(1)).split('/')[:3]) if lk else None
            cls = 'files cards' if pk and nrow < len(bypack[pk]) else 'files'
            parts, out = re.split(r'(?=<div class="fhead">)', inner), []
            for part in parts:
                if not part:
                    continue
                if part.startswith('<div class="fhead">'):
                    head, _, rest = part.partition('</div>')
                    out.append('<div class="fgroup">' + head + '</div><div class="frows">' + rest + '</div></div>')
                else:
                    out.append('<div class="fgroup"><div class="frows">' + part + '</div></div>')
            return '<div class="' + cls + '">' + ''.join(out) + '</div>'
        sec, k = re.subn(r'<div class="files(?: cards)?">(.*?)</div></section>', lambda m: regroup(m) + '</section>', sec, flags=re.S)
    return sec, typetext


def design(s):
    m = re.search(r'<style>(.*?)</style>', s, re.S)
    old = m.group(1)
    fonts = ''.join(re.findall(r'@font-face\{[^}]*\}', old))
    board = old[old.index('#board{'):] if '#board{' in old else ''
    s = s[:m.start(1)] + CSS + '\n' + fonts + '\n' + board + s[m.end(1):]

    covers, types = {}, {}
    ms, out, pos = list(SECT.finditer(s)), [], 0
    for i, sm in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(s)
        out.append(s[pos:sm.start()])
        sec, tt = apply_design(sm.group(1), s[sm.start():end], covers)
        types[sm.group(1)] = tt
        out.append(sec)
        pos = end
    out.append(s[pos:])
    s = ''.join(out)

    # category cards
    def fix_card(m):
        head, n = m.group(1), m.group(2)
        if n in covers:
            return head + '<img src="' + wurl(covers[n], 480) + '" alt="" loading="lazy">'
        return head + f'<div class="noimg">{types[n]}</div>'
    s = re.sub(r'(<a class="pc" href="#p(\d+)">)(<img[^>]*>|<div class="noimg">[^<]*</div>)', fix_card, s)

    # home collage = first two packs of the category that have a cover
    cat_of = {}
    for sm in SECT.finditer(s):
        sec = s[sm.start():s.index('</section>', sm.start())]
        bk = re.search(r'<a class="bk" href="#(c\d)">', sec)
        if bk:
            cat_of[sm.group(1)] = bk.group(1)
    for k in sorted(set(re.findall(r'<a class="catc" href="#(c\d+)"><div class="coll"><img', s))):
        chosen = [n for n in sorted(cat_of, key=int) if cat_of[n] == k and n in covers][:2]
        if len(chosen) < 2:
            continue
        imgs = ''.join('<img src="' + wurl(covers[n], 120) + '" alt="">' for n in chosen)
        s = re.sub(r'(<a class="catc" href="#' + k + r'"><div class="coll")>.*?(</div><div class="ct">)',
                   lambda mm: mm.group(1) + '>' + imgs + mm.group(2), s, count=1)

    # search array
    i, j = s.index('var packs='), s.index('];', s.index('var packs='))
    arr = json.loads(s[i + len('var packs='):j + 1])
    for e in arr:
        n = str(e['g'])
        if n in covers:
            e['cov'] = wurl(covers[n], 480).replace('&amp;', '&')
            e.pop('t', None)
        else:
            e['cov'], e['t'] = '', types[n]
    s = s[:i] + 'var packs=' + json.dumps(arr, ensure_ascii=False) + s[j + 1:]

    if "'+(p.cov?" not in s:   # patch once, not on every pass
        s = s.replace("'<img src=\"'+p.cov+'\" alt=\"\" loading=\"lazy\">'",
                      "'+(p.cov?'<img src=\"'+p.cov+'\" alt=\"\" loading=\"lazy\">':'<div class=\"noimg\">'+(p.t||'FILES')+'</div>')+'")
    s = s.replace("cl.style.display='block'", "cl.style.display=''")
    return s


# ---------------------------------------------------------------- 3. licence tiles
def section_packs(s):
    """pack path -> pack section id, so a licence tile can reach its pack's
    chosen cover (COVERS is keyed by section id, e.g. '21')."""
    out = {}
    ms = list(SECT.finditer(s))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(s)
        lk = LINK.search(s, m.end())
        if lk and lk.start() < end:
            out['/'.join(urllib.parse.unquote(lk.group(1)).split('/')[:3])] = m.group(1)
    return out


def preview_for(path, pack, used, sec):
    """A preview for a licence card: a sibling first, else the pack's chosen
    cover, else any artwork in the pack - never an image another row already
    shows."""
    d = path.rsplit('/', 1)[0]
    cov = COVERS.get(sec)
    for group in (sorted(p for p in dirfiles[d] if p != path),
                  [cov[1]] if cov and cov[0] == 'img' else [],
                  sorted(bypack.get(pack, []))):
        cand = [p for p in group
                if p.lower().endswith(RAST) and p != path and not LICENCE.search(p)]
        fresh = [p for p in cand if p not in used]
        if fresh:
            return fresh[0]
    return None   # nothing unused -> the row becomes a badge instead of a duplicate


def fix_licence_tiles(s, sec_of_pack):
    changed = []
    used = {urllib.parse.unquote(m.group(1))
            for m in re.finditer(r'<a href="' + re.escape(P) + r'([^"]+)">', s)
            if not LICENCE.search(urllib.parse.unquote(m.group(1)).rsplit('/', 1)[-1])}

    def do_row(m):
        row = m.group(0)
        a = LINK.search(row)
        img = re.search(r'<img[^>]*class="fthumb"[^>]*>', row)
        if not a or not img:
            return row
        path = urllib.parse.unquote(a.group(1))
        if not LICENCE.search(path.rsplit('/', 1)[-1]):
            return row
        pack = '/'.join(path.split('/')[:3])
        pv = preview_for(path, pack, used, sec_of_pack.get(pack))
        if pv:
            new = re.sub(r'src="[^"]*"', lambda mm: 'src="' + thumb_url(pv) + '"', img.group(0), count=1)
            new = re.sub(r"(onerror=\"this\.onerror=null;this\.src=')[^']*'",
                         lambda mm: mm.group(1) + P + q1(pv) + "'", new)
            row2 = row.replace(img.group(0), new)
            used.add(pv)
            changed.append((pack, path.rsplit('/', 1)[-1], pv.rsplit('/', 1)[-1]))
        else:
            ext = path.rsplit('.', 1)[-1].upper()[:5]
            row2 = row.replace(img.group(0), f'<span class="fbadge">{ext}</span>')
            changed.append((pack, path.rsplit('/', 1)[-1], 'badge ' + ext))
        return row2

    s = ROW.sub(do_row, s)
    for c in changed:
        print('  tile %-44s -> %s' % (c[0].split('/')[-1] + '/' + c[1], c[2]))
    return s


# ---------------------------------------------------------------- run
s = open(BASE, encoding='utf-8').read()
print('base', BASE, len(s), 'chars')
print('data sync:')
s = map_sections(s, sync_data)
s = sync_cards(s)
s = sync_header(s)
print('design:')
s = design(s)
print('licence tiles:')
s = fix_licence_tiles(s, section_packs(s))
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s), 'chars')
