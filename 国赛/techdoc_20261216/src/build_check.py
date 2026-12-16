from pathlib import Path
import re, json, hashlib, sys
from pypdf import PdfReader,PdfWriter
from pypdf.generic import DecodedStreamObject
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[1]
raw=root/'.cache/print.pdf';pdf=root/'out/techdoc.pdf'
r=PdfReader(raw); w=PdfWriter(clone_from=r)
# SimSun has no separate bold face. Stroke its large headings in the same text
# operation as the fill. CSS synthetic strokes would give a second text layer.
for p in w.pages:
    names={k.encode() for k,v in p['/Resources']['/Font'].items() if str(v.get_object().get('/BaseFont','')).endswith('+SimSun')}
    def weight(m):
        if m[1] not in names or float(m[2])<18: return m[0]
        return b'q\n1 j '+('%.3f'%(.030*float(m[2]))).encode()+b' w\n'+m[0].replace(b' Tf\n',b' Tf\n2 Tr\n',1)+b'\nQ'
    stream=DecodedStreamObject();stream.set_data(re.sub(rb'BT\n(/F\d+) ([\d.]+) Tf\n.*?\nET',weight,p.get_contents().get_data(),flags=re.S));p.replace_contents(stream);p.compress_content_streams()
w.add_metadata({'/Title':'PathLab AI · 技术文档 · N2','/Subject':'意图控制策略、架构设计与可复现性论证','/Author':'PathLab AI','/Keywords':'A*, BFS, PathLab AI, N2, 旁路增强, 可复现性'})
with pdf.open('wb') as dest:w.write(dest)
result=PdfReader(pdf,strict=True);layout=json.loads((root/'out/layout.json').read_text(encoding='utf8'));pages=layout['pages'];assert len(pages)==len(result.pages)==30
assert not layout['externalOrErrors'] and all(q['width']<=1 and q['height']<=1 and not q['out'] and max(q['red'],q['blue'])<=2 for q in pages)
fulltext=[];texts=[];fonts=set();links=0;figures=[];tables=[];checkpages={2,3,4,12,18,23,27,28,29,30}
for i,p in enumerate(result.pages,1):
    assert abs(float(p.mediabox.width)-595.28)<1 and abs(float(p.mediabox.height)-841.89)<1
    s=p.extract_text();assert s==r.pages[i-1].extract_text(),f'text changed {i}'
    assert not re.search(r'[\u2e80-\u2fff\ufffd□\x00]',s),i
    fulltext.append(s);norm=''.join(s.split());texts.append(norm)
    assert i==1 or f'第{i}页/共30页' in norm,i
    figures.extend(re.findall(r'图\s*([0-9]-\d+)',s));tables.extend(re.findall(r'表\s*([AB0-9]-\d+)',s))
    for f in p['/Resources']['/Font'].values():
        x=f.get_object();fonts.add(str(x['/BaseFont']));assert x['/Subtype'] in ('/Type0','/TrueType') and '/ToUnicode' in x
        font=x['/DescendantFonts'][0].get_object() if '/DescendantFonts' in x else x
        d=font['/FontDescriptor']; assert any(k in d and len(d[k].get_data())>0 for k in ('/FontFile','/FontFile2','/FontFile3'))
    tar=[]
    for rec in p.get('/Annots',[]):
        annot=rec.get_object();dest=annot['/Dest'];assert '/A' not in annot and annot['/Subtype']=='/Link';links+=1
        num=result.get_destination_page_number(result.named_destinations[dest])+1; assert str(dest)==f'/p{num}';tar.append(num)
    if i>=2:assert {2,12,18,23}.issubset(tar) and 'PathLabAI·技术文档·N2' in norm,(i,tar)
    if i==1:assert set(tar)=={12,18,23},tar
    if i==2:assert set(tar)==checkpages|set(range(4,12))|{15,20,25},tar
    core_links={12:{15},15:{20},17:{18},21:{8},22:{23},23:{25},26:{15,20,27}}
    if i in core_links:assert core_links[i].issubset(tar),(i,tar)
    if i in checkpages-{2}:assert checkpages.issubset(tar),(i,tar)
    if 5<=i<=11:assert set(range(4,12)).issubset(tar),(i,tar)
assert result.trailer['/Size']==max(result.xref[0])+1
assert not re.search(rb'/URI\s*\(|/JavaScript\s*\(|/Launch\s*\(',pdf.read_bytes())
assert set(figures)=={f'{chapter}-{n+1}' for chapter,size in enumerate((2,11,5,5,4,4)) for n in range(size)}
assert set(tables)=={f'{chapter}-{n+1}' for chapter,size in zip('0123456AB',(1,1,3,4,3,2,1,1,3)) for n in range(size)}
assert len(figures)==31==sum(q['fig'] for q in pages) and len(tables)==19==sum(q['tbl'] for q in pages)
from PIL import Image
receipt=json.loads((root/'out/station-shots.json').read_text(encoding='utf8'))
assert receipt['sourceSHA256']=='c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad'
assert receipt['offline'] and not receipt['errors'] and receipt['actor']=='AI'
shots=receipt['screenshots']
assert len(shots)==len({f['sha256'] for f in shots})==9
for i,name in enumerate(['认识A*','生活里的A*','图解A*','视频课','互动入门课','闯关游戏','任务工作台','自由实验']):
    text=texts[3+i];assert name in text and '图1-'+str(i+4) in text and all(s in text for s in ['先看哪里','动手试试','读懂结果','记住这一点']),name
    records=[a for a in shots if a['station']==i+1]
    images=[a.image.convert('RGB') for a in result.pages[3+i].images]
    assert len(records)==len(images)==(2 if i==6 else 1)
    for shot in records:
        f=root/'assets/stations'/shot['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==shot['sha256']
        with Image.open(f) as im:
            rgb=im.convert('RGB');assert any(rgb.size==p.size and rgb.tobytes()==p.tobytes() for p in images),f.name
    assert f'第{i+1}站第{records[0]["step"]}步' in text
for i,title in [(3,'一页看懂'),(4,'八站实景导览'),(12,'意图控制策略'),(18,'架构设计与代码约束'),(23,'可复现性论证'),(27,'创新设计与体验证据'),(28,'结论与验证边界'),(29,'白话术语表'),(30,'文件、命令与提交索引'),(25,'十分钟复核路径')]:
    assert title+f'{i:02}' in texts[1],(i,title)
    assert title in texts[i-1],(i,title)
html=(root/'src/doc.html').read_text('utf8');assert html.count('<figure class="station">')==8 and html.count('class="key"')==1
assert html.split('<div class="key">')[1].split('</div></div></div>')[0].count('class="ico"')==12
assert not re.search(r'(src=[\'\"]|url\([\'\"]?)https?://',html)
assert html.count('class="pathbar"')==9 and html.count('<small>来源：')>=31
plain='\n'.join(fulltext); norm=''.join(texts)
# A single N2 product: check the rendered text, clean source, document properties and bookmarks.
BANNED=[r'(?<![A-Za-z0-9])N1(?![0-9])',r'改进版',r'旧',r'新版',r'上一版',r'历史版本',r'此前版本',r'原站',r'原版',r'老版本',r'净增',r'逐字节',r'前缀断言',r'前缀比较',r'基线',r'改造前',r'改造后',r'还原\s*N1',r'版本对比',r'版本对照',r'更新前',r'更新后',r'国赛',r'候选版',r'7,?328,?926',r'11b001b6',r'\+136,?618',r'原代码',r'初版',r'升级版',r'真人测试通过',r'官方认证',r'从零重写',r'引入ReactBits组件']
def bookmarks(doc):return ' '.join(bookmarks(e) if isinstance(e,list) else e.title for e in doc)
all_sources=[plain,norm,html,str(result.metadata),bookmarks(result.outline)]
hits=[(i,pattern)for i,s in enumerate(all_sources) for pattern in BANNED if re.search(pattern,s,re.I)];print('banned hits:',len(hits));assert not hits,hits
# The brief simultaneously excludes a version-delta word and requests it in the quiz.
# State the quiz calculation instead, with the pre- and post-test inputs explicit.
kw={'意图控制':30,'可复现':15,'旁路增强':4,'SHA-256':8,'pathlab.journey.v1':4,'跳过':4,'我学完了':2,'AI执行':4,'非真人':2,'前测':2,'后测':2,'答对题数变化':1}
for k in ['R0','R5','8步','f=6','h=5','f=10/7/12/9','3分16秒','T←D←B←S','15★','9×7','一层一层抵达','施工区绕行','封锁东门，重新规划','调度员复盘','299','70','37','21','14','12','五级翻译','PL-YYYYMMDD-XXXX','gateRun','check_n2.py','verify_n2.cjs','13节','0.23%','1.83%','未实测']:
    assert k in norm,k
counts={k:norm.count(k) for k in kw};assert all(counts[k]>=v for k,v in kw.items()),counts
assert 'c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad' in texts[29] and 'bfed950366336d5858532162b2c0e81ad611f8038bf6254261ff7f1253482365' in texts[29]
assert all(phrase in texts[17] for phrase in ('React19.3.1','Next.js','Node.js','Python','Playwright','原生JavaScript','不需要启动Next.js服务'))
assert all(word in texts[23] for word in ['(0,4)','(4,4)','第8次选择'])
assert 'lens first split 8 g+h picks (0, 4) g+2h picks (4, 4)' in (root/'src/facts-check.txt').read_text('utf8')
assert html.count('class="page core ')==15 and html.count('class="chHero"')==3
assert 'gate control: expected 5, computed 4; mismatch detected 1/8' in (root/'out/verify_n2.txt').read_text('utf8')
assert 'exit 0' in (root/'out/verify_n2.txt').read_text('utf8')
for log,lines in [('out/verify_n2.txt',[1,3,-5,-4,-2,-1]),('src/facts-check.txt',[-1,-2])]:
    lines_read=(root/log).read_text(encoding='utf8').splitlines()
    for idx in lines:assert ''.join(lines_read[idx].split()) in texts[24],log
import pdfplumber
with pdfplumber.open(pdf) as doc:
    for i,page in enumerate(doc.pages,1):
        if i in (12,18,23):
            assert any('YaHei-Bold' in ch['fontname'] and ch['size']>=25 for ch in page.chars),('chapter headline',i)
        outside=[c for c in page.chars if c['text'].strip() and (c['x0']<-1 or c['x1']>page.width+1 or c['top']<-1 or c['bottom']>page.height+1)]
        assert len(outside)==0,(i,len(outside))
        page.close()
print('PASS | 30 A4 pages; 29 correct N2 running headers; TOC 10/10;',links,'validated internal links')
print('PASS | overflow or off-page text: 0; external requests: 0; emphasis within limits')
print('PASS |',len(fonts),'embedded Type0 font subsets with Unicode; searchable PDF text retained')
print('PASS | 31 figures, 19 tables, 8 full station pages; 9 pixel-identical screenshots, 12 icons, 9 chapter paths; keywords:',counts)
print('PASS | cover shortcuts, 15 highlighted core pages, 3 large headings, runtime roles and negative control')
print('PDF',pdf.stat().st_size,'bytes; SHA-256',hashlib.sha256(pdf.read_bytes()).hexdigest())
