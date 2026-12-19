"""Offline, read-only source audit. Run in either extracted N2 edition (Python 3.9+, Git).
--export HEAD or a commit prefix: additionally restore sources into a new local directory.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
SITE = '03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html'
ARCHIVE = '源码版本.tar.xz'
STEPS = [
    ('E080','home-copy','f82d52dfee95314605f2acc37dcb6ec3528535d4bb4fe72117dc8837ac2b9ab9'),
    ('E082','home-motion-preview','a764beb0e7d0125a2bb59aec1f2f0b99c264f4c9e5e456301f4edafa0d46409c'),
    ('E083','title-clicks','fda87fffa64b3692dd4c7152fa0b64e4c0dcf1294af1d8061fe0e5098c9b964d'),
    ('E084','title-click-repair','a0b1e0c081ce61dad112b525ac71d43fcf1548de9459aa4d0289940bfda91b0d'),
    ('E085','title-hover','57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f'),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(export=None):
    base = HERE.parent
    check(base.drive.upper() != 'C:', '请将整个版本解压到非系统盘再运行。')
    with tempfile.TemporaryDirectory(dir=base, prefix='n2-replay-') as tmp:
        work = Path(tmp)
        env = dict(os.environ, TEMP=tmp, TMP=tmp, TMPDIR=tmp, GIT_CEILING_DIRECTORIES=str(base))
        for key in ('GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE'):
            env.pop(key, None)
        site = work / SITE
        site.parent.mkdir()
        patches, restored = {}, {}
        with tarfile.open(HERE / ARCHIVE, 'r|xz') as arc:
            first = arc.next()
            check(first.isfile() and first.name == 'index.json', 'Missing source index')
            index = json.load(arc.extractfile(first))
            snapshots = index['snapshots']
            if export:
                ids = [c for c in snapshots if c.startswith(export)] if export != 'HEAD' else [index['head']]
                check(len(ids) == 1, 'Unknown or ambiguous revision')
                paths = snapshots[ids[0]]
                check(paths, 'No program yet at that revision')
                target = base / ('复核工程-' + ids[0][:7])
                check(not target.exists(), 'Directory already exists: ' + target.name)
                wanted = set(paths.values())
            seen = set()
            for member in arc:
                if member.name == 'index.json':
                    continue
                oid = member.name.split('/')[-1]
                check(member.isfile() and oid in index['sha256'] and oid not in seen, member.name)
                data = arc.extractfile(member).read()
                check(sha(data) == index['sha256'][oid], 'SHA-256 mismatch: ' + oid)
                check(hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest() == oid, 'Git blob mismatch')
                seen.add(oid)
                if oid == index['baseline']:
                    site.write_bytes(data)
                if oid in index['patches'].values():
                    patches[oid] = data
                if export and oid in wanted:
                    restored[oid] = data
            check(seen == set(index['sha256']), 'Missing object')
            check(all(oid in seen for item in snapshots.values() for oid in item.values()), 'Broken snapshot')
            check(len(index['web']) == len(set(index['web'].values())) == 29, 'Website lineage')
        print(f"{len(snapshots)} commits, {len(seen)} Git source blobs; 29 website revisions verified")
        check(sha(site.read_bytes()) == 'c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad', 'N2 baseline')
        for label, name, expected in STEPS:
            raw = patches[index['patches'][name]]
            # E081 named the preview; E082 applied its unchanged HTML to the local edition.
            raw = raw.replace('N2-首页双动效预览-20261219.html'.encode(), SITE.encode())
            sections = [p for p in raw.split(b'diff --git ') if p.startswith(b'a/' + SITE.encode() + b' ')]
            check(len(sections) == 1, 'Unexpected change set: ' + name)
            subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--no-index', '-'],
                           input=b'diff --git ' + sections[0], cwd=work, env=env, check=True)
            check(sha(site.read_bytes()) == expected, label + ' mismatch')
            print(label, expected)
        check(site.read_bytes() == (base / SITE).read_bytes(), 'Different from packaged HTML')
        print('PASS: E066 + 5 HTML changes = E085, byte for byte')
        if export:
            for name in paths:
                check((target / name).resolve().is_relative_to(target), 'Unsafe source path')
            target.mkdir()
            for name, oid in paths.items():
                out = target / name
                out.parent.mkdir(parents=True, exist_ok=True)
                with out.open('xb') as stream:
                    stream.write(restored[oid])
            print('Source export:', target.name, len(paths), 'files (Git source snapshot, not a new Git repository)')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--export', metavar='HEAD_OR_PREFIX')
    audit(ap.parse_args().export)
