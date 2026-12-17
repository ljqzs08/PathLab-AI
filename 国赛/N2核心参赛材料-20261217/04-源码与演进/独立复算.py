"""Package edition: only the input path differs. PathLab AI: inspect one N2 file; recompute the examples with Python 3.9+."""
from pathlib import Path
import ast, hashlib, heapq, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
if not __debug__: raise RuntimeError('Run without -O to enable checks')
base=Path(__file__).resolve().parents[1]
site=base/'03-离线体验'/'PathLab_AI_v4_国赛版_N2_20261215.html'
b=site.read_bytes()
t=b.decode('utf-8');lines=b.splitlines(keepends=True)
digest=hashlib.sha256(b).hexdigest()
print('N2 SHA-256',digest)
print('bytes',len(b),'characters',len(t),'lines',len(lines))
assert digest=='c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad'
assert (len(b),len(t),len(lines))==(7465544,7395649,5714)
extra=t[t.index('<style id="pl-journey-style">'):t.rindex('</body>')]
def block(txt,id):
    h=txt.index('id="'+id+'"'); start=txt.index('>',h)+1; return txt[start:txt.index('</'+('style' if txt[txt.rindex('<',0,h):h].startswith('<style') else 'script')+'>',start)]
print('line 2088 chars',len(lines[2087].decode().rstrip('\n')))
print('layers incl. tags and final LF')
total=0
for key,intervals in [('runtime',[(2088,2144)]),('ui',[(1021,1381),(2150,2566)]),('national',[(1382,2080),(2567,4124)]),('journey',[(4126,5712)])]:
    size=sum(sum(map(len,lines[i-1:j])) for i,j in intervals); total+=size; print(key,intervals,size,'%.3f%%'%(size*100/len(b)))
print('shell',len(b)-total,'%.3f%%'%((len(b)-total)*100/len(b)))
for k in ['data-testid','data-nx','data-pl-action','aria-label','<script src=','version:"19.3.1"']: print(k,t.count(k))
for name in ['pl-national-data','pl-coach-data','pl-ui-script','pl-ui-enhancement','pl-national-script','pl-national-style']:
    print(name,len(block(t,name)),'characters')
css=block(t,'pl-journey-style');js=block(t,'pl-journey-script');print('journey CSS / JS chars:',len(css),len(js))
for k in ['@keyframes','@media','prefers-reduced-motion','motion.matches','MutationObserver','IntersectionObserver','requestAnimationFrame','localStorage.setItem','crypto.getRandomValues','toBlob']:print(k,css.count(k),js.count(k))
print('plj tokens:',len(set(re.findall('plj-[a-zA-Z0-9-]+',extra))))
assert re.findall(r'localStorage\.setItem\(([^,]+)',extra)==['storageKey'] and "const storageKey = 'pathlab.journey.v1'" in extra
assert not re.search(r'<script src=|@import|\bfetch\(|XMLHttpRequest|\bWebSocket\(',extra)
media=re.findall(r'"([\w.-]+)":"data:([^;]+);base64,([A-Za-z0-9+/=]+)"',lines[2087].decode());assert len(media)==6
print('media base64 lengths',[(x,len(z)) for x,y,z in media]);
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
lens_frames={}
for w,expected in enumerate([(37,10),(21,10),(14,12)]):
    path,seen,lens_frames[w]=search(data['lens'],w)
    assert (len(seen),len(path)-1)==expected
    print('lens (closed) weight',w,'steps',len(path)-1,'expanded',len(seen),path)
# Pinpoint the first decision that changes solely because of heuristic weight.
split=next(j for j,(a,b) in enumerate(zip(lens_frames[1],lens_frames[2])) if a[0]!=b[0])
(u,frontier),(v,frontier2)=(lens_frames[w][split] for w in (1,2))
assert frontier==frontier2 and (split+1,u,v)==(8,(0,4),(4,4))
assert frontier[u]==(1,7) and frontier[v]==(7,3)
print('lens first split',split+1,'g+h picks',u,'g+2h picks',v,'candidates (g,h)',sorted(frontier.items()))
count=len(set(re.findall(r'plj-[a-zA-Z0-9-]+',extra)))
writes=re.findall(r'localStorage\.setItem\(([^,]+)',extra)
external=bool(re.search(r'<script\s+src=|@import|\bfetch\(|XMLHttpRequest|\bWebSocket\(|url\(["\x27]?https?://',extra,re.I))
assert count==198 and writes==['storageKey'] and not external
print('plj unique',count,'/ setItem',len(writes),'/ external',external)
print('PASS: 5 choices + 1 door + 2 races + weighted example')
