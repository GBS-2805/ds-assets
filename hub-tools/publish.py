#!/usr/bin/env python3
"""Publish the hub to its gist, but only a checked, fresh build.

  python3 publish.py [--dry-run] [--allow-template-edits]
                     [--allow-missing-baseline] [hub.html]

Gates before upload:
  1. check_copies.py - both data copies match ds-assets, and the manifest
     matches the ds-assets file tree;
  2. regen3.py run on hub.html reproduces it byte for byte, so the hub is
     current with the data and code in front of us and is a fixed point
     (a second pass cannot change it);
  3. the template - the page head and any markup outside the sections, style
     and script array that regen rewrites - must match the revision already on
     the gist. A difference there is a hand edit regen copies through, so
     publishing is refused unless --allow-template-edits says it is intended.
     If that revision cannot be read the gate fails closed: with no baseline
     there is nothing to compare, so publishing is refused unless
     --allow-missing-baseline says to go ahead without the comparison.
After uploading it compares the revision it read before the upload with the one the
gist reports afterwards, says plainly when no new revision was created, and fetches
the raw file back by revision, failing unless those bytes match.
--dry-run stops after the gates.
"""
import glob, hashlib, os, re, shutil, subprocess, sys, tempfile, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
GIST = os.environ.get('HUB_GIST', '7380962a5eb22bdae8de73178a8ed6f7')
FILE = os.environ.get('HUB_GIST_FILE', 'hub_full_publish.html')
USER = os.environ.get('HUB_GIST_USER', 'GBS-2805')

# everything regen writes; what remains is the template it copies through
OWNED = re.compile(
    r'<section class="view[^"]*" id="[^"]*">.*?</section>'
    r'|<style>.*?</style>'
    r'|var packs=.*?\];', re.S)


def die(message):
    sys.exit('refusing to publish: ' + message)


def say(step, what):
    print(f'{step} {what}', flush=True)


def gh_bin():
    found = shutil.which('gh') or next(
        (p for p in sorted(glob.glob('/tmp/gh_*/bin/gh'), reverse=True) if os.access(p, os.X_OK)),
        None)
    return found or die('no gh client found (put gh on PATH)')


def raw_url(rev):
    return f'https://gist.githubusercontent.com/{USER}/{GIST}/raw/{rev}/{FILE}'


def fetch(url):
    try:
        return urllib.request.urlopen(url, timeout=30).read()
    except OSError:
        return b''


def gist_revision(gh):
    return subprocess.check_output(
        [gh, 'api', f'gists/{GIST}', '--jq', '.history[0].version'],
        cwd=HERE, text=True).strip()


def check_data():
    say('1/4', 'data drift check')
    if subprocess.run([sys.executable, 'check_copies.py'], cwd=HERE).returncode:
        die('check_copies.py failed - the hub data is out of date')


def fresh_regen(hub):
    say('2/4', 'fresh, idempotent regen')
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, 'hub_regen.html')
        run = subprocess.run([sys.executable, 'regen3.py', hub, out], cwd=HERE,
                             capture_output=True, text=True)
        if run.returncode:
            die('regen3.py failed:\n' + (run.stdout + run.stderr).strip())
        fresh = open(out, 'rb').read()
    current = open(hub, 'rb').read()
    if fresh != current:
        die(f'{os.path.basename(hub)} is stale: regen3.py produces different bytes\n'
            f'  regen {hashlib.sha256(fresh).hexdigest()[:12]} ({len(fresh)} B)\n'
            f'  file  {hashlib.sha256(current).hexdigest()[:12]} ({len(current)} B)\n'
            '  fix: python3 regen3.py hub.html hub_new.html, review it, '
            'cp hub_new.html hub.html')
    return current


def template_bytes(data):
    return OWNED.sub('', data.decode('utf-8')).encode()


def no_baseline(why, allow):
    """No published template to compare with: refuse, or warn under the flag."""
    message = (f'the template cannot be checked against what is published: {why}\n'
               '  the gate compares the page head and markup outside the sections regen '
               'owns with the revision on the gist;\n'
               '  without that revision the comparison is skipped and hand edits would ship '
               'unchecked,\n'
               '  so publishing is refused unless --allow-missing-baseline is given')
    if allow:
        print('warning: ' + message, flush=True)
        return None
    die(message)


def check_template(current, gh, allow, allow_missing):
    """Refuse a hub whose template bytes differ from the published revision.

    Returns the revision read from the gist, or None when the gate was bypassed
    with no baseline, so the upload step can tell whether it changed anything."""
    say('3/4', 'template check')
    try:
        rev = gist_revision(gh)
    except subprocess.CalledProcessError as e:
        return no_baseline(f'cannot read the published revision ({e})', allow_missing)
    if not rev:
        return no_baseline('the gist reports no published revision', allow_missing)
    published = fetch(raw_url(rev))
    if not published:
        return no_baseline(f'published revision {rev} is unreachable', allow_missing)
    before, after = template_bytes(published), template_bytes(current)
    if before == after:
        print(f'template matches published revision {rev}', flush=True)
        return rev
    offset = next((i for i, (x, y) in enumerate(zip(before, after)) if x != y),
                  min(len(before), len(after)))
    message = (f'hand edit outside the sections regen owns\n'
               f'  published {rev}: template {len(before)} B, local: {len(after)} B, '
               f'first difference at byte {offset}\n'
               '  regen copies the page head, title and markup between sections through, '
               'so this edit would ship unchecked;\n'
               '  if it is intended, rerun with --allow-template-edits')
    if allow:
        print('warning: ' + message, flush=True)
        return rev
    die(message)


def upload(hub, current, gh, before_rev):
    say('4/4', 'upload and read-back')
    try:
        subprocess.run([gh, 'gist', 'edit', GIST, '-f', FILE, hub], cwd=HERE, check=True)
        rev = gist_revision(gh)
    except subprocess.CalledProcessError as e:
        die('gist upload failed: ' + str(e))

    url = raw_url(rev)
    got = b''
    for attempt in range(3):
        got = fetch(url)
        if got == current:
            break
        if attempt < 2:
            time.sleep(2)
    if got != current:
        die(f'published bytes do not match {os.path.basename(hub)} '
            f'({len(got)} vs {len(current)} B): {url}')

    if before_rev is None:
        print(f'published revision {rev} (the previous revision was not read, '
              'so a change cannot be confirmed)')
    elif rev == before_rev:
        print(f'gist unchanged: revision {rev} is still the head, no new revision was '
              f'created ({len(current)} B, identical to what was already published)',
              flush=True)
    else:
        print(f'published revision {rev} (replaces {before_rev})', flush=True)
    print(f'https://gist.githack.com/{USER}/{GIST}/raw/{rev}/{FILE}#p0')
    print(f'verified read-back  sha256 {hashlib.sha256(current).hexdigest()}  {len(current)} B')


def main():
    flags = {'--dry-run', '--allow-template-edits', '--allow-missing-baseline'}
    dry = '--dry-run' in sys.argv
    allow = '--allow-template-edits' in sys.argv
    allow_missing = '--allow-missing-baseline' in sys.argv
    args = [a for a in sys.argv[1:] if a not in flags]
    if len(args) > 1:
        sys.exit('usage: publish.py [--dry-run] [--allow-template-edits] '
                 '[--allow-missing-baseline] [hub.html]')
    hub = os.path.abspath(args[0] if args else os.path.join(HERE, 'hub.html'))
    if not os.path.exists(hub):
        sys.exit('no such file: ' + hub)
    check_data()
    current = fresh_regen(hub)
    gh = gh_bin()
    before_rev = check_template(current, gh, allow, allow_missing)
    if dry:
        print('dry run: gates passed, not uploading')
        return
    upload(hub, current, gh, before_rev)


if __name__ == '__main__':
    main()
