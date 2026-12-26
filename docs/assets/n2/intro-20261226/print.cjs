// Render the introduction only. Publishing or replacing a package copy is a separate step.
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict');
const dir=fs.realpathSync(__dirname);assert.equal(dir,'D:\\竞赛\\docs\\assets\\n2\\intro-20261226');
const cache=path.join(dir,'.cache');fs.mkdirSync(cache,{recursive:true});assert.equal(cache,fs.realpathSync(cache));
const tmp=fs.mkdtempSync(path.join(cache,'print-'));
for(const k of ['TEMP','TMP','TMPDIR','LOCALAPPDATA','APPDATA','XDG_CACHE_HOME','CRASHPAD_DATABASE_PATH'])process.env[k]=tmp;
const {chromium}=require(path.resolve(dir,'../../../../PathLab-AI/node_modules/playwright'));
let browser;
(async()=>{try{
  browser=await chromium.launch({channel:'msedge',downloadsPath:tmp,args:['--disable-component-update','--disable-background-networking','--no-first-run','--disable-breakpad','--disable-crash-reporter','--disable-extensions','--disable-gpu','--disk-cache-dir='+path.join(tmp,'disk')]});
  const p=await browser.newPage({offline:true,viewport:{width:860,height:1190}}),errors=[];
  p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('external resource')});
  await p.emulateMedia({media:'print'});await p.goto(pathToFileURL(path.join(dir,'作品介绍.html')).href);
  await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});
  const pages=await p.evaluate(()=>Array.from(document.querySelectorAll('.pg'),s=>{
    const bounds=n=>n.getBoundingClientRect(),body=s.querySelector('main'),r=bounds(body),items=[...body.children].map(bounds);
    const overflow=[];
    for(const e of s.querySelectorAll('main>*,h1,h2,h3,td,th,p,img,figure,figcaption,.toc a,.mid>div,.step>div,svg')){
      const b=bounds(e);if(e.closest('main')&&(b.left<r.left-1||b.right>r.right+1||b.bottom>r.bottom+1||b.top<r.top-1)&&e.tagName!=='H1')overflow.push(e.tagName+':'+e.textContent.slice(0,12));
      if(e.scrollWidth>e.clientWidth+2)overflow.push('wide '+e.tagName+':'+e.textContent.slice(0,12));
    }
    for(const a of s.querySelectorAll('a'))if(!a.hash||!document.getElementById(a.hash.slice(1)))overflow.push('link');
    return {id:s.id,free:Math.round(r.bottom-items.at(-1).bottom),gap:Math.floor(Math.min(...items.slice(1).map((x,i)=>x.top-items[i].bottom))),overflow,images:s.querySelectorAll('img').length};
  }));
  console.log('Margins/gaps:',pages.map(x=>x.id+' '+x.free+'/'+x.gap).join('; '));
  const bad=pages.filter(x=>x.free < -1||x.gap<8||x.overflow.length);if(bad.length)console.log('Layout:',bad);
  assert.equal(pages.length,14);assert.deepEqual(errors,[]);assert.equal(pages.reduce((n,p)=>n+p.images,0),16);
  if(!process.argv.includes('--proof'))assert.deepEqual(bad,[]);
  await p.pdf({path:path.join(cache,'intro.pdf'),preferCSSPageSize:true,printBackground:true,outline:false,tagged:true,displayHeaderFooter:false,margin:{top:0,right:0,bottom:0,left:0}});
  if(!bad.length)fs.writeFileSync(path.join(cache,'layout.json'),JSON.stringify({browser:browser.version(),pages,errors},null,2)+'\n');
}finally{
  await browser?.close();if(fs.realpathSync(tmp)===tmp&&path.dirname(tmp)===cache&&/^print-[a-z0-9]{6}$/i.test(path.basename(tmp)))fs.rmSync(tmp,{recursive:true,maxRetries:4});
}})().catch(e=>{console.error(e);process.exitCode=1});
