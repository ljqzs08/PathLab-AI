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
w.add_metadata({'/Title':'PathLab AI 国赛版 N2｜技术文档','/Subject':'意图控制策略、架构设计与可复现性论证','/Author':'PathLab AI','/Keywords':'A*, BFS, PathLab AI, N2, 旁路增强, 可复现性'})
with pdf.open('wb') as dest:w.write(dest)
result=PdfReader(pdf,strict=True);layout=json.loads((root/'out/layout.json').read_text(encoding='utf8'));pages=layout['pages'];assert len(pages)==len(result.pages)==28
assert not layout['externalOrErrors'] and all(q['width']<=1 and q['height']<=1 and not q['out'] and max(q['red'],q['blue'])<=2 for q in pages)
texts=[];fonts=set();links=0;figures=[];tables=[];checkpages={2,3,4,5,10,15,19,21,22,26,27}
for i,p in enumerate(result.pages,1):
    assert abs(float(p.mediabox.width)-595.28)<1 and abs(float(p.mediabox.height)-841.89)<1
    s=p.extract_text();assert s==r.pages[i-1].extract_text(),f'text changed {i}'
    assert not re.search(r'[\u2e80-\u2fff\ufffd□\x00]',s),i
    norm=''.join(s.split());texts.append(norm)
    assert i==1 or f'第{i}页/共28页' in norm,i
    figures.extend(re.findall(r'图\s*([0-9]-\d+)',s));tables.extend(re.findall(r'表\s*([AB0-9]-\d+)',s))
    for f in p['/Resources']['/Font'].values():
        x=f.get_object();fonts.add(str(x['/BaseFont']));assert x['/Subtype'] in ('/Type0','/TrueType') and '/ToUnicode' in x
        font=x['/DescendantFonts'][0].get_object() if '/DescendantFonts' in x else x
        d=font['/FontDescriptor']; assert any(k in d and len(d[k].get_data())>0 for k in ('/FontFile','/FontFile2','/FontFile3'))
    tar=[]
    for rec in p.get('/Annots',[]):
        annot=rec.get_object();dest=annot['/Dest'];assert '/A' not in annot and annot['/Subtype']=='/Link';links+=1
        num=result.get_destination_page_number(result.named_destinations[dest])+1; assert str(dest)==f'/p{num}';tar.append(num)
    if i>1:assert {2,5,10,15}.issubset(tar),(i,tar)
    if i==2:assert set(tar)==checkpages
assert len(set(figures))==sum(p['fig'] for p in pages)>=22
assert len(set(tables))==sum(p['tbl'] for p in pages)>=10
for i,name in enumerate(['认识A*','生活里的A*','图解A*','视频课','互动入门课','闯关游戏','任务工作台','自由实验']):
    text=texts[21+i//2];assert name in text and '图1-'+str(i+4) in text and all(text.count(s)>=2 for s in ['学什么','怎么学','看这个数','学完得到'])
alltext=''.join(texts);kw={'意图控制':30,'可复现':12,'旁路':6,'SHA-256':8,'pathlab.journey.v1':4,'跳过':4,'我学完了':2,'AI执行':3,'非真人':2}
for chunk in ['8步','f=6','h=5','f=10/7/12/9','3分16秒','T←D←B←S','前测','后测','净增','15★','9×7','0fc2a07','299','70','少检查7格','本地不判自由文本对错']:assert chunk in alltext,chunk
counts={k:alltext.count(k) for k in kw};assert all(counts[k]>=n for k,n in kw.items()),counts
for filename in ['PathLab_AI_v4_国赛版_N1_改进版_20261208.html','PathLab_AI_v4_国赛版_N2_20261215.html','../scripts/verify-national-journey.mjs']:
    sh=hashlib.sha256((root.parent/filename).read_bytes()).hexdigest();assert sh in texts[26],filename
html=(root/'src/doc.html').read_text('utf8');assert html.count('<figure class="station">')==8 and html.count('class="key"')==1
assert html.split('<div class="key">')[1].split('</div></div></div>')[0].count('class="ico"')==12
assert not re.search(r'(src=[\'\"]|url\([\'\"]?)https?://',html)
print('PASS 1 | 28/28 A4 portrait; correct folios; TOC 10/10;',links,'internal link targets; 8/8 station cards')
print('PASS 2 | 28/28 pages: no content overflow, no external requests or page errors, emphasis <=2 per colour/page')
print('PASS 3 |',len(fonts),'embedded Type0 subsets, all mapped, no missing/replacement glyphs; text retained')
print('PASS 4 |',len(figures),'unique numbered figures;',len(tables),'numbered tables; 12 icons; keyword checks:',counts)
print('PDF',pdf.stat().st_size,'bytes; SHA-256',hashlib.sha256(pdf.read_bytes()).hexdigest());print('fonts:',', '.join(sorted(fonts)))
