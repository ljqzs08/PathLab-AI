// Independent N2-only offline browser checks. Run from the repository root.
// The Playwright behavior tests are adapted from the project's journey verifier.
const { createHash }=require('node:crypto');
const { mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync }=require('node:fs');
const { basename, dirname, resolve }=require('node:path');
const { pathToFileURL }=require('node:url');
const assert=require('node:assert/strict');
const start=performance.now();
const folder=realpathSync(resolve(__dirname,'..'));
const root=realpathSync(resolve(folder,'../..'));
const file=resolve(dirname(folder),'N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html');
const output=readFileSync(file);
const sha=createHash('sha256').update(output).digest('hex');
assert.equal(sha,'57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f');
console.log('N2 SHA-256',sha);
const html=output.toString('utf8');
const extra=html.slice(html.indexOf('<style id="pl-journey-style">'),html.lastIndexOf('</body>'));
assert.match(extra, /^<style id="pl-journey-style">[\s\S]+<script id="pl-journey-script">[\s\S]+<\/script>\s*$/);
assert.deepEqual(extra.match(/localStorage\.setItem\([^,]+/g), ['localStorage.setItem(storageKey']);
assert.match(extra, /const storageKey = 'pathlab\.journey\.v1'/);
assert.doesNotMatch(extra, /<script src=|@import|\bfetch\(|XMLHttpRequest|\bWebSocket\(/);
const data = JSON.parse(html.split('<script id="pl-national-data" type="application/json">')[1].split('</script>')[0]);
const core = html.split('<script id="pl-national-script">')[1].split('</script>')[0];
const runChecks = Function('DATA', core.slice(core.indexOf('const NEI'),core.indexOf('/* 一格之差')) + ';return selfCheck()');const checks=runChecks(data);
assert.equal(checks.length, 8);
for (const check of checks) assert.ok(check.ok, JSON.stringify(check));
console.log('selfCheck 8/8');
const lens=Function('DATA',core.slice(core.indexOf('const NEI'),core.indexOf('/* 一格之差'))+';return lensRun(false)')(data);
const stats=lens.runs.map(x=>[x.expanded.length,x.path.length-1]);
assert.deepEqual(stats,[[37,10],[21,10],[14,12]]);
console.log('lens: [expanded,steps]',JSON.stringify(stats));
const cache=resolve(folder,'.cache');mkdirSync(cache,{recursive:true});assert.equal(realpathSync(cache),cache);
const work=mkdtempSync(resolve(cache,'edge-'));
for(const key of ['TEMP','TMP','TMPDIR','APPDATA','LOCALAPPDATA','XDG_CACHE_HOME','CRASHPAD_DATABASE_PATH'])process.env[key]=work;
const { chromium }=require(resolve(root,'PathLab-AI/node_modules/playwright'));
const url = pathToFileURL(file).href, errors = [];
const ids = ['intro','life','pictures','video','primer','game','lab','playground'];
let browser;
async function open(motion='reduce') {
  const p = await browser.newPage({offline:true,viewport:{width:1366,height:768},reducedMotion:motion});
  p.setDefaultTimeout(6000);
  p.on('pageerror', e=>errors.push(e.message));
  p.on('console', e=>{if(e.type()==='error')errors.push(e.text().slice(0,200));});
  p.on('request', r=>{if(/^https?:/.test(r.url()))errors.push('unexpected HTTP(S)');});
  await p.addInitScript(()=>{
    new MutationObserver(()=>{if(document.querySelectorAll('dialog[open]').length>1)console.error('overlapping dialogs');})
      .observe(document,{subtree:true,attributes:true,attributeFilter:['open']});
  });
  await p.goto(url);await p.waitForSelector('#plj-start');return p;
}
async function homeTheme(){
  const p=await open(), toggle=p.locator('#plj-home-theme');
  assert.equal(await toggle.isVisible(),true,'Home needs a day/night switch beside restart');
  const progress=()=>p.evaluate(()=>localStorage.getItem('pathlab.journey.v1'));
  const initial=await progress();
  for(const [width,height] of [[320,740],[360,800],[390,844],[1366,768],[1440,960]]){
    await p.setViewportSize({width,height});
    const b=await toggle.boundingBox(), restart=await p.locator('.plj-restart').boundingBox();
    assert.ok(b.x>=restart.x+restart.width&&b.x+b.width<=width&&Math.abs(b.y-restart.y)<4);
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width);
  }
  console.log('Header: 320/360/390/1366/1440; scroll width OK');
  await toggle.focus();await p.keyboard.press('Space');
  assert.equal(await toggle.getAttribute('aria-checked'),'true');
  assert.equal(await p.evaluate(()=>localStorage.getItem('pathlab-theme')),'dark');
  assert.equal(await toggle.evaluate(b=>b.getAnimations({subtree:true}).length),0);
  assert.equal(await progress(),initial);
  await p.reload();await toggle.waitFor();assert.equal(await toggle.getAttribute('aria-checked'),'true');
  await p.emulateMedia({reducedMotion:'no-preference'});
  const saved=await progress();
  await toggle.hover({position:{x:12,y:18}});
  const x=await toggle.evaluate(b=>b.style.getPropertyValue('--plj-lens-x'));
  await toggle.hover({position:{x:57,y:18}});
  assert.ok(x&&x!==await toggle.evaluate(b=>b.style.getPropertyValue('--plj-lens-x')));
  await toggle.click();assert.equal(await toggle.getAttribute('aria-checked'),'false');
  assert.ok(await toggle.evaluate(b=>b.getAnimations({subtree:true}).some(a=>a.animationName==='plj-shape-blur')));
  await p.mouse.move(10,90);await p.waitForTimeout(750);
  assert.equal(await toggle.evaluate(b=>b.getAnimations({subtree:true}).length),0);
  assert.equal(await p.evaluate(()=>localStorage.getItem('pathlab-theme')),'light');assert.equal(await progress(),saved);
  await p.click('#plj-start');await p.waitForSelector('#view-intro:visible');assert.ok(await toggle.isHidden());
  await p.click('.plj-nav [data-plj-action=theme]');await p.click('.brand');await toggle.waitFor();
  assert.equal(await toggle.getAttribute('aria-checked'),'true');
  await p.close();console.log('Home theme, five header widths, lens, keyboard, reduced motion, persistence and course sync OK');
}
async function effects() {
  const p=await open('no-preference');
  await p.waitForSelector('#nx-opening[open]');await p.click('#nx-film-skip');await p.waitForSelector('.plj-landing[data-plj-seen]');
  const hover=async(selector,x=.7,y=.22)=>{
    const r=await p.locator(selector).first().boundingBox();
    await p.mouse.move(r.x+r.width*x,r.y+r.height*y);
  };
  const peek=p.locator('button.plj-reward');
  assert.equal(await peek.count(),1,'Home reward must be a button');
  const record=()=>p.evaluate(()=>localStorage.getItem('pathlab.journey.v1'));
  const initial=await record();
  const tree='.plj-island use[href="#plj-tree"]';
  const trunk=await p.locator(tree).first().boundingBox();
  const title=p.locator('.plj-glyph');assert.equal(await title.count(),10);
  for(const [i,n] of [1,2,3,4,4,5,6,7,8,'G'].entries()){
    const r=await title.nth(i).boundingBox();await p.mouse.move(r.x+r.width*.5,r.y+r.height*.5);
    await p.waitForFunction(k=>document.querySelector('.plj-location b')?.textContent===String(k),n);
    if(i===1){
      await p.waitForTimeout(170);
      const moved=await p.locator(tree).first().boundingBox();
      assert.ok(Math.abs(trunk.y-moved.y)<1&&Math.abs(trunk.x-moved.x)<1,'trees stay planted while the route lights up');
    }
  }
  await p.mouse.move(8,80);await p.waitForSelector('.plj-twinkle,.plj-flying,.plj-tracing,.plj-scout',{state:'detached'});
  assert.equal(await record(),initial);
  await peek.focus();await p.keyboard.press('Enter');await p.waitForSelector('#plj-certificate[data-plj-sample] #plj-fireworks');
  assert.equal(await p.locator('#plj-student,[data-plj-action=png],[data-plj-action=print]').count(),0);
  assert.deepEqual(await p.locator('.plj-paper li').evaluateAll(nodes=>nodes.map(el=>getComputedStyle(el,'::before').content)),ids.map((_,i)=>`"${i+1}"`));
  await p.click('#plj-certificate [data-plj-action=fire]');
  assert.equal(await p.locator('#plj-fireworks').count(),1);
  await p.keyboard.press('Escape');await p.waitForSelector('#plj-certificate',{state:'detached'});
  assert.equal(await peek.evaluate(b=>b===document.activeElement),true);assert.equal(await record(),initial);
  await hover('.brand');await p.waitForSelector('.brand.plj-neon');
  await hover('.plj-island',.5,.54);await p.waitForSelector('.plj-charged');
  await hover('.plj-links');await p.waitForSelector('.plj-links.plj-reflect');
  await p.click('.plj-links [data-plj-action=route]');
  await p.waitForFunction(()=>document.querySelector('.plj-card').getBoundingClientRect().bottom<innerHeight);
  await p.waitForTimeout(550);await hover('.plj-card');await p.waitForSelector('.plj-card.plj-shimmer');
  await p.click('.plj-card');await p.waitForSelector('#plj-where .plj-flip');
  await p.click('.plj-nav [data-plj-action=theme]');assert.equal(await p.locator('body.light-theme').count(),0);
  await p.click('.plj-nav [data-plj-action=directory]');await p.click('#plj-directory a[href="#playground"]');
  await p.waitForSelector('#view-playground[data-plj-step="1"]');
  for(let j=0;j<2;j++)await p.click('#view-playground [data-plj-action=next]');
  await p.click('#view-playground [data-plj-action=finish]');await p.waitForSelector('#plj-locked[open]');
  assert.equal(await p.locator('#plj-locked a').count(),7);assert.equal(await p.locator('#plj-certificate').count(),0);
  await p.close();console.log('Ten glyphs, preview integrity, four optical effects, theme, skip and out-of-order lock OK');
}
async function skipAndRestart(){
  const p=await open();
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('pathlab.journey.v1')));
  const check=async(id)=>{
    await p.waitForSelector(`#view-${id} .plj-dock [data-plj-action=skip]:visible`);
    assert.equal(await p.locator('.plj-dock:visible [data-plj-action=skip]').count(),1);
    assert.equal(await p.locator('.standalone-notice,[data-plj-action=about]').count(),0);
    const s=await state();assert.equal(s.cert.id,'');assert.equal(s.cert.issuedAt,null);
    assert.ok(ids.every(k=>s.stations[k].state!=='done'&&s.stations[k].doneAt===null));
  };
  assert.equal(await p.locator('.standalone-notice').count(),0,'Removed standalone notice');
  await p.click('#plj-start');
  for(const [i,id] of ids.entries()){
    await check(id);
    if(i===0){await p.click('#view-intro [data-plj-action=next]');await p.waitForSelector('[data-testid=intro-step-2]');}
    if(i===1){
      await p.reload();await check(id);assert.equal((await state()).current,'life');
      await p.click('.brand');await p.waitForSelector('#plj-start');assert.match(await p.locator('#plj-start').innerText(),/第 2 站/);
      await p.click('#plj-start');await check('life');
    }
    if(i===3)await p.setViewportSize({width:390,height:844});
    await p.click(`#view-${id} [data-plj-action=skip]`);
    assert.equal((await state()).stations[id].state,'skipped');
  }
  await p.waitForSelector('#plj-locked[open]');assert.equal(await p.locator('#plj-locked a').count(),8);
  await p.keyboard.press('Escape');await p.click('.plj-nav [data-plj-action=directory]');
  assert.equal(await p.locator('#plj-directory [data-plj-state=skipped]').count(),8);
  await p.keyboard.press('Escape');await p.click('[data-plj-action=restart]:visible');await check('intro');
  await p.waitForSelector('[data-testid=intro-step-1]');
  assert.ok(Object.values((await state()).stations).every(s=>s.step===1&&s.state!=='skipped'));
  await p.click('.plj-toast [data-plj-action=undo]');await p.waitForFunction(()=>Object.values(JSON.parse(localStorage.getItem('pathlab.journey.v1')).stations).every(s=>s.state==='skipped'));
  await p.close();console.log('No notice; all eight skips, resume, lock, restart and undo OK');
}
async function course(fillGap=false){
  const shot=async(s,n)=>{ if(fillGap){await p.mouse.move(4,4);await p.locator(s).screenshot({path:resolve(folder,'assets',n+'.png'),animations:'disabled',caret:'hide'});} };
  const p=await open(), one=s=>p.locator(s).first(), tap=s=>one(s).click();
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('pathlab.journey.v1')));
  for(const [width,height] of [[1440,960],[390,844],[1366,768]]){
    await p.setViewportSize({width,height});
    assert.deepEqual(await p.evaluate(()=>[document.documentElement.scrollWidth,
      [...document.querySelectorAll('button,a,summary,input,select,textarea')].filter(el=>!el.closest('[inert]')&&el.getClientRects().length&&el.getBoundingClientRect().y<innerHeight).length]),[width,7]);
  }
  await p.locator('.plj-glyph').first().hover();assert.equal(await p.locator('.plj-flying,.plj-tracing,.plj-twinkle').count(),0);
  await shot('.plj-landing','home');const before=await state();await tap('.plj-reward');await p.waitForSelector('#plj-certificate[data-plj-sample]');
  await shot('#plj-certificate','preview');assert.equal(await p.locator('#plj-fireworks').count(),0);await tap('#plj-certificate [data-plj-action=close]');
  assert.deepEqual(await state(),before);
  await tap('.plj-links [data-plj-action=route]');await tap('#plj-route .plj-award');
  assert.equal(await p.locator('#plj-locked a').count(),8);await p.keyboard.press('Escape');await tap('#plj-start');
  const order=fillGap?[...ids,'game']:ids;
  for(const [visit,id] of order.entries()){
    const index=ids.indexOf(id);
    if(visit===8){
      await p.waitForSelector('#plj-locked[open]');assert.equal(await p.locator('#plj-locked a').count(),1);
      assert.equal(await p.locator('#plj-locked a').getAttribute('href'),'#game');
      assert.equal((await state()).cert.id,'');assert.equal((await state()).stations.game.state,'skipped');
      await shot('#plj-locked','locked');await p.click('#plj-locked a');
    }
    const view='#view-'+id, hit=s=>tap(`${view} ${s}`), next=()=>hit('[data-plj-action=next]'), prev=()=>hit('[data-plj-action=prev]');
    await p.waitForSelector(`${view}[data-plj-step="1"]`);await p.waitForTimeout(120);
    assert.equal((await state()).current,id);assert.equal((await state()).cert.id,'');
    assert.equal(await p.locator('#plj-where').getAttribute('data-plj-number'),String(index+1));
    if(fillGap&&visit===5){await hit('[data-plj-action=skip]');continue;}
    if(id==='pictures'){
      await p.goto(url+'#home');await p.waitForSelector('.plj-reward:visible');
      const partial=await state();await tap('.plj-reward');await p.waitForSelector('#plj-certificate[data-plj-sample]');
      assert.match(await p.locator('#plj-certificate .plj-private').innerText(),/还差 6 站/);
      assert.deepEqual(await state(),partial);await tap('#plj-certificate [data-plj-action=learn]');
      await p.waitForSelector('#view-pictures:visible');await p.waitForSelector('#plj-certificate',{state:'detached'});
    }
    if(id==='intro'){
      await next();await prev();await next();await hit('.tile--start');await hit('.tile--goal');
      await next();await hit('.intro-step .choice:nth-child(2)');await next();await hit('[data-testid=intro-wave]');
      await next();await hit('.intro-text .choice:nth-child(2)');await p.locator('.intro-text .choice:nth-child(2)').last().click();
      await next();await p.fill('.intro-step input','8');await hit('.intro-step [type=submit]');
      await next();await hit('.intro-text .chip');await next();await hit('[data-testid=intro-walk]');
      await p.waitForSelector('.intro-step .stat-row[data-checked=expanded]');await next();
    }else if(id==='life'){
      for(let n=1;n<=3;n++)await hit(`ul.nav-match>li:nth-child(${n}) button:nth-child(${n})`);
      await p.waitForSelector('.nx-odometer:visible');await hit('.nx-guide button');await hit('[data-testid=walker] .tile--road');await next();
    }else if(id==='pictures'){
      for(let j=1;j<=4;j++){await p.waitForSelector(`${view}[data-plj-step="${j}"]`);await hit('.slide-text .choice-list button:nth-child(3)');if(j<4)await next();}
    }else if(id==='video'){
      await p.selectOption('[aria-label="视频播放速度"]','1.25');await hit('.video-chapters li:nth-child(3) button');
      await p.waitForFunction(()=>document.querySelector('#view-video video').currentTime>54);
      await hit('[data-study=graph]');assert.ok(await one(view+' video').evaluate(e=>e.paused));
      await hit('[data-study=back-video]');await hit('[data-study=rewind]');await next();await hit('[data-testid=graph-pick] .chip');
      await p.waitForSelector('[data-testid=graph-fill]');await next();
    }else if(id==='primer'){
      await hit('.nx-guide button');await p.keyboard.press('Space');
      for(let j=0;j<6;j++){await next();await p.waitForTimeout(110);}
      for(const item of await p.locator('.primer-test .primer-question').all())await item.locator('input').first().check();
      await hit('[data-testid^="primer-finish-"]');await p.waitForSelector('.primer-report');
    }else if(id==='game'){
      await next();await hit('.tile.nx-reachable');await p.waitForFunction(()=>document.querySelector('.nx-distance').innerText.includes('已走 1 步'));
      await hit('.game-actions button');await next();
    }else if(id==='lab'){
      await hit('[data-testid=mission-L02]');await hit('[data-testid=mission-L01]');await next();await hit('.launch-state button');
      await p.waitForSelector('#prediction-panel');assert.ok(await one('[data-testid=submit-prediction]').isDisabled());await next();
    }else{
      await hit('.playground-cell[data-kind=road]');await next();await p.selectOption('[aria-label="扩展数量预测"]','astar');
      await hit('.playground-console .action-primary');await hit('[data-study=pin]');await next();
    }
    await p.waitForSelector(view+' .plj-review:visible');assert.equal((await state()).stations[id].state,visit===8?'skipped':'doing');
    if(fillGap&&visit===7)assert.doesNotMatch(await p.locator(view+' [data-plj-action=finish]').innerText(),/领取/);
    await hit('[data-plj-action=finish]');assert.equal((await state()).stations[id].state,'done');
  }
  await p.waitForSelector('#plj-certificate[open]');assert.equal(await p.locator('#plj-fireworks').count(),0);
  assert.equal((await state()).current,'done');assert.equal(await p.evaluate(()=>document.activeElement.id),'plj-heading');
  await shot('#plj-certificate','signed');const serial=(await state()).cert.id;assert.match(serial,/^PL-\d{8}-[A-F0-9]{4}$/);
  await p.fill('#plj-student','示例');await p.keyboard.press('Escape');await p.waitForFunction(()=>document.activeElement?.dataset.pljAction==='finish');
  await p.goto(url+'#home');await p.reload();await tap('.plj-reward');assert.equal(await p.locator('#plj-certificate[data-plj-sample]').count(),0);assert.equal((await state()).cert.id,serial);assert.equal(await p.inputValue('#plj-student'),'示例');
  const [dl]=await Promise.all([p.waitForEvent('download'),tap('[data-plj-action=png]')]);
  const png=readFileSync(await dl.path());assert.equal(dl.suggestedFilename(),`PathLab-结业证书-${serial.slice(3,11)}.png`);
  assert.deepEqual([png.readUInt32BE(16),png.readUInt32BE(20)],[2048,1448]);
  const pdf=(await p.pdf({preferCSSPageSize:true,printBackground:true})).toString('latin1');
  assert.equal(pdf.match(/\/Type \/Page\b/g)?.length,1);assert.match(pdf,/\/MediaBox\s*\[0 0 84\d[.\d]* 59\d/);
  await p.emulateMedia({reducedMotion:'no-preference'});await tap('[data-plj-action=fire]');await p.waitForSelector('#plj-fireworks');
  await p.waitForSelector('#plj-fireworks',{state:'detached',timeout:5800});await tap('[data-plj-action=fire]');await p.waitForSelector('#plj-fireworks');
  await p.keyboard.press('Escape');await p.waitForSelector('#plj-fireworks',{state:'detached'});
  await p.click('[data-plj-action=restart]:visible');await p.waitForSelector('#view-intro [data-testid=intro-step-1]');
  const fresh=await state();assert.equal(fresh.cert.id,'');assert.equal(fresh.current,'intro');
  assert.ok(Object.values(fresh.stations).every(s=>!s.doneAt&&s.step===1));
  await p.click('.brand');await p.click('.plj-reward');await p.waitForSelector('#plj-certificate[data-plj-sample]');
  assert.equal(await p.locator('#plj-student,[data-plj-action=png],[data-plj-action=print]').count(),0);
  await p.keyboard.press('Escape');await p.waitForSelector('#plj-certificate',{state:'detached'});
  await tap('#plj-start');await tap('.plj-nav [data-plj-action=directory]');await tap('#plj-directory [data-plj-action=undo]');
  await p.waitForSelector('#plj-start:visible');assert.equal((await state()).cert.id,serial);
  await tap('.plj-links [data-plj-action=route]');await tap('#plj-route [href="#life"]');
  await tap('#view-life [data-plj-action=skip]');await p.waitForSelector('#view-pictures:visible');
  assert.equal((await state()).cert.id,serial);assert.equal((await state()).stations.life.state,'done');
  await p.close();console.log(fillGap?'Skip 6 → 7 → 8 → lock → finish 6 → issue OK':'Eight confirmations in order OK','; resume, PNG, PDF, animation and restart OK');
}
(async()=>{try{
  browser=await chromium.launch({channel:'msedge',downloadsPath:work,args:['--disable-background-networking','--no-first-run','--disable-extensions','--disable-component-update','--disable-breakpad','--disable-crash-reporter','--disk-cache-dir='+resolve(work,'disk')]});
  console.log('AI browser test: Edge',browser.version());
  await homeTheme(); await skipAndRestart(); await effects(); await course(true); await course(false);
  // Negative control: only the expected answer in an in-memory copy is varied.
  // A verifier that merely repeated its answer key would fail this check.
  const testData=structuredClone(data), gateIndex=Object.keys(data.cases).length;
  assert.equal(testData.cases.main.expect.openPath,4);
  testData.cases.main.expect.openPath=5;
  const probe=runChecks(testData);
  assert.deepEqual(probe.flatMap((row,i)=>row.ok?[]:[i]),[gateIndex]);
  assert.equal(probe[gateIndex].actual,checks[gateIndex].actual);
  assert.match(probe[gateIndex].actual,/开 4 步/);
  assert.match(probe[gateIndex].expect,/开 5 步/);
  assert.deepEqual(runChecks(data),checks);
  console.log('gate control: expected 5, computed 4; mismatch detected 1/8');
  console.log('original data rechecked: 8/8');
  assert.deepEqual(errors,[]);
  console.log('No unexpected HTTP(S), page errors, console errors, or overlapping dialogs observed.');
}finally{
  await browser?.close();
  if(realpathSync(work)===work&&dirname(work)===cache&&/^edge-[A-Za-z0-9]{6}$/.test(basename(work))) rmSync(work,{recursive:true,maxRetries:4});
}
console.log('PASS: offline journey / elapsed',((performance.now()-start)/1000).toFixed(2),'s');
})().catch(e=>{console.error(e);process.exitCode=1});
