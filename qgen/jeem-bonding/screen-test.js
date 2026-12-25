const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs'),path=require('path');const R='/home/claude/quiz/';
const app='export const initializeApp=()=>({});';
const auth='export const getAuth=()=>({});export const onAuthStateChanged=(a,cb)=>{setTimeout(()=>cb({uid:"u1",email:"s@x.com",displayName:"Test",emailVerified:true}),0)};export class GoogleAuthProvider{setCustomParameters(){}};export const signInWithPopup=async()=>{};export const signOut=async()=>{};';
const fst='const U={name:"Test",email:"s@x.com",phone:"+91 1",cls:"12",courses:["jeem"],session:"s1",created:1,intro:1,introSeen:1};const S=(d)=>({exists:()=>!!d,data:()=>d||{},docs:[]});export const initializeFirestore=()=>({});export const getFirestore=()=>({});export const doc=(d,...p)=>p.join("/");export const collection=(d,...p)=>p.join("/");export const getDoc=async p=>S(p==="users/u1"?U:null);export const getDocs=async()=>({docs:[],forEach(){},size:0,empty:true});export const setDoc=async(p,v)=>{Object.assign(U,p==="users/u1"?v:{})};export const updateDoc=setDoc;export const addDoc=async()=>({id:"x"});export const deleteDoc=async()=>{};export const query=(...a)=>a[0];export const where=()=>0;export const orderBy=()=>0;export const limit=()=>0;export const onSnapshot=()=>()=>{};export const serverTimestamp=()=>0;export const arrayUnion=()=>0;export const increment=()=>0;export const deleteField=()=>0;export const writeBatch=()=>({set(){},update(){},delete(){},commit:async()=>{}});';
(async()=>{const b=await chromium.launch();let errs=[],bad=[];
for(const [nm,w,h,mob] of [['phone',390,844,1],['split',410,1100,1],['tablet',820,1180,1],['desk',1280,900,0]]){
 const c=await b.newContext({viewport:{width:w,height:h},hasTouch:!!mob});await c.addInitScript(()=>localStorage.setItem('ap_sess_u1','s1'));const p=await c.newPage();p.on('pageerror',e=>errs.push(nm+': '+e.message));
 await p.route('**/*',r=>{const u=r.request().url();const js=t=>r.fulfill({contentType:'text/javascript',headers:{'access-control-allow-origin':'*'},body:t});
  if(u.includes('firebase-app.js'))return js(app);if(u.includes('firebase-auth.js'))return js(auth);if(u.includes('firebase-firestore.js'))return js(fst);
  const m=u.match(/^http:\/\/app\.test\/([^?#]*)/);if(m){const f=R+(m[1]||'index.html');if(fs.existsSync(f))return r.fulfill({path:f});}return r.abort();});
 await p.goto('http://app.test/index.html?app=1');await p.waitForTimeout(2500);
 const n=await p.evaluate(()=>CHAPTERS.jeem.find(x=>x.id==='m03-bond').qs.length);if(nm==='phone'){console.log('qs',n,'view',await p.evaluate(()=>JSON.stringify(VIEW)+' '+!!me()));
  await p.evaluate(()=>go('chapter',{cid:'jeem',chid:'m03-bond'}));await p.waitForTimeout(500);await p.screenshot({path:'ch.png',fullPage:true});}
 for(let i=0;i<n;i++){
  await p.evaluate(async i=>{document.querySelectorAll('dialog[open]').forEach(d=>d.close());ME.attempts=[];const q=CHAPTERS.jeem.find(x=>x.id==='m03-bond').qs[i];await startQuiz({cid:'jeem',chid:'m03-bond',mode:'list',list:[q]});Q.warnings=-99},i);
  await p.waitForTimeout(60);
  const pre=await p.evaluate(()=>({sw:document.documentElement.scrollWidth-innerWidth,tab:!!document.querySelector('.mtab'),li:/List-I/.test(Q.cur.q),raw:/[_^]/.test(document.getElementById('qtext').innerText)}));
  if([14,24,36].includes(i)||(nm==='phone'&&[0,17].includes(i)))await p.screenshot({path:`${nm}-${i+1}a.png`,fullPage:true});
  const post=await p.evaluate(()=>{const q=Q.cur;if(q.type==='num'){document.getElementById('nAns').value='99999';answerSel(false)}else{answerQ((q.answer+1)%4)}return new Promise(r=>setTimeout(()=>{const t=document.getElementById('app').innerText;r({ana:!!document.querySelector('.ana'),dis:document.getElementById('nextBtn').disabled,sol:t.includes(q.explain.split('\n').pop().slice(0,12).split(/[₀-₉⁰-⁹⁺⁻_]/)[0]),sw:document.documentElement.scrollWidth-innerWidth,raw:/[_^]\{?\w/.test(t)})},60))});
  if([0,21,24,35].includes(i)&&nm!=='split')await p.screenshot({path:`${nm}-${i+1}b.png`,fullPage:true});
  if(pre.sw>0||post.sw>0||pre.li!==pre.tab||pre.raw||post.raw||!post.ana||!post.dis||!post.sol)bad.push([nm,i+1,pre,post]);
  await p.evaluate(()=>{Q.active=false;clearInterval(Q.timerId);clearInterval(WATCH)});
 }await c.close();}
console.log('bad',bad.length,JSON.stringify(bad.slice(0,6)),'errs',[...new Set(errs)].slice(0,5));await b.close()})();
