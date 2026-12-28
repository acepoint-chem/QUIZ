const CH=process.argv[2].split(','),SHOT=(process.argv[3]||'').split(',');
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs'),path=require('path');const R='/home/claude/quiz/';
const app='export const initializeApp=()=>({});';
const auth='export const getAuth=()=>({});export const onAuthStateChanged=(a,cb)=>{setTimeout(()=>cb({uid:"u1",email:"s@x.com",displayName:"Test",emailVerified:true}),0)};export class GoogleAuthProvider{setCustomParameters(){}};export const signInWithPopup=async()=>{};export const signOut=async()=>{};';
const fst='const U={name:"Test",email:"s@x.com",phone:"+91 1",cls:"12",courses:["cbse12","cbse10"],session:"s1",created:1,intro:1,introSeen:1};const S=(d)=>({exists:()=>!!d,data:()=>d||{},docs:[]});export const initializeFirestore=()=>({});export const getFirestore=()=>({});export const doc=(d,...p)=>p.join("/");export const collection=(d,...p)=>p.join("/");export const getDoc=async p=>S(p==="users/u1"?U:null);export const getDocs=async()=>({docs:[],forEach(){},size:0,empty:true});export const setDoc=async(p,v)=>{Object.assign(U,p==="users/u1"?v:{})};export const updateDoc=setDoc;export const addDoc=async()=>({id:"x"});export const deleteDoc=async()=>{};export const query=(...a)=>a[0];export const where=()=>0;export const orderBy=()=>0;export const limit=()=>0;export const onSnapshot=()=>()=>{};export const serverTimestamp=()=>0;export const arrayUnion=()=>0;export const increment=()=>0;export const deleteField=()=>0;export const writeBatch=()=>({set(){},update(){},delete(){},commit:async()=>{}});';
(async()=>{const b=await chromium.launch();let errs=[],bad=[];
for(const [nm,w,h,mob] of [['phone',390,844,1],['split',410,1100,1],['tablet',820,1180,1],['desk',1280,900,0]]){
 const c=await b.newContext({viewport:{width:w,height:h},hasTouch:!!mob});await c.addInitScript(()=>localStorage.setItem('ap_sess_u1','s1'));const p=await c.newPage();p.on('pageerror',e=>errs.push(nm+': '+e.message));
 await p.route('**/*',r=>{const u=r.request().url();const js=t=>r.fulfill({contentType:'text/javascript',headers:{'access-control-allow-origin':'*'},body:t});
  if(u.includes('firebase-app.js'))return js(app);if(u.includes('firebase-auth.js'))return js(auth);if(u.includes('firebase-firestore.js'))return js(fst);
  const m=u.match(/^http:\/\/app\.test\/([^?#]*)/);if(m){const f=R+(m[1]||'index.html');if(fs.existsSync(f))return r.fulfill({path:f});}return r.abort();});
 await p.goto('http://app.test/index.html?app=1');await p.waitForTimeout(2500);

 await p.evaluate(()=>{window.CO=c=>c.startsWith('c10')?'cbse10':'cbse12'});for(const ch of CH){const ids=await p.evaluate(ch=>chapterOf(CO(ch),ch).pyq.map(q=>q.id),ch);
 for(const id of ids){
  const r=await p.evaluate(async([ch,id])=>{document.querySelectorAll('dialog[open]').forEach(d=>d.close());ME.attempts=[];const q=chapterOf(CO(ch),ch).pyq.find(x=>x.id===id);await startQuiz({cid:CO(ch),chid:ch,mode:'list',list:[q]});Q.warnings=-99;const t=document.getElementById('qtext').innerText;return {w:q.type==='written',badge:!!document.querySelector('.askd'),sw:document.documentElement.scrollWidth-innerWidth,raw:/[_^]|undefined/.test(t),match:/List-I/.test(q.q)?!!document.querySelector('.mtab'):true}},[ch,id]);
  if(SHOT.includes(id))await p.screenshot({path:`${nm}-${id}a.png`,fullPage:true});
  if(r.raw)r.t=await p.evaluate(()=>{const t=document.getElementById("qtext").innerText;return t.slice(Math.max(0,t.search(/[_^]/)-30),t.search(/[_^]/)+20)});const z=await p.evaluate(async()=>{const q=Q.cur;if(q.type==='written'){Q.wShow(null);window._m=kwCheck(q.answer,q.keywords).missing.length}else answerQ((q.answer+1)%4);await new Promise(r=>setTimeout(r,40));const t=document.getElementById('app').innerText;const o={x:(t.match(/.{0,25}[_^]\\{?\\w.{0,10}/)||[""])[0],sw:document.documentElement.scrollWidth-innerWidth,raw:/[_^]\{?\w|undefined/.test(t),miss:(q.type==='written'?window._m:0),ways:!!document.querySelector('.ways')};return o});
  if(SHOT.includes(id))await p.screenshot({path:`${nm}-${id}b.png`,fullPage:true});
  if(r.sw>0||z.sw>0||!r.badge||r.raw||z.raw||!r.match||z.miss||!z.ways)bad.push([nm,id,r,z]);
  await p.evaluate(()=>{Q.active=false;clearInterval(Q.timerId);clearInterval(WATCH)});
 }}console.log(nm,'done');await c.close();}
console.log('bad',bad.length,JSON.stringify(bad.slice(0,6)),'errs',[...new Set(errs)]);await b.close()})();