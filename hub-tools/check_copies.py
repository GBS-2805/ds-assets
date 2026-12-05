#!/usr/bin/env python3
"""Guard the hub's data against the ds-assets clone.

manifest.json and psd-index.json in this folder are copies of the files one
directory up, and every count and type list on the page comes from the manifest.
Three ways the page goes stale without showing it:

  manifest.json   != ds-assets/manifest.json    the copy was not refreshed
  psd-index.json  != ds-assets/psd-index.json   the copy was not refreshed
  manifest.json   != files in ds-assets         the manifest was never rebuilt

  python3 check_copies.py                   # all three
  python3 check_copies.py <local> <source>  # one copy pair

Exit 0 everything agrees, 1 something differs, 2 a file is missing. regen3.py
and publish.py run the same checks and refuse to continue when one fails.

The tree comparison imports SKIP_DIRS/SKIP_FILES from ../mkmanifest.py and
compares each file's byte size: a stat walk, not a 1.7 GB hash.
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PAIRS = (
    ('manifest.json',  os.path.join(HERE, 'manifest.json'),
                       os.path.join(REPO, 'manifest.json')),
    ('psd-index.json', os.path.join(HERE, 'psd-index.json'),
                       os.path.join(REPO, 'psd-index.json')),
)

sys.dont_write_bytecode = True      # importing the generator must not litter the clone
sys.path.insert(0, REPO)
try:
    from mkmanifest import SKIP_DIRS, SKIP_FILES   # the generator's own rules
except ImportError:
    SKIP_DIRS = SKIP_FILES = None


def digest(path):
    with open(path, 'rb') as f:
        data = f.read()
    return hashlib.sha256(data).hexdigest()[:12], len(data)


def check(local, source):
    """(status, message): 0 agree, 1 differ, 2 one file is missing."""
    for path in (local, source):
        if not os.path.exists(path):
            return 2, 'missing: ' + path
    a, na = digest(local)
    b, nb = digest(source)
    if a == b:
        return 0, f'ok  {a}  {na} B'
    return 1, (f'DRIFT  {a} ({na} B) != {b} ({nb} B)\n'
               f'  fix: cp {os.path.relpath(source, HERE)} {os.path.relpath(local, HERE)}')


def tree_files(root):
    """Path -> bytes for every file the generator would list."""
    found = {}
    for path, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name not in SKIP_FILES:
                full = os.path.join(path, name)
                found[os.path.relpath(full, root).replace(os.sep, '/')] = os.path.getsize(full)
    return found


def check_tree(manifest, root=REPO):
    """(status, message): manifest entries against the files actually on disk."""
    if not os.path.exists(manifest):
        return 2, 'missing: ' + manifest
    if not os.path.isdir(root):
        return 2, 'missing: ' + root
    if SKIP_DIRS is None:
        return 2, 'no rules: cannot import ' + os.path.join(root, 'mkmanifest.py')
    with open(manifest) as f:
        listed = {e['path']: e['bytes'] for e in json.load(f)['entries']}
    actual = tree_files(root)
    if listed == actual:
        return 0, f'ok  {len(actual)} files  {sum(actual.values())} B'

    gone  = sorted(set(listed) - set(actual))
    extra = sorted(set(actual) - set(listed))
    sized = sorted(p for p in listed.keys() & actual.keys() if listed[p] != actual[p])
    lines = [f'out of date  {len(actual)} files on disk vs {len(listed)} in manifest']
    for label, items in (('listed, not on disk', gone),
                         ('on disk, not listed', extra),
                         ('byte size changed', sized)):
        if items:
            lines.append(f'  {label} ({len(items)}): ' + ', '.join(items[:4])
                         + (' ...' if len(items) > 4 else ''))
    lines.append('  fix: python3 ../mkmanifest.py .. write, '
                 'then cp ../manifest.json manifest.json')
    return 1, '\n'.join(lines)


def report(label, status, message):
    print(f'{label:<14} {message}', file=sys.stderr if status else sys.stdout)
    return status


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 2:
        jobs = [(os.path.relpath(args[0], HERE),) + check(*args)]
    elif not args:
        jobs = [(name,) + check(local, source) for name, local, source in PAIRS]
        jobs.append(('ds-assets tree',) + check_tree(PAIRS[0][1]))
    else:
        sys.exit('usage: check_copies.py [local source]')
    sys.exit(max(report(*job) for job in jobs))
