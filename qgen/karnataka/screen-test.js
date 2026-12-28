const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const R='/home/claude/quiz/';
global.window={};require(R+'data/karnataka.js');const D=window.KARNATAKA;
// ---- keys against the published answer keys
const key=(s)=>[...s.replace(/\s/g,'')].map(x=>'abcd'.indexOf(x.toLowerCase())>=0?'abcd'.indexOf(x.toLowerCase()):+x-1);
const all=(c,k)=>Object.fromEntries(D[c].flatMap(x=>x[k]).map(q=>[q.year+'-'+q.qno,q]));
const P=all('kpuc2','kbpyq'),K=all('kcet','cetpyq');
const cmp=(n,o,y,a)=>a.forEach((v,i)=>{const q=o[y+'-'+(i+1)];if(!q)console.log(n,y,i+1,'not on site');else if(typeof q.answer==='number'&&q.answer!==v)console.log(n,y,i+1,'KEY DIFFERS site',q.answer+1,'key',v+1)});
// 2nd PUC: options are re-ordered and repeats merged (qgen/kar12), so the keys were compared by content, not by letter
cmp('KCET',K,2026,key('DBCAADDCBDCCCAAABBCACDBBBAABCCBDBBABDDCADCDCABABCCBBDABCDCBB'));
cmp('KCET',K,2025,[1,3,3,1,4,4,4,4,1,3,3,2,4,2,3,2,2,4,1,3,3,2,3,4,3,1,1,1,3,1,2,1,3,4,3,4,1,4,4,3,2,3,1,2,4,4,1,3,3,2,4,2,2,3,1,4,1,1,3,2].map(x=>x-1)); // 31 and 39: same answer, option order differs; 38: options from another set
const app='export const initializeApp=()=>({});';
const s=fs.readFileSync(R+'qgen/jee-adv-dec25/screen-test.js','utf8');const auth=s.match(/const auth='(.*)';/)[1],fst=s.match(/const fst='(.*)';/)[1].replace('["jee","jeem"]','["kpuc2","kcet"]');
(async()=>{const b=await chromium.launch();let errs=[],bad=[];const shots=new Set((process.argv[2]||'').split(','));
await Promise.all([['phone',390,844,1],['split',410,1100,1],['tablet',820,1180,1],['desk',1280,900,0]].map(async([nm,w,h,mob])=>{
 const c=await b.newContext({viewport:{width:w,height:h},hasTouch:!!mob});await c.addInitScript(()=>localStorage.setItem('ap_sess_u1','s1'));const p=await c.newPage();p.on('pageerror',e=>errs.push(nm+': '+e.message));
 await p.route('**/*',r=>{const u=r.request().url();const js=t=>r.fulfill({contentType:'text/javascript',headers:{'access-control-allow-origin':'*'},body:t});
  if(u.includes('firebase-app.js'))return js(app);if(u.includes('firebase-auth.js'))return js(auth);if(u.includes('firebase-firestore.js'))return js(fst);
  const m=u.match(/^http:\/\/app\.test\/([^?#]*)/);if(m){const f=R+(m[1]||'index.html');if(fs.existsSync(f))return r.fulfill({path:f});}return r.abort();});
 await p.goto('http://app.test/index.html?app=1');await p.waitForTimeout(3500);
 for(const cid of['kpuc2','kcet']){await p.evaluate(cid=>go('course',{cid,tab:'practice'}),cid);await p.waitForTimeout(300);await p.screenshot({path:`${nm}-${cid}.png`});
  const sw=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(sw>0)bad.push([nm,cid,'scroll'])}
 await p.evaluate(()=>go('chapter',{cid:'kpuc2',chid:'kp-co'}));await p.waitForTimeout(300);await p.screenshot({path:`${nm}-ch.png`});
 await p.evaluate(()=>go('catalogue'));await p.waitForTimeout(300);await p.screenshot({path:`${nm}-cat.png`,fullPage:true});
 const list=await p.evaluate(()=>['kpuc2','kcet'].flatMap(cid=>CHAPTERS[cid].flatMap(c=>allQs(c).map(q=>[cid,c.id,q.id]))));if(nm==='phone')console.log('n',list.length);
 for(const [cid,ch,id] of list){
  const pre=await p.evaluate(async([cid,ch,id])=>{ME.attempts=[];const q=QIDX[cid][id];await startQuiz({cid,chid:ch,mode:'list',list:[q]});Q.warnings=-99;const el=document.getElementById('qtext');const m=/List-I\b/.test(q.q)?matchParse(q.q):1;
   const n=(q.q.match(/^\([a-zA-Zivx]+\) /gm)||[]).length;
   return{sw:document.documentElement.scrollWidth-innerWidth,mok:!!m&&(m===1||m.left.length+m.right.length===n),raw:(el.innerText+(document.getElementById('opts')?.innerText||'')).match(/[A-Za-zΔ]_[A-Za-z0-9]|\^|<\/?su|\*\*/)?.[0]||0,hint:document.getElementById('pyqTools').style.display}},[cid,ch,id]);
  if(shots.has(id+'@'+nm))await p.screenshot({path:`${nm}-${id}a.png`,fullPage:true});
  const post=await p.evaluate(()=>{const q=Q.cur;showHint();const hint=document.getElementById('hintBox').innerText;const o=typeof q.answer==='number'&&q.options?q.options[q.answer]:null;if(q.type==='written')skipQ();else if(q.type==='num'){document.getElementById('nAns').value='-9';answerSel(false)}else answerQ((q.answer+1)%4);document.querySelectorAll('.cheer,#cheer,#pop').forEach(x=>x.style.display='none');
   return new Promise(r=>setTimeout(async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));const t=document.getElementById('feedback').innerText;r({ana:!!document.querySelector('.ana'),dis:document.getElementById('nextBtn').disabled,sol:q.type==='written'||/Correct answer/.test(t),aim:!q.aimg||[...document.images].some(i=>i.src.includes('img/kar'))&&[...document.images].filter(i=>i.src.includes('img/kar')).every(i=>i.naturalWidth>50),sw:document.documentElement.scrollWidth-innerWidth,raw:t.match(/[A-Za-zΔ]_[A-Za-z0-9]|\^|<\/?su|undefined/)?.[0]||0,leak:o&&o.length>3&&hint.includes(o)?hint:0,gen:/Think about: /.test(hint)&&q.type!=='written'?hint:0})},30))});
  if(shots.has(id+'@'+nm)){await p.waitForTimeout(4200);await p.screenshot({path:`${nm}-${id}b.png`,fullPage:true});}
  const good=await p.evaluate(async([cid,ch,id])=>{const stop=()=>{Q.active=false;clearInterval(Q.timerId);clearInterval(WATCH)};stop();ME.attempts=[];const q=QIDX[cid][id];if(q.type==='written')return true;await startQuiz({cid,chid:ch,mode:'list',list:[q]});Q.warnings=-99;if(q.type==='num'){document.getElementById('nAns').value=q.answer;answerSel(false)}else answerQ(q.answer);const r=Q.asked[0].ok;stop();return r},[cid,ch,id]);
  if(nm==='phone'&&(post.leak||post.gen))console.log('HINT',id,post.leak||post.gen);
  if(pre.sw>0||post.sw>0||!pre.mok||pre.raw||post.raw||pre.hint!=='flex'||!post.ana||!post.dis||!post.sol||!post.aim||!good)bad.push([nm,id,pre,post,good]);
 }await c.close();}));
console.log('bad',bad.length,JSON.stringify(bad.slice(0,12)),'errs',[...new Set(errs)].slice(0,5));await b.close()})();
