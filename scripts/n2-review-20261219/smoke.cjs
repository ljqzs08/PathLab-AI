// Local, read-only smoke test for either the trial or the final extracted review set.
const fs = require('node:fs'), path = require('node:path');
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
const root=path.resolve(__dirname,'../..'),scratch=path.resolve(root,'.n2-check-e094');
const base=path.resolve(scratch,process.argv[2],'N2核心参赛材料-20261219');
assert.equal(root,'D:\\竞赛');assert.ok(base.startsWith(scratch+path.sep));
const work=fs.mkdtempSync(path.join(scratch,'edge-'));
for(const k of ['TMPDIR','TEMP','TMP','APPDATA','LOCALAPPDATA','XDG_CACHE_HOME','CRASHPAD_DATABASE_PATH'])process.env[k]=work;
const {chromium}=require(path.join(root,'PathLab-AI/node_modules/playwright'));
const errors=[];
const start=pathToFileURL(path.join(base,'00-材料汇总与提交核查.html')).href;
const snap=(p,id)=>p.screenshot({path:path.join(scratch,id+'.png'),animations:'disabled'});
async function test(browser,w){
  const p=await browser.newPage({offline:true,viewport:{width:w,height:w<600?844:900},reducedMotion:'reduce'});
  p.setDefaultTimeout(12000);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('console',e=>{if(e.type()==='error') errors.push(e.text().slice(0,130));});
  p.on('request',r=>{if(/^https?:/i.test(r.url()))errors.push('Unexpected web request');});
  const fits=async()=>{assert(await p.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1),decodeURI(p.url()));};
  await p.goto(start);await fits();await snap(p,'overview-'+w);
  assert.equal(await p.locator('tr[data-rule]').count(),18);
  assert.equal(await p.locator('tr[data-file]').count(),require('node:fs').readdirSync(path.join(base,'带视频版'),{recursive:true,withFileTypes:true}).filter(x=>x.isFile()).length);
  for(let i=0;i<2;i++){
    await p.goto(start);await p.locator('.edition').nth(i).click();await p.waitForSelector('.tocmain');
    const home=p.url();await fits();assert.equal(await p.locator('.tocmain a').count(),7-i);
    assert.equal(await p.locator('a[href*=".mp4"]').count()>0,i===0);
    if(!i)await snap(p,'home-'+w);
    await p.locator('.rail a[href$="#photos"]').click();await p.waitForSelector('#photos:target');await fits();
    assert.equal(await p.locator('#photos figure').count(),15);
    await p.locator('#photos img').first().evaluate(img=>img.decode());if(!i&&w>600)await snap(p,'photos-'+w);
    await p.locator('button.expand').click();assert.equal(await p.locator('details.snap[open]').count(),57);
    await fits();await p.locator('button.expand').click();await p.locator('#hover a[href$="#g210251f"]').click();
    await p.waitForSelector('#g210251f[open]');await fits();
    await p.goto(home);await p.locator('.tocmain a').nth(5).click();await p.waitForSelector('#s7');await fits();
    if(!i&&w>600){
      await p.goto(home);await p.locator('.hero a[href$=".mp4"]').click();
      await p.waitForFunction(()=>document.querySelector('video')?.readyState>=1);
      const v=await p.locator('video').evaluate(v=>[v.videoWidth,v.videoHeight,v.duration]);assert.deepEqual(v,[1920,1080,420]);
    }
    await p.goto(home);await p.locator('.btn.gold').click();await p.waitForSelector('#plj-start');
    await p.click('#plj-start');await p.waitForSelector('#view-intro:visible .plj-dock');
  }
  await p.close();console.log('PASS',w,'both editions opened independently; photos, links, evidence, Git and station 1');
}
(async()=>{
  const browser=await chromium.launch({channel:'msedge',downloadsPath:work,args:['--disable-background-networking','--no-first-run','--disable-extensions','--disable-component-update','--disable-breakpad','--disable-crash-reporter','--disk-cache-dir='+path.join(work,'disk')]});
  try{console.log('Edge',browser.version());for(const width of [1366,390])await test(browser,width);assert.deepEqual(errors,[]);console.log('PASS offline, no unexpected network or page errors');}
  finally{await browser.close();}
})().catch(err=>{console.error(err);console.error(errors);process.exitCode=1});
