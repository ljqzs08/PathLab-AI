"""PathLab N2 · read-only package verification (Python 3.9+, standard library)."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile
from collections import Counter
import json
import re
import sys

if not __debug__:
    raise SystemExit('Please run without -O; checks must be enabled.')
ROOT = Path(__file__).resolve().parents[1]
SITE = '03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html'
INDEX = '00-打开最新参赛材料.html'
META = {'manifest.json', 'SHA256SUMS.txt'}


def digest(path):
    h = sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 ** 2), b''):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def safe(root, name):
    p = (root / name).resolve()
    assert p.is_relative_to(root.resolve()) and p.is_file(), f'Missing/unsafe: {name}'
    return p


class Targets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value:
                continue
            if key in ('src', 'href', 'poster', 'xlink:href'):
                self.links.append(value)
            if key == 'id':
                self.ids.add(value)


def links(root):
    """Check package navigation, not historical links in transcripts or quoted source code."""
    pages = {}
    for p in sorted(root.rglob('*')):
        if not p.is_file() or p.suffix not in ('.html', '.md'):
            continue
        name = p.relative_to(root).as_posix()
        if '本机' in name or 'node_modules/' in name or '.cache/' in name:
            continue
        if p.suffix == '.md' and name.startswith('04-源码与演进/工程/') and p.name != 'README.md':
            continue
        raw = p.read_text(encoding='utf-8-sig')
        parser = Targets()
        if p.suffix == '.md':
            raw = re.sub(r'```[\s\S]*?```|`[^`\n]+`', '', raw)
            parser.links += re.findall(r'\]\(([^\n)]+)\)', raw)
        parser.feed(raw)
        if p.suffix == '.html' and name != SITE:
            parser.links += re.findall(r'''url\(['"]?([^)'"\s]+)['"]?\)''', raw)
        pages[name] = parser
    assert pages[INDEX].links.count(SITE) == 1
    assert not any('N1_' in x for x in pages[INDEX].links)
    count = 0
    for name, page in pages.items():
        for raw in page.links:
            url = urlsplit(raw)
            if url.scheme in ('data', 'blob'):
                continue
            assert not (url.scheme or url.netloc), (name, raw)
            dest = (root / name).parent / unquote(url.path) if url.path else root / name
            path = dest.resolve().relative_to(root.resolve()).as_posix()
            assert dest.is_file(), (name, raw, path)
            if url.fragment and path in pages:
                assert unquote(url.fragment) in pages[path].ids, (name, raw)
            elif url.fragment and path.endswith('.pdf'):
                assert re.fullmatch(r'page=(?:[1-9]|[12]\d|30)', url.fragment), raw
            count += 1
    return {'documents': len(pages), 'targets': count}


def evidence(root):
    data = read(root / '05-开发证据/对话选编.json')
    ms = data['messages']
    assert [c['id'] for c in data['chains'] if c['countsToward3']] == ['H1', 'H2', 'H3']
    assert len(ms) == 43 and len({m['snapshot'] for m in ms}) == 12
    assert sum(m['phase'].startswith('final') for m in ms) == 8
    assert all(sha256(m['text'].encode()).hexdigest() == m['displaySha256'] for m in ms)
    original = ms[0]['text']
    changed = original.replace('把这里去掉不需要', '将这里去掉不需要', 1)
    assert len(changed) == len(original) and changed != original
    assert sha256(changed.encode()).hexdigest() != ms[0]['displaySha256']
    slots = read(root / '05-开发证据/待补照片清单.json')
    assert len(slots) == 14 and all(p['status'] == '待补' for p in slots)
    originals = root / '05-开发证据/本机原件/Prompt历史快照_20261217'
    if originals.is_dir():
        copies = originals / '90-原轮快照'
        rows = read(copies / 'manifest.json')['files']
        assert len(rows) == 24
        for row in rows:
            assert digest(safe(copies, row['file'])) == row['sha256']
        for chain in read(originals / '92-核验/chain-index.json')['chains']:
            page = safe(originals, chain['file']).read_text(encoding='utf-8-sig')
            for stem in chain['snapshots']:
                lines = safe(copies, stem + '.jsonl').read_text(encoding='utf-8-sig').splitlines()
                expected = [m for m in ms if m['snapshot'] == stem]
                assert len(lines) == len(expected)
                for line, row in zip(lines, expected):
                    m = json.loads(line)
                    marker = '<!-- quote:' + stem + '.jsonl#' + str(m['sequence']) + ' -->\n'
                    block = page.split(marker, 1)[1].split('\n> 来源：', 1)[0]
                    text = '\n'.join(re.sub('^> ?', '', s) for s in block.split('\n'))
                    assert text == m['text'] and sha256(text.encode()).hexdigest() == row['sourceTextSha256']
    shots = read(root / '06-实际截图/station-shots.json')['screenshots']
    assert len(shots) == 9 and len({s['station'] for s in shots}) == 8
    for shot in shots:
        assert digest(safe(root / '06-实际截图/stations', shot['file'])) == shot['sha256']
    mapping = read(root / '04-源码与演进/演进索引.json')
    assert [m['event'] for m in mapping] == [f'E{i:03d}' for i in range(58, 73)]
    history = root / '04-源码与演进/版本历史'
    if (history / '本机档案').is_dir():
        meta = read(history / '字节对照.json')
        prev = meta['versions'][2]
        old = safe(history / '本机档案', PurePosixPath(prev['path']).name + '.txt').read_bytes()
        assert sha256(old).hexdigest() == prev['sha256']
        pos = old.rindex(b'</body>')
        new = (root / SITE).read_bytes()
        assert new[:pos] + new[pos + meta['insertionBytes']:] == old
    return {'rounds': 12, 'messages': 43, 'negative': 'rejected', 'stationShots': 9, 'events': 15}


def verify(root=ROOT):
    package = read(root / 'manifest.json')
    rows = package['files']
    paths = {r['path'] for r in rows}
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    assert len(paths) == len(rows) and actual == paths | META, sorted(actual ^ (paths | META))[:8]
    for row in rows:
        p = safe(root, row['path'])
        assert row['bytes'] == p.stat().st_size and digest(p) == row['sha256'], row['path']
    assert digest(root / SITE) == 'c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad'
    assert len(list((root / '03-离线体验').glob('*.html'))) == 1
    assert digest(root / '02-技术文档/PathLab_AI_v4_国赛版_N2_技术文档.pdf') == 'e9f93c4cb835d4da3eeb2805d404d579fe396d9d92b32d32e1dbfe2078c5eeae'
    unavailable = []
    external = {r['path']: r['sha256'] for r in package['references']}
    for line in (root / 'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
        if not line or line.startswith('#'):
            continue
        value, name = line.split('  ', 1)
        if name in external:
            assert value == external[name]
            if not re.fullmatch(r'\.\./releases/PathLab-AI-N2-(?:full|minimal-html)-20261215\.zip', name) or not (root / name).is_file():
                unavailable.append(name)
                continue
            p = safe(root.parent / 'releases', PurePosixPath(name).name)
        else:
            p = safe(root, name)
        assert digest(p) == value, name
    for archive in (root / '提交压缩包').glob('*.zip'):
        with ZipFile(archive) as z:
            assert z.testzip() is None
            assert not any(p.lower().endswith('.zip') for p in z.namelist())
            assert len(z.namelist()) == len(set(z.namelist()))
            inner = json.loads(z.read('manifest.json'))['files']
            assert set(z.namelist()) == {r['path'] for r in inner} | META
            for row in inner:
                assert sha256(z.read(row['path'])).hexdigest() == row['sha256']
    result = {'scope': package['scope'], 'files': len(actual), 'roles': dict(Counter(r['role'] for r in rows)),
              'navigation': links(root), 'evidence': evidence(root), 'externalNotInScope': unavailable}
    print(json.dumps(result, ensure_ascii=False))
    print('PASS: package integrity. Not a check of permissions, competition eligibility or learning outcomes.')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    verify()
