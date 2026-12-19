"""Verify the 12-page N2 introduction. Does not replace the package or the historical PDF."""
from pathlib import Path
from hashlib import sha256
import json,re,sys,io,contextlib,runpy
import pdfplumber
from lxml import html
from PIL import Image
from pypdf import PdfReader,PdfWriter
import pypdfium2 as pdfium
if not __debug__:raise SystemExit('Run with assertions enabled.')
r=Path(__file__).resolve().parent
assert r==Path(r'D:\竞赛\国赛\intro_20261219')
pkg=r.parent/'N2核心参赛材料-20261217'
web=next((pkg/'03-离线体验').glob('*.html'))
sha=lambda f:sha256(f.read_bytes()).hexdigest()
load=lambda f:json.loads((r/'out'/f).read_text('utf8'))
text=lambda v:''.join(v.split())
source=html.fromstring((r/'作品介绍.html').read_text('utf8'));pages=source.xpath('//section');assert len(pages)==12
site=web.read_text('utf8');shots=load('station-shots.json');screens=load('screens.json');layout=load('layout.json')
assert sha(web)==shots['sourceSHA256']==screens['html']=='57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f'
assert not any(x['errors'] for x in (shots,screens,layout))
assert len(layout['pages'])==12 and all(v['gap']>=8 and v['free']>=-1 and not v['overflow'] for v in layout['pages'])
assert 'PASS: offline journey' in (r/'out/verify_n2.txt').read_text('utf8')
assert 'PASS: title' in (r/'out/check_interfaces.txt').read_text('utf8')
assert 'PASS: 8 stations' in (r/'out/capture_stations.txt').read_text('utf8')
assert 'const copy=\'A* 路径学习实验室。\'' in site
print('AI verification / local N2',sha(web))
# This package script reads the same HTML and independently computes paths in Python.
# Keep its standard output in memory. Only its algorithm checks are used, not line-based size estimates.
class Capture(io.StringIO):
    def reconfigure(self,**kwargs): pass
log=Capture()
with contextlib.redirect_stdout(log):
    solver=runpy.run_path(str(pkg/'04-源码与演进/独立复算.py'))
assert 'PASS: 5 choices + 1 door + 2 races + weighted example' in log.getvalue()
assert list(solver['steps'])==['intro','life','pictures','video','primer','game','lab','playground']
for el,(key,steps),time in zip(pages[2].xpath('.//tbody/tr'),solver['steps'].items(),solver['minutes'],strict=True):
    assert text(el[2].text_content())==f'{len(steps)}步·{time}分钟'
boards=pages[8].xpath('.//div[@class="board"]/svg');assert len(boards)==2
for weight,svg in enumerate(boards,1):
    m=solver['data']['lens'];route,expanded,_=solver['search'](m,weight)
    xy=[tuple(map(int,k.split(',')))for k in svg.xpath('./polyline/@points')[0].split()]
    assert xy==[(20+40*x,20+40*y)for x,y in route]
    assert len(svg.xpath('./rect'))==49
    for rect in svg.xpath('./rect'):
        x,y=[(int(rect.get(c))-2)//40 for c in ['x','y']]
        expected='#425b54' if m['rows'][y][x]=='#' else '#d2e5dc' if (x,y) in expanded else '#fff'
        assert rect.get('fill')==expected,(x,y,weight)
    print('p.9 A* weight',weight,':',len(expanded),'expanded,',len(route)-1,'steps, all 49 cells and route vertices matched')
assert '作品介绍第 9 页' in (pkg/'README.md').read_text('utf8')
assert '01-作品介绍/PathLab-AI-N2-作品介绍.pdf' in (pkg/'00-打开最新参赛材料.html').read_text('utf8')
assert sha(r.parent/'作品介绍.pdf')=='365311647b777f7ab63ede8d59c24ba99fa6408d0921da0170e440bd75ee4706'
raw=r/'.cache/intro.pdf';original=PdfReader(raw,strict=True);assert len(original.pages)==12
writer=PdfWriter(clone_from=original);title='A*算法实验室_作品介绍_N220261219';assert source.xpath('//title/text()')==[title]
writer.add_metadata({'/Title':title,'/Subject':'面向初学者的交互式路径搜索教学网站','/Author':'PathLab AI','/Keywords':'A*算法实验室，作品介绍，路径搜索，交互教学'})
book=['《A*算法实验室》作品介绍','作品概览与目录','八站课程与学习入口','第 1 站 · 展开数与路径长度','第 2 至 4 站 · 从距离到代价','第 5 至 6 站 · 同分候选与路径构造','第 7 站 · 预测与回放','第 8 站 · 单格对照','进阶实验室 · 加权搜索反例','跳过、补学与结业','教学设计与 AI 协作','十分钟体验指南']
for k,v in enumerate(book):writer.add_outline_item(v,k,bold=k in (0,1,2,11))
stream=io.BytesIO();writer.write(stream);output=stream.getvalue();pdf=PdfReader(io.BytesIO(output),strict=True)
assert pdf.trailer['/Size']==max(pdf.xref[0])+1 and pdf.metadata.title==title and len(pdf.pages)==12
for idx in pdf.xref[0]:pdf.get_object(idx)
assert [pdf.get_destination_page_number(b)for b in pdf.outline]==list(range(12))
assert not re.search(rb'/URI\s*\(|/JavaScript\s*\(|/Launch\s*\(',output)
links=0;images=0;fonts=set();contents=[];targets={};crops=[]
for ix,(page,webpage) in enumerate(zip(pdf.pages,pages,strict=True),1):
    assert abs(float(page.mediabox.width)-595.28)<1 and abs(float(page.mediabox.height)-841.89)<1
    txt=page.extract_text();contents.append(txt);assert f'{ix:02}/12' in text(txt)
    assert text(webpage.xpath('.//h2')[0].text_content()) in text(txt),ix
    assert not re.search(r'[\ufffd□\0]',txt)
    for ref in page['/Resources']['/Font'].values():
        f=ref.get_object();fonts.add(f['/BaseFont']);assert '/ToUnicode' in f
        desc=(f['/DescendantFonts'][0].get_object()if '/DescendantFonts' in f else f)['/FontDescriptor']
        assert any(x in desc and desc[x].get_data()for x in ('/FontFile','/FontFile2','/FontFile3'))
    dests=[]
    for a in page.get('/Annots',[]):
        ann=a.get_object();assert ann['/Subtype']=='/Link' and '/A' not in ann
        dest=ann['/Dest'];n=pdf.get_destination_page_number(pdf.named_destinations[dest])+1
        assert dest==f'/p{n}' and 1<=n<=12;dests.append(n);links+=1
    targets[ix]=dests;assert sorted(dests)==sorted(int(t[2:]) for t in webpage.xpath('.//a/@href'))
    pictures=[u.image.convert('RGB') for u in page.images];refs=webpage.xpath('.//img');assert len(pictures)==len(refs)
    for tag in refs:
        asset=(r/tag.get('src')).resolve();assert asset.is_relative_to(r.parent)
        if asset.name[0].isdigit():assert sha(asset)==next(q['sha256']for q in shots['screenshots'] if q['file']==asset.name)
        elif asset.stem in screens['images']:assert sha(asset)==screens['images'][asset.stem]
        with Image.open(asset)as im: a=im.convert('RGB')
        matches=[b for b in pictures if b.width==a.width and a.tobytes().find(b.tobytes())>=0]
        assert len(matches)==1,(ix,asset.name)
        if matches[0].height!=a.height:crops.append(asset.name)
        images+=1
assert set(targets[2])=={1,*range(3,13)} and images==16 and links==75
assert sorted(crops)==['05-primer.png','06-game.png']
merged=text(''.join(contents));assert all(f'图{x:02d}' in merged for x in range(1,18))
assert [v.strip() for v in source.xpath('//figcaption/b/text()')]==[f'图 {x:02d}'for x in [1,2,3,4,5,6,7,8,9,10,11,*range(13,18)]]
for k in ('修订二版','离线单文件','E085','R2','2026年12月15日','国赛N2','第12–26页','再打开结业页','C:\\Users','D:\\竞赛'):assert k not in merged,k
for k in ('《A*算法实验室》','8站','29步','67分钟','f=g+h','20→8','56→32','35→8','展开21格','展开14格','7/8','8/8','10种图案','八站目录','任务工作台','无需再回第8站','十分钟体验指南'):assert k in merged,k
with pdfplumber.open(io.BytesIO(output)) as f:
    for p in f.pages:
        assert not any(c['text'].strip() and (c['x0']<-1 or c['x1']>p.width+1 or c['top']<-1 or c['bottom']>p.height+1) for c in p.chars)
        p.close()
# Verify that adding bookmarks did not change a pixel of the printed proof.
a,b=pdfium.PdfDocument(raw),pdfium.PdfDocument(output)
for ix in range(12):
    pg,copy=a[ix],b[ix];assert pg.render(scale=1.5).to_pil().tobytes()==copy.render(scale=1.5).to_pil().tobytes(),ix;pg.close();copy.close()
a.close();b.close()
print('PASS | 12 A4 pages, 12 bookmarks,',links,'internal links,',len(fonts),'embedded fonts, 17 numbered figures')
print('PASS |',images,'matching image sources, including two unmodified vertical crops; checked all page bounds and rendered pixels')
name='A＊算法实验室_作品介绍_N220261219.pdf';final=r.parent/name
if final.exists() and final.read_bytes()!=output:raise FileExistsError('Retain the prior validated PDF; inspect the new result separately.')
if not final.exists():final.write_bytes(output)
print('Validated:',name,final.stat().st_size,sha(final))
