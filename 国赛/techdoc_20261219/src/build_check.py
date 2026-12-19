"""Finish and inspect the locally printed edition. Run after node src/print.cjs."""
import hashlib,json,re,sys
from pathlib import Path
from lxml import html as H
from PIL import Image
from pypdf import PdfReader, PdfWriter
import pdfplumber
sys.stdout.reconfigure(encoding='utf-8')
if not __debug__:raise SystemExit('Run without -O to retain all validations.')
root=Path(__file__).resolve().parents[1]
assert root==Path(r'D:\竞赛\国赛\techdoc_20261219'); source=root/'src/doc.html'
site=next(root.parent.glob('*_N2_20261215.html'));site_sha=hashlib.sha256(site.read_bytes()).hexdigest()
assert site_sha=='c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad'
raw=root/'.cache/print.pdf'; final=root/'.cache/validated.pdf'
layout=json.loads((root/'out/layout.json').read_text('utf8'));assert len(layout['pages'])==30 and not layout['externalOrErrors']
assert not any(p['out'] or p['height']>1 or p['width']>1 for p in layout['pages'])
html=source.read_text('utf8');dom=H.fromstring(html);pages=dom.xpath('//section');assert len(pages)==30
assert len(dom.xpath('//main//figure'))==31 and len(dom.xpath('//main//table'))==19
assert len(dom.xpath('//figure[figcaption/small]'))==31
assert not re.search(r'(?:src=[\'"]|url\([\'"]?)https?://',html)
title='《A*算法实验室》';assert pages[0].xpath('.//h1')[0].text_content()==title
assert len(dom.xpath('//section[contains(@class," core ")]'))==15 and len(dom.xpath('//*[@class="chHero" or @class="hero"]'))==3
r=PdfReader(raw,strict=True);assert len(r.pages)==30
w=PdfWriter(clone_from=r)
w.add_metadata({'/Title':title,'/Subject':'A* 启发式路径搜索与交互教学系统技术文档','/Author':'PathLab AI','/Keywords':'A*算法实验室，路径搜索，BFS，交互式学习，意图控制，架构设计，可复现性'})
# Display the same hierarchy in the PDF outline as in the printed contents page.
w.add_outline_item(title,0,bold=True);w.add_outline_item('目录',1)
index={};sections=pages[1].xpath('.//div[contains(@class,"tocBlock")]')
for g in sections:
    links=g.xpath('./a');first=int(links[0].get('href')[2:]);name=g.xpath('h2')[0].text_content();parent=w.add_outline_item(name,first-1,bold=True)
    for a in links:
        n=int(a.get('href')[2:]);lead=a.xpath('i')[0].text_content();label=a.xpath('b')[0].text_content();assert int(a.xpath('span')[0].text_content())==n
        assert n not in index;index[n]=(lead,label)
        if len(links)>1:w.add_outline_item(lead+'　'+label,n-1,parent=parent)
assert list(index)==list(range(3,31))
with final.open('wb') as f:w.write(f)
pdf=PdfReader(final,strict=True);assert pdf.metadata.title==title and len(pdf.pages)==30
assert pdf.trailer['/Size']==max(pdf.xref[0])+1
assert not re.search(rb'/URI\s*\(|/JavaScript\s*\(|/Launch\s*\(',final.read_bytes())
fonts=set();texts=[];links=0;targets={}
def no_ws(s):return ''.join(s.split())
for n,p in enumerate(pdf.pages,1):
    assert abs(float(p.mediabox.width)-595.28)<1 and abs(float(p.mediabox.height)-841.89)<1
    rawtext=p.extract_text();assert rawtext==r.pages[n-1].extract_text()
    assert not re.search(r'[\u2e80-\u2fff\ufffd□\0]',rawtext),n
    text=no_ws(rawtext);texts.append(text)
    if n>1:assert 'A*算法实验室' in text and f'{n:02}/30' in text,(n,text[-60:])
    for v in p['/Resources']['/Font'].values():
        font=v.get_object();fonts.add(font['/BaseFont']);assert font['/Subtype'] in ('/Type0','/TrueType') and '/ToUnicode' in font
        desc=(font['/DescendantFonts'][0].get_object() if '/DescendantFonts' in font else font)['/FontDescriptor']
        assert any(k in desc and len(desc[k].get_data())>0 for k in ('/FontFile','/FontFile2','/FontFile3'))
    dests=[]
    for rec in p.get('/Annots',[]):
        ann=rec.get_object();assert ann['/Subtype']=='/Link' and '/A' not in ann
        d=ann['/Dest'];target=pdf.get_destination_page_number(pdf.named_destinations[d])+1;assert str(d)==f'/p{target}'
        dests.append(target);links+=1
    targets[n]=set(dests);assert targets[n]=={int(x.get('href')[2:]) for x in pages[n-1].xpath('.//a[@href]') if not(n==2 and x.get('href')=='#p2')},(n,targets[n])
assert targets[1]=={14,19,24} and targets[2].issuperset(range(3,31))
assert {1,14,19,24}<=targets[2] and all({1,2,14,19,24}<=targets[i]for i in range(3,31))
for n,(lead,label) in index.items():
    assert no_ws(label)+f'{n:02}' in texts[1],(n,label)
    assert (lead in texts[n-1] if n<30 else '参考文献与复核索引' in texts[n-1]),(n,lead)
    if 6<=n<=13:assert set(range(6,14))<=targets[n] and no_ws(label.split('：')[0]) in texts[n-1]
    elif n not in [29,30]:assert no_ws(label) in texts[n-1],(n,label)
def bookmarks(x):return [v for y in x for v in (bookmarks(y) if isinstance(y,list) else [y])]
book=bookmarks(pdf.outline);assert {pdf.get_destination_page_number(x)+1 for x in book}==set(range(1,31));assert book[0].title==title
visible=''.join(texts);assert title in texts[0] and visible.count('PathLabAI')==1
for term in ['国赛版','旧版','N1改进版','清流智检','先看哪里','读懂结果','你可以','本章三句话','？','上手指南','净增','行业领先','官方认证','真人测试通过']:
    assert term not in visible and term not in ' '.join(x.title for x in book),term
for key in ['f(n)=g(n)+h(n)','启发式','主要用途','学习意义','交互式学习优势','网站定位与功能结构','意图控制策略','Prompt','架构设计与代码约束','可复现性论证','创新总结与验证边界','同一张地图','课堂','29步','路径长度','实测','8/8','7/8','0/8','500字','PL-YYYYMMDD-XXXX','3分16秒','T←D←B←S','15★','9×7','0.23%','1.83%','2048×1448','9b35fd2','10.1109/TSSC.1968.300136','10.1145/960568.782998',site_sha]:assert key in visible,key
printed='\n'.join(p.extract_text() for p in pdf.pages)
assert re.findall(r'图\s*(\d-\d+)',printed)==[f'{i}-{j}' for i,total in enumerate([4,8,6,6,7],1)for j in range(1,total+1)]
assert re.findall(r'表\s*([\dA]-\d+)',printed)==[f'{i}-{j}' for i,total in zip('13456A',[2,4,5,4,2,2]) for j in range(1,total+1)]
for name,idxs in [('behavior.txt',[1,3,-5,-4,-2,-1]),('independent.txt',[-2,-1])]:
    lines=(root/'out'/name).read_text('utf8').splitlines()
    for i in idxs:assert no_ws(lines[i]) in texts[26],(name,i)
shots=json.loads((root.parent/'techdoc_20261216/out/station-shots.json').read_text('utf8'));assert shots['sourceSHA256']==site_sha and len(shots['screenshots'])==9
photos=0
for n in [3,*range(6,14),26]:
    pngs=pages[n-1].xpath('.//img');pictures=[a.image.convert('RGB')for a in pdf.pages[n-1].images];assert len(pngs)==len(pictures),(n,len(pngs),len(pictures))
    for asset in pngs:
        original=(source.parent/asset.get('src')).resolve();assert original.is_relative_to(root.parent.resolve())
        with Image.open(original) as im:
            ref=im.convert('RGB');assert any(i.size==ref.size and i.tobytes()==ref.tobytes()for i in pictures),(n,original.name)
        if 6<=n<=13:
            match=next(i for i in shots['screenshots']if i['file']==original.name);assert match['station']==n-5 and hashlib.sha256(original.read_bytes()).hexdigest()==match['sha256']
        photos+=1
assert photos==13
with pdfplumber.open(final) as f:
    for i,p in enumerate(f.pages,1):
        if i in [1,14,19,24]:assert any('YaHei-Bold' in ch['fontname'] and ch['size']>=(46 if i==1 else 25) for ch in p.chars),('title type size',i)
        assert not any(c['text'].strip() and (c['x0']<-1 or c['x1']>p.width+1 or c['top']<-1 or c['bottom']>p.height+1) for c in p.chars),i
        p.close()
# Keep the official delivery package and its signed-off checksum intact.
import shutil
release=root.parent/'A星算法实验室_技术文档_20261219.pdf'
if release.exists() and hashlib.sha256(release.read_bytes()).digest()!=hashlib.sha256(final.read_bytes()).digest():
    print('Review copy retained in .cache/validated.pdf; the existing named PDF was not replaced.')
else:
    shutil.copyfile(final,release)
    assert release.read_bytes()==final.read_bytes()
print('PASS |',title,'cover + metadata + outline; PathLab AI secondary label only')
print('PASS | 30 A4 portrait pages, 15 core pages, 28/28 TOC section destinations;',links,'internal links;',len(book),'bookmarks')
print('PASS | 31 numbered figures, 19 tables, 8 individual lessons, 13 pixel-matched screenshots including 9 station images')
print('PASS |',len(fonts),'embedded fonts; no out-of-page text, clipping, missing glyph indicators or external actions; no banned terms')
print('PASS | evidence excerpts matched; xref size',pdf.trailer['/Size'])
print('PDF',final.stat().st_size,'bytes; SHA-256',hashlib.sha256(final.read_bytes()).hexdigest())
