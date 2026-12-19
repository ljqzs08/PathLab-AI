"""Replay the existing three E086 browser checks without rewriting any historical evidence."""
from pathlib import Path
import subprocess,hashlib,tempfile,json,sys,os
r=Path(__file__).resolve().parent
assert r==Path(r'D:\竞赛\国赛\intro_20261219') and __debug__
prev=r.parent/'techdoc_20261219_r2';pkg=r.parent/'N2核心参赛材料-20261217';site=next((pkg/'03-离线体验').glob('*.html'))
sha=hashlib.sha256(site.read_bytes()).hexdigest();assert sha=='57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f'
print('N2',sha,flush=True)
scratch=r/'.cache';scratch.mkdir(exist_ok=True);assert scratch.resolve()==scratch
with tempfile.TemporaryDirectory(dir=scratch,prefix='verify-')as tmp:
    d=Path(tmp);assert d.resolve().parent==scratch
    for k in ['src','out','assets']:(d/k).mkdir()
    for name in ['capture_stations','verify_n2','check_interfaces']:
        code=(prev/'src'/(name+'.cjs')).read_text('utf8')
        # Resolve the application and input independently of this temporary evidence folder.
        code=code.replace(str(prev).replace('\\','\\\\'),str(d).replace('\\','\\\\'))
        for start in ['../','']:
            code=code.replace("'"+start+site.relative_to(r.parent).as_posix()+"'",json.dumps(site.as_posix(),ensure_ascii=False))
        code=code.replace("'../../PathLab-AI/node_modules/playwright'","'D:/竞赛/PathLab-AI/node_modules/playwright'").replace("resolve(folder,'../..')","resolve('D:/竞赛')")
        # The feedback block appears before its text has finished streaming. Keep the original assertion.
        ready="await p.waitForSelector('[data-testid=primer-step-explanation]');"
        code=code.replace(ready,ready+"await p.waitForFunction(()=>document.querySelector('[data-testid=primer-step-explanation]').innerText.includes('(2,1) 比 (2,3) 先加入'));")
        f=d/'src'/(name+'.cjs');f.write_text(code,'utf8')
        p=subprocess.run(['node',f],capture_output=True,encoding='utf8',env={**os.environ,'TEMP':tmp,'TMP':tmp,'TMPDIR':tmp})
        print(name,p.returncode,p.stdout[-174:],p.stderr[-440:],flush=True);assert p.returncode==0
        (r/'out'/(name+'.txt')).write_text(p.stdout,encoding='utf8',newline='\n')
        if name=='capture_stations':
            ss=json.loads((d/'out/station-shots.json').read_text('utf8'));assert ss['sourceSHA256']==sha
            (r/'out/station-shots.json').write_bytes((d/'out/station-shots.json').read_bytes())
            assert len(ss['screenshots'])==9 and not ss['errors']
            for shot in ss['screenshots']:
                a,b=(d/'assets/stations'/shot['file']),(prev/'assets/stations'/shot['file'])
                raw=a.read_bytes();assert hashlib.sha256(raw).hexdigest()==shot['sha256']
                if raw!=b.read_bytes():
                    print('New capture:',a.name,flush=True)
                    (r/'assets'/shot['file']).write_bytes(raw)
            print('9/9 fresh images checked against capture manifest',flush=True)
        if name=='verify_n2':
            for k in ['preview','signed','locked']:
                data=(d/'assets'/(k+'.png')).read_bytes()
                if data!=(prev/'assets'/(k+'.png')).read_bytes():(r/'assets'/(k+'.png')).write_bytes(data)
print('PASS', flush=True)
