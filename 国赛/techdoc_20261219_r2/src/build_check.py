"""Finalize the two locally printed E085 reports and check their evidence. Run after print.cjs."""
from pathlib import Path
import hashlib, json, re, sys
from lxml import html
from pypdf import PdfReader, PdfWriter
from PIL import Image
import pdfplumber
if not __debug__:
    raise SystemExit('Keep assertions enabled.')
root=Path(__file__).resolve().parents[1]
assert root==Path(r'D:\竞赛\国赛\techdoc_20261219_r2')
site=root.parent/'N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html'
repo=root.parent/site.name
fingerprint=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
sha=fingerprint(site)
assert sha=='57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f'
assert fingerprint(repo)=='c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad'
assert fingerprint(root.parent/'A星算法实验室_技术文档_20261219.pdf')=='c02a98a6129df1b37ef5e0c4c4a13927035be596f1a0da3667d83eb5abb43b66'
a,b=repo.read_bytes(),site.read_bytes();marker=b'<style id="pl-journey-style">'
assert a.split(marker)[0]==b.split(marker)[0] and a.rsplit(b'</script>',1)[1]==b.rsplit(b'</script>',1)[1]
assert b.index(marker)==7328910 and (len(a),len(b))==(7465544,7476567)
for src,passed in [('interfaces','PASS: title'),('behavior','PASS: offline journey'),('independent','PASS: 5 choices')]:
    log=(root/f'out/{src}.txt').read_text(encoding='utf-8-sig');assert sha in log and passed in log
shots=json.loads((root/'out/station-shots.json').read_text('utf8'))
assert shots['sourceSHA256']==sha and len(shots['screenshots'])==9 and not shots['errors']
for shot in shots['screenshots']:
    f=root/'assets/stations'/shot['file'];assert fingerprint(f)==shot['sha256']
    assert f.read_bytes()==(root.parent/'techdoc_20261216/assets/stations'/shot['file']).read_bytes()

def flat(outline):return [v for e in outline for v in (flat(e) if isinstance(e,list) else [e])]
def compact(s):return ''.join(s.split())

def finish(stem,title,n,filename):
    markup=(root/f'src/{stem}.html').read_text('utf8');dom=html.fromstring(markup);pages=dom.xpath('//section');assert len(pages)==n
    layout=json.loads((root/f'out/{stem}-layout.json').read_text('utf8'))
    assert len(layout['pages'])==n and not layout['externalOrErrors']
    assert not any(v['out'] or v['height']>1 or v['width']>1 for v in layout['pages'])
    assert not dom.xpath('//script') and not re.search(r'(?:src=[\'"]|url\([\'"]?)https?://',markup)
    raw=root/f'.cache/{stem}.pdf';doc=PdfReader(raw,strict=True);assert len(doc.pages)==n
    out=PdfWriter(clone_from=doc);out.add_metadata({'/Title':title,'/Author':'PathLab AI','/Subject':'A* 路径学习实验室 | N2' if stem=='doc' else 'A* 路径学习实验室 | N2 · E085 | 2026-12-19','/Keywords':'A*算法实验室，路径搜索，交互教学，BFS，学习路线，可复现性'})
    if stem=='doc':
        out.add_outline_item('《A*算法实验室》项目技术文档',0,bold=True);out.add_outline_item('目录',1)
        for block in pages[1].xpath('.//div[starts-with(@class,"tocBlock")]'):
            links=block.xpath('./a');ix=int(links[0].get('href')[2:]);name=block.find('h2').text_content();parent=out.add_outline_item(name,ix-1,bold=True)
            for k in links:
                idx=int(k.get('href')[2:]);assert idx==int(k.find('span').text)
                if len(links)>1:out.add_outline_item(k.find('i').text+'　'+k.find('b').text,idx-1,parent=parent)
    else:
        for i,p in enumerate(pages):out.add_outline_item(p.xpath('.//h1')[0].text_content(),i,bold=True)
    final=root/'.cache'/filename
    with final.open('wb') as f:out.write(f)
    reader=PdfReader(final,strict=True);assert len(reader.pages)==n and reader.metadata.title==title
    marks=flat(reader.outline);assert {reader.get_destination_page_number(x)+1 for x in marks}==set(range(1,n+1))
    assert not re.search(rb'/URI\s*\(|/JavaScript\s*\(|/Launch\s*\(',final.read_bytes())
    links=0;fonts=set();images=0;alltext=[];refs={}
    for j,(page,source) in enumerate(zip(reader.pages,pages),1):
        assert abs(float(page.mediabox.width)-595.28)<1 and abs(float(page.mediabox.height)-841.89)<1
        printed=page.extract_text();assert printed==doc.pages[j-1].extract_text();t=compact(printed);alltext.append(printed)
        assert not re.search(r'[\u2e80-\u2fff\ufffd□\0]',printed),j
        if j>1 or stem=='review':assert 'A*算法实验室' in t and f'{j:02}/{n:02}' in t,(stem,j,t[-55:])
        assert compact(source.xpath('.//h1')[0].text_content()) in t,(stem,j)
        for val in page['/Resources']['/Font'].values():
            font=val.get_object();fonts.add(font['/BaseFont']);assert '/ToUnicode' in font
            desc=(font['/DescendantFonts'][0].get_object() if '/DescendantFonts' in font else font)['/FontDescriptor']
            assert any(k in desc and len(desc[k].get_data())>0 for k in ('/FontFile','/FontFile2','/FontFile3'))
        targets=set()
        for ref in page.get('/Annots',[]):
            ann=ref.get_object();assert ann['/Subtype']=='/Link' and '/A' not in ann
            d=ann['/Dest'];target=reader.get_destination_page_number(reader.named_destinations[d])+1
            assert str(d)==f'/p{target}' and 1<=target<=n
            links+=1;targets.add(target)
        refs[j]=targets
        expected={int(v.get('href')[2:])for v in source.xpath('.//a[@href]')};assert expected-{j}<=targets<=expected,(stem,j,expected,targets)
        assets=source.xpath('./main//img');
        if assets:
            pics=[i.image.convert('RGB')for i in page.images];assert len(assets)==len(pics),(stem,j,len(pics))
            for el in assets:
                f=(root/'src'/el.get('src')).resolve();assert f.is_relative_to(root/'assets')
                with Image.open(f) as im:
                    v=im.convert('RGB');assert any(i.size==v.size and i.tobytes()==v.tobytes()for i in pics),(stem,j,f.name)
                images+=1
    cat='\n'.join(alltext);visible=compact(cat)
    assert not any(a in visible for a in ['清流智检','YOLO','C:\\Users','D:\\竞赛','真人测试通过','待补写','Loremipsum','TODO:'])
    if stem=='doc':
        assert '离线单文件' not in visible and '修订二版' not in visible and '2026年12月19日' not in compact(alltext[0])
        assert 'E085' not in alltext[0]+alltext[1] and 'E085·R2' not in visible
        assert len(dom.xpath('//header/span[@class="unit" and text()="N2"]'))==29
        assert set(range(3,31))<=refs[2] and all({1,2,14,19,24}<=(refs[k]|{k})for k in range(3,31))
        assert all(set(range(6,14))<=refs[k]|{k} for k in range(6,14))
        assert len(dom.xpath('//section[contains(@class," core ")]'))==15 and images==13
        assert re.findall(r'图\s*(\d-\d+)',cat)==[f'{i}-{j}'for i,m in enumerate([4,8,6,6,7],1)for j in range(1,m+1)]
        assert re.findall(r'表\s*([\dA]-\d+)',cat)==[f'{i}-{j}'for i,m in zip('13456A',[2,4,5,4,2,2])for j in range(1,m+1)]
        for name in ['intro','life','pictures','video','primer','game','lab','playground']:assert '#'+name in visible,name
        for name in ['7,476,567','5,836','147,641','4126–5834','E085','pointerenter','pointerdown','L02-P1','PL-YYYYMMDD-XXXX','f(n)=g(n)+h(n)','进阶实验室','20→8','56→32','35→8','2120×1000','2048×1448','1MiB','pathlab.journey.v1','pathlab.progress.v1','pathlab-coach-e037','pathlab-theme','8/8','7/8','0/8','catalogSignature','1.0.0',sha]:assert name in visible,name
        for name in ['c92ef5b6','7,465,544','198个','44.48','5712','1.83%','92.83%','4594–4606','techdoc_20261216']:assert name not in visible,name
    else:
        assert all(f'T{i:02}' in visible for i in range(1,10)) and len(dom.xpath('//table'))==4
    with pdfplumber.open(final) as f:
        for j,p in enumerate(f.pages,1):
            assert not any(ch['text'].strip() and (ch['x0']<-1 or ch['x1']>p.width+1 or ch['top']<-1 or ch['bottom']>p.height+1) for ch in p.chars),j
            p.close()
    print(f'{stem}: PASS | {len(reader.pages)} A4 pages, {links} internal links, {len(marks)} bookmarks, {len(fonts)} embedded fonts; {images} matching screenshot images, {len(dom.xpath("//figure"))} figures, {len(dom.xpath("//table"))} tables.')
    print(filename,final.stat().st_size,fingerprint(final));return final

print('AI verification | N2 E085 | 2026-12-19')
print('Original HTML:',sha,'| 7,328,910 bytes before journey block match the previous web release; eight station images and one feedback image re-captured, byte-identical to originals.')
files=[finish('doc','A*算法实验室_技术文档_N220261219',30,'A＊算法实验室_技术文档_N220261219.pdf'),finish('review','《A*算法实验室》技术文档评审与交接核对　N2 · E085',4,'A星算法实验室_技术文档评审与交接核对_N2_E085_20261219.pdf')]
print('Verified copies: .cache/ (keep the existing PDFs intact).')
