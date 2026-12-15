"""Read-only audit for the N2 technical report. Python 3.9+, standard library only."""
from pathlib import Path
import ast, json, re, sys, hashlib, heapq
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parents[2]
files=[base/('PathLab_AI_v4_国赛版_'+n+'.html') for n in ('N1_改进版_20261208','N2_20261215')]
a,b=[f.read_bytes() for f in files]
sha=lambda x:hashlib.sha256(x).hexdigest()
for f,v,digest in zip(files,[a,b],['11b001b6c68dd370a251d46f802c8c2941eb419be4db94c63d962b4954844708','c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad']):
    print(f.name,len(v),'bytes;',len(v.decode()),'characters;',len(v.splitlines()),'lines; SHA-256',sha(v)); assert sha(v)==digest
cut=a.rindex(b'</body>'); delta=len(b)-len(a); extra=b[cut:cut+delta].decode()
print('byte offset',cut,'inserted',delta,'B /',len(extra),'chars; increase %.3f%%; share %.3f%%'%(delta*100/len(a),delta*100/len(b)))
print('prefix equal:',a[:cut]==b[:cut],'; suffix equal:',a[cut:]==b[cut+delta:],'; restored N1:',a==b[:cut]+b[cut+delta:]);assert a==b[:cut]+b[cut+delta:]
s,t=a.decode(),b.decode(); lines=b.splitlines(keepends=True)
def block(txt,id):
    h=txt.index('id="'+id+'"'); start=txt.index('>',h)+1; return txt[start:txt.index('</'+('style' if txt[txt.rindex('<',0,h):h].startswith('<style') else 'script')+'>',start)]
for name in ['pl-national-data','pl-coach-data','pl-ui-script','pl-ui-enhancement','pl-national-script','pl-national-style']:
    u,v=block(s,name),block(t,name); print(name,len(u),len(v),'equal:',u==v);assert u==v
print('line 2088 chars',len(lines[2087].decode().rstrip('\n')))
print('layers incl. tags and final LF')
total=0
for key,intervals in [('runtime',[(2088,2144)]),('ui',[(1021,1381),(2150,2566)]),('national',[(1382,2080),(2567,4124)]),('journey',[(4126,5712)])]:
    size=sum(sum(map(len,lines[i-1:j])) for i,j in intervals); total+=size; print(key,intervals,size,'%.3f%%'%(size*100/len(b)))
print('shell',len(b)-total,'%.3f%%'%((len(b)-total)*100/len(b)))
for k in ['data-testid','data-nx','data-pl-action','aria-label','<script src=','version:"19.3.1"']:print(k,s.count(k),t.count(k))
print('http(s) literals:',len(re.findall(r'https?://',t)), 'not necessarily requests')
css=block(t,'pl-journey-style');js=block(t,'pl-journey-script');print('journey CSS / JS chars:',len(css),len(js))
for k in ['@keyframes','@media','prefers-reduced-motion','motion.matches','MutationObserver','IntersectionObserver','requestAnimationFrame','localStorage.setItem','crypto.getRandomValues','toBlob']:print(k,css.count(k),js.count(k))
print('plj tokens:',len(set(re.findall('plj-[a-zA-Z0-9-]+',extra))))
assert re.findall(r'localStorage\.setItem\(([^,]+)',extra)==['storageKey'] and "const storageKey = 'pathlab.journey.v1'" in extra
assert not re.search(r'<script src=|@import|\bfetch\(|XMLHttpRequest|\bWebSocket\(',extra)
media=re.findall(r'"([\w.-]+)":"data:([^;]+);base64,([A-Za-z0-9+/=]+)"',lines[2087].decode());assert len(media)==6
print('media base64 lengths',[(x,len(z)) for x,y,z in media]); print('media line identical:',a.splitlines()[2087]==b.splitlines()[2087])
steps={k:ast.literal_eval(v) for k,v in re.findall(r'  (\w+): (\[.*?\])',js.split('const PLJ_STEPS = {')[1].split('};')[0])}
minutes=ast.literal_eval(re.search('const minutes = (.*?);',js)[1]);print('steps:',[(k,len(v)) for k,v in steps.items()],sum(map(len,steps.values())),minutes,sum(minutes));assert (len(steps),sum(map(len,steps.values())),sum(minutes))==(8,29,67)
# Compute results independently. No use of expect fields for selecting nodes or generating paths.
data=json.loads(block(t,'pl-national-data'))
def search(m,weight=1,open_door=False):
    rows=list(m['rows']); s,g=tuple(m['s']),tuple(m['g']); q=[];seen=[]; cost={}; parent={};serial=0; frames=[]
    if open_door:
        x,y=m['gate'];rows[y]=rows[y][:x]+'.'+rows[y][x+1:]
    def push(cell,p,d):
        nonlocal serial
        h=abs(cell[0]-g[0])+abs(cell[1]-g[1]);serial+=1;cost[cell]=d;parent[cell]=p
        heapq.heappush(q,(d+weight*h,h if weight else 0,serial,cell,d))
    push(s,None,0)
    while q:
        f,h,_,u,d=heapq.heappop(q)
        if u in seen or d!=cost[u]:continue
        frames.append((u,{c:(dv,hv) for _,hv,_,c,dv in q+[(f,h,0,u,d)] if c not in seen and dv==cost[c]}))
        if u==g:
            path=[]
            while u is not None:path.append(u);u=parent[u]
            return path[::-1],seen,frames
        seen.append(u);x,y=u
        for p in [(x,y-1),(x+1,y),(x,y+1),(x-1,y)]:
            i,j=p
            if 0<=i<len(rows[0]) and 0<=j<len(rows) and rows[j][i]=='.' and p not in seen and d+1<cost.get(p,1e9):push(p,u,d+1)
    raise ValueError('goal unreachable')
for k,m in data['cases'].items():
    path,seen,frames=search(m);u,fr=frames[m['sel']]; pairs={key:fr[tuple(pos)] for key,pos in m['labels'].items()}; answer=next(key for key,pos in m['labels'].items() if tuple(pos)==u);e=m['expect']
    assert all(list(v)==e[key] for key,v in pairs.items()) and answer==e['answer'] and m['sel']==e['seen']
    print(k,m['title'],pairs,answer,'seen:',seen[:m['sel']]);
    if k=='main':
        for door in (False,True):
            route,checked,f=search(m,1,door); print('door',door,'path',route,'h(S)',f[0][1][tuple(m['s'])][1],'expanded',len(checked));assert len(route)-1==e['openPath' if door else 'closedPath'] and f[0][1][tuple(m['s'])][1]==e['hStart']
for k,m in data['race'].items():
    for w,n in enumerate(['bfs','astar']):
        path,seen,_=search(m,w);print(k,n,'steps',len(path)-1,'expanded',len(seen));assert len(path)-1==m['expect']['path'] and len(seen)==m['expect'][n]
for w in (0,1,2):
    path,seen,_=search(data['lens'],w);print('lens (closed) weight',w,'steps',len(path)-1,'expanded',len(seen),path)
print('PASS: protected blocks 6/6; independent cases 5 + door 1 + race 2')
