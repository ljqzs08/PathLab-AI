"""Read-only audit of the 2026-12-17 N2 hand-in, against local sources and Git.
Run with python -B scripts/verify-n2-core-20261217.py (pypdf required).
Does not validate publication, image rights, or original chat screenshots.
"""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from zipfile import ZipFile
import json
import re
import subprocess
import sys

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
N = ROOT / '国赛'
PACK = N / 'N2核心参赛材料-20261217'
ZIP = N / 'releases/PathLab-AI-N2-核心参赛包-20261217.zip'
SITE = 'PathLab_AI_v4_国赛版_N2_20261215.html'
PDF = 'PathLab_AI_v4_国赛版_N2_技术文档.pdf'
INTRO = '01-作品介绍/PathLab-AI-N2-作品介绍.pdf'
MOVIE = '07-演示视频/PathLab-AI-N2-功能演示与AI协同.mp4'
LOG = '05-开发证据/Prompt历史快照.html'
CODE = '04-源码与演进/源码与演进.html'
RUN = '04-源码与演进/独立复算.py'
SOURCES = ROOT / 'prompts/sessions'


def read(p):
    return p.read_text(encoding='utf-8-sig')


def digest(p):
    h = sha256()
    with p.open('rb') as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(data)
    return h.hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-c', 'core.quotepath=false', *args], cwd=ROOT)


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.messages = []
        self.active = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            self.ids.add(d['id'])
        for key in ['href', 'src', 'poster']:
            if d.get(key):
                self.links.append(d[key])
        if 'data-source' in d:
            self.active = [int(d['id'][3:]), d['data-source'], d['data-display'], '']

    def handle_data(self, data):
        if self.active:
            self.active[-1] += data

    def handle_endtag(self, tag):
        if tag == 'div' and self.active:
            self.messages.append(self.active)
            self.active = None


def redact(value):
    value = value.split('# My request:')[-1]
    value = re.sub(r'<image name=.*?</image>', '', value, flags=re.S)
    value = re.sub(r'!?(\[[^\]\n]+\])\((?:D:|C:)[^\n)]*\)', r'\1', value)
    value = re.sub(r'(?i)[CD]:[\\/][^`\s）)\]]+', '〔本机路径〕', value)
    return re.sub(r'(?i)codex-clipboard-[\da-f-]+\.png', '〔附图〕', value).strip()


def verify_messages(messages):
    rows, session_ids = [], set()
    for name in ['journey', 'tools', 'finale', 'optics', 'preview', 'skip', 'home-theme']:
        stem = '2026-12-15-n2-' + name
        session_ids.add(re.search(r'Session ID: `([^`]+)`', read(SOURCES / (stem + '.md')))[1])
        rows.extend(map(json.loads, read(SOURCES / (stem + '.jsonl')).splitlines()))
    assert len(session_ids) == 1 and len(rows) == len(messages) == 22
    assert sum(x['role'] == 'user' for x in rows) == 7
    assert [x['sourceLine'] for x in rows if x['phase'].startswith('final')] == [1012, 1262, 1415, 1535]
    for row, (number, source, shown, body) in zip(rows, messages):
        assert row['sourceLine'] == number
        assert sha256(row['text'].encode()).hexdigest() == row['textSha256'] == source
        assert redact(row['text']) == body and sha256(body.encode()).hexdigest() == shown, number


def pdf_info(p, count):
    r = PdfReader(p, strict=True)
    assert len(r.pages) == count
    pages = {pg.indirect_reference.idnum for pg in r.pages}
    links = 0
    for pg in r.pages:
        assert abs(float(pg.mediabox.width) - 595) < 1 and abs(float(pg.mediabox.height) - 842) < 1
        for ref in pg.get('/Annots', []):
            item = ref.get_object()
            if item['/Subtype'] != '/Link':
                continue
            dest = item.get('/Dest', item.get('/A', {}).get('/D'))
            if isinstance(dest, str):
                assert 0 <= r.get_destination_page_number(r.named_destinations[dest]) < count
            else:
                assert dest[0].idnum in pages
            links += 1
    return {'pages': count, 'internalLinks': links, 'sha256': digest(p)}


def main():
    if not __debug__:
        raise RuntimeError('Checks require assertions. Do not pass -O.')
    files = {p.relative_to(PACK).as_posix(): p for p in PACK.rglob('*') if p.is_file()}
    shots = json.loads(read(N / 'techdoc_20261216/out/station-shots.json'))
    allow = {'00-打开最新参赛材料.html', 'README.md', INTRO, '02-技术文档/' + PDF,
             '03-离线体验/' + SITE, RUN, CODE, LOG, MOVIE, '06-实际截图/home.png',
             '06-实际截图/八站图解.html', '06-实际截图/阅读样式.css'}
    for shot in shots['screenshots']:
        name = '06-实际截图/' + shot['file']
        assert digest(files[name]) == shot['sha256']
        allow.add(name)
    assert set(files) == allow and len(files) == 21, set(files) ^ allow
    assert digest(files['03-离线体验/' + SITE]) == digest(N / SITE) == shots['sourceSHA256']
    assert digest(files['02-技术文档/' + PDF]) == digest(N / PDF)
    assert digest(files[MOVIE]) == '9a3533630f1523c56a42d460c19ed4eff204aeeee737378fbdebb633cb195d8d'
    assert digest(files['06-实际截图/home.png']) == digest(N / 'techdoc_20261216/assets/home.png')
    pages = {}
    for name, p in files.items():
        if p.suffix not in ('.md', '.html'):
            continue
        parser = Reader()
        raw = read(p)
        parser.feed(raw)
        if p.suffix == '.md':
            parser.links.extend(re.findall(r'\]\(([^)\n]+)\)', raw))
        if p.name != SITE:
            assert not re.search(r'C:[\\/]|codex-clipboard-|sk-[a-zA-Z0-9_-]{24,}|github_pat_|ghp_[0-9A-Za-z]{25,}', raw)
        pages[name] = parser
    local = 0
    for name, page in pages.items():
        for link in page.links:
            u = urlsplit(link)
            if u.scheme in ('blob', 'data'):
                continue
            if u.scheme or u.netloc:
                assert u.scheme == 'https' and u.hostname == 'github.com' and u.path.startswith('/ljqzs08/PathLab-AI')
                continue
            target = files[name].parent / unquote(u.path) if u.path else files[name]
            rel = target.resolve().relative_to(PACK.resolve()).as_posix()
            assert rel in files, (name, rel)
            if u.fragment and rel in pages:
                assert unquote(u.fragment) in pages[rel].ids, (name, link)
            local += 1
    verify_messages(pages[LOG].messages)
    corrupt = [x.copy() for x in pages[LOG].messages]
    corrupt[0][-1] = 'X' + corrupt[0][-1][1:]
    try:
        verify_messages(corrupt)
    except AssertionError:
        pass
    else:
        raise RuntimeError('Altered quotation accepted')
    commits = git('log', '--reverse', '--format=%H', 'd1c0a6e', '--', '国赛/' + SITE).decode().splitlines()
    assert len(commits) == 9 and all(h in read(files[CODE]) for h in commits)
    assert git('show', commits[-1] + ':国赛/' + SITE) == files['03-离线体验/' + SITE].read_bytes()
    check = subprocess.check_output([sys.executable, '-B', str(files[RUN])], cwd=PACK)
    assert check.decode().splitlines() == read(N / 'techdoc_20261216/src/facts-check.txt').splitlines()
    with ZipFile(ZIP) as z:
        assert z.testzip() is None and len(z.namelist()) == len(files) and set(z.namelist()) == allow
        for name, path in files.items():
            with z.open(name) as f, path.open('rb') as ref:
                for chunk in iter(lambda: f.read(1024 * 1024), b''):
                    assert ref.read(len(chunk)) == chunk, name
                assert not ref.read(1)
    print(json.dumps({'executor': 'AI 执行', 'entries': len(files), 'localLinks': local,
                      'websiteMessages': 22, 'websiteTurns': 7, 'sharedThenIndependentFinals': [1012, 1262, 1415, 1535],
                      'websiteCommits': len(commits), 'changedPrompt': 'rejected', 'algorithm': 'same as verified reference',
                      'intro': pdf_info(files[INTRO], 12), 'tech': pdf_info(files['02-技术文档/' + PDF], 30),
                      'videoSha256': digest(files[MOVIE]), 'zip': ZIP.name, 'zipBytes': ZIP.stat().st_size,
                      'zipSha256': digest(ZIP), 'zipCrc': 'PASS', 'zipContent': 'byte-identical'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
