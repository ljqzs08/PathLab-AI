"""Rebuild the dated review folder from pinned local evidence. Never touches the baseline.
Run with Python 3.12+ -B build.py [--trial] from the repository. Requires Git, Pillow, pypdf.
"""
import argparse
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
from datetime import datetime, timedelta, timezone
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED

from PIL import Image
from pypdf import PdfReader
from restore import ARCHIVE, SITE, STEPS, sha

ROOT = Path(__file__).resolve().parents[2]
N = ROOT / '国赛'
SRC = N / 'N2核心参赛材料-20261217'
DOC = N / 'techdoc_20261219_r2'
INTRO = N / 'intro_20261219'
OUT = N / 'N2核心参赛材料-20261219'
ZIP = N / 'releases/PathLab-AI-N2-双版本参赛包-20261219.zip'
TMP = ROOT / '.n2-check-e094'
TITLES = ('带视频版', '不带视频版')
HOME = '00-打开最新参赛材料.html'
OVERVIEW = '00-材料汇总与提交核查.html'
CODE = '04-源码与演进'
EVID = '05-开发证据'
SHOTS = '06-实际截图'
GIT = CODE + '/源码与演进.html'
PROMPT = EVID + '/Prompt历史快照.html'
PHOTOS = 'prompt历史照片'
PICTURES = SHOTS + '/八站图解.html'
INTROPDF = '01-作品介绍/A＊算法实验室_作品介绍_N220261219.pdf'
TECHPDF = '02-技术文档/A＊算法实验室_技术文档_N220261219.pdf'
VIDEO = '07-演示视频/PathLab_AI功能演示与AI协同.mp4'
SRT = '07-演示视频/同步字幕.srt'
SITE_HASH = STEPS[-1][2]
URL = 'https://github.com/ljqzs08/PathLab-AI'
PUBLIC = '32e04c9473513a8b6b582a46a1cb526b17f2d2f7'  # unauthenticated API check 2026-12-19, UTC+8
CONTENT = '5de0e6ca273e0b93a8d09d5adef2fe0d9ca60fc3'
PIN = {INTROPDF:'c9fc6c353438a4f9e5b008f71b8ec03c45fe54f4eab0dd94eb64c68a2a64bd9c',
       TECHPDF:'17543009e2c3b40f26846a042d72f1787675b695bfcb66f2e22c5233072c5e92',
       VIDEO:'5da4f88809199a84cd1c887019541ef053dbab2f524228d7e8944a965fca2b00', SITE:SITE_HASH}
ESC = html.escape


def git(*args):
    return subprocess.check_output(['git','-c','core.quotepath=false',*args],cwd=ROOT)


def read(path):
    return path.read_text(encoding='utf-8-sig')


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(text.rstrip()+'\n')


def cp(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    assert not dst.exists() and src.is_file() and src.resolve().is_relative_to(ROOT)
    shutil.copyfile(src, dst)


def digest(file):
    with file.open('rb') as data:
        return hashlib.file_digest(data, 'sha256').hexdigest()


def link(path, text, cls=''):
    return f'<a class="{cls}" href="{ESC(path)}">{ESC(text)}</a>'


def history():
    data = git('log','--reverse','--topo-order','--format=%H%x00%P%x00%T%x00%an%x00%aI%x00%cI%x00%B%x1e','HEAD').decode()
    commits = {}
    for rec in data.strip().strip('\x1e').split('\x1e'):
        oid,parents,tree,author,date,ctime,body = rec.strip().split('\x00',6)
        assert author == 'LJQZS08'
        body = re.sub(r'[^\s<>]+@[\w.-]+\.[\w-]+','〔邮箱略〕',body)
        commits[oid] = (parents,tree,author,date,ctime,body)
    ids = list(commits)
    assert len(ids) == int(git('rev-list','--all','--count')) and ids[0].startswith('30523e1')
    assert ids[-1] == CONTENT or (ids[-2] == CONTENT and 'e094' in commits[ids[-1]][-1].lower())
    assert ids.index(PUBLIC) == 132
    return commits


def archive(target, commits):
    # Store source bytes once by Git blob ID. Exclude old conversations, PDFs, personal data and generated builds.
    pages = ['PathLab-AI/PathLab AI.html','PathLab_AI_v4_optimized_final.html',
             '国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html', '国赛/'+Path(SITE).name]
    web, patches, snapshots, digests = {}, {}, {}, {}
    for page, count in zip(pages,(9,2,9,9)):
        keys = git('log','--reverse','--diff-filter=AM','--format=%H','25d1aa8','--',page).decode().splitlines()
        assert len(keys)==count
        for rev in keys:
            web[rev] = git('rev-parse',rev+':'+page).decode().strip()
    assert len(set(web.values())) == 29
    for _,name,_ in STEPS:
        patches[name]=git('rev-parse',CONTENT+':docs/assets/n2/'+name+'-20261219.patch').decode().strip()
    head = list(commits)[-1]
    names = ['PathLab-AI/','scripts/Invoke-ProjectNpm.ps1',*pages[1:], 'docs/assets/n2/',
             'docs/evidence/stage-2-bfs.json','docs/evidence/stage-3-comparison.json','README.md']
    for commit in commits:
        files = {}
        for line in git('ls-tree','-rz',commit,'--',*names).split(b'\0'):
            if not line: continue
            obj,name = line.decode().split('\t',1)
            if name.startswith('docs/assets/n2/') and not name.endswith('.patch'): continue
            mode, kind, ident = obj.split()
            assert kind=='blob' and mode in ('100644','100755')
            assert not re.search(r'(^|/)(node_modules|\.env(?!\.example)|\.cache|\.git/)',name)
            files[name]=ident
        snapshots[commit]=files
    order = list(dict.fromkeys([x for obj in snapshots.values() for x in obj.values()]))
    assert set(web.values()) <= set(order) and set(patches.values()) <= set(order)
    blobs={}
    with subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE, stdout=subprocess.PIPE, cwd=ROOT) as proc:
        for oid in order:
            proc.stdin.write((oid+'\n').encode());proc.stdin.flush()
            h,kind,length=proc.stdout.readline().split()
            assert h.decode()==oid and kind==b'blob'
            data=proc.stdout.read(int(length));assert proc.stdout.read(1)==b'\n'
            digests[oid]=sha(data);blobs[oid]=data
        proc.stdin.close()
    base=web[next(rev for rev in web if rev.startswith('0fc2a07'))]
    n1=blobs[web[next(rev for rev in web if rev.startswith('213da4a'))]]
    pos=n1.rindex(b'</body>')
    for oid in list(web.values())[-9:]:
        assert blobs[oid].startswith(n1[:pos]) and blobs[oid].endswith(n1[pos:])
    assert len([p for p in snapshots[head] if p.startswith('PathLab-AI/')])==108
    info={'head':head, 'baseline':base,'patches':patches,'web':web,'snapshots':snapshots,'sha256':digests}
    with tarfile.open(target,'x:xz',preset=5,format=tarfile.USTAR_FORMAT) as t:
        def add(name,data):
            entry=tarfile.TarInfo(name); entry.size=len(data);t.addfile(entry,io.BytesIO(data))
        add('index.json',json.dumps(info,ensure_ascii=False,separators=(',',':')).encode())
        # Consecutive versions share ~7 MB of HTML; adjacent blocks fit the LZMA dictionary.
        for oid in [k for k in order if k not in web.values()] + list(web.values()):
            add('objects/'+oid,blobs[oid])
    print('History:',len(commits),len(web),len(blobs),target.stat().st_size,flush=True)
    return web, digests


def base_files(folder):
    cp(SRC/SITE,folder/SITE)
    for filename,pages in [(INTROPDF,12),(TECHPDF,30)]:
        f=N/Path(filename).name
        pdf=PdfReader(f, strict=True);assert len(pdf.pages)==pages and not pdf.is_encrypted
        assert f.read_bytes()==git('show',CONTENT+':国赛/'+f.name)
        if pages==30:
            for i,key in [(14,'意图控制策略'),(19,'架构设计与代码约束'),(24,'可复现性论证'),(30,SITE_HASH)]:
                assert key in ''.join(pdf.pages[i-1].extract_text().split())
        cp(f,folder/filename)
    cp(N/Path(VIDEO).name,folder/VIDEO)
    subs = N/'PathLab_AI_功能演示与AI协同_中文配音字幕版.srt'
    assert read(subs).count(' --> ')==132 and '00:06:55' in read(subs)
    cp(subs,folder/SRT)
    for f,h in PIN.items(): assert digest(folder/f)==h,f
    py=read(SRC/CODE/'独立复算.py')
    # The earlier helper still printed E066 layer sizes despite checking the correct E085 digest.
    assert "('journey',[(4126,5712)])" in py
    put(folder/CODE/'独立复算.py', py.replace("('journey',[(4126,5712)])","('journey',[(4126,5834)])").replace('only the input path differs.', 'E085 line ranges.'))
    cp(Path(__file__).with_name('restore.py'),folder/CODE/'还原源码.py')
    cp(ROOT/'PathLab-AI/.env.example',folder/CODE/'.env.example')
    assert all(k+'=\n' in read(folder/CODE/'.env.example') for k in ['AI_API_KEY','AI_ACCESS_TOKEN'])
    for n in ('verify_n2','check_interfaces','capture_stations'):
        # Keep the original tests, point at this edition, write only into its restored working copy.
        text=read(DOC/'src'/(n+'.cjs'))
        text=text.replace("assert.equal(doc,'D:\\\\竞赛\\\\国赛\\\\techdoc_20261219_r2');",'')
        text=text.replace("const root=realpathSync(resolve(folder,'../..'));","const root=folder;")
        text=text.replace('N2核心参赛材料-20261217/','').replace('../../PathLab-AI/node_modules/','PathLab-AI/node_modules/')
        text=text.replace("const cache=path.join(doc,'.cache')", "fs.mkdirSync(path.join(doc,'out'),{recursive:true});\nconst cache=path.join(doc,'.cache')")
        wait="await p.waitForSelector('[data-testid=primer-step-explanation]');"
        text=text.replace(wait,wait+"await p.waitForFunction(()=>document.querySelector('[data-testid=primer-step-explanation]').innerText.includes('(2,1) 比 (2,3) 先加入'));")
        assert 'D:' not in text and '20261217' not in text
        put(folder/CODE/'浏览器复测'/(n+'.cjs'),text)
    for name in ['independent.txt','interfaces.txt','behavior.txt','station-shots.json']:
        src=INTRO/'out'/{'behavior.txt':'verify_n2.txt','interfaces.txt':'check_interfaces.txt'}.get(name,name)
        if name=='independent.txt':
            # The original output includes a stale line range. Generate the current result with the verified helper.
            out=subprocess.check_output([sys.executable,'-B',folder/CODE/'独立复算.py']).decode('utf8').replace('\r\n','\n')
            assert 'PASS: 5 choices' in out and '147641' in out and '84432' in out
            put(folder/CODE/'复测记录'/name,out)
        else:
            assert SITE_HASH in read(src)
            cp(src,folder/CODE/'复测记录'/name)
    for p in (ROOT/'prompts/attachments').iterdir():
        if p.name in ['L298-2.png','L1019-2.png','L1019-5.png','L1269-2.png','L1422-2.png','n2-brief.txt']:
            assert p.read_bytes()==git('show',CONTENT+':prompts/attachments/'+p.name)
            cp(p,folder/EVID/'提问附件'/p.name)
    photos=SRC/PHOTOS
    assert {f.name for f in photos.glob('*.png')}=={f'{i}.png' for i in range(1,16)}
    assert len({digest(f) for f in photos.glob('*.png')})==15
    for i in range(1,16): cp(photos/f'{i}.png',folder/EVID/PHOTOS/f'{i}.png')
    shots=json.loads(read(INTRO/'out/station-shots.json'))
    assert len(shots['screenshots'])==9 and not shots['errors'] and shots['sourceSHA256']==SITE_HASH
    for x in shots['screenshots']:
        p=DOC/'assets/stations'/x['file'];assert digest(p)==x['sha256'];cp(p,folder/SHOTS/p.name)
    screens=json.loads(read(INTRO/'out/screens.json'));assert screens['html']==SITE_HASH
    for name in ['home','title','station','postcard','signed']:
        f=INTRO/'assets'/(name+'.png')
        if name!='signed':assert screens['images'][name]==digest(f)
        else:assert f.read_bytes()==git('show',CONTENT+':国赛/intro_20261219/assets/signed.png')
        cp(f,folder/SHOTS/f.name)
    for img in folder.rglob('*.png'):
        with Image.open(img) as im:im.load()
    newshots=''.join(f'<figure>{link_image(k+".png",v)}<figcaption>{v}</figcaption></figure>' for k,v in [('home','首页 · 八站路线'),('title','主标题 · 悬停反馈'),('station','八字导览 · 地图联动'),('postcard','实验明信片 · 最后一格'),('signed','正式证书样例 · 自动化测试，不代表真实学员成绩')])
    orig=read(SRC/PICTURES).replace('八站，九张实景','八站实景与学习结果').replace('第 7 站保留提交前后两张图。','2026-12-19 · 9 张分站截图与 5 张补充实景。第 7 站保留提交前后两张图。')
    put(folder/PICTURES,orig.replace('</main>','<section id="more"><h2>首页与学习结果</h2>'+newshots+'</section></main>'))
    print('Validated primary inputs, independent search, screenshots and photos',flush=True)


def link_image(src, label):
    return f'<a href="{src}"><img src="{src}" loading="lazy" alt="{ESC(label)}"></a>'

STYLE = '''
html{scroll-padding-top:20px}body{overflow-wrap:anywhere}h1{font-weight:800}.heroart{mask-image:linear-gradient(to right,transparent,#000 4%,#000 90%,transparent);aspect-ratio:1.4}.heroart img{width:189%;top:-18%;right:-1%;mask-image:linear-gradient(0deg,transparent 9%,black 16%,black 83%,transparent 89%)}
.hero h1 em{color:#9a5006}.hero h1{font-size:clamp(31px,3.4vw,54px);line-height:1.3}.front .hero{padding:32px 0 24px}.front .rail h2{font-size:23px}.article .topic{background:#eff2e9;border-radius:12px;padding:18px 22px;margin:18px 0}.topic p:last-child{margin-bottom:0}
.versions{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:28px}.edition{display:block;background:#e7eee6;border:1px solid #dbe3d6;border-radius:16px;padding:21px 26px}.edition:first-child{color:#fff;background:#104e40;border-color:#104e40}.edition b{display:block;font-size:21px;margin-bottom:3px}.edition:hover{text-decoration:none;box-shadow:0 4px 20px #1435291a;outline:2px solid #d5912a}.edition span{color:inherit;font-size:15px}
.group{margin:28px 0}.group>h2{font-size:25px}.available{color:#145849;font-weight:650}.caution{color:#894000;font-weight:650}.tablewrap{overflow-x:auto}td{vertical-align:top}td:first-child{font-family:Consolas,'Microsoft YaHei',sans-serif;font-size:14px}.mainlist td,.mainlist th{font-size:14px;padding:10px 9px}.mainlist tr:hover{background:#f3f2e9}.mainlist a,.check a,.nav a,figcaption a,.talk a,.article li a,.textlink{text-decoration:underline;text-underline-offset:3px;text-decoration-color:#90ada1}.muted{color:#596e65}.tag{font-size:12px;background:#f6e6c1;color:#72440d;border-radius:6px;padding:3px 8px;display:inline-block}.source{display:block;color:#546a61;font:12px/1.55 Consolas,monospace;word-break:break-all}.history summary{display:grid;grid-template-columns:94px 70px 1fr;column-gap:8px;font-size:14px}.history summary:before{content:none}.history .meta{font-size:13px}.history details:target,.article section:target{border-top:3px solid #d38c18}.history summary time{font-weight:400;color:#526960}.history summary b{font:600 14px/1.7 Consolas,monospace;color:#995208}.talk{font-size:15px;word-break:normal}.talk strong{display:block}.paper{max-width:1000px}.gallery{display:grid;grid-template-columns:1fr 1fr;gap:18px}.gallery figure{margin:0 0 12px}.gallery img{aspect-ratio:1.75;object-fit:contain;background:white}.gallery figcaption{margin:5px 0}.rail>.nav a,.links a{font-size:14px}.tiny{font-size:13px;line-height:1.6}.group .nav{margin-bottom:14px}.check .state{white-space:nowrap;font-weight:650}.check td:nth-child(2){width:23%}.check td:nth-child(3){width:23%}.article a:hover,.mainlist a:hover,.check a:hover{color:#864400}.rowlinks{display:flex;gap:10px;flex-wrap:wrap}.actions a:not(.btn){font-weight:650}.n2top{margin:1em 0;display:block}
@media(max-width:750px){.versions,.gallery{grid-template-columns:1fr}.heroart{aspect-ratio:1.47;margin-bottom:14px}.heroart img{width:179%}.history summary{grid-template-columns:1fr 1fr}.history summary span{grid-column:1/-1}.mainlist,.check{min-width:810px}.front .hero{padding:23px 0}.front .hero .actions{gap:16px}.brand{font-size:20px}.edition{padding:15px 18px}.front .rail h2{font-size:21px}.meta{font-size:12px}.article{margin:25px 0}.article h1{font-size:32px}.nav{gap:7px 15px}}
@media print{body{background:white;color:#172d2a}.heroart,footer,.actions,.nav,.versions{display:none}.wrap{width:100%}.hero{display:block!important;padding:0!important}h1,.hero h1{font-size:24px!important}h2{break-after:avoid}tr,.topic,figure{break-inside:avoid}table td,table th,.mainlist td,.mainlist th{font-size:10px;padding:4px}.tablewrap{overflow:visible}thead{display:table-header-group}a{color:inherit}.group{break-before:page}.group:first-of-type{break-before:auto}.group .mainlist{table-layout:fixed} .mainlist th:nth-child(4){width:32%} .mainlist th:nth-child(1){width:9%}}
'''


def page(title, label, content, depth=1):
    pre='../'*depth
    brand=read(SRC/HOME).split('<span class="brand">')[1].split('</span></span>')[0]+'</span>'
    back=pre+HOME if depth else '#top'
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>{title} · PathLab AI N2</title><link rel="stylesheet" href="{pre}{SHOTS}/阅读样式.css"></head>
<body id="top"><div class="wrap"><header><a href="{back}" class="brand">{brand}</a><span class="meta">{label}</span></header>
{content}
<footer><span>PathLab AI　/　N2　·　2026.12.19</span><span class="links"><a href="#top">回到页首 ↑</a><a href="{back}">材料首页</a><a href="{pre}README.md">复现指南</a><a href="{URL}" target="_blank" rel="noreferrer">GitHub 仓库 ↗</a></span></footer></div></body></html>'''


def redact(text):
    # Display only the author's message and the persisted, visible responses. No tool payloads.
    text=text.split('# My request:')[-1]
    text=re.sub(r'<oai-mem-citation>.*?</oai-mem-citation>', '', text, flags=re.S)
    text=re.sub(r'<image name=.*?</image>', '', text, flags=re.S)
    text=re.sub(r'!?(\[[^\]\n]+\])\((?:[CDE]:|file:/)[^\n)]*\)',r'\1',text)
    text=re.sub(r'(?i)(?:file:/+)?[CDE]:[\\/][^`\s）)\]，。；、]+', '〔本机路径〕',text)
    text=re.sub(r'(?i)codex-clipboard-[\da-f-]+\.png','〔附图〕',text)
    text=re.sub(r'(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}','〔邮箱略〕',text)
    text=re.sub(r'(?i)[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}', '〔编号略〕',text)
    text=re.sub(r':codex-annotation\{[^}]*\}|\ue200[^\ue201]*\ue201','',text)
    text=re.sub('::browser-complete\\{title="([^"]+)"\\}',r'〔界面状态：\1〕',text)
    return text.strip()


# IDs link different user corrections to their own response blocks; no duplicated quotations.
GROUPS=[
 ('offline','01　单文件离线课堂','用户要的是完整网页，首个交付只保存了网址。作者明确拒绝入口页后，AI 改为离线应用，并修正无障碍地标与本地文件检查。第一个文件不是成品。',
  '5e369b5 4b11729','10-17:local-html-entry standalone-html-correction'),
 ('assist','02　辅助复盘入口','作者先将复盘改为在本机整理事实、手动打开网页，再指出独立文件看不到入口。复查发现首页可用入口为 0；补常驻按钮后，专项检查 312/312。原回归首轮 312/316，修正外链激活时机后 316/316。两阶段分属不同会话，属同一功能沿革。',
  'd235a91 ce566d2 8c1e6c9','10-17:deepseek-integration deepseek-configuration-guide deepseek-web-alternative web-review-workbench;11-15:web-review-entry'),
 ('hover','03　标题导览与逐字反馈','先看作者指出逐字点击看不到图案，再看 AI 复查入场信号依赖，最后是作者澄清“移过去”才是预期。E084 修正触发可靠性；E085 改为鼠标移入、触摸按下。AI 复测十个字符各一种图案，未把模拟触屏当真机。',
  'aeb82bf 63c134a 4f96efe 0d55d33 9b3f500 210251f','12-19:n2-home-copy n2-home-motion n2-home-apply n2-title-clicks n2-check-open n2-click-repair n2-title-hover'),
 ('c1','N2 · 01　八站路线与站末确认','八站、工具图标、证书和反馈连续追加，前四次输入共用 L1012 的阶段答复。证书自动聚焦导致动效停止，由 AI 测试发现并缩小暂停条件。',
  '179a9f2 1cd2f7c fca3dad db20c8f 75e1864','12-15:n2-journey n2-tools n2-finale n2-optics'),
 ('c2','N2 · 02　预览证书与标题联动','预览不签发，移入标题只预览站点。站序显示为 0 和树随星光漂移均由 AI 自测发现。影片中的故障排查是复现，不是开发当天的用户报错录屏。',
  '1414b8f 8c80a50','12-15:n2-preview'),
 ('c3','N2 · 03　跳过不算完成','作者在 L1269 明确八站完成后才发证；L1281 对应处理方法，L1365 对应两条实际复测，L1415 是阶段答复。八站全跳仍为 0；跳过第 6 站则补齐后签发。',
  '9b35fd2','12-15:n2-skip'),
 ('theme','N2 · 04　日夜切换','主题入口不改变学习进度。此处是 12 月 15 日网站会话的最后一轮。', '0fc2a07','12-15:n2-home-theme'),
 ('engine','早期工程 · C01 / C02 / C03','C01：确定性 BFS、A* 与边界验证。C02：先预测再揭示，按事件回放。C03：改变一个条件后必须重跑；AI 发现复盘焦点越出视口并复测。L1926–3271 是一次连续开发，只收录一次，不能拆成三次作者报错。',
  '5c3eec6 5ade0e8 572e15d fd82d8f 3b2e9f3 f4a43ca','10-17:stage-2-bfs autonomous-iterations'),
 ('foundation','工程补充 · 规则、界面、存档与自由实验','按开发顺序保留基础规格、任务页面、存档恢复、动效和可编辑地图等实现轮次。',
  'd870a9f ca4aa7d 14a7881 16138c2 c51334d 39e51b2','10-17:stage-0 stage-1 evidence-correction-storage motion-interaction free-playground;11-15:ui-beginner'),
 ('n1','国赛前序 · N1 教学实验','从单格实验、开场、八站到实验明信片和加权反例。部分指令在阶段答复前连续追加。',
  '5755607 4eb192b 0a7ff5c a3085bb e888752 368bb0e 7e82c5e 213da4a','12-12:national-pc-lab pathlab-intro pathlab-all-stations pathlab-scope pathlab-finale;12-13:n1-learning n1-footer'),
 ('paper','材料制作 · 技术文档与介绍','需求澄清、重点章节和成稿核对。历史记录中的文件名和版本只代表当时，不作为本次交付入口。此组不计为核心功能。',
  '3af7fd3 f307580 e3f36b9 619161a f28e2d7 1a92788 3522aa7 3f535ed','12-15:n2-techdoc n2-techdoc-scope n2-techdoc-focus;12-16:n2-techdoc n2-station-guide;12-17:n2-core-review;12-19:astar-report astar-site-audit astar-site-scope n2-report-revision n2-report-language n2-report-clean-labels n2-report-name n2-intro-refresh'),
 ('media','材料制作 · 复现指南与视频','复现路线、搜索图表、录屏和配音的相关轮次。12 月 19 日核验的是配音字幕成片，早期视频不随包重复提交。',
  '9716d00 d3412e3 32e04c9 8e71e69 a6efec8 5de0e6c','12-17:n2-readme-packages;12-18:n2-readme-chart n2-readme-replay;12-19:n2-video-replace n2-video-agenda n2-video-ending n2-narration')]


def rounds(spec):
    for seq in spec.split(';'):
        date, files=seq.split(':')
        for name in files.split(): yield '2026-'+date+'-'+name


def dialogues(folder):
    saved,records,turns,finals,sections=set(),[],0,0,[]
    public=re.findall(r'\*\*[^*]+? · L(\d+)\*\*\n\n````text\n(.*?)\n````',read(ROOT/'prompts/README.md'),re.S)
    for ident,title,desc,keys,spec in GROUPS:
        logs='　'.join(link('../'+GIT+'#g'+k,k,'textlink') for k in keys.split())
        parts=[]
        for stem in rounds(spec):
            pref=ROOT/'prompts/sessions'/stem
            sid=re.search(r'Session ID: `([^`]+)`',read(pref.with_suffix('.md')))[1]
            rows=list(map(json.loads,read(pref.with_suffix('.jsonl')).splitlines()))
            assert rows[0]['role']=='user' and all(r['role']=='assistant' for r in rows[1:])
            assert all(a['sourceLine']<b['sourceLine'] for a,b in zip(rows,rows[1:]))
            turns+=1; fin=rows[-1]['phase'] in ('final_answer','final');finals+=fin
            blocks=[]
            for row in rows:
                num=row['sourceLine'];orig=row['text'];usr=row['role']=='user'
                assert (sid,num) not in saved and sha(orig.encode())==row['textSha256']
                saved.add((sid,num));txt=redact(orig); assert txt,stem
                if ident in ('c1','c2','c3','theme'):
                    records.append((str(num),txt))
                actor='作者提问' if usr else ('AI 阶段答复' if row['phase'].startswith('final') else 'AI 过程回复')
                date=datetime.fromisoformat(row['timestamp'].replace('Z','+00:00')).astimezone(timezone(timedelta(hours=8))).strftime('%Y-%m-%d %H:%M:%S')
                event='r'+str(turns)+'l'+str(num)
                blocks.append(f'<div id="{event}" class="talk role-{row["role"]}" data-source="{row["textSha256"]}" data-display="{sha(txt.encode())}"><strong>{actor}　·　L{num}　·　{date}</strong><span>{ESC(txt)}</span></div>')
            end='含阶段答复' if fin else '此轮未单列末答'
            parts.append(f'<details class="snap"><summary>{date[:10]}　L{rows[0]["sourceLine"]}–{rows[-1]["sourceLine"]}　·　{len(rows)} 条　·　{end}<br><small class="muted">{ESC(redact(rows[0]["text"])[:63])}</small></summary><p class="mini">快照 {stem}　·　源会话代号 {sha(sid.encode())[:8]}　·　UTC+8</p>{"".join(blocks)}</details>')
        sections.append(f'<section id="{ident}"><h2>{title}</h2><p>{desc}</p><div class="nav">Git　{logs}</div>{"".join(parts)}<a class="n2top" href="#index">回到证据索引 ↑</a></section>')
    assert len(records)==22 and records==public,[(a[0],a[1][:15]) for a,b in zip(records,public) if a!=b]
    print('Prompt turns / messages / final answers',turns,len(saved),finals,flush=True)
    captions=['学习平台需求','用户需求分析','学习闭环','候选格与代价','交互与技术实现','作品呈现','技术文档修改意见','技术文档交付说明','章节与核验','教学实验设计','项目说明与仓库','算法图与代码示例','八站互动优化','终章与地图回顾','页面与实验优化']
    gallery=''.join(f'<figure>{link_image(PHOTOS+"/"+str(i)+".png",v)}<figcaption>图 {i:02d}　{v}　·　{link(PHOTOS+"/"+str(i)+".png","查看原图")}</figcaption></figure>' for i,v in enumerate(captions,1))
    attachments=''.join(link('提问附件/'+f.name,f.name) for f in sorted((folder/EVID/'提问附件').iterdir()))
    nav=''.join(link('#'+i,t) for i,t in [('offline','① 离线交付'),('assist','② 辅助复盘'),('hover','③ 逐字交互'),('c1','八站路线'),('c2','预览与联动'),('c3','跳过与补学'),('theme','日夜切换'),('engine','C01–C03'),('foundation','工程补充'),('n1','N1 前序'),('paper','文档'),('media','视频'),('photos','15 张历史照片')])
    text=f'''<main class="article"><div class="mark">05　/　开发证据</div><h1>从提问到修正</h1>
<p class="lead">先看三次作者纠正，再核对 N2 的学习路线、预览和结业规则。每个短码都通向同一份 Git 日志。</p>
<div id="index" class="topic"><b>按功能定位</b><div class="nav">{nav}</div></div>
<p>收录 {turns} 次输入、{len(saved)} 条去重后的可见消息，其中 {finals} 次有阶段答复。来源为项目会话的可见文字快照，不是平台原生全量导出。按主题归类，组内按时间保留提问、追加意见和回复。L 是原会话行号；不同会话不共用行号。段前导读为整理说明，不是引语。</p>
<p class="mini">仅展示与作品、开发和成稿相关的轮次。去除附件包装、界面引用标记，遮蔽设备路径、邮箱和会话编号，保留原消息与展示文本的 SHA-256（各消息的 data-source / data-display）。没有单独答复的输入据实标出；未附的历史图片不由照片替代。测试均为 AI 操作，非作者真人验收。</p>
<p><b>12 月 15 日网站原对话：</b>7 次输入、15 条回复。按 L10 至 L1535 核对，共 22 条。下列资料是当时任务书的脱敏文本和已保存的 5 幅提问附图。</p><div class="nav">{attachments}</div>
<div class="actions"><button type="button" class="expand">展开全部消息</button><a href="#photos">直接看历史照片 ↓</a></div>
{''.join(sections)}<section id="photos"><h2>Prompt 历史照片 · 15 张</h2><p>作者提供的原始 PNG，按文件编号排列。部分展示方案或材料整理，不以图片数量代替功能链数量，亦不把复演当成原始录屏。点击可查看原尺寸。</p><div class="gallery">{gallery}</div></section></main>
<script>document.querySelector('.expand').onclick=function(){{const open=this.textContent.startsWith('展开');document.querySelectorAll('details').forEach(e=>e.open=open);this.textContent=open?'收起全部消息':'展开全部消息'}};</script>'''
    put(folder/PROMPT,page('Prompt 历史快照','05　/　对话与照片',text))
    return turns,len(saved),finals


def code_page(folder,commits,web,digests):
    ids=list(commits);end=ids[-1][:7];extra=len(ids)-ids.index(PUBLIC)-1
    stats=git('log','--root','--no-renames','--format=@%H','--shortstat','HEAD').decode()
    changes={x[:40]:x[40:].strip() for x in stats.split('@')[1:]}
    assert set(commits)==set(changes)
    groups={k:(id_,title) for id_,title,_,keys,_ in GROUPS for k in keys.split()}
    touched=git('log','--format=@@%H','--name-only','--no-renames','HEAD').decode().split('@@')[1:]
    modules={}
    for line in touched:
        item,*paths=line.strip().splitlines()
        parts=set()
        for name in filter(bool,paths):
            path=name.split('/')
            if path[0]=='PathLab-AI' and len(path)>2:parts.add('/'.join(path[:2]))
            elif len(path)>1:parts.add(path[0])
            else:parts.add('根目录')
        modules[item]='、'.join(sorted(parts))
    assert set(modules)==set(commits)
    public_check=json.loads(read(ROOT/'docs/evidence/n2-review-20261219-access.json'))['responses']
    assert public_check[0]['data']['visibility']=='public' and public_check[1]['data']['sha']==PUBLIC
    receipt=ESC(json.dumps(public_check,ensure_ascii=False,indent=2))
    tags=git('for-each-ref','--format=%(refname:short) %(objectname:short) %(objecttype) %(*objectname:short)','refs/tags').decode().strip().splitlines()
    tags=' · '.join(x.split()[0]+' '+x.split()[-1 if ' tag ' in x else 1] for x in tags)
    logs=[]
    for i,(oid,(parents,tree,author,date,ctime,body)) in enumerate(commits.items(),1):
        title,_,details=body.partition('\n')
        ref=link(URL+'/commit/'+oid,'GitHub 查看','textlink') if i<=133 else '<span class="tag">本地提交</span>'
        match=groups.get(oid[:7]);direct=''
        if match:direct=link('../'+PROMPT+'#'+match[0],'回看对话 · '+match[1],'textlink')
        logs.append(f'''<details id="g{oid[:7]}" class="commit" data-id="{oid}"><summary><time>{date[:10]}</time><b>{oid[:7]}</b><span>{ESC(title)}</span></summary>
<p class="mini">#{i:03d}　{author}　·　作者时间 {date}　·　提交时间 {ctime}　{ref}</p><p class="mini">涉及：{ESC(modules[oid])}　{direct}</p>
<pre>{ESC(details.strip())+chr(10) if details.strip() else ''}{ESC(changes[oid])}\ncommit  {oid}\nparent  {parents or '—'}\ntree    {tree}</pre></details>''')
    lineage=[]
    for k,(oid,blob) in enumerate(web.items()):
        name='工程 HTML' if k<9 else '界面增强' if k<11 else 'N1 改进' if k<20 else 'N2 初版'
        lineage.append(f'<tr><td>{k+1:02}</td><td>{name}</td><td>{link("#g"+oid[:7],oid[:7],"textlink")}</td><td><code class="source">{digests[blob]}</code></td></tr>')
    for k,((lbl,_,digest_value),key) in enumerate(zip(STEPS,['aeb82bf','4f96efe','0d55d33','9b3f500','210251f']),30):
        lineage.append(f'<tr><td>{k}</td><td>N2 · {lbl}</td><td>{link("#g"+key,key,"textlink")}</td><td><code class="source">{digest_value}</code></td></tr>')
    text=f'''<main class="article paper"><div class="mark">04　/　源码与演进</div><h1>从最早的规则到可运行的课堂</h1>
<p class="lead">参赛源码就是 <a class="textlink" href="../{SITE}">03 中的单文件网页</a>。用文本编辑器打开它，可同时查看算法、交互和资源。查旧版本时，再使用下面的源码档案。</p>
<div class="nav"><a href="#route">源码导读</a><a href="#archive">离线还原</a><a href="#web">34 个网页版本</a><a href="#log">{len(ids)} 次 Git 提交</a><a href="../{PROMPT}">对应对话</a></div>
<section id="remote"><h2>先确认查看的是哪个版本</h2><p><a class="textlink" href="{URL}">GitHub · ljqzs08/PathLab-AI</a>　2026-12-19 18:49（UTC+8）匿名读取为 Public，默认分支 main 当时为 <a href="#g32e04c9">32e04c9</a>。此包记录至 <b>{end}</b>，含其后的 {extra} 条本地记录。课程选用 E085，不是公开版同名文件。离线复核不依赖网站访问。</p><details><summary>匿名访问回执 · 仅保留仓库属性和主线提交号</summary><pre>{receipt}</pre></details></section>
<section id="route"><h2>如何读源码</h2><div class="tablewrap"><table><thead><tr><th>要核对的行为</th><th>在 HTML 中搜索</th><th>对应的原始记录</th></tr></thead><tbody>
<tr><td>相同输入，算法如何选格</td><td><code>runAstar · runBfs · selfCheck</code></td><td>C01　<a href="#g5c3eec6">5c3eec6</a> / <a href="#g5ade0e8">5ade0e8</a></td></tr>
<tr><td>先预测，再显示回放</td><td><code>prediction-feedback · pathlab.progress.v1</code></td><td>C02　<a href="#g572e15d">572e15d</a> / <a href="#gfd82d8f">fd82d8f</a></td></tr>
<tr><td>改一格，比较并复盘</td><td><code>lensRun · gateRun</code></td><td>C03 基础　<a href="#g3b2e9f3">3b2e9f3</a> / <a href="#gf4a43ca">f4a43ca</a></td></tr>
<tr><td>哪些站尚未完成</td><td><code>readJourney · pending · advance · award</code></td><td><a href="../{PROMPT}#c3">E065 · 跳过与补学</a></td></tr>
<tr><td>指针移入与地图联动</td><td><code>titleTrail · letterJourney · pointerenter</code></td><td><a href="../{PROMPT}#hover">E080–085 · 作者纠正</a></td></tr>
</tbody></table></div><p class="mini">前 3 行左侧是现版查找入口，右侧是原工程模块的起点，并非声称所有现版函数都在第一版实现。</p></section>
<section id="archive"><h2>不联网，核对本版是怎样形成的</h2>
<p>在当前版本目录运行。第一条用 Python 独立求解，不需要 Git；第二条需要 Git，检查每个源码对象，并在临时副本中依次应用 5 个网页补丁，逐次对照指纹，最后与 03 原件逐字节比较。</p>
<pre>python -B .\\04-源码与演进\\独立复算.py\npython -B .\\04-源码与演进\\还原源码.py</pre>
<p><a class="textlink" href="{ARCHIVE}">源码版本.tar.xz</a> 收录 <b>{len(commits)}</b> 个提交节点的源码清单及 <b>{len(digests)}</b> 份去重 Git 对象。范围：PathLab-AI 工程、工程测试所需 README 与两份固定数据、npm 包装脚本、网站版本及首页补丁。<a class="textlink" href="还原源码.py">还原脚本</a> 加 <code>--export HEAD</code> 可另存工程；改传如 <code>--export 213da4a</code> 可查看当时源码。不会写入原仓库。</p>
<p>不能用工程构建结果替代参赛页。仓库里的同名 HTML 是 E066；E081 先用预览文件名验证，E082 采用该网页补丁。各次变更都来自 Git，未把预览和应用重复算作两个版本。档案不含原始邮箱、无关聊天或工作区缓存，也不是重新制作的 Git 仓库。版本轨迹可复查，但不能单独证明每行代码的原创性。</p>
<div class="nav"><a href="独立复算.py">独立求解</a><a href=".env.example">环境变量模板</a><a href="复测记录/independent.txt">复算结果</a><a href="复测记录/behavior.txt">八站回归</a><a href="复测记录/interfaces.txt">交互与存档</a><a href="复测记录/station-shots.json">截图指纹</a></div></section>
<section id="web"><h2>网页版本 · 29 份 Git 原件与 5 次后续改动</h2><p>前 29 份均可按短码还原。九版 N2 文件在 N1 的结束标签前增加学习路线，前后原字节均保留。最后五行是逐次应用变更的结果；E085 对应技术文档第 30 页。</p>
<div class="tablewrap"><table class="mainlist"><thead><tr><th>次序</th><th>阶段</th><th>提交</th><th>网页 SHA-256</th></tr></thead><tbody>{''.join(lineage)}</tbody></table></div></section>
<section id="log" class="history"><h2>完整 Git 日志 · 从早到晚</h2><p>首个提交 <a class="textlink" href="#g30523e1">30523e1</a> 只有规则、任务书和留证工具等 8 项。之后才出现教学外壳、BFS、A*、回放和复盘。点击任一行查看涉及模块、正文、变更规模、父提交及完整哈希。能定位到原对话的关键提交附回看入口。历史正文中邮箱已遮蔽，保留实际署名；文档、测试和归档提交不计作功能开发。</p>
<p class="mini">本地标签：{ESC(tags)}</p><div class="actions"><button class="expand" type="button">展开全部提交</button><a href="#g{end}">跳到最新一条 ↓</a></div>
{''.join(logs)}</section></main><script>
function reveal(){{const d=document.getElementById(location.hash.slice(1));if(d&&d.matches('details')){{d.open=true;d.scrollIntoView()}}}}window.addEventListener('hashchange',reveal);reveal();
document.querySelector('.expand').onclick=function(){{const open=this.textContent.startsWith('展开');document.querySelectorAll('details').forEach(e=>e.open=open);this.textContent=open?'收起全部提交':'展开全部提交'}};</script>'''
    put(folder/GIT,page('源码与演进','04　/　离线版本档案',text))


def readme(which,commits):
    root=which is None
    eid=list(commits)[-1][:7]
    full=which!=TITLES[1]
    prefix=TITLES[0]+'/' if root else ''
    navigation=(f'[材料汇总与逐条核查]({OVERVIEW})　·　[带视频版]({TITLES[0]}/{HOME})　·　[不带视频版]({TITLES[1]}/{HOME})' if root else f'当前目录：**{which}**　·　[打开评审首页]({HOME})')
    if root: navigation+= '\n\n下文链接默认指向带视频版。运行命令前，先进入希望核查的版本目录，确认能看到 `03-离线体验` 与 `04-源码与演进`。'
    video=f'[观看演示]({prefix}{VIDEO})　·　[同步字幕]({prefix}{SRT})' if full else '当前目录不包含演示 MP4 和外置字幕；需要与单列视频一起提交。'
    direct=json.loads(read(ROOT/'PathLab-AI/package.json'))
    env='\n'.join(l for l in read(ROOT/'PathLab-AI/.env.example').splitlines() if l and not l.startswith('#'))
    def deps(kind): return '、'.join(f'`{name} {ver}`' for name,ver in direct[kind].items())
    return f'''# A*算法实验室 · PathLab AI N2｜带视频版与不带视频版

本套材料含 **带视频版** 和 **不带视频版**，二选一使用。第 2.3 条要求演示视频：**合并提交选带视频版**；仅在平台另收 MP4 时使用不带视频版，并另交同一成片。两版课程完全相同，保留第 4 站内嵌教学视频。

{navigation}

[打开离线作品]({prefix}{SITE})　·　[作品介绍 · 12 页]({prefix}{INTROPDF})　·　[技术文档 · 30 页]({prefix}{TECHPDF})　·　[八站实景]({prefix}{PICTURES})

## 1. 10 分钟复现：先体验，不装工程

将 ZIP **完整解压**到本机有读写权限的非系统盘短路径。用桌面 Edge 或 Chrome 打开 `03-离线体验` 中唯一的 HTML。允许 JavaScript；图片、课程运行时和教学短片均已内嵌，无需服务器、数据库、账号、网络或密钥。进度保存在当前浏览器本地，存储被禁用时刷新会丢失；不要用清理浏览器数据的方式重置他人的学习记录。可直接打开“8 站路线”选站。

| 时间 | 操作 | 应当观察到的结果 |
| --- | --- | --- |
| 0–2 分钟 | 第 1 站，点下一步并依次选择 S、G。先猜步数，再播放。 | 两条路线都走 8 步，BFS 展开 29 格，A* 展开 8 格。 |
| 2–5 分钟 | 第 7 站选“施工区绕行”与 BFS，在回放前预测并提交。 | 第 2 次有效选择为 (1,0)，入队序号 1。对照[提交前后]({prefix}{PICTURES}#s7)。 |
| 5–8 分钟 | 第 8 站选“绕路挑战”，先提交预测并固定对照，只擦掉顶行中间 (4,0) 的墙，再提交。 | 路线 20→8 步；BFS 展开 56→32 格，A* 展开 35→8 格。 |
| 8–10 分钟 | 对照作品介绍第 9 页的关门案例，比较估计权重 1 和 2。 | 展开 21→14 格，路线反而从 10 变为 12 步。少查不一定少走。 |

这是抽查路线，不是完整课程用时。预览证书不改变进度，跳过也不算完成。课程完成数不代表掌握程度。

## 2. 复算与来源核对

交付网页沿用 20261215 文件名，内容为 **2026-12-19 E085**，7,476,567 字节，SHA-256 为 `{SITE_HASH}`。可在文本编辑器中搜索 `runAstar`、`selfCheck`、`lensRun`、`readJourney`。浏览器不能正常打开时，请确认不是在压缩包中预览，且没有把 HTML 另存或转码。

在选定版本目录的 PowerShell 中执行；复算只需 Python 3.9+ 标准库（不要用 `-O`），还原还需 Git 命令行。两项都不需要联网。

```powershell
Get-FileHash -Algorithm SHA256 .\\03-离线体验\\*.html
python -B .\\04-源码与演进\\独立复算.py
python -B .\\04-源码与演进\\还原源码.py
```

预期分别出现 `PASS: 5 choices + 1 door + 2 races + weighted example` 和 `PASS: E066 + 5 HTML changes = E085, byte for byte`。第二项逐个校验源码对象，基于 12 月 15 日的网页应用 5 个真实网页变更。临时副本在当前版本目录中创建并自动清理。若不符，请重新解压并核对版本，不要修改期望值。

## 3. 选做：复查工程与浏览器回归

**无需先构建工程才能打开 N2。** 下列命令复查原始工程和技术文档第 27 页的三项浏览器测试。工程 HTML 不含全部 N2 增强层，不能用它覆盖 03 中的作品。请先核对脚本来源。下面流程面向 Windows、PowerShell 7、Git、Python、Node.js {direct['engines']['node']} 与 npm。自动化需要桌面 Edge。首次安装依赖需联网或已有本地 npm 缓存，不计入 10 分钟。

- 运行依赖：{deps('dependencies')}。
- 开发依赖：{deps('devDependencies')}。
- `PathLab-AI/package.json` 记录直接依赖，`package-lock.json` 固定传递依赖。`ci` 仅在新还原的工程中执行。脚本会把 npm 缓存和临时文件放入该副本。

```powershell
python -B .\\04-源码与演进\\还原源码.py --export HEAD
Copy-Item -LiteralPath .\\04-源码与演进\\浏览器复测 -Destination .\\复核工程-{eid} -Recurse
Set-Location .\\复核工程-{eid}
.\\scripts\\Invoke-ProjectNpm.ps1 ci
.\\scripts\\Invoke-ProjectNpm.ps1 run check
node .\\浏览器复测\\verify_n2.cjs
node .\\浏览器复测\\check_interfaces.cjs
node .\\浏览器复测\\capture_stations.cjs
```

复核目录已存在时导出会停止，换干净副本重试即可。`run check` 覆盖类型、静态检查和工程测试。验证器先检查内核 8/8，故意仅在内存中把开门预期从 4 改成 5 时应报 1 项不符，恢复后仍为 8/8。另查标题悬停、存档、补学和导出。脚本已按交付目录调整相对路径和截图等待条件；新截图写入复核工程，不覆盖 06。可只看[现有测试记录]({prefix}{GIT}#archive)。

### 环境变量模板（仅工程可选服务）

[.env.example]({prefix}{CODE}/.env.example) 默认关闭远程复盘。使用离线课堂或跑以上检查时**不需要填值**。如果单独调试服务端，在已还原工程下复制 `PathLab-AI/.env.example` 为 `PathLab-AI/.env.local`，默认保持关闭。`AI_ALLOWED_ORIGIN` 须与浏览器实际地址一致，超时单位为毫秒，请求上限按进程计。`AI_API_KEY` 和至少 32 字符的独立 `AI_ACCESS_TOKEN` 不得共用，均不随参赛包交付。不要上传 `.env.local`。

```dotenv
{env}
```

可选工程预览：在复核工程根目录运行 `.\\scripts\\Invoke-ProjectNpm.ps1 run dev`，打开 `http://127.0.0.1:3000`，用 Ctrl+C 停止。只有本人明确配置并授权后才启用外部服务；不影响离线复现。

## 4. 从作者要求到代码

- [GitHub 仓库]({URL})　·　[完整提交日志与可还原版本]({prefix}{GIT})。2026-12-19 匿名核对时远端为 `32e04c9`，记录至本地 `{eid}`（{len(commits)} 次提交）。网页以包内指纹为准。完整提交日志保留原提交号、父提交、时间、标题、正文和变更规模；不复制历史私人邮箱、原始会话库或整个 `.git`。
- [作者纠正离线交付]({prefix}{PROMPT}#offline)　·　[辅助复盘入口]({prefix}{PROMPT}#assist)　·　[标题联动与悬停]({prefix}{PROMPT}#hover)　·　[15 张原始照片]({prefix}{PROMPT}#photos)。工程 C01–C03 有共享的连续开发轮，未冒称三次独立报错。
- 技术文档第 14–18 页：意图与上下文；第 19–23 页：架构与代码约束；第 24–28 页：复现与验证。第 30 页可核对交付指纹。
- {video} 片长 07:00；04:00–06:56 为 AI 协同过程复现，含需求和方案对照、故障排查及 05:56 开始的[跳过与补学]({prefix}{PROMPT}#c3)案例。树木位移由 AI 自测发现，视频是复演。画面已有中文字幕，SRT 供检索，不必重复加载。
'''

SHOT_NAMES={'01-intro':'第 1 站 · 认识 A*','02-life':'第 2 站 · 生活导航','03-pictures':'第 3 站 · 图解距离','04-video':'第 4 站 · 视频课','05-primer':'第 5 站 · 候选排序','06-game':'第 6 站 · 闯关游戏','07-lab':'第 7 站 · 提交前','07-lab-feedback':'第 7 站 · 提交后','08-playground':'第 8 站 · 单格实验','home':'首页全景','title':'标题移入反馈','station':'地图站点联动','postcard':'实验明信片','signed':'测试证书界面'}


def edition_home(which,n,count):
    full=which==TITLES[0]
    tag='带视频版　/　完整材料' if full else '不带视频版　/　视频单列时使用'
    right=link(VIDEO,'观看 7 分钟演示') if full else link(TECHPDF,'阅读技术文档')
    cards=[(INTROPDF,'作品介绍','12 页 · 课程、交互与实验结果'),(TECHPDF,'技术文档','30 页 · 意图、架构与复现见第 14–28 页'),
           (SITE,'离线体验','浏览器直接打开，免安装、免登录'),(GIT,'源码与演进',f'{n} 次提交 · 34 个网页版本可核对'),
           (PROMPT,'开发证据',f'{count} 条可见消息 · 3 条作者纠正记录'),(PICTURES,'实际截图','八站实景、首页、明信片与测试证书')]
    if full: cards.append((VIDEO,'演示视频','07:00 · 1080p · 配音与中文字幕'))
    items=''.join(f'<a class="item" href="{src}"><span class="no">{i:02}</span><span><strong>{label}</strong><small>{sub}</small></span><i aria-hidden="true">↗</i></a>' for i,(src,label,sub) in enumerate(cards,1))
    clip=(link(VIDEO+'#t=240','04:00　协同复现')+'　'+link(VIDEO+'#t=356','05:56　补学复测')) if full else '本版不含独立演示片，按第 2.3 条须另附 MP4。'
    body=f'''<main class="front"><div class="hero"><div><div class="mark">PathLab AI　/　A* 算法实验室</div><h1>同样走 8 步，<br><em>为什么少查 21 格？</em></h1>
<p>在同一张地图上对比 BFS 和 A*。<br>先猜下一格，再回放算法的选择。</p><div class="actions">{link(SITE,'打开 N2 作品　→','btn gold')}{right}</div></div><div class="heroart"><img src="{SHOTS}/home.png" alt="作品首页的校园导航地图与向导"></div></div>
<div class="rail"><h2>参赛材料</h2><div class="nav">{link('README.md','10 分钟复现')}{link(PROMPT+'#photos','15 张 Prompt 照片')}{link(GIT+'#log','Git 日志')}</div></div><div class="grid tocmain">{items}</div>
<div class="note"><strong>允许跳关，为什么不能提前发证？</strong>　{link(PROMPT+'#c3','查看作者提问和 AI 复测 →','textlink')}<br>{clip}</div></main>'''
    return page('参赛材料',tag,body,0)


def checklist(commits,counts):
    n=len(commits);last=list(commits)[-1][:7];rounds_count,total,_=counts
    # Each atomic requirement has one authoritative target; multiple requirements may cite one PDF, video or README.
    rows=[
     ('2.1a','GitHub / Gitee 公开或可审阅',URL,'GitHub · main','匿名可读','2026-12-19 匿名访问返回 Public，main 为 32e04c9。本地至 '+last+'，后续记录随包，不把它们标为线上提交。'),
     ('2.1b','完整、细粒度的提交历史',GIT+'#log','Git 提交日志','已核对',f'{n} 个提交号、父提交、时间与变更说明。只有首个节点没有父提交。'),
     ('2.1c','首个提交不得囊括全部功能',GIT+'#g30523e1','首个提交 30523e1','已核对','8 项规则、方案和证据工具。BFS、A*、预测、回放及复盘在后续提交中分步落地。'),
     ('2.1d','对话或功能模块与提交的对应关系',GIT+'#route','源码与模块导读','分项列明','关键迭代可按模块、短码、原始提问交叉复核。测试、文档和证据归档也保留原名，未算作新的功能。不能据此断言每次提交都有单独一轮对话。'),
     ('2.1e','对话快照，或原始截图、录屏',PROMPT,'Prompt 历史快照','已收录',f'{rounds_count} 次输入，{total} 条可见消息，另有 15 张原图。源自可见消息快照，非平台全部聊天导出。'),
     ('2.1f','至少 3 个核心功能迭代的完整 Prompt 链',PROMPT+'#index','三条作者纠正记录','已列 3 条','按功能展示提问、建议、真实追问、改动和复验：单文件离线课堂、辅助复盘入口、标题交互。前两条为前序功能；N2 学习与补学记录另列。是否认定为核心由评审判断。'),
     ('2.1g','展示如何引导 AI 修复问题',PROMPT+'#hover','逐字交互 · E083–085','已核对','先报告逐字点击无反馈，AI 复查并解除入场依赖，作者再澄清为移入触发。与 AI 自测发现的树木漂移分开。'),
     ('2.2a','README 与十分钟极速复现','README.md','README §1','已提供','完整解压后双击作品；按第 1、7、8 站和加权案例核对预期。十分钟为抽查路线，不含安装工程环境。'),
     ('2.2b','完整的环境配置说明','README.md','README §2–3','已提供','浏览器离线体验、Python 独立复算、Git 源码还原、可选 Node 工程复测分开说明。'),
     ('2.2c','运行和开发依赖清单','README.md','README §3 · 依赖','已核对','4 项运行依赖、8 项开发依赖；工程包内保存 package.json 和锁文件。'),
     ('2.2d','环境变量模板',CODE+'/.env.example','.env.example','已核对','8 项配置，密钥和访问令牌为空。在线服务默认关闭，离线体验无需填写。'),
     ('2.3a','MP4，1080p，时长 5–8 分钟',VIDEO,'演示成片','已核对','07:00，1920 × 1080，30 帧/秒，H.264 + AAC。音画完整解码，12,600 帧。'),
     ('2.3b','演示作品主要功能',VIDEO+'#t=16','00:16 起 · 功能演示','已抽查','路线、课程、预测回放与一格实验。配音字幕版为本次唯一提交视频。'),
     ('2.3c','至少 2 分钟 AI 协同过程复现',VIDEO+'#t=240','04:00–06:56 · 协同复现','已抽查','约 2 分 56 秒，包含需求与方案、界面对照、问题排查。05:56 起展示提问、建议、代码和补学复测。按章节和画面抽查计，不把它当作开发当日原始录屏。'),
     ('2.3d','技术文档为 PDF，不超过 30 页',TECHPDF,'技术文档','已核对','恰好 30 页。12 页作品介绍独立提供，未并入技术文档。'),
     ('2.3e','意图控制：上下文与 Prompt 设计',TECHPDF+'#page=14','技术文档 · 14–18 页','已定位','目标、需求拆分、验收条件、作者反馈与变更追踪。'),
     ('2.3f','架构设计与 AI 代码约束',TECHPDF+'#page=19','技术文档 · 19–23 页','已定位','单文件结构、模块接口、状态管理、寻路内核和扩展边界。'),
     ('2.3g','可复现性论证',TECHPDF+'#page=24','技术文档 · 24–28 页','已定位','负对照、独立复算、交互回归与部署。附录第 30 页标记网页指纹。')]
    htmlrows=''
    for key,rule,path,label,status,how in rows:
        dest=path if path.startswith('https://') else TITLES[0]+'/'+path
        state='caution' if key in ('2.1a','2.1d','2.1f') else 'available'
        htmlrows+=f'<tr data-rule="{key}"><td>{key}</td><td>{rule}</td><td>{link(dest,label)}</td><td class="{state} state">{status}</td><td>{how}</td></tr>'
    return '<div class="tablewrap"><table class="check"><thead><tr><th>条款</th><th>要求</th><th>唯一主材料</th><th>核对结果</th><th>核对依据</th></tr></thead><tbody>'+htmlrows+'</tbody></table></div>'


def names():
    data={HOME:'本版评审入口','README.md':'十分钟复现指南',INTROPDF:'作品介绍（12 页）',TECHPDF:'技术文档（30 页）',SITE:'可运行网页及源码',GIT:'Git 全日志与网页版本索引',CODE+'/'+ARCHIVE:'工程与网站历史源码对象',CODE+'/还原源码.py':'离线还原与版本核验',CODE+'/独立复算.py':'算法独立复算',CODE+'/.env.example':'环境变量模板',PROMPT:'对话快照、纠正记录与照片索引',PICTURES:'八站实景导读',SHOTS+'/阅读样式.css':'导读页面共用样式',VIDEO:'功能演示与 AI 协同（07:00）',SRT:'同步字幕（132 条）'}
    for name,label in [('verify_n2','八站与签发回归'),('check_interfaces','标题、存档与导出复查'),('capture_stations','分站截图复采')]:data[CODE+'/浏览器复测/'+name+'.cjs']=label
    for name,label in [('behavior.txt','八站与签发测试记录'),('independent.txt','独立复算结果'),('interfaces.txt','交互与存档测试记录'),('station-shots.json','分站实景采集清单')]:data[CODE+'/复测记录/'+name]=label
    for name,label in [('n2-brief.txt','网站改造任务书（脱敏）'),('L298-2.png','工具按钮原图'),('L1019-2.png','证书预告原图'),('L1019-5.png','首页标题原图'),('L1269-2.png','待移除的提示条原图'),('L1422-2.png','模式切换位置原图')]:data[EVID+'/提问附件/'+name]=label
    for i in range(1,16):data[f'{EVID}/{PHOTOS}/{i}.png']=f'Prompt 历史照片 {i:02}'
    for k,v in SHOT_NAMES.items():data[f'{SHOTS}/{k}.png']=v
    return data


def overview(dst,commits,counts):
    full,light=(dst/n for n in TITLES);prefix=TITLES[0]+'/'
    rows='';numbers={};files=names()
    assert set(files)=={f.relative_to(full).as_posix() for f in full.rglob('*') if f.is_file()}
    grouped=sorted(files,key=lambda p:(p[:2] if '/' in p else '00',list(files).index(p)))
    for p in grouped:
        category=p.split('/')[0] if '/' in p else '00-阅读入口'
        no=category[:2];numbers[no]=numbers.get(no,0)+1
        version=('N2 · E085' if p==SITE else '2026-12-15' if '/提问附件/' in p else '2026-12-19')
        targets=[];signs=[]
        for source,title,short in [(full,TITLES[0],'带视频'),(light,TITLES[1],'不带视频')]:
            if not (source/p).is_file():
                assert no=='07';continue
            targets.append(link(title+'/'+p,short))
            value=digest(source/p)
            if not signs or value!=signs[0][1]:signs.append((short,value))
        fp=''.join(f'<span class="source">{n+" · " if len(signs)>1 else ""}{d}</span>' for n,d in signs)
        rows+=f'<tr data-file="{ESC(p)}"><td>{no}-{numbers[no]:02}</td><td>{files[p]}</td><td>{version}</td><td>{ESC(p)}<details><summary class="tiny">SHA-256</summary>{fp}</details></td><td>{category[3:]}</td><td><div class="rowlinks">{"".join(targets)}</div></td></tr>'
    intro=f'''<main class="front"><div class="hero"><div><div class="mark">国赛作品　/　N2　·　2026.12.19</div><h1>A* 算法实验室<br><em>参赛材料总览</em></h1><p>在校园地图上预测下一格，再用回放检验判断。<br>两版共享同一课堂，差别只在独立演示片及其字幕。</p><div class="actions">{link(prefix+SITE,'直接体验作品　→','btn gold')}{link(prefix+VIDEO,'观看演示　07:00')}</div></div><div class="heroart"><img src="{prefix}{SHOTS}/home.png" alt="作品界面的校园路线地图"></div></div>
<div class="versions">{link_edition(TITLES[0],'完整提交用，含 1080p 演示片和字幕。')}{link_edition(TITLES[1],'适合平台单收视频，须另外提交 MP4。')}</div>
<div class="rail"><h2>按提交要求核对</h2><div class="nav">{link('README.md','复现指南')}{link('#list','文件清单 ↓')}{link(prefix+PROMPT+'#photos','15 张照片')}{link(prefix+GIT+'#log','Git 日志')}</div></div>
<p class="mini">依据参赛者提供的 2.1–2.3 截图拆成 18 项。每行只指向一个主材料，同一份文档或视频可对应多条要求。下表默认打开带视频版。此核查不代表赛事平台已经收件。</p>
{checklist(commits,counts)}<section id="list" class="group"><div class="rail"><h2>材料汇总 · {len(files)} 个相对路径</h2><div class="nav"><a href="#top">回到版本选择 ↑</a></div></div><p>两版可分别取出独立使用。同一材料只登记一行，点最后一列打开对应版本。带视频版 {len(files)} 个文件，不带视频版 {len(files)-2} 个文件。总目录另有本汇总页及一份 README，不重复计作参赛材料。</p>
<p class="mini">日期标识材料的内容版本或此次整理日期。12 月 15 日的同名网页已于 12 月 19 日修订，以 E085 内容指纹为准。PDF 与 MP4 均取作者指定的 12 月 19 日文件。历史源码集中封装，不作为多个候选版本提交。</p>
<div class="tablewrap"><table class="mainlist"><thead><tr><th>材料编号</th><th>材料名称</th><th>版本号或修改日期</th><th>对应文件名</th><th>所属类别</th><th>打开版本</th></tr></thead><tbody>{rows}</tbody></table></div></section></main>'''
    text=page('材料汇总与提交核查','国赛　/　双版本材料包',intro,0)
    return text.replace('href="'+SHOTS+'/阅读样式.css"','href="'+prefix+SHOTS+'/阅读样式.css"').replace('href="#top">材料首页</a>','href="#list">文件清单</a>')


def link_edition(title,sub):
    return f'<a class="edition" href="{title}/{HOME}"><b>{title}　→</b><span>{sub}</span></a>'


def build(dest,zipfile):
    assert __debug__ and ROOT == Path(r'D:\竞赛') and git('rev-parse','--show-toplevel').decode().strip()==ROOT.as_posix()
    assert not dest.exists() and not zipfile.exists(), 'Refusing to overwrite an existing edition or ZIP'
    assert all(f.resolve().is_relative_to(ROOT) for f in (dest,zipfile,TMP))
    TMP.mkdir(exist_ok=True)
    for k in ['TMP','TEMP','TMPDIR']:os.environ[k]=str(TMP)
    commits=history()
    a,b=(dest/v for v in TITLES)
    base_files(a)
    put(a/SHOTS/'阅读样式.css',read(SRC/SHOTS/'阅读样式.css')+'\n'+STYLE+'''button.expand{font:600 14px/1.7 "Segoe UI","Microsoft YaHei",sans-serif;background:#165745;border:none;border-radius:8px;color:white;padding:10px 18px;cursor:pointer}button.expand:focus-visible{outline:3px solid #e39b22;outline-offset:4px}.mainlist details{border:0;padding:0}.mainlist details summary{padding:2px 0}.check{font-size:14px}.mainlist td:nth-child(4){width:34%}.history .tag{margin-top:3px}.mainlist td{font-variant-numeric:tabular-nums}.article .talk span{font-size:15px}''')
    counts=dialogues(a)
    web,digests=archive(a/CODE/ARCHIVE,commits)
    code_page(a,commits,web,digests)
    for src in a.rglob('*'):
        if src.is_file() and src.parent.name!='07-演示视频':cp(src,b/src.relative_to(a))
    for d in (a,b):
        put(d/HOME,edition_home(d.name,len(commits),counts[1]));put(d/'README.md',readme(d.name,commits))
    put(dest/'README.md',readme(None,commits));put(dest/OVERVIEW,overview(dest,commits,counts))
    zipfile.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(zipfile,'x') as z:
        for f in sorted(dest.rglob('*')):
            if f.is_file():
                comp=ZIP_STORED if f.suffix in ('.mp4','.xz','.pdf','.png') else ZIP_DEFLATED
                z.write(f,f.relative_to(dest.parent).as_posix(),compress_type=comp,compresslevel=6)
    print('ZIP',zipfile.name,zipfile.stat().st_size,digest(zipfile),flush=True)


if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--trial',action='store_true')
    trial=arg.parse_args().trial
    build(TMP/OUT.name if trial else OUT,TMP/ZIP.name if trial else ZIP)
