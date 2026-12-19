"""Read-only N2 audit. Run from a full clone: python -B scripts/verify-n2-history.py"""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import os

ROOT = Path(__file__).resolve().parents[1]
BASE = '25d1aa858cc4dce4d90e1bf4f6455d9901c59a72'  # last tree before repository cleanup
ENGINE = 'PathLab-AI/PathLab AI.html'
N1 = '国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html'
N2 = '国赛/PathLab_AI_v4_国赛版_N2_20261215.html'
PAPER = 'scripts/check-n2.py'
REVIEW = 'fd31443bacdaf7d4627d860d1aaa8f5383f575da'
EVIDENCE = '国赛/N2核心参赛材料-20261217/05-开发证据/Prompt历史快照.html'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def at(revision, path):
    return git('show', f'{revision}:{path}')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify_release(baseline, actual):
    """Replay only the website sections; never apply a patch to the working tree."""
    git('merge-base', '--is-ancestor', REVIEW, 'HEAD')
    check(git('rev-list', '--count', REVIEW).strip() == b'150', 'Incomplete submission history')
    changes = [
        ('home-copy', 'f82d52dfee95314605f2acc37dcb6ec3528535d4bb4fe72117dc8837ac2b9ab9'),
        ('home-motion-preview', 'a764beb0e7d0125a2bb59aec1f2f0b99c264f4c9e5e456301f4edafa0d46409c'),
        ('title-clicks', 'fda87fffa64b3692dd4c7152fa0b64e4c0dcf1294af1d8061fe0e5098c9b964d'),
        ('title-click-repair', 'a0b1e0c081ce61dad112b525ac71d43fcf1548de9459aa4d0289940bfda91b0d'),
        ('title-hover', '57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f'),
    ]
    cache = ROOT / '.cache'
    cache.mkdir(exist_ok=True)
    check(cache.resolve() == cache, 'Cache must remain inside the project')
    with tempfile.TemporaryDirectory(dir=cache, prefix='n2-history-') as folder:
        env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(cache), TEMP=folder, TMP=folder, TMPDIR=folder)
        for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
            env.pop(key, None)
        site = Path(folder) / '03-离线体验' / Path(N2).name
        site.parent.mkdir()
        site.write_bytes(baseline)
        name = site.relative_to(folder).as_posix().encode()
        for stem, digest in changes:
            patch = f'docs/assets/n2/{stem}-20261219.patch'
            raw = at(REVIEW, patch)
            check(raw == (ROOT / patch).read_bytes(), 'Patch changed: ' + stem)
            raw = raw.replace('N2-首页双动效预览-20261219.html'.encode(), name)
            sections = [p for p in raw.split(b'diff --git ') if p.startswith(b'a/' + name + b' ')]
            check(len(sections) == 1, 'Wrong patch target: ' + stem)
            subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--no-index', '-'],
                           cwd=folder, input=b'diff --git ' + sections[0], env=env, check=True)
            check(sha(site.read_bytes()) == digest, 'Replay mismatch: ' + stem)
        check(site.read_bytes() == actual, 'Working N2 differs from the E085 submission')
    print('PASS: E066 + 5 HTML changes = E085, byte for byte')


def check_websites():
    git('merge-base', '--is-ancestor', BASE, 'HEAD')
    check(git('rev-list', '--count', BASE).strip() == b'128', 'Incomplete history before cleanup')
    index = (ROOT / 'docs/site-history.md').read_text('utf8')
    n1 = at(BASE, N1)
    split = n1.rindex(b'</body>')
    seen = set()
    for page, count in [(ENGINE, 9), ('PathLab_AI_v4_optimized_final.html', 2), (N1, 9), (N2, 9)]:
        commits = git('log', '--reverse', '--diff-filter=AM', '--format=%H', BASE, '--', page).decode().splitlines()
        check(len(commits) == count, page)
        for rev in commits:
            check(f'/blob/{rev}/' + page.replace(' ', '%20') in index, 'Missing index entry: ' + rev)
            data = at(rev, page)
            seen.add(sha(data))
            if page == N2:
                check(data.startswith(n1[:split]) and data.endswith(n1[split:]), 'N1 mismatch: ' + rev)
                extra = data[split:len(data) - (len(n1) - split)]
                check(b'pl-journey-style' in extra and b'pl-journey-script' in extra, 'Journey layer: ' + rev)
    check(len(seen) == 29, 'Expected 29 distinct website bodies')
    actual = (ROOT / N2).read_bytes()
    verify_release(at(BASE, N2), actual)
    print('PASS: 128 original commits, 29 distinct websites, N1 preserved in 9/9 N2 revisions')

    original = at(BASE, ENGINE)
    if (ROOT / ENGINE).exists():
        check((ROOT / ENGINE).read_bytes() == original, 'Local build differs from archived engineering HTML')
        print('PASS: local engineering HTML = archived base (the verifier does not rebuild it)')
    else:
        print('INFO: using the archived engineering HTML; optional local build not present')
    # Compare the single inline runtime only. This is a byte comparison, not an authorship test.
    before, after = [re.search(rb'<script>.*?</script>', f, re.S)[0].split(b'"') for f in (original, actual)]
    check(len(before) == len(after), 'Inline runtime layout changed')
    changes = [b for a, b in zip(before, after) if a != b]
    check(len(changes) == 6 and sha(b'\0'.join(changes)) ==
          'a5ae225bec018fda4bbc604a084fe14b515fae07873c95201b50893011fb0e3c', 'Unexpected runtime changes')
    print('PASS: six documented teaching text differences in the embedded base runtime')


def check_messages():
    # File order follows the offline review packet; pagination must not alter any message.
    parts = ('records.md', 'course.md', 'engineering.md', 'n1.md', 'materials.md')
    public = '\n'.join((ROOT / 'prompts' / name).read_text('utf8') for name in parts)
    messages = re.findall(r'\*\*([^*]+?)　·　L(\d+)　·　([^\n]+?)\*\*\n\n````text\n(.*?)\n````', public, re.S)
    check(len(messages) == 218 and sum(row[0] == '作者提问' for row in messages) == 57, 'Review message count')
    payload = json.dumps(messages, separators=(',', ':'), ensure_ascii=False).encode()
    check(sha(payload) == '674c65b249e54932f24a4f8ba7853de77333c873c2c5b5ba2c117c0ae6e98118', 'Review transcript mismatch')
    print('PASS: submitted transcript, 57 inputs and 161 responses, including authors and source lines')
    # Keep the original independent E066 author / dialogue integrity check as well.
    rows = []
    for stem in ('journey', 'tools', 'finale', 'optics', 'preview', 'skip', 'home-theme'):
        raw = at(BASE, 'prompts/sessions/2026-12-15-n2-' + stem + '.jsonl')
        rows.extend(map(json.loads, raw.splitlines()))
    evidence = at(BASE, EVIDENCE).decode('utf8')
    hashes = re.findall(r'id="msg(\d+)" data-source="([a-f0-9]{64})" data-display="([a-f0-9]{64})"', evidence)
    public = at(REVIEW, 'prompts/README.md').decode('utf8')
    visible = re.findall(r'\*\*([^*]+?) · L(\d+)\*\*\n\n````text\n(.*?)\n````', public, re.S)
    check(len(rows) == len(hashes) == len(visible) == 22, 'Incomplete message chain')
    check(sum(row['role'] == 'user' for row in rows) == 7, 'User message count')
    for row, (line, source, display), (role, number, text) in zip(rows, hashes, visible):
        check(line == number == str(row['sourceLine']), 'Unexpected order at L' + line)
        check((role == '作者') == (row['role'] == 'user'), 'Role mismatch at L' + line)
        check(sha(row['text'].encode()) == row['textSha256'] == source, 'Source mismatch at L' + line)
        check(sha(text.encode()) == display, 'Public text mismatch at L' + line)
    check([r['sourceLine'] for r in rows if r['phase'].startswith('final')] == [1012, 1262, 1415, 1535],
          'Unexpected final response boundaries')
    attachments = ROOT / 'prompts/attachments'
    for name, digest in {
        'L298-2.png': '54e1e1de44ec9843d9ffaaeaf9446a11e9a5b199f26f55da675a0eb4f4d05654',
        'L1019-2.png': '5d0c5bbcb257cca0e6ffaef3b470992d38b220de94ef778f8bc50879179646ee',
        'L1019-5.png': '697bc1c02a417acaa3c59e716f8075d151b925da90017a3010b3bea92429c51e',
        'L1269-2.png': 'ea584ea88faba82f2b29298e3f7944907e3bc22871e92d589db932fec3000a00',
        'L1422-2.png': '9e3972cc7ecc6382e7216a12382f8b3430c3f025ac03d84ef446db67f8b43030',
        'n2-brief.txt': 'e76da7e60d30f77f8bfb350c6cb50d159633ee92c93cc05592217293209fe0c5',
    }.items():
        check(sha((attachments / name).read_bytes()) == digest, 'Attachment mismatch: ' + name)
    print('PASS: 22 messages in order, 7 author inputs, 4 final responses, 5 images and 1 brief')


if __name__ == '__main__':
    if not shutil.which('git') or not (ROOT / '.git').exists() or subprocess.run(
        ['git', 'cat-file', '-e', BASE], cwd=ROOT, stderr=subprocess.DEVNULL
    ).returncode:
        sys.exit('Use a full Git clone for history. For the offline experiment alone: python -B ' + PAPER)
    try:
        check_websites()
        check_messages()
        sys.stdout.flush()
        subprocess.run([sys.executable, '-B', PAPER], cwd=ROOT, check=True)
    except (OSError, ValueError, subprocess.CalledProcessError) as err:
        sys.exit('FAIL: ' + str(err))
