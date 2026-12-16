const [COMMAND, SHELL_DIR, RUNTIME_DIR, WORK_DIR] = ["/usr/local/bin/frame-emulator","/opt/frame-emulator/cache/shell/from-fad1c211dce9b5a8/ad82cdee2a40efe8c85fdf9d6d9e25a5547c2d50","/opt/frame-emulator/cache/runtime-checked-8c27e07157be02c7","/opt/frame-emulator/run"];
const PLAYWRIGHT="/opt/node-tools/node_modules/playwright-core";
const TYPE_FILES="/opt/frame-emulator/run/type-f3c7rtt1", PROJECT=process.env.PROJ;
const W=+process.env.VW||390;
const EXTRA=["--contract","0.2.47","--caps-from-meta","--project",PROJECT];
const { spawn } = require("node:child_process"), { once } = require("node:events");
const fs=require("node:fs"),path=require("node:path"),readline=require("node:readline");
process.env.NO_PROXY ??= "127.0.0.1,localhost"; delete process.env.NODE_OPTIONS;
const Module=require("node:module"),lookIn=Module._resolveLookupPaths;
Module._resolveLookupPaths=(...a)=>lookIn(...a)?.filter(d=>(d+"/").startsWith(PLAYWRIGHT+"/"))??null;
process.env.WS_NO_BUFFER_UTIL=process.env.WS_NO_UTF_8_VALIDATE="1";
const {chromium}=require(PLAYWRIGHT+"/index.js");
const out=fs.mkdtempSync(path.join(WORK_DIR,"mob-"));
(async()=>{
 const serve=spawn(COMMAND,["serve",TYPE_FILES,"--shell-dir",SHELL_DIR,"--runtime-dir",RUNTIME_DIR,...EXTRA],{stdio:["ignore","pipe","ignore"]});
 const ended=once(serve,"exit");
 try{
  const [line]=await Promise.race([once(readline.createInterface({input:serve.stdout}),"line"),ended.then(()=>[""])]);
  const ready=JSON.parse(line);
  const browser=await chromium.connectOverCDP(ready.cdp);
  const page=await browser.contexts()[0].newPage();
  if(process.env.DARK) await page.emulateMedia({colorScheme:"dark"});
  await page.setViewportSize({width:W,height:844});
  await page.goto(ready.shellUrl);
  try{await page.waitForFunction(()=>(window.__frameEmulator?.diag()?.marks??[]).some(m=>m.ev==="ready"),null,{timeout:15000});}catch{}
  await page.waitForTimeout(4000);

  let fr=null;for(const f of page.frames()){try{if(await f.evaluate(()=>!!document.querySelector('.rt'))){fr=f;break;}}catch{}}
  const R={};
  await fr.evaluate(()=>{document.querySelector('#dejstva').scrollIntoView();});
  await page.waitForTimeout(3500);
  await fr.evaluate(()=>window.scrollTo(0,0));
  R.facts=await fr.evaluate(()=>document.querySelector('#dejstva').outerHTML);
  R.tabs=[];
  const nt=await fr.evaluate(()=>document.querySelectorAll('[role=tab]').length);
  for(let i=0;i<nt;i++){
    await fr.evaluate(i=>document.querySelectorAll('[role=tab]')[i].click(),i);
    await page.waitForTimeout(250);
    R.tabs.push(await fr.evaluate(()=>document.querySelector('[role=tabpanel]').innerHTML));
  }
  await fr.evaluate(()=>document.querySelectorAll('[role=tab]')[0].click());
  await page.waitForTimeout(250);
  R.faq=[];
  const nf=await fr.evaluate(()=>document.querySelectorAll('#faq button').length);
  for(let i=0;i<nf;i++){
    await fr.evaluate(i=>{const b=document.querySelectorAll('#faq button');if(b[i].getAttribute('aria-expanded')!=='true')b[i].click();},i);
    await page.waitForTimeout(250);
    R.faq.push(await fr.evaluate(i=>{const b=document.querySelectorAll('#faq button')[i];return b.parentElement.children[1].innerHTML;},i));
  }
  await fr.evaluate(()=>{const b=document.querySelectorAll('#faq button');for(let i=b.length-1;i>0;i--)if(b[i].getAttribute('aria-expanded')==='true')b[i].click();b[0].getAttribute('aria-expanded')!=='true'&&b[0].click();});
  await page.waitForTimeout(300);
  await fr.evaluate(()=>document.querySelector('.bg').click());
  await page.waitForTimeout(300);
  R.menu=await fr.evaluate(()=>document.querySelector('.mm').outerHTML);
  await fr.evaluate(()=>{const c=document.querySelector('.mm button');c.click();});
  await page.waitForTimeout(300);
  R.root=await fr.evaluate(()=>document.querySelector('.rt').outerHTML);
  R.menuClosed=await fr.evaluate(()=>!document.querySelector('.mm'));
  R.faqOpen=await fr.evaluate(()=>[...document.querySelectorAll('#faq button')].map(b=>b.getAttribute('aria-expanded')));
  fs.writeFileSync(process.env.OUTJ,JSON.stringify(R));
  console.log("ok",R.tabs.length,R.faq.length,R.menuClosed,R.faqOpen.join(","),R.root.length);
 }catch(e){console.error("failed",String(e).slice(0,800));}
 finally{serve.kill("SIGTERM");await Promise.race([ended,new Promise(r=>setTimeout(r,10000))]);}
 process.exit(0);
})();
