"""Validate the offline introduction against E085, then save a bookmarked copy."""
from pathlib import Path
from hashlib import sha256
import contextlib, io, json, re, runpy
from lxml import html
from PIL import Image
import pdfplumber
from pypdf import PdfReader, PdfWriter

r=Path(__file__).resolve().parent
base=r.parents[3]
if not __debug__ or base!=Path(r'D:\竞赛'):raise RuntimeError('Expected the project root and active assertions')
sha=lambda p:sha256(p.read_bytes()).hexdigest()
text=lambda s:''.join(s.split())
source=html.fromstring((r/'作品介绍.html').read_text('utf8'))
pages=source.xpath('//section');assert len(pages)==14
layout=json.loads((r/'.cache/layout.json').read_text('utf8'))
assert not layout['errors'] and len(layout['pages'])==14
assert all(p['gap']>=8 and p['free']>=-1 and not p['overflow'] for p in layout['pages'])
assert sha(base/'国赛/作品介绍.pdf')=='c9fc6c353438a4f9e5b008f71b8ec03c45fe54f4eab0dd94eb64c68a2a64bd9c'
class Capture(io.StringIO):
    def reconfigure(self,**kwargs):pass
with contextlib.redirect_stdout(Capture()) as log:
    solver=runpy.run_path(str(base/'scripts/check-n2.py'))
assert 'PASS: 5 choices + 1 door + 2 races + weighted example' in log.getvalue()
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
gates=pages[11].xpath('.//div[@class="gatepair"]/div/svg');assert len(gates)==2
for opened,svg in enumerate(gates):
    m=solver['data']['cases']['main']
    route,expanded,_=solver['search'](m,1,opened)
    assert (len(route)-1,len(expanded))==[(8,9),(4,4)][opened]
    assert svg.xpath('./polyline/@points')==[' '.join(f'{x*42+21},{y*42+21}' for x,y in route)]
    assert len(svg.xpath('./rect'))==25
    for rect in svg.xpath('./rect'):
        x,y=[(int(rect.get(c))-2)//42 for c in ('x','y')]
        color=('#ffdfa0' if opened else '#945211') if [x,y]==m['gate'] else ('#415d55' if m['rows'][y][x]=='#' else '#fffdf8')
        assert rect.get('fill')==color
bars=pages[12].xpath('.//div[@class="testchart"]//tbody/tr')
assert [len(row.xpath('.//i')) for row in bars]==[8,8,8]
assert [row.xpath('.//i[@class="bad"]/text()') for row in bars]==[[],['×'],[]]
assert bars[1].xpath('.//i')[5].get('class')=='bad'
raw=r/'.cache/intro.pdf';original=PdfReader(raw,strict=True);assert len(original.pages)==14
writer=PdfWriter(clone_from=original);title=source.xpath('//title/text()')[0]
writer.add_metadata({'/Title':title,'/Subject':'面向初学者的交互式路径搜索教学网站','/Author':'PathLab AI','/Keywords':'A*算法实验室，路径搜索，教学实验，AI 辅助测试'})
book=['《A*算法实验室》作品介绍','作品亮点与目录','八站课程与学习入口','第 1 站 · 展开数与路径长度','第 2 至 4 站 · 从距离到代价','第 5 至 6 站 · 同分候选与路径构造','第 7 站 · 预测与回放','第 8 站 · 单格对照','进阶实验室 · 加权搜索反例','跳过、补学与结业','版本基础与改进','关键技术与开门实验','AI 辅助测试与复核','十分钟体验指南']
for k,v in enumerate(book):writer.add_outline_item(v,k,bold=k in (0,1,11,12,13))
stream=io.BytesIO();writer.write(stream);output=stream.getvalue();pdf=PdfReader(io.BytesIO(output),strict=True)
assert pdf.trailer['/Size']==max(pdf.xref[0])+1 and pdf.metadata.title==title and len(pdf.pages)==14
for idx in pdf.xref[0]:pdf.get_object(idx)
assert [pdf.get_destination_page_number(b)for b in pdf.outline]==list(range(14))
assert not re.search(rb'/URI\s*\(|/JavaScript\s*\(|/Launch\s*\(',output)
links=0;images=0;fonts=set();contents=[];targets={};crops=[]
for ix,(page,webpage) in enumerate(zip(pdf.pages,pages,strict=True),1):
    assert abs(float(page.mediabox.width)-595.28)<1 and abs(float(page.mediabox.height)-841.89)<1
    txt=page.extract_text();contents.append(txt);assert f'{ix:02}/14' in text(txt)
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
        assert dest==f'/p{n}' and 1<=n<=14;dests.append(n);links+=1
    targets[ix]=dests;assert sorted(dests)==sorted(int(t[2:]) for t in webpage.xpath('.//a/@href'))
    pictures=[u.image.convert('RGB') for u in page.images];refs=webpage.xpath('.//img');assert len(pictures)==len(refs)
    for tag in refs:
        asset=(r/tag.get('src')).resolve();assert asset.is_relative_to(r.parent)
        with Image.open(asset)as im: a=im.convert('RGB')
        matches=[b for b in pictures if b.width==a.width and a.tobytes().find(b.tobytes())>=0]
        assert len(matches)==1,(ix,asset.name)
        if matches[0].height!=a.height:crops.append(asset.name)
        images+=1
assert set(targets[2])=={1,*range(3,15)} and images==16 and links==85
assert sorted(crops)==['05-primer.png','06-game.png']
merged=text(''.join(contents));assert all(f'图{x:02d}' in merged for x in range(1,19))
assert [v.strip() for v in source.xpath('//figcaption/b/text()')]==[f'图 {x:02d}'for x in [1,2,3,4,5,6,7,8,9,10,11,*range(13,19)]]
for k in ('获奖','曾发表','是否发表','C:\\Users','D:\\竞赛'):assert k not in merged,k
for k in ('《A*算法实验室》','8站','29步','67分钟','f=g+h','20→8','56→32','35→8','展开21格','展开14格','7/8','8/8','10种不同图案','八站目录','任务工作台','无需再回第8站','十分钟体验指南','负对照','N1改进版','独立复算','AI测试技术','关键技术','自动化脚本','启用JavaScript','8项算法自检'):assert k in merged,k
with pdfplumber.open(io.BytesIO(output)) as f:
    for p in f.pages:
        assert not any(c['text'].strip() and (c['x0']<-1 or c['x1']>p.width+1 or c['top']<-1 or c['bottom']>p.height+1) for c in p.chars)
        p.close()
print('PASS | 14 A4 pages, 14 bookmarks,',links,'internal links,',len(fonts),'embedded fonts, 18 numbered figures')
print('PASS |',images,'matching image sources, two vertical crops; four route diagrams and page boundaries checked')
final=base/'output/pdf/A＊算法实验室_作品介绍_N220261226.pdf'
assert final.resolve()==final
final.parent.mkdir(exist_ok=True,parents=True)
if final.exists() and final.read_bytes()!=output:raise FileExistsError('Retain the prior validated PDF; inspect the new result separately.')
if not final.exists():final.write_bytes(output)
print('Validated:',final.name,final.stat().st_size,sha(final))
