// Reprint the local HTML with the repository's existing Playwright and installed Edge.
const fs=require('node:fs'), path=require('node:path'), {pathToFileURL}=require('node:url');
const dir=fs.realpathSync(path.resolve(__dirname,'..'));
if(dir!=='D:\\竞赛\\国赛\\techdoc_20261219_r2')throw Error('Check the project output path first.');
const review=process.argv.includes('--review'), stem=review?'review':'doc';
const cache=path.join(dir,'.cache');fs.mkdirSync(cache,{recursive:true});
const temp=fs.mkdtempSync(path.join(cache,'print-'));
for(const v of ['TMP','TEMP','TMPDIR','LOCALAPPDATA','APPDATA','XDG_CACHE_HOME','CRASHPAD_DATABASE_PATH'])process.env[v]=temp;
const {chromium}=require(path.resolve(dir,'../../PathLab-AI/node_modules/playwright'));
(async()=>{let browser;try{
  browser=await chromium.launch({channel:'msedge',headless:true,args:['--disable-component-update','--disable-background-networking','--disable-crash-reporter','--disable-breakpad','--disable-extensions','--no-first-run','--disable-gpu','--disk-cache-dir='+path.join(temp,'disk')]});
  const p=await browser.newPage({offline:true,viewport:{width:940,height:1190}}), errors=[];
  p.on('request',r=>{if(/^https?:/i.test(r.url()))errors.push('unexpected external resource')});p.on('pageerror',e=>errors.push(e.message));
  await p.emulateMedia({media:'print'});await p.goto(pathToFileURL(path.join(dir,'src',stem+'.html')).href);await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});
  const res=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((page,i)=>{
    const q=s=>[...page.querySelectorAll(s)],body=page.querySelector('main'),pr=page.getBoundingClientRect(),bounds=body?.getBoundingClientRect()||pr;
    const out=[];const kids=body?[...body.children]:[];
    for(const el of kids){const r=el.getBoundingClientRect();if(r.bottom>bounds.bottom+1||r.left<bounds.left-1||r.right>bounds.right+1)out.push(el.tagName+':'+el.textContent.slice(0,12)+' '+(r.bottom-bounds.bottom).toFixed(1))}
    for(const el of q('main td,main th,main pre,.station,dd,.toc a'))if(el.scrollWidth-el.clientWidth>2)out.push('horizontal '+el.textContent.slice(0,16));
    for(const v of q('svg.graphic')){const r=v.getBoundingClientRect();for(const t of v.querySelectorAll('text')) {const b=t.getBoundingClientRect();if(b.x<r.x-1||b.right>r.right+1||b.y<r.y-2||b.bottom>r.bottom+2)out.push('svg '+t.textContent)}}
    for(const el of q('main img,.tocBlock a,.front h1,.coverlinks,.page>header,.page>footer')){
      const b=el.getBoundingClientRect(); if(b.x<pr.x-1||b.right>pr.right+1||b.y<pr.y-1||b.bottom>pr.bottom+1)out.push('bounds '+el.tagName);
    }
    if (i===0 && page.classList.contains('cover')){const title=q('h1')[0], brand=q('.minorbrand')[0];
      if(title.textContent!=='《A*算法实验室》'||title.offsetHeight>95||parseFloat(getComputedStyle(title).fontSize)<3*parseFloat(getComputedStyle(brand).fontSize))out.push('cover hierarchy');
      if(q('.coverlinks')[0].getBoundingClientRect().bottom>pr.top+pr.height*.90)out.push('cover links');}
    const free=kids.length?(bounds.height-kids.reduce((a,x)=>a+x.getBoundingClientRect().height,0))/(kids.length-1):0;
    return {page:i+1,height:page.scrollHeight-page.clientHeight,width:page.scrollWidth-page.clientWidth,gap:+free.toFixed(1),out,red:q('.red,.risk').length,blue:q('.blue,.def').length,fig:q('figcaption').length,tbl:q('table').length};
  }));
  console.log('Pages / mean gap (px):',res.map(x=>x.page+':'+x.gap).join(' '));
  let bad=res.filter(r=>r.out.length||r.width>1||r.height>1||r.gap<0);if(bad.length)console.log(JSON.stringify(bad));
  const proof=process.argv.includes('--proof');
  if((bad.length||errors.length||res.length!==(review?4:30))&&!proof)throw Error('Layout/asset count check failed: '+errors.join(', '));
  await p.pdf({path:path.join(dir,'.cache/'+stem+'.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true,outline:false,displayHeaderFooter:false,margin:{top:0,right:0,bottom:0,left:0}});
  if(!proof)fs.writeFileSync(path.join(dir,'out/'+stem+'-layout.json'),JSON.stringify({browser:browser.version(),pages:res,externalOrErrors:errors},null,2)+'\n');
}finally{await browser?.close();if(fs.realpathSync(temp)===temp && path.dirname(temp)===cache && /^print-[a-zA-Z0-9]{6}$/.test(path.basename(temp)))fs.rmSync(temp,{recursive:true,force:true,maxRetries:4});}})().catch(e=>{console.error(e);process.exitCode=1});
