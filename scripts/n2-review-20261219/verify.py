"""AI package audit, run with -B. Verifies extracted bytes, links, Prompt text, Git snapshot and offline replay."""
import argparse
import html
from html.parser import HTMLParser
import json
import re
import subprocess
import sys
import tarfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

import build as b


class Links(HTMLParser):
    def __init__(self,text):
        super().__init__()
        self.ids=set()
        self.urls=[]
        self.feed(text)

    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:
            assert d['id'] not in self.ids, d['id']
            self.ids.add(d['id'])
        self.urls.extend(d[key] for key in ('href','src','poster') if d.get(key))


def check_page(f,root):
    s=b.read(f)
    if f.suffix=='.md':
        links=re.findall(r'\]\(([^)\n]+)\)',s)
    else:
        links=Links(s).urls
    for url in links:
        split=urlsplit(url)
        if split.scheme:
            assert url.startswith(b.URL),url[:56]
            continue
        path=(f.parent/unquote(split.path)).resolve() if split.path else f
        frag=unquote(split.fragment)
        assert path.is_relative_to(root) and path.is_file(),(f.name,url)
        if not frag:continue
        if path.suffix=='.html':assert frag in Links(b.read(path)).ids,(path,frag)
        elif path.suffix=='.mp4':assert re.fullmatch('t=[0-9]+',frag) and int(frag[2:])<420
        elif path.suffix=='.pdf':assert 1<=int(frag.split('=')[1])<=30
        else:raise ValueError(url)
    return len(links)


def check_dialogues(d):
    expected=[]
    for *_,spec in b.GROUPS:
        for stem in b.rounds(spec):
            for line in b.read(b.ROOT/'prompts/sessions'/(stem+'.jsonl')).splitlines():
                row=json.loads(line);text=row['text'];original=b.sha(text.encode());shown=b.redact(text)
                assert original==row['textSha256']
                expected.append((row['role'],original,b.sha(shown.encode()),shown))
    t=b.read(d/b.PROMPT)
    actual=[(role,orig,digest,html.unescape(text)) for role,orig,digest,text in re.findall(
        r'class="talk role-(\w+)" data-source="([0-9a-f]+)" data-display="([0-9a-f]+)"><strong>.*?</strong><span>(.*?)</span></div>',t,re.S)]
    assert actual==expected and len(actual)==218 and len([r for r in actual if r[0]=='user'])==57
    for i in range(1,16):
        photo=f'{i}.png'
        assert (d/b.EVID/b.PHOTOS/photo).read_bytes()==(b.SRC/b.PHOTOS/photo).read_bytes()
    scan=re.compile(r'(?i)C:[\\/]+Users|[A-Z0-9_.+-]+@[\w.-]+\.[a-z]{2,}|(?<![\w.])1[3-9][0-9]{9}(?![\w.])|github_pat_|gh[pousr]_[A-Za-z0-9]{22,}|\bsk-[a-z0-9_-]{22,}|^\s*(?:AI_ACCESS_TOKEN|AI_API_KEY)\s*=[a-z\d_-]{12,}|Handoff Summary|<INSTRUCTIONS>|<permissions|codex-clipboard|<oai-mem-citation>|rollout_summaries|<environment_context>',re.M)
    for f in [d/b.GIT,d/b.PROMPT,d/'README.md',d/b.CODE/'.env.example',d/b.EVID/'提问附件/n2-brief.txt']:
        assert not scan.search(html.unescape(b.read(f))),('review redactions',f.name)


def check_history(d,commits):
    log=b.read(d/b.GIT)
    assert list(commits)==re.findall('class="commit" data-id="([0-9a-f]{40})"',log)
    for rev,(parents,tree,*_) in commits.items():
        assert ('parent  '+(parents or '—')+'\ntree    '+tree) in log
    with tarfile.open(d/b.CODE/b.ARCHIVE,'r|xz') as tar:
        idx=json.load(tar.extractfile(tar.next()))
        assert list(idx['snapshots'])==list(commits) and idx['head']==list(commits)[-1]
        assert len(idx['web'])==29 and len(idx['patches'])==5
        for oid in idx['web'].values():assert idx['sha256'][oid] in log
        for _,_,digest in b.STEPS:assert digest in log
        for rev,files in idx['snapshots'].items():
            assert all(not re.search(r'^(?:prompts/|\.git/)|/node_modules/|/\.env(?!\.example)',p) for p in files)
        assert not idx['snapshots'][list(commits)[0]].get('PathLab-AI/package.json')
        checked=set()
        with subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,cwd=b.ROOT) as proc:
            for member in tar:
                if member.name=='index.json':continue
                oid=member.name.split('/')[-1];proc.stdin.write((oid+'\n').encode());proc.stdin.flush()
                name,kind,sz=proc.stdout.readline().split()
                assert name.decode()==oid and kind==b'blob' and tar.extractfile(member).read()==proc.stdout.read(int(sz))
                assert proc.stdout.read(1)==b'\n';checked.add(oid)
            proc.stdin.close()
        assert checked==set(idx['sha256'])
    print('Git revision IDs, parents, trees, source blobs checked:',len(commits),len(checked))


def audit(folder,zfile,extract):
    assert __debug__ and b.ROOT==Path(r'D:\竞赛') and extract.resolve().parent==b.TMP and not extract.exists()
    extract.mkdir()
    files={f.relative_to(folder.parent).as_posix():f for f in folder.rglob('*') if f.is_file()}
    with ZipFile(zfile) as z:
        assert len(set(z.namelist()))==len(files)==len(z.namelist()) and set(z.namelist())==set(files)
        assert z.testzip() is None
        assert all((extract/f).resolve().is_relative_to(extract) for f in z.namelist())
        assert all(f.flag_bits&0x800 for f in z.infolist())
        z.extractall(extract)
    for key,f in files.items():assert b.digest(extract/key)==b.digest(f),key
    dst=extract/folder.name;a,light=(dst/n for n in b.TITLES)
    A={p.relative_to(a).as_posix():b.digest(p) for p in a.rglob('*') if p.is_file()}
    B={p.relative_to(light).as_posix():b.digest(p) for p in light.rglob('*') if p.is_file()}
    assert len(A)==len(set(A.values()))==57 and len(B)==len(set(B.values()))==55
    assert set(A)==set(b.names()) and set(A)-set(B)=={b.VIDEO,b.SRT} and not set(B)-set(A)
    assert {k for k in B if A[k]!=B[k]}=={b.HOME,'README.md'}
    assert all(A[k]==v for k,v in b.PIN.items())
    assert len(files)==114 and len(list(dst.rglob('*.mp4')))==1 and len(list(dst.rglob('*.pdf')))==4
    summary=b.read(dst/b.OVERVIEW)
    assert len(set(re.findall('data-rule="([^"]+)"',summary)))==18
    assert set(re.findall('data-file="([^"]+)"',summary))==set(A)
    assert all(v in summary for v in [*A.values(),*B.values()])
    count=0
    for f in dst.rglob('*'):
        if f.suffix in ('.html','.md') and f.name!=Path(b.SITE).name:
            count+=check_page(f, dst if f.parent==dst else dst/f.relative_to(dst).parts[0])
    print('ZIP CRC and SHA-256:',len(files),'files; 18 requirements; 57 materials; links:',count)
    for p in [dst,a,light]:
        md=b.read(p/'README.md');assert all(label in md[:135] for label in [*b.TITLES,'2.3'])
        assert len(re.findall('^AI_[A-Z_]+=',md,flags=re.M))==8
        assert all(f'`{k} {v}`' in md for t in ['dependencies','devDependencies'] for k,v in json.loads(b.read(b.ROOT/'PathLab-AI/package.json'))[t].items())
    check_dialogues(a);check_history(a,b.history())
    print('PASS 218 displayed messages, 57 author inputs, 15/15 original photos, SHA-256 matched')
    for d in [a,light]:
        for name in ('独立复算.py','还原源码.py'):
            data=subprocess.check_output([sys.executable,'-B',d/b.CODE/name],cwd=d).decode('utf8')
            assert 'PASS:' in data and b.SITE_HASH in data
            print(d.name,name,data.strip().splitlines()[-1],flush=True)
    print('Verified ZIP:',zfile.stat().st_size,b.digest(zfile))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--trial',action='store_true')
    trial=parser.parse_args().trial
    audit(b.TMP/b.OUT.name if trial else b.OUT,b.TMP/b.ZIP.name if trial else b.ZIP,b.TMP/('test' if trial else 'final'))
