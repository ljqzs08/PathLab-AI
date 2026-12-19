// Offline, AI-operated N2 classroom examples. Only normal lesson controls change progress.
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{createHash}=require('node:crypto');
const assert=require('node:assert/strict');
const doc=fs.realpathSync(path.resolve(__dirname,'..'));
assert.equal(doc,'D:\\竞赛\\国赛\\techdoc_20261219_r2');
const site=path.resolve(doc,'../N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html');
const digest=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex');
assert.equal(digest(site),'57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f');
const cache=path.join(doc,'.cache'),output=path.join(doc,'assets','stations');
for (const d of [cache,output]){fs.mkdirSync(d,{recursive:true});assert.equal(fs.realpathSync(d),d);}
const work=fs.mkdtempSync(path.join(cache,'edge-'));
for (const k of ['TEMP','TMP','TMPDIR','APPDATA','LOCALAPPDATA','XDG_CACHE_HOME','CRASHPAD_DATABASE_PATH'])process.env[k]=work;
const { chromium }=require(path.resolve(doc,'../../PathLab-AI/node_modules/playwright'));
const ids=['intro','life','pictures','video','primer','game','lab','playground'];
const errors=[];let browser;
(async()=>{try{
 browser=await chromium.launch({channel:'msedge',downloadsPath:work,args:['--disable-background-networking','--no-first-run','--disable-extensions','--disable-component-update','--disable-breakpad','--disable-crash-reporter','--disk-cache-dir='+path.join(work,'disk')]});
 console.log('Edge',browser.version());
 const screenshots=[];
 const p=await browser.newPage({viewport:{width:1180,height:870},deviceScaleFactor:1.5,offline:true,reducedMotion:'reduce'});
 p.setDefaultTimeout(8000);
 p.on('pageerror',e=>errors.push(e.message));
 p.on('console',e=>{if(e.type()==='error')errors.push(e.text().slice(0,110))});
 p.on('request',r=>{if(/^https?:/i.test(r.url()))errors.push('Unexpected HTTP request')});
 const url=pathToFileURL(site).href;
 await p.goto(url);await p.waitForSelector('#plj-start');
 for(const [i,id] of ids.entries()){
  const width=id==='lab'?1510:1180,height=[870,870,1070,840,995,1060,1550,1190][i];
  await p.setViewportSize({width,height});
  const view='#view-'+id,el=s=>p.locator(view+' '+s).first(),hit=s=>el(s).click(),next=()=>hit('[data-plj-action=next]');
  await p.goto(url+'#'+id);await p.waitForSelector(view+':visible .plj-dock');await p.waitForTimeout(350);
  const snap=async(step,facts,clip,detail='')=>{
   await p.mouse.move(3,5);await p.waitForTimeout(400);await p.evaluate(()=>document.fonts.ready);
   assert.equal(await p.locator('#plj-where').getAttribute('data-plj-number'),String(i+1));
   assert.equal(await p.locator(view).getAttribute('data-plj-step'),String(step));
   assert.ok(p.url().endsWith('#'+id));assert.equal(await p.locator('dialog[open]').count(),0);
   const text=await p.locator(view).innerText();for(const s of facts)assert.ok(text.includes(s),id+': '+s);
   const name=`0${i+1}-${id}${detail}.png`,file=path.join(output,name);
   const options={path:file,animations:'disabled',caret:'hide'};
   if(detail){await el('[data-testid=prediction-feedback]').screenshot(options);}
   else{if(clip)options.clip=clip;await p.screenshot(options);}
   const raw=fs.readFileSync(file);
   screenshots.push({station:i+1,route:'#'+id,step,viewport:[width,height],clip:clip||(detail?'feedback panel':'viewport'),file:name,pixels:[raw.readUInt32BE(16),raw.readUInt32BE(20)],sha256:digest(file),checkedText:facts});console.log(name,step,'OK');
  };
  if(id==='intro'){
   await next();await hit('.tile--start');await hit('.tile--goal');await next();await hit('.intro-step .choice:nth-child(2)');await next();await hit('[data-testid=intro-wave]');
   await next();await hit('.intro-text .choice:nth-child(2)');await p.locator(view+' .intro-text .choice:nth-child(2)').last().click();await next();await el('.intro-step input').fill('8');await hit('.intro-step [type=submit]');await next();await hit('.intro-text .chip');await next();await hit('[data-testid=intro-walk]');await p.waitForSelector('.intro-step .stat-row[data-checked=expanded]');
   await snap(4,['两种方法都走 8 步','29 格']);
  }else if(id==='life'){
   for(let n=1;n<=3;n++)await hit(`ul.nav-match>li:nth-child(${n}) button:nth-child(${n})`);
   await p.waitForSelector('.nx-odometer:visible');await hit('.nx-guide button');await p.waitForSelector('[data-testid=walker] .tile--road');
   await el('[data-testid=walker] input[type=checkbox]').check();await p.locator(view+' [data-testid=walker] .tile--road').last().click();
   await snap(2,['走了 18 步','26 个格子','56 个']);
  }else if(id==='pictures'){
   await hit('.slide-text .choice-list button:nth-child(3)');await next();await hit('.slide-text .choice-list button:nth-child(2)');await next();await hit('.slide-text .choice-list button:nth-child(2)');
   await snap(3,['核心公式解读','(2,3)','(5,1)','答对了'],{x:30,y:171,width:1120,height:775});
  }else if(id==='video'){
   console.log('Video duration',await el('video').evaluate(v=>v.duration));await hit('.video-chapters li:nth-child(3) button');await p.waitForFunction(()=>document.querySelector('#view-video video').currentTime>54);await hit('[data-study=graph]');assert.ok(await el('video').evaluate(v=>v.paused));await hit('[data-study=back-video]');await next();await hit('[data-testid=graph-pick] .chip');
   for(const [g,f] of [['1','11'],['4','6']]){const fields=p.locator(view+' [data-testid=graph-fill] input');await fields.nth(0).fill(g);await fields.nth(1).fill(f);await hit('[data-testid=graph-fill] button');}
   await snap(2,['算对了','B（f=6）','A（f=11）']);
  }else if(id==='primer'){
   await hit('.nx-guide button');await p.keyboard.press('Space');for(let j=0;j<5;j++){await next();await p.waitForTimeout(170);}
   for(const pos of ['1,2','2,2']){await hit('[data-testid=primer-next-step]');await hit('button[aria-label*="('+pos+')"]');await hit('[data-testid=primer-reveal]');}
   await hit('[data-testid=primer-next-step]');await hit('button[aria-label*="(2,1)"]');
   await snap(4,['第 4 / 9 轮','清单里有 6 个待选格子','(2,1)\t3\t5\t8\t7','(2,3)\t3\t5\t8\t8'],{x:16,y:0,width:1148,height:846});
   await hit('[data-testid=primer-reveal]');await p.waitForSelector('[data-testid=primer-step-explanation]');assert.match(await p.locator(view).innerText(),/\(2,1\) 比 \(2,3\) 先加入/);
  }else if(id==='game'){
   await next();for(const xy of ['0,3','1,3','2,3','3,3','4,3','5,3','6,3','6,2'])await hit('.tile[aria-label^="('+xy+')"]');
   await snap(2,['你的路线 8 步 · 最短 8 步','9 个格子','30 个','小区门口 ★★★'],{x:0,y:0,width:1180,height:884});
  }else if(id==='lab'){
   await hit('[data-testid=mission-L02]');await next();await hit('.launch-state button');await p.waitForSelector('#prediction-panel');
   assert.equal(await el('[data-testid=submit-prediction]').isDisabled(),true);await hit('[data-testid=candidate-1-0]');
   await snap(2,['施工区绕行','入队序号 1','第 2 次有效选择前'],{x:84,y:184,width:1342,height:1036});
   await hit('[data-testid=submit-prediction]');await p.waitForSelector('[data-testid=prediction-feedback]');
   await snap(2,['你选择 (1, 0)；实际选择 (1, 0)','排队号 1','首次作答'],null,'-feedback');
  }else{
   const compare=async()=>{await p.selectOption('[aria-label="扩展数量预测"]','astar');await hit('.playground-console .action-primary');await p.waitForSelector('[data-testid=playground-results]');};
   await next();await compare();await hit('[data-study=pin]');await el('select:has(option:text("擦除障碍"))').selectOption({label:'擦除障碍'});await hit('[data-play-cell="4,0"][data-kind=wall]');await compare();
   await p.selectOption('[aria-label=自由地图回放算法]','astar');for(let j=0;j<9;j++)await hit('.playground-controls button:nth-child(2)');
   await snap(2,['只改了 1 格墙','20 → 8','56 → 32','35 → 8','9 / 9 个节点 · 回放完成'],{x:33,y:180,width:1114,height:888});
  }
 }
 assert.deepEqual(errors,[]);assert.equal(new Set(screenshots.map(x=>x.station)).size,8);
 fs.writeFileSync(path.join(doc,'out','station-shots.json'),JSON.stringify({sourceSHA256:digest(site),actor:'AI',engine:'Edge '+browser.version(),offline:true,reducedMotion:'reduce',deviceScaleFactor:1.5,screenshots,errors},null,2)+'\n');
 console.log('PASS: 8 stations and one feedback detail, no HTTP(S) or page errors');
}finally{
 await browser?.close();if(fs.realpathSync(work)===work&&path.dirname(work)===cache&&/^edge-[A-Za-z0-9]{6}$/.test(path.basename(work)))fs.rmSync(work,{recursive:true,maxRetries:4});
}})().catch(e=>{console.error(e);process.exitCode=1});
