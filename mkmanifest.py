#!/usr/bin/env python3
"""Build manifest.json from the ds-assets tree.

  python3 mkmanifest.py [root]          compare the committed manifest to the tree
  python3 mkmanifest.py [root] write    rewrite manifest.json

SKIP_DIRS/SKIP_FILES below are the single source of truth for what belongs in
the manifest: hub-tools/check_copies.py imports them, so the hub's drift check
and this generator cannot disagree about the file set.
"""
import json, os, re, struct, sys

BASE   = 'https://raw.githubusercontent.com/GBS-2805/ds-assets/main'
REPO   = 'https://github.com/GBS-2805/ds-assets'
LAYOUT = 'type-first: <type>/<brand>/<pack>/<file>'

SKIP_DIRS  = {'.git', '_pull-gallery', 'draft', 'node_modules', 'assets', 'hub-tools'}
SKIP_FILES = {'manifest.json'}
RASTER     = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.bmp', '.tif', '.tiff'}

try:
    from PIL import Image          # dimensions only, never required
except ImportError:
    Image = None


def psd_dims(path):
    with open(path, 'rb') as f:
        head = f.read(26)
    if head[:4] != b'8BPS':
        return None, None
    h, w = struct.unpack('>II', head[14:22])
    return w, h


def svg_dims(path):
    text = open(path, encoding='utf-8', errors='ignore').read(4000)
    box = re.search(r'viewBox=["\']\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)', text)
    if box:
        return round(float(box.group(3))), round(float(box.group(4)))
    w, h = re.search(r'width=["\']([\d.]+)', text), re.search(r'height=["\']([\d.]+)', text)
    return (round(float(w.group(1))), round(float(h.group(1)))) if w and h else (None, None)


def dims(path):
    """Pixel size where it is cheap to read, otherwise (None, None)."""
    ext = os.path.splitext(path)[1].lower()
    width = height = None
    try:
        if ext in RASTER and Image:
            with Image.open(path) as im:
                width, height = im.size
        elif ext == '.psd':
            width, height = psd_dims(path)
        elif ext == '.svg':
            width, height = svg_dims(path)
    except Exception:
        pass
    return width, height


def collect(root):
    entries = []
    for path, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name in SKIP_FILES:
                continue
            full = os.path.join(path, name)
            width, height = dims(full)
            entries.append({'path': os.path.relpath(full, root).replace(os.sep, '/'),
                            'bytes': os.path.getsize(full),
                            'width': width, 'height': height})
    entries.sort(key=lambda e: e['path'])
    return entries


def build(root, generated_from=''):
    entries = collect(root)
    types, brands = {}, {}
    for entry in entries:
        parts = entry['path'].split('/')
        if len(parts) > 2:
            types[parts[0]] = types.get(parts[0], 0) + 1
            brands[parts[1]] = brands.get(parts[1], 0) + 1
    return {
        'base': BASE,
        'brands': dict(sorted(brands.items())),
        'entries': entries,
        'files': [e['path'] for e in entries],
        'generated_from_commit': generated_from,
        'layout': LAYOUT,
        'repo': REPO,
        'totals': {'bytes': sum(e['bytes'] for e in entries), 'files': len(entries)},
        'types': dict(sorted(types.items())),
    }


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1
                           else os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(root, 'manifest.json')
    old = json.load(open(path)) if os.path.exists(path) else {}
    new = build(root, old.get('generated_from_commit', ''))

    if len(sys.argv) > 2 and sys.argv[2] == 'write':
        json.dump(new, open(path, 'w'), indent=1, ensure_ascii=False)
        print('written', new['totals'])
        return 0

    before = {e['path']: e for e in old.get('entries', [])}
    after = {e['path']: e for e in new['entries']}
    added = sorted(after.keys() - before.keys())
    gone = sorted(before.keys() - after.keys())
    changed = sorted(p for p in before.keys() & after.keys() if before[p] != after[p])
    if not (added or gone or changed):
        print(f'manifest is up to date  {len(after)} files')
        return 0
    print(f'tree {len(after)} files, manifest {len(before)}')
    for label, items in (('added', added), ('removed', gone), ('changed', changed)):
        if items:
            print(f'  {label} ({len(items)}): ' + ', '.join(items[:5])
                  + (' ...' if len(items) > 5 else ''))
    print(f'run: python3 mkmanifest.py {root} write')
    return 1


if __name__ == '__main__':
    sys.exit(main())
