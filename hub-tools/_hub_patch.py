#!/usr/bin/env python3
"""Hub side of the PSD move: drop the 37 .psd rows, add one Release row per pack."""
import json, re

S = 'hub.html'
P = 'https://raw.githubusercontent.com/GBS-2805/ds-assets/main/'
REL = 'https://github.com/GBS-2805/ds-assets/releases/tag/psd-masters-2026-12'
PACKS = {
    '42': ('plastic-textures-map', 10, 'psd'),
    '43': ('glass-displacement', 5, 'psd'),
    '54': ('glitch-textures-map', 7, 'webp'),
    '55': ('halftone-textures-map', 5, 'webp'),
    '56': ('liquid-map-textures-sample', 10, 'webp'),
}
s = open(S, encoding='utf-8').read()
orig = s
ROW = re.compile(r'<div class="frow">(?:(?!</div>).)*</div>', re.S)


def section(n):
    m = re.search(r'<section class="view" id="p' + n + r'">', s)
    assert m, n
    return m.start(), s.index('</section>', m.start())


def closing_div(text, start):
    """Index just past the </div> that closes the div opened at `start`."""
    depth, i = 0, start
    while True:
        nxt = text.find('<div', i)
        end = text.find('</div>', i)
        if end == -1:
            raise ValueError('unbalanced')
        if nxt != -1 and nxt < end:
            depth += 1
            i = nxt + 4
            continue
        depth -= 1
        i = end + 6
        if depth == 0:
            return i


removed = 0
for n, (pack, count, kind) in PACKS.items():
    a, b = section(n)
    sec = s[a:b]
    dead = re.compile(re.escape(P + 'textures/zuli/' + pack + '/') + r'[^"]*\.psd')
    kept, k = [], 0
    for m in ROW.finditer(sec):
        if dead.search(m.group(0)):
            kept.append(m.group(0))
            k += 1
    new_sec = ROW.sub(lambda m: '' if dead.search(m.group(0)) else m.group(0), sec)
    removed += k
    # release row goes last inside the final frows block, after the surviving rows
    j = new_sec.rfind('<div class="frows">')
    assert j != -1, n
    end = closing_div(new_sec, j)
    row = ('<div class="frow"><span class="fbadge">PSD</span>'
           f'<a href="{REL}">PSD masters &middot; {count} files (Release)</a></div>')
    new_sec = new_sec[:end - 6] + row + new_sec[end - 6:]
    s = s[:a] + new_sec + s[b:]

print('rows removed:', removed)
assert removed == 37, removed

# pack meta lines: the PSD type no longer applies to the repo copy
for n, (pack, count, kind) in PACKS.items():
    a, b = section(n)
    sec = s[a:b]
    if n in ('42', '43'):
        sec = re.sub(r'(<div class="pmeta"><b>[^<]*</b><span>züli &middot; )\d+ files &middot; psd',
                     lambda m: m.group(1) + f'{count} psd &middot; release', sec, count=1)
    else:
        sec = re.sub(r'(<span>züli &middot; \d+) files &middot; md · psd · webp',
                     lambda m: m.group(1) + ' files &middot; md · webp', sec, count=1)
    s = s[:a] + sec + s[b:]

# category cards for the two PSD-only packs: "release" instead of a repository file count
for name, count in (('Plastic textures map', 10), ('Glass displacement', 5)):
    s = re.sub(r'(<b>' + name + r'</b><span>züli &middot; )\d+ files',
               lambda m, c=count: m.group(1) + f'{c} psd &middot; release', s, count=1)

# search index counts = repository files per pack
i, j = s.index('var packs='), s.index('];', s.index('var packs='))
arr = json.loads(s[i + len('var packs='):j + 1])
counts = {'42': 1, '43': 1, '54': 2, '55': 2, '56': 2}
for e in arr:
    if str(e.get('g')) in counts:
        e['files'] = counts[str(e.get('g'))]
s = s[:i] + 'var packs=' + json.dumps(arr, ensure_ascii=False) + s[j + 1:]

open(S, 'w', encoding='utf-8').write(s)
print('chars', len(orig), '->', len(s))
print('psd raw links left:', len(re.findall(r'textures/zuli/[^"]*\.psd', s)))
print('release rows:', s.count(REL))
