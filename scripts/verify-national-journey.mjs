// Run from the repository root: node scripts/verify-national-journey.mjs
// Isolated Edge contexts, never an existing learner profile. No fixture grades or direct writes to progress.
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';
import { mkdtempSync, readFileSync, realpathSync, rmSync } from 'node:fs';
import { basename, dirname, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import assert from 'node:assert/strict';

const root = realpathSync(fileURLToPath(new URL('../', import.meta.url)));
assert.equal(realpathSync(process.cwd()), root);
assert.equal(root, 'D:\\竞赛');
const input = readFileSync(resolve(root, '国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html'));
const file = resolve(root, '国赛/PathLab_AI_v4_国赛版_N2_20261215.html');
const output = readFileSync(file);
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
assert.equal(sha(input), '11b001b6c68dd370a251d46f802c8c2941eb419be4db94c63d962b4954844708');
const i = input.lastIndexOf('</body>');
assert.ok(input.subarray(0, i).equals(output.subarray(0, i)) && input.subarray(i).equals(output.subarray(i + output.length - input.length)));
const html = output.toString();
const extra = output.subarray(i, i + output.length - input.length).toString();
assert.match(extra, /^<style id="pl-journey-style">[\s\S]+<script id="pl-journey-script">[\s\S]+<\/script>\s*$/);
assert.deepEqual(extra.match(/localStorage\.setItem\([^,]+/g), ['localStorage.setItem(storageKey']);
assert.match(extra, /const storageKey = 'pathlab\.journey\.v1'/);
assert.doesNotMatch(extra, /<script src=|@import|\bfetch\(|XMLHttpRequest|\bWebSocket\(/);
const data = JSON.parse(html.split('<script id="pl-national-data" type="application/json">')[1].split('</script>')[0]);
const core = html.split('<script id="pl-national-script">')[1].split('</script>')[0];
const checks = Function('DATA', core.slice(core.indexOf('const NEI'),core.indexOf('/* 一格之差')) + ';return selfCheck()')(data);
assert.equal(checks.length, 8);
for (const check of checks) assert.ok(check.ok, JSON.stringify(check));
console.log('N1 byte identity + selfCheck 8/8', data.cases.main.expect, 'N2 sha256', sha(output));

const work = mkdtempSync(resolve(root, '.n2-check-'));
process.env.TEMP = process.env.TMP = process.env.TMPDIR = work;
const { chromium } = createRequire(new URL('../PathLab-AI/package.json',import.meta.url))('playwright');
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
async function course(){
  const p=await open(), one=s=>p.locator(s).first(), tap=s=>one(s).click();
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('pathlab.journey.v1')));
  for(const [width,height] of [[1440,960],[390,844],[1366,768]]){
    await p.setViewportSize({width,height});
    assert.deepEqual(await p.evaluate(()=>[document.documentElement.scrollWidth,
      [...document.querySelectorAll('button,a,summary,input,select,textarea')].filter(el=>!el.closest('[inert]')&&el.getClientRects().length&&el.getBoundingClientRect().y<innerHeight).length]),[width,5]);
  }
  await p.locator('.plj-glyph').first().hover();assert.equal(await p.locator('.plj-flying,.plj-tracing,.plj-twinkle').count(),0);
  const before=await state();await tap('.plj-reward');await p.waitForSelector('#plj-certificate[data-plj-sample]');
  assert.equal(await p.locator('#plj-fireworks').count(),0);await tap('#plj-certificate [data-plj-action=close]');
  assert.deepEqual(await state(),before);
  await tap('.plj-links [data-plj-action=route]');await tap('#plj-route .plj-award');
  assert.equal(await p.locator('#plj-locked a').count(),8);await p.keyboard.press('Escape');await tap('#plj-start');
  for(const [index,id] of ids.entries()){
    const view='#view-'+id, hit=s=>tap(`${view} ${s}`), next=()=>hit('[data-plj-action=next]'), prev=()=>hit('[data-plj-action=prev]');
    await p.waitForSelector(`${view}[data-plj-step="1"]`);await p.waitForTimeout(120);
    assert.equal((await state()).current,id);assert.equal((await state()).cert.id,'');
    assert.equal(await p.locator('#plj-where').getAttribute('data-plj-number'),String(index+1));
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
    await p.waitForSelector(view+' .plj-review:visible');assert.equal((await state()).stations[id].state,'doing');
    await hit('[data-plj-action=finish]');assert.equal((await state()).stations[id].state,'done');
  }
  await p.waitForSelector('#plj-certificate[open]');assert.equal(await p.locator('#plj-fireworks').count(),0);
  assert.equal((await state()).current,'done');assert.equal(await p.evaluate(()=>document.activeElement.id),'plj-heading');
  const serial=(await state()).cert.id;assert.match(serial,/^PL-\d{8}-[A-F0-9]{4}$/);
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
  console.log('Eight confirmations, resume, personalized PNG, landscape PDF, motion, replay and reduced motion OK');
}
try{
  browser=await chromium.launch({channel:'msedge',downloadsPath:work,args:['--disable-background-networking','--disable-breakpad','--disable-crash-reporter']});
  console.log('AI browser test: Edge',browser.version());await effects();await course();assert.deepEqual(errors,[]);
  console.log('No unexpected HTTP(S), page errors, console errors, or overlapping dialogs observed.');
}finally{
  await browser?.close();
  if(realpathSync(work)===work&&dirname(work)===root&&/^\.n2-check-[a-zA-Z0-9]{6}$/.test(basename(work)))rmSync(work,{recursive:true,maxRetries:4});
}
