// node testrun.js N : answers all 20 questions at 400 px width, checks score and overflow
const {chromium}=require('playwright');(async()=>{const n=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:400,height:850}});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file:///home/claude/arminenglish.github.io/'+n+'/index.html',{waitUntil:'domcontentloaded'});await p.waitForTimeout(800);
const src=require('fs').readFileSync('/home/claude/arminenglish.github.io/'+n+'/index.html','utf8');const Q=eval(src.match(/const Q=(\[[\s\S]*?\}\]);/)[1]);const F=JSON.parse(src.match(/const F=(\{.*?\});/)[1]);
const shots={0:1,3:1,7:1,12:1,14:1,19:1};let over=0;
for(let i=0;i<Q.length;i++){const x=Q[i];const q=await p.textContent('#q');if(x.t!='m'&&q!=x.q)console.log('MISMATCH',i,q);if(new Set(x.a).size!=x.a.length)console.log('dup',i);
 if(x.t=='o'){for(const w of x.a)await p.locator('#opts button:visible',{hasText:w}).filter({hasText:new RegExp('^'+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'$')}).first().click()}
 else if(x.t=='f'){const k=await p.evaluate(([v])=>{const i=[...document.querySelectorAll('#opts img')].findIndex(m=>m.src==v);return i},[F[x.a[0]]]);await p.locator('#opts button').nth(k).click()}
 else await p.locator('#opts button').filter({hasText:new RegExp('^'+x.a[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'$')}).first().click();
 const br=await p.evaluate(()=>[...document.images].filter(m=>!m.hidden&&m.offsetParent&&m.naturalWidth==0).length);if(br)console.log('BROKEN PICTURE',i);over=Math.max(over,await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));if(shots[i])await p.screenshot({path:'/home/claude/work/q'+i+'.png'});await p.click('#next')}
console.log('score',await p.textContent('#score'),'overflow',over,'errors',er);await p.screenshot({path:'/home/claude/work/qend.png'});await b.close()})()
