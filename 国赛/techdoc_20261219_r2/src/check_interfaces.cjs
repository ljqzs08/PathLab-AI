const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url'),{createHash}=require('node:crypto');
const dir=fs.realpathSync(path.resolve(__dirname,'..'));
const site=path.resolve(dir,'../N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html');
const buf=fs.readFileSync(site), html=buf.toString('utf8'), sha=createHash('sha256').update(buf).digest('hex');
assert.equal(sha,'57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f');
console.log('N2 E085',sha,buf.length,'bytes');
const l=html.match(/[^\n]*\n|[^\n]+$/g), begin=l.findIndex(x=>x.startsWith('<style id="pl-journey-style">'))+1;
const end=l.findLastIndex(x=>x.trim()==='</script>')+1;
const groups={runtime:[[2088,2144]],ui:[[1021,1381],[2150,2566]],experiment:[[1382,2080],[2567,4124]],journey:[[begin,end]]};
let counted=0;const share=n=>(100*n/buf.length).toFixed(3)+'%';
for(const [k,a] of Object.entries(groups)){
 const n=a.reduce((total,[i,j])=>total+Buffer.byteLength(l.slice(i-1,j).join('')),0);
 console.log(k,JSON.stringify(a),n,share(n));counted+=n;
}
console.log('shell',buf.length-counted,share(buf.length-counted));assert.deepEqual([l.length,begin,end,buf.length-counted],[5836,4126,5834,84432]);
const data=JSON.parse(html.split('<script id="pl-national-data" type="application/json">')[1].split('</script>')[0]);
const core=html.split('<script id="pl-national-script">')[1].split('</script>')[0];
const {runAstar,runBfs}=Function(core.slice(core.indexOf('const NEI'),core.indexOf('function buildCase'))+';return {runAstar,runBfs}')();
const scores=t=>[t.path.length-1,t.expanded.length];
const compare=(m,x,y)=>{let rows=[...m.rows]; assert.equal(rows[y][x],'#');rows[y]=rows[y].slice(0,x)+'.'+rows[y].slice(x+1);
 const a=runAstar(rows,m.s,m.g),b=runBfs(rows,m.s,m.g);assert.ok(a.found&&b.found);assert.equal(a.path.length,b.path.length);return scores(a)};
const twin=data.cases.transfer, orig=m=>scores(runAstar(m.rows,m.s,m.g));
const twins=[orig(twin),compare(twin,3,1),compare(twin,1,2)];console.log('twin: baseline, (3,1), (1,2) [steps,expanded]',JSON.stringify(twins));
const studio=data.studio,base=orig(studio),wins=[];
studio.rows.forEach((row,y)=>[...row].forEach((v,x)=>{if(v==='#'){let z=compare(studio,x,y);if(z[0]<base[0]&&z[1]>base[1])wins.push({x,y,scores:z});}}));
console.log('studio',JSON.stringify({base,wins}));assert.ok(wins.length);
const cache=path.join(dir,'.cache');fs.mkdirSync(cache,{recursive:true});assert.equal(fs.realpathSync(cache),cache);
const work=fs.mkdtempSync(path.join(cache,'cases-'));
for(const v of ['TMP','TEMP','TMPDIR','LOCALAPPDATA','APPDATA','XDG_CACHE_HOME','CRASHPAD_DATABASE_PATH'])process.env[v]=work;
const {chromium}=require(path.resolve(dir,'../../PathLab-AI/node_modules/playwright'));
const url=pathToFileURL(site).href,errs=[],journey='pathlab.journey.v1',progress='pathlab.progress.v1';let browser;
async function open(touch=false,motion='reduce',init){
 const p=await browser.newPage({offline:true,viewport:{width:1440,height:960},reducedMotion:motion,hasTouch:touch});p.setDefaultTimeout(4300);
 p.on('request',r=>{if(/^https?:/.test(r.url()))errs.push('Unexpected network request')});p.on('pageerror',e=>errs.push(e.message));
 if(init)await p.addInitScript(init);await p.goto(url);await p.waitForSelector('#plj-start');return p;
}
const read=(p,k)=>p.evaluate(k=>localStorage.getItem(k),k);
async function title(touch,motion){
 const p=await open(touch,motion);if(motion!=='reduce'){await p.click('#nx-film-skip');await p.waitForSelector('.plj-landing[data-plj-seen]');await p.waitForTimeout(1250);}
 const s=await read(p,journey),letters=p.locator('.plj-copy h1 .plj-letter');assert.equal(await letters.count(),10);
 const art=new Set();await p.evaluate(()=>{window.ev=[0,0];for(const [i,k] of ['pointerdown','click'].entries())document.querySelector('.plj-copy h1').addEventListener(k,()=>ev[i]++);});
 for(let j=0;j<10;j++){
  let el=letters.nth(j);if(touch)await el.tap();else await el.hover();
  const mark=p.locator('.plj-name-hit');await mark.waitFor();art.add(await mark.innerHTML());
  if(motion==='reduce')assert.equal(await mark.evaluate(e=>e.getAnimations({subtree:true}).length),0);
 }
 assert.equal(art.size,10);const ev=await p.evaluate(()=>ev);if(!touch)assert.deepEqual(ev,[0,0]);assert.equal(await read(p,journey),s);
 console.log('Title',touch?'simulated touch':'mouse',motion,art.size,'distinct patterns, pointerdown/click',ev,'record unchanged');await p.close();
}
async function labs(){const p=await open();const before=await read(p,journey);
 await p.click('.plj-links [data-plj-action=advanced]');await p.waitForSelector('#nx-home:visible');
 await p.click('[data-nx=studio]:visible');const {x,y}=wins[0];await p.click(`[data-wall="${x},${y}"]`);await p.click('[data-nx=verify-wall]');
 assert.match(await p.innerText('#nx-studio'),/反例成立/);await p.click('[data-post=studio]');await p.click('[data-card=reveal]');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('[data-card=save]')]);const b=fs.readFileSync(await dl.path());assert.deepEqual([b.readUInt32BE(16),b.readUInt32BE(20)],[2120,1000]);
 await p.click('[data-card=close]');assert.equal(await read(p,journey),before);console.log('Studio → postcard 2120x1000; no route change');await p.close();}
async function io(){const p=await open();await p.goto(url+'#lab');const hit=s=>p.locator('#view-lab '+s).first().click();
 await hit('[data-testid=mission-L02]');await hit('[data-plj-action=next]');await hit('.launch-state button');await hit('[data-testid=candidate-1-0]');await hit('[data-testid=submit-prediction]');await hit('[data-plj-action=next]');
 await hit('.progress-tools summary');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.getByText('导出当前进度 JSON',{exact:true}).click()]);const b=fs.readFileSync(await dl.path());const rec=JSON.parse(b);assert.equal(rec.selectedId,'L02');assert.equal(rec.sessions.length,4);
 console.log('backup',dl.suggestedFilename(),Object.keys(rec).join('/'),rec.schemaVersion,rec.algorithmVersion,rec.sessions.length,'sessions');
 const input=p.locator('[aria-label="选择 JSON 存档"]');const load=buffer=>input.setInputFiles({name:'test.json',mimeType:'application/json',buffer});
 const route=await read(p,journey),record=await read(p,progress);await load(Buffer.from('{'));await p.getByText(/不是有效 JSON/).first().waitFor();assert.equal(await read(p,progress),record);
 await load(Buffer.alloc(1048577,32));await p.getByText(/超过 1 MiB/).first().waitFor();assert.equal(await read(p,progress),record);
 await load(Buffer.from(JSON.stringify({...rec,schemaVersion:2})));await p.getByText(/存档或算法版本不兼容/).first().waitFor();assert.equal(await read(p,progress),record);
 await load(Buffer.from(JSON.stringify({...rec,catalogSignature:'test-only'})));await p.getByText(/存档关卡版本与当前任务不兼容/).first().waitFor();assert.equal(await read(p,progress),record);
 await load(b);await p.getByText('校验通过，尚未导入').waitFor();await p.getByText('取消，保留现状').click();assert.equal(await read(p,progress),record);
 await load(b);await p.getByText('校验通过，尚未导入').waitFor();assert.equal(await read(p,progress),record);await p.getByText('确认导入，替换当前进度').click();await p.waitForSelector('[data-testid=progress-preview]',{state:'hidden'});
 const loaded=JSON.parse(await read(p,progress));assert.equal(loaded.selectedId,'L02');assert.deepEqual(loaded.sessions,rec.sessions);assert.equal(await read(p,journey),route);console.log('invalid / oversize / version / catalog rejected; preview, cancel and confirmed restore OK; journey unaffected');await p.close();}
async function noPath(){
 const p=await open();await p.goto(url+'#playground');const v=p.locator('#view-playground');
 await v.locator('select:has(option[value="wall"])').selectOption('wall');
 for (const pt of ['1,0','0,1']){const cell=v.locator(`[data-play-cell="${pt}"]`);assert.equal(await cell.getAttribute('data-kind'),'road');await cell.click();assert.equal(await cell.getAttribute('data-kind'),'wall');}
 await v.locator('[data-plj-action=next]').click();await p.selectOption('[aria-label="扩展数量预测"]','astar');await v.locator('.playground-console .action-primary').click();
 await p.waitForSelector('[data-testid=playground-results]');assert.match(await v.innerText(),/不可达/);await p.click('[data-post=free]');await p.click('[data-card=zero]');assert.match(await p.innerText('.np-response'),/0 步意味着/);await p.click('[data-card=blocked]');await p.waitForSelector('[data-card=save]');await p.close();console.log('Playground: isolated S, no path; 0 steps rejected, unreachable accepted');
}
async function storage(){const p=await open(false,'reduce',()=>{Object.defineProperty(window,'localStorage',{get(){throw new DOMException('unavailable','SecurityError')}})});
 await p.click('#plj-start');await p.click('#view-intro [data-plj-action=skip]');await p.waitForSelector('#view-life:visible');await p.click('.brand');await p.waitForSelector('#plj-start:visible');assert.match(await p.innerText('#plj-start'),/第 2 站/);await p.reload();await p.waitForSelector('#plj-start');assert.match(await p.innerText('#plj-start'),/第 1 站/);await p.close();console.log('storage denied: skipped to 2 in memory, reload returned to 1');}
(async()=>{try{browser=await chromium.launch({channel:'msedge',downloadsPath:work,args:['--disable-background-networking','--disable-breakpad','--disable-crash-reporter','--no-first-run','--disk-cache-dir='+path.join(work,'disk')]});console.log('AI, offline Edge',browser.version());
 for(const test of [()=>title(false,'no-preference'),()=>title(true,'reduce'),()=>title(false,'reduce'),labs,io,noPath,storage])try{await test()}catch(e){console.error(e);process.exitCode=1}
 assert.deepEqual(errs,[]);if(!process.exitCode)console.log('PASS: title, storage, progress import/export and postcard, no observed HTTP(S) or uncaught page errors');
 }finally{await browser?.close();if(fs.realpathSync(work)===work&&path.dirname(work)===cache&&/^cases-[a-zA-Z0-9]{6}$/.test(path.basename(work)))fs.rmSync(work,{recursive:true,maxRetries:3});}})().catch(e=>{console.error(e);process.exitCode=1});
