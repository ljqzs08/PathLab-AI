// Run from D:\竞赛: node --experimental-strip-types scripts/verify-national-pc.mjs
import { readFileSync, mkdtempSync, rmdirSync, rmSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
import { runAstar } from '../PathLab-AI/src/domain/algorithms/astar.ts';
import { runBfs } from '../PathLab-AI/src/domain/algorithms/bfs.ts';

const file = resolve('国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html');
const before = readFileSync('output/backups/PathLab-N1-1208-before-PC-20261212.html','utf8');
const html = readFileSync(file,'utf8');
assert.equal(createHash('sha256').update(before).digest('hex'),'6a8e9efe8a101fc4f647d5853c7c49ec689cef359ec028414fe354f6b0e2327f');
const protectedParts = s => s.replace(/<(script|style) id="pl-national-(?:style|script|data)"[^>]*>[\s\S]*?<\/\1>/g,'');
assert.ok(protectedParts(before)===protectedParts(html),'changes outside the three national blocks');
const DATA = JSON.parse(html.split('id="pl-national-data" type="application/json">')[1].split('</script>')[0]);
const src = html.split('<script id="pl-national-script">')[1].split('</script>')[0];
const inline = Function('DATA',src.slice(src.indexOf('const NEI'),src.indexOf('/* 一格之差'))+';return {runBfs,runAstar,selfCheck,buildCase,lensRun}') (DATA);
const checks=inline.selfCheck();assert.equal(checks.length,8);
for(const check of checks)assert.ok(check.ok,JSON.stringify(check));
for(const id of Object.keys(DATA.cases)){
  const m=inline.buildCase(id);assert.equal(m.frontier,2);
  for(const p of m.c){assert.equal(m.routes[p.id].length-1,p.g);assert.deepEqual(m.routes[p.id].at(-1),p.xy);}
}
const xy=({x,y})=>[x,y];
const grids=[...Object.values(DATA.cases),...Object.values(DATA.race),DATA.studio];
// Check both route graphs against the domain engines. The 2x mode is a separate demonstration.
const studies=[inline.lensRun(false),inline.lensRun(true)];
for(const [opened,{rows,runs,split}] of studies.entries()){
  const {s,g,gate}=DATA.lens;
  grids.push({rows,s,g});
  assert.deepEqual(rows.flatMap((r,y)=>[...r].flatMap((c,x)=>DATA.lens.rows[y][x]===c?[]:[[x,y]])),opened?[gate]:[]);
  assert.equal(split,opened?-1:7);
  assert.deepEqual(runs.map(r=>[r.path.length-1,r.expanded.length]),opened?[[8,32],[8,8],[8,8]]:[[10,37],[10,21],[12,14]]);
  const [bfs,normal,heavy]=runs,k=studies[0].split;
  assert.deepEqual(heavy.expanded.slice(0,k),normal.expanded.slice(0,k));
  assert.deepEqual(heavy.frames[k].pick,opened?gate:[4,4]);assert.deepEqual(normal.frames[k].pick,opened?gate:[0,4]);
  if(opened)assert.deepEqual(normal.path,heavy.path);
  const validPath=(path,to)=>{
    assert.deepEqual(path[0],s);assert.deepEqual(path.at(-1),to);
    for(const [i,[x,y]] of path.entries()){
      assert.equal(rows[y][x],'.');if(i)assert.equal(Math.abs(x-path[i-1][0])+Math.abs(y-path[i-1][1]),1);
    }
  };
  validPath(heavy.path,g);assert.ok(heavy.path.length>=bfs.path.length);
  for(const f of heavy.frames){
    assert.deepEqual(f.pick,f.frontier[0].xy);
    for(const [i,n] of f.frontier.entries()){
      assert.equal(n.h,Math.abs(n.xy[0]-g[0])+Math.abs(n.xy[1]-g[1]));assert.equal(n.f,n.g+2*n.h);
      if(i)assert.ok(f.frontier[i-1].f<n.f||f.frontier[i-1].f===n.f&&f.frontier[i-1].h<=n.h);
    }
  }
  const captured=inline.runAstar(rows,s,g,k).frames[k];
  assert.equal(captured.frontier.length,5+opened);
  for(const n of captured.frontier){
    validPath(n.route,n.xy);assert.equal(n.route.length-1,n.g);
    const same=heavy.frames[k].frontier.find(e=>String(e.xy)===String(n.xy));
    assert.deepEqual([same.g,same.h],[n.g,n.h]);
  }
}
const wins=[];
for(const [y,row] of DATA.studio.rows.entries()) for(const [x,ch] of [...row].entries()){
  if(ch!=='#') continue;
  const rows=DATA.studio.rows.slice();rows[y]=row.slice(0,x)+'.'+row.slice(x+1);
  grids.push({...DATA.studio,rows});
  const a=inline.runAstar(rows,DATA.studio.s,DATA.studio.g);
  if(a.path.length-1<12 && a.expanded.length>16) wins.push([x,y]);
}
assert.deepEqual(wins,[[2,4],[1,5]]);
for(const [m,x,y] of [[DATA.cases.main,2,1],[DATA.cases.transfer,3,1],[DATA.cases.transfer,1,2]]){
  const rows=m.rows.slice();rows[y]=rows[y].slice(0,x)+'.'+rows[y].slice(x+1);grids.push({...m,rows});
}
grids.push({rows:['...','###','...'],s:[0,0],g:[2,2]});
for(const {rows,s,g} of grids){
  const input={grid:{width:rows[0].length,height:rows.length,rows},start:{x:s[0],y:s[1]},goal:{x:g[0],y:g[1]}};
  for(const fn of [runAstar,runBfs]){
    const actual=inline[fn.name](rows,s,g),ref=fn(input);
    assert.deepEqual(actual.path,ref.path.map(xy));
    assert.deepEqual(actual.expanded,ref.events.filter(t=>t.type==='node_expanded').map(t=>xy(t.payload.node)));
    if(fn===runAstar){
      let frame=0,frontier;
      for(const event of ref.events){
        if(event.type==='frontier_snapshot')frontier=event.payload.nodes;
        if(event.type==='node_selected'){
          const f=actual.frames[frame++];assert.deepEqual(f.pick,xy(event.payload.node));
          assert.deepEqual(f.frontier,frontier.map(({node,g,h,f})=>({xy:xy(node),g,h,f})));
        }
      }
      assert.equal(actual.frames.length,frame);
    }
  }
}
console.log('PASS: baseline hash, protected bytes, 8 engine checks, 27 paired BFS/A* maps (all 13 single walls), decision frames and both 2x examples');
const work=mkdtempSync(resolve('.nx-pc-'));
process.env.TEMP=process.env.TMP=process.env.TMPDIR=work;
const {chromium}=createRequire(new URL('../PathLab-AI/package.json',import.meta.url))('playwright');
const browser=await chromium.launch({channel:'msedge',downloadsPath:work,args:['--disable-background-networking']});
try{
  for(const [width,height] of [[1366,768],[1440,960],[1093,614],[1920,1080]]){
    const errors=[];
    const p=await browser.newPage({offline:true,viewport:{width,height},reducedMotion:width===1440?'reduce':'no-preference'});
    p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('unexpected network request')});
    p.setDefaultTimeout(3500);
    const l=s=>p.locator(s).first(), click=s=>l(s).click(), act=k=>click(`[data-nx="${k}"]`), choose=(k,v)=>click(`[data-choice="${k}"][data-value="${v}"]`);
    const text=s=>l(s).innerText(), attr=(s,a)=>l(s).getAttribute(a);
    const box=async s=>{const r=await l(s).boundingBox();assert.ok(r && r.y>=0 && r.y+r.height<=height,`${width} ${s}: ${JSON.stringify(r)}`);return r;};
    const sameWidth=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
    const memory=()=>p.evaluate(()=>JSON.stringify(localStorage));
    async function checkFooter(){
      const footer=l('.site-footer');
      assert.equal(await p.locator('#development-status:visible,.nx-foot').count(),0);
      assert.equal((await footer.innerText()).replace(/\s/g,''),'PathLabAI/让每一步，都有理由。');
      assert.equal(await footer.locator('svg[aria-hidden="true"]').count(),1);
      assert.ok(await footer.evaluate(e=>e.scrollWidth<=e.clientWidth));
    }
    await p.goto(pathToFileURL(file).href);await l('#nx-submit').waitFor();await p.waitForTimeout(320);
    if(width===1440){
      assert.equal(await p.locator('dialog[open]').count(),0,'no auto motion when reduced');
    }else{
      assert.equal(await l('#nx-opening').isVisible(),true,'home must play the introduction');
      assert.equal(await p.locator('.nx-film-cell.choice').count(),2);
      assert.deepEqual(await p.locator('.nx-film-cell.choice').allTextContents(),['A','B']);
      if(width===1366){
        await l('#nx-opening.exit').waitFor({timeout:4600});
        assert.match(await l('.nx-film-map').evaluate(e=>e.style.getPropertyValue('--dock')),/translate/);
        await l('#nx-opening').waitFor({state:'hidden',timeout:1600});
      }else if(width===1093)await p.keyboard.press('Escape');
      else await click('#nx-film-skip');
    }
    assert.equal(await p.locator('dialog[open]').count(),0);await sameWidth();
    await checkFooter();
    const r=await box('#nx-submit');await box('#nx-board');assert.ok(await l('#nx-submit').isDisabled());
    // Roll back only the four already-executed checks. The original prediction must survive.
    const points=path=>path.map(([x,y])=>`${50+100*x},${50+100*y}`).join(' ');
    const beforeWalk=await memory();
    const noAnswer=async()=>{
      assert.equal(await p.locator('#nx-challenge :is([data-via],.nx-answer,.nx-costrow,[data-nx=rerun])').count(),0);
      assert.doesNotMatch(await text('#nx-challenge'),/先查 A：|1\s*\+\s*5|开门后|4→4/);
    };
    await noAnswer();await box('#nx-roll');await l('#nx-roll').press('Enter');await noAnswer();
    await box('#nx-rewind .nx-board');await box('[data-nx=rewind-next]');
    assert.equal(await attr('#nx-rewind','data-frame'),'0');
    for(const [i,label] of ['是墙','边缘','能走','能走'].entries()){
      await click(`[data-dir="${i}"]`);assert.ok((await text('#nx-observe')).includes(label));
      assert.equal(await p.locator('#nx-rewind polyline').count(),i<2?0:1);
    }
    const firstMap=DATA.cases.main, main=inline.runAstar(firstMap.rows,firstMap.s,firstMap.g);
    for(let k=1;k<=firstMap.sel;k++){
      await act('rewind-next');await noAnswer();
      const positions=sel=>p.locator('#nx-rewind .nx-cell.'+sel).evaluateAll(els=>els.map(e=>e.dataset.spot).sort());
      assert.deepEqual(await positions('waiting'),main.frames[k].frontier.map(n=>String(n.xy)).sort());
      assert.deepEqual(await positions('recent'),[String(main.expanded[k-1])]);
      if(k===3){
        assert.match(await text('#nx-observe'),/1 步/);await click('#nx-rewind [data-look=B]');
        assert.match(await text('#nx-observe'),/3 步/);assert.equal(await attr('#nx-rewind polyline','points'),'450,150 350,150 350,250 450,250');
      }
    }
    await click('#nx-rewind .nx-cell[data-look=A]');assert.match(await text('#nx-observe'),/1 步/);
    await click('[data-beat="1"]');assert.equal(await attr('#nx-rewind','data-frame'),'1');await act('rewind-end');
    assert.ok(await l('#nx-submit').isDisabled());assert.equal(await memory(),beforeWalk);await sameWidth();
    await click('#nx-pick-A');await choose('reason','sum');await box('#nx-submit');
    await act('rewind');await click('[data-beat="4"]');await act('rewind-end');
    assert.equal(await attr('#nx-pick-A','aria-pressed'),'true');assert.ok(await l('#nx-submit').isEnabled());
    assert.match(await text('#nx-trace-note'),/横 4 ＋ 竖 1 ＝ 5/);assert.equal(await memory(),beforeWalk);
    console.log(`${width}x${height}: submit y=${r.y.toFixed(1)} bottom=${(r.y+r.height).toFixed(1)}`);
    if(width===1920){await p.close();continue;}
    const lensAction=name=>click(`[data-lens="${name}"]`),gear=i=>click(`[data-weight="${i}"]`);
    const lensResult=async(open,i)=>{
      const result=studies[+open].runs[i];
      assert.equal(await attr(`[data-weight="${i}"]`,'aria-pressed'),'true');
      assert.deepEqual(await p.locator('#nl-readings strong').allTextContents(),[String(result.path.length-1),String(result.expanded.length)]);
      assert.equal(await attr('#nl-grid polyline','points'),points(result.path));await box('#nl-grid');await box('[data-lens=split]');
    };
    await act('lens');await l('#nx-lens[open]').waitFor();await lensResult(false,1);
    await gear(0);await lensResult(false,0);await gear(2);await lensResult(false,2);
    assert.match(await text('#nl-finding'),/少查 7 格，多走 2 步/);await lensAction('split');
    for(const open of [false,true]){
      if(open)await l('[data-lens=door]').press('Enter');
      assert.match(await text('#nl-title'),/第 8 次/);await box('[data-lens=split]');
      assert.equal(await attr('[data-lens=gate]','aria-pressed'),String(open));
      assert.equal(await p.locator('#nl-grid svg').count(),0);
      const trs=p.locator('#nl-scores tbody tr');assert.equal(await trs.count(),open?6:5);
      const {rows,runs}=studies[+open],k=studies[0].split;
      const candidates=inline.runAstar(rows,DATA.lens.s,DATA.lens.g,k).frames[k].frontier;
      for(const row of await trs.all()){
        const probe=row.locator('button'),key=await probe.getAttribute('data-probe');
        const n=candidates.find(n=>String(n.xy)===key);
        assert.deepEqual((await row.locator('td').allTextContents()).map(s=>parseInt(s,10)),[n.g,n.h,n.f,n.g+2*n.h]);
        for(const i of [1,2])assert.equal((await row.locator('td').nth(i+1).innerText()).includes('先查'),String(runs[i].frames[k].pick)===key);
        await probe.click();assert.equal(await attr('#nl-grid .nx-past','points'),points(n.route));
        assert.equal(await attr('#nl-grid .nx-future','points'),points([n.xy,[6,n.xy[1]],DATA.lens.g]));
      }
      await click('#nl-grid [data-probe="4,4"]');assert.match(await text('#nl-key'),/实线 g = 7.*横 2.*竖 1 = 3/);
      assert.equal(await attr('#nl-scores [data-probe="4,4"]','aria-pressed'),'true');
    }
    await lensAction('split');await lensResult(true,2);await gear(1);await lensResult(true,1);await gear(0);await lensResult(true,0);
    await lensAction('gate');await lensResult(false,0);await click('#nl-proof summary');
    // Native details dispatches toggle after the click; wait for its scroll, never force it in the test.
    await p.waitForFunction(()=>{
      const end=document.querySelector('#nl-proof>p').getBoundingClientRect();
      return end.height>0&&end.bottom<=document.querySelector('#nx-lens').getBoundingClientRect().bottom+1;
    });
    await box('#nl-proof>p');await box('[data-lens=close]');
    await sameWidth();await p.keyboard.press('Escape');await l('#nx-lens').waitFor({state:'hidden'});
    assert.equal(await p.evaluate(()=>document.activeElement.dataset.nx),'lens');
    assert.equal(await attr('#nx-pick-A','aria-pressed'),'true');assert.equal(await memory(),beforeWalk);
    const oldStore=await memory();
    const card=op=>click(`#nx-post [data-card="${op}"]`);
    const openPost=async source=>{
      await click(`[data-post=${source}]`);await l('#nx-post[open]').waitFor();
      await box('#nx-post .np-paper');await box('#nx-post [data-card=reveal]');
      assert.equal(await attr('#nx-post','data-phase'),'ask');assert.equal(await p.locator('#nx-post .np-ink').count(),0);
    };
    assert.equal(await p.locator('[data-post=quiz],[data-post=studio]').count(),0);
    await act('studio');await box('#nx-hunt-board');assert.equal(await p.locator('[data-wall]').count(),13);
    assert.ok(await l('[data-nx=verify-wall]').isDisabled());
    await click('[data-wall="5,1"]');await act('verify-wall');assert.match(await text('#nx-hunt-answer'),/没有增加/);
    await act('wall-hint');assert.match(await text('#nx-studio .nx-tip'),/起点/);
    await click('[data-wall="1,5"]');await act('verify-wall');assert.match(await text('#nx-hunt-answer'),/反例成立/);
    assert.match(await text('#nx-hunt-answer'),/多查了 4 格/);assert.match(await text('#nx-studio .nx-verified'),/10 步/);
    await openPost('studio');await click('#nx-post [data-cell="1,5"]');
    assert.match(await text('.np-response'),/路线的第 1 步/);await card('none');assert.match(await text('.np-response'),/还有亮点/);
    await card('peek');assert.equal(await p.locator('#nx-post .np-ink').count(),1);
    await click('#nx-post [data-cell="0,4"]');assert.match(await text('.np-scene'),/第 2 次展开/);
    assert.equal(await p.locator('#nx-post [data-cell]').count(),10);
    await click('#nx-post [data-cell="0,3"]');assert.match(await text('.np-scene'),/第 3 次展开/);
    if(width===1366){
      const got=p.waitForEvent('download');await card('save');const png=await got;
      const bytes=readFileSync(await png.path());assert.equal(bytes.subarray(1,4).toString(),'PNG');
      assert.deepEqual([bytes.readUInt32BE(16),bytes.readUInt32BE(20)],[2120,1000]);await png.delete();
    }
    await card('switch');assert.match(await text('.np-scene'),/BFS/);await card('reveal');await card('retry');await p.keyboard.press('Escape');
    assert.equal(await p.evaluate(()=>document.activeElement.dataset.post),'studio');
    await act('original');assert.equal(await p.locator('[data-post=studio]').count(),0);assert.equal(await p.locator('.nx-break').count(),0);await act('original');assert.equal(await p.locator('.nx-break').count(),1);
    await click('[data-history="5,1"]');assert.match(await text('#nx-hunt-answer'),/没有增加/);
    await act('back-lesson');assert.equal(await attr('#nx-pick-A','aria-pressed'),'true');
    await act('shortcut');await act('shortcut');assert.equal(await attr('#nx-pick-A','aria-pressed'),'true');
    await click('#nx-board [data-pick=B]');await choose('reason','h');await click('#nx-submit');
    assert.match(await text('.nx-answer'),/先查 A/);await click('[data-trace=A]');assert.match(await text('#nx-trace-note'),/已走 1/);
    await click(`[data-via=${width===1366?'yes':'no'}]`);
    assert.equal(await attr('#nx-board polyline','points'),points(main.path));assert.match(await text('#nx-trace-note'),/先查 A.*B/);
    await click('[data-via=bfs]');assert.match(await text('#nx-trace-note'),/经过 A 和 B/);
    assert.equal(await attr('#nx-board polyline','points'),points(inline.runBfs(firstMap.rows,firstMap.s,firstMap.g).path));
    await click('[data-via=astar]');await click('[data-via=back]');assert.equal(await p.locator('#nx-board polyline').count(),2);
    assert.equal(await attr('[data-trace=B]','aria-pressed'),'true');
    await act('guided');await click('#nx-pick-A');await choose('reason','sum');await click('#nx-submit');
    await act('go-gate');await click('#nx-round summary');assert.equal(await p.locator('[data-nx=rerun]').count(),0);
    await choose('gateGuess','both');await act('lock-gate');await act('rerun');
    const blind=await text('#nx-round-body');assert.match(blind,/重.*关门.*8 步/);assert.doesNotMatch(blind,/开门|开 4|4→4|少走/);
    if(width===1366)await l('#nx-gate').dragTo(l('#nx-drop'));else await l('#nx-gate').press('Enter');
    assert.equal(await attr('#nx-gate','aria-pressed'),'true');await act('rerun');assert.match(await text('#nx-rerun-out'),/开门.*4 步/);
    await act('gate-toggle');assert.match(await text('.nx-readouts'),/8 步/);await act('go-twin');
    for(const i of [1,0]){
      await click(`[data-door="${i}"]`);assert.ok(await l('#nx-check-door').isDisabled());
      await choose('distance','减少');await choose('work',i?'增加':'减少');await act('check-door');
      assert.match(await text('#nx-frame'),/第 8 次/);assert.match(await text('.nx-answer'),/两个预测都对/);
      assert.ok((await text('.nx-comparison')).includes(`7 步 · 展开 ${i?12:9} 格`));
      if(width===1366 && i===1){
        await act('play-pair');await p.waitForFunction(()=>document.querySelector('[data-nx=play-pair]').textContent==='继续播放',null,{timeout:6000});
        assert.match(await text('#nx-pos'),/^8 /);
        await act('play-pair');await p.waitForFunction(()=>document.querySelector('[data-nx=play-pair]').textContent==='从头播放',null,{timeout:3400});
        assert.equal(await p.locator('#nx-pair svg').count(),2);
      }
      await click('.nx-decision summary');assert.match(await text('.nx-decision'),/ = 7/);
      await l('#nx-scrub').press('Home');assert.match(await text('#nx-pos'),/^0 /);await act('finish');
      assert.equal(await p.locator('#nx-pair svg').count(),2);await act('split');assert.match(await text('#nx-pos'),/^8 /);await sameWidth();
    }
    await act('go-transfer');
    async function submitQuiz(pick,a,b,hint=false){
      await click('#nx-pick-'+pick);await choose('reason','sum');assert.ok(await l('#nx-submit').isDisabled());
      await p.fill('#nx-sum-A',a);assert.ok(await l('#nx-submit').isDisabled());await p.fill('#nx-sum-B',b);
      if(hint)await act('hint');await click('#nx-submit');
    }
    await submitQuiz('B','8','5');assert.equal(await p.locator('[data-post=quiz]').count(),0);assert.match(await text('.nx-answer'),/你填了 8/);await act('next-quiz');
    await submitQuiz('A','7','9',true);assert.match(await text('.nx-summary'),/首答独立正确 0 \/ 2/);
    await openPost('quiz');await click('#nx-post [data-cell="0,3"]');assert.match(await text('.np-scene'),/有 6 格被检查过/);
    await card('close');assert.match(await text('.nx-summary'),/首答独立正确 0 \/ 2/);
    await act('practice');await submitQuiz('B','7','5');await act('next-quiz');await submitQuiz('A','7','9');
    assert.match(await text('.nx-summary'),/首答独立正确 0 \/ 2/);assert.match(await text('.nx-summary'),/重练正确/);
    await act('new-user');await act('cancel-clear');assert.ok(await l('.nx-summary').isVisible());
    await act('new-user');await act('confirm-clear');assert.equal(await attr('#nx-challenge','data-stage'),'0');
    await act('studio');assert.equal(await p.locator('[data-history]').count(),0);await act('back-lesson');
    assert.equal(await memory(),oldStore,'lab must not write course saves');
    await act('shortcut');for(const i of [0,1]){await click(`[data-door="${i}"]`);await choose('distance','减少');await choose('work','增加');await act('check-door');}
    await act('go-transfer');assert.equal(await p.locator('.nx-stages li.done').count(),1);
    await submitQuiz('B','7','5');await act('next-quiz');await submitQuiz('A','7','9');assert.match(await text('.nx-summary'),/首答独立正确 2 \/ 2/);
    await click('.nx-summary [data-nx=lens]');await lensResult(false,1);assert.equal(await attr('#nl-proof','open'),null);
    await lensAction('close');assert.match(await text('.nx-summary'),/首答独立正确 2 \/ 2/);
    await click('#pl-open-coach');await l('#pl-coach').waitFor();await l('#pl-coach .pl-step-meter').waitFor();
    await click('[data-pl-stage="1"]');assert.equal(await attr('[data-pl-stage="1"]','aria-current'),'step');
    if(width===1440){
      await click('[data-pl-stage="4"]');assert.equal(await p.locator('[data-post=coach]').count(),0);
      for(let i=0;i<4;i++)await click(`#pl-quiz-form [name="pl-q-${i}"]`);
      await click('#pl-quiz-form [type=submit]');await openPost('coach');await card('reveal');assert.match(await text('.np-scene'),/绕墙例题/);await card('close');
    }
    await act('course');await p.waitForTimeout(850);await box('#route-title');
    await act('race');await p.waitForTimeout(800);await box('#nx-race-play');await sameWidth();
    await p.selectOption('#nx-race-guess','astar');await l('#nx-race-seek').press('End');assert.match(await text('#nx-race-result'),/预测正确.*299.*70.*23/);
    await p.selectOption('#nx-race-map','corridor');await p.selectOption('#nx-race-guess','tie');await l('#nx-race-seek').press('End');assert.match(await text('#nx-race-result'),/预测正确.*并列.*23/);
    await click('#nx-preview');await l('#nx-intro[open]').waitFor();await click('#nx-intro-close');
    await act('intro-replay');await l('#nx-opening[open]').waitFor();
    if(width===1440)assert.equal(await text('#nx-film-skip'),'返回练习');
    await click('#nx-film-skip');assert.equal(await p.evaluate(()=>document.activeElement.dataset.nx),'intro-replay');
    assert.match(await text('.nx-summary'),/首答独立正确 2 \/ 2/);
    await click('#pl-theme-toggle');assert.ok(await p.evaluate(()=>!document.body.classList.contains('light-theme')));
    for(const id of ['intro','life','pictures','video','primer','game','lab','playground','home']){
      await click(`.station-nav a[href="#${id}"]`);await l('#view-'+id).waitFor();
      await checkFooter();
      if(id==='home')continue;
      const view='#view-'+id;
      await l(view+' .nx-guide').waitFor();await sameWidth();
      assert.equal(await p.locator(view+' .nx-guide').count(),1);
      if(id==='intro'){
        assert.doesNotMatch(await text('.intro-lead'),/而且算得很快/);
        await click('[data-testid=intro-next]');await l('[data-testid=intro-step-2]').waitFor();
        await p.waitForFunction(()=>document.querySelector('#view-intro .nx-guide').innerText.includes('2 / 9'));
        await click('#view-intro .tile--start');await click('#view-intro .tile--goal');assert.ok(await l('[data-testid=intro-next]').isEnabled());
        if(width===1440){
          const next=()=>click('[data-testid=intro-next]');
          await next();await click('.intro-step .choice:nth-child(2)');await next();await click('[data-testid=intro-wave]');await next();
          await click('.intro-text .choice:nth-child(2)');await p.locator('.intro-text .choice:nth-child(2)').last().click();await next();
          await p.fill('.intro-step input','8');await click('.intro-step [type=submit]');await next();await click('.intro-text .chip');await next();
          for(let i=0;i<2;i++){
            await click('[data-testid=intro-walk]');await l('.intro-step .stat-row[data-checked=expanded]').waitFor();
            assert.deepEqual(await p.locator('.intro-step .stat-row dd').allTextContents(),['8 步','8 格','29 格']);
            assert.match(await text('.intro-step .is-right'),/BFS 展开 29 格/);
          }
          await next();await l('[data-testid=intro-finish]').waitFor();
        }
      }else if(id==='life'){
        assert.ok(await l('.nx-odometer').isHidden());
        for(let n=1;n<=3;n++)await click(`ul.nav-match>li:nth-child(${n}) button:nth-child(${n})`);
        await l('.nx-odometer').waitFor();assert.match(await text('.nx-guide:visible'),/3 \/ 3/);
        await click('#view-life .nx-guide button');assert.equal(await p.evaluate(()=>document.activeElement.dataset.testid),'walker');
      }else if(id==='pictures'){
        await click('#view-pictures .nx-guide button');assert.ok(await l('.slide-text .slide-points').isHidden());
        assert.ok(await l('.slide-text .choice-list').isVisible());await click('.slide-text .choice-list button:nth-child(3)');
        await click('[data-testid=slide-next]');await l('[data-testid=slide-principle]').waitFor();
        await click('#view-pictures .nx-guide button');assert.ok(await l('.slide-text .slide-points').isVisible());
      }else if(id==='video'){
        const v=l('#view-video video');await p.waitForFunction(()=>document.querySelector('#view-video video')?.readyState>=1,null,{timeout:7000});
        await p.selectOption('[aria-label="视频播放速度"]','1.25');assert.equal(await v.evaluate(e=>e.playbackRate),1.25);
        await click('.video-chapters li:nth-child(3) button');await p.waitForFunction(()=>document.querySelector('#view-video video').currentTime>54,{},{timeout:5500});
        await click('[data-study=graph]');assert.ok(await v.evaluate(e=>e.paused));
        const anchor=await v.evaluate(e=>e.currentTime);await click('[data-study=back-video]');await click('[data-study=rewind]');
        assert.ok(Math.abs(await v.evaluate(e=>e.currentTime)-anchor+10)<1);
        await click('[data-testid=graph-pick] .chip');await l('[data-testid=graph-fill]').waitFor();
      }else if(id==='primer'){
        await click('#view-primer .nx-guide button');assert.equal(await p.evaluate(()=>document.activeElement.type),'radio');
        await p.keyboard.press('Space');await p.waitForFunction(()=>document.querySelector('#view-primer .nx-guide').innerText.includes('1 / 5'));
        assert.equal(await p.locator('.primer-test .is-answer').count(),0);
        if(width===1440){
          await p.locator('.primer-chapters button').last().click();await l('.primer-text h3').waitFor();
          assert.match(await text('.primer-text'),/BFS 处理的格子\s*29\s*A\* 处理的格子\s*8/);
          const items=p.locator('.primer-test .primer-question');assert.equal(await items.count(),5);
          for(const item of await items.all())await item.locator('input').first().check();
          await click('[data-testid^="primer-finish-"]');await openPost('primer');await card('none');
          assert.match(await text('.np-scene'),/没多查一格/);await card('switch');await card('reveal');
          assert.match(await text('.np-scene'),/有 21 格被检查过/);await card('close');
        }
      }else if(id==='game'){
        assert.ok(await p.locator('.tile.nx-reachable').count()>0);assert.equal(await p.locator('.tile--wall.nx-reachable').count(),0);
        await click('.tile.nx-reachable');await p.waitForFunction(()=>document.querySelector('.nx-distance').innerText.includes('已走 1 步'));
        await click('.game-actions button');assert.equal(await text('[data-testid=draw-steps]'),'0');
      }else if(id==='lab'){
        await l('.nx-run-steps').waitFor();assert.equal(await text('.nx-run-steps [aria-current]'),'读任务');
        assert.equal(await p.locator('[data-testid=run-summary]').count(),0);
        await click('.launch-state button');await l('#prediction-panel').waitFor();
        await p.waitForFunction(()=>document.querySelector('.nx-run-steps [aria-current]')?.innerText==='先预测');assert.ok(await l('[data-testid=submit-prediction]').isDisabled());
      }else if(id==='playground'){
        const submit=async()=>{await p.selectOption('[aria-label="扩展数量预测"]','astar');await click('.playground-console .action-primary');await l('[data-study=pin]').waitFor()};
        assert.ok(await l('.nx-baseline').isHidden());await submit();
        await openPost('free');await card('reveal');assert.match(await text('.np-scene'),/有 15 格被检查过/);await card('close');
        await click('[data-study=pin]');
        await click('.playground-cell[data-kind=road]');await p.waitForFunction(()=>document.querySelector('.nx-baseline p').innerText.includes('重新提交后'));
        assert.equal(await p.locator('[data-testid=playground-results]').count(),0);assert.ok(await l('[data-post=free]').isHidden());
        await submit();assert.match(await text('.nx-baseline p'),/只改了 1 格墙/);await click('[data-study=unpin]');
        if(width===1366){
          await click('.playground-presets button:first-child');await submit();await openPost('free');await card('none');
          assert.match(await text('.np-scene'),/没多查一格/);await card('close');
          await click('[data-play-cell="0,1"]');await click('[data-play-cell="1,0"]');await submit();await openPost('free');
          await card('zero');assert.match(await text('.np-response'),/不同位置/);await card('blocked');
          assert.match(await text('.np-scene'),/不可达/);assert.equal(await p.locator('#nx-post .np-ink').count(),0);await card('close');
        }
        await click('#pl-open-review');await click('.nx-topic-link');assert.equal(await l('#pl-review-topic').inputValue(),'compare');
        assert.match(await l('#pl-review-preview').inputValue(),/BFS/);await click('#pl-review-close');
        await click('#pl-go-next');await l('#route-title').waitFor();await p.waitForTimeout(850);await box('#route-title');
      }
    }
    await l('.nx-summary').waitFor();assert.equal(await p.locator('#nx-home').count(),1);
    assert.equal(await p.locator('dialog[open]').count(),0,'returning home should not start another intro');
    if(width===1366){
      await p.goto(pathToFileURL(file).href+'#video');await p.reload();await l('#view-video').waitFor();
      assert.equal(await p.locator('dialog[open]').count(),0,'direct station links must not be interrupted');
    }
    if(width===1440){
      await p.waitForTimeout(500);
      const edits=await p.evaluate(async()=>{
        let n=0;const observer=new MutationObserver(list=>n+=list.length);
        observer.observe(document.getElementById('pathlab-root'),{subtree:true,childList:true,characterData:true});
        await new Promise(r=>setTimeout(r,250));observer.disconnect();return n;
      });assert.ok(edits<4,`unexpected idle DOM churn: ${edits}`);
    }
    assert.deepEqual(errors,[]);await p.close();console.log(`PASS: ${width} interaction, doors, quizzes, isolation, race, stations and finale`);
  }
  console.log('Edge '+browser.version());
} finally {
  await browser.close();
  // Edge on this host leaves an otherwise empty temporary directory with a diagnostics log.
  rmSync(resolve(work,'cv_debug.log'),{force:true});
  rmdirSync(work);
}
