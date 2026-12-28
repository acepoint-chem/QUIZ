# python3 lib/disp.py c11-1 outdir [id,id..]  opens every ncert + exemplar question on 4 screen sizes, answers it, checks layout; saves shots of the given ids + a sample
import sys,threading,http.server,functools; from common import *; from playwright.sync_api import sync_playwright
ch,out=sys.argv[1:3]; ask=sys.argv[3].split(',') if len(sys.argv)>3 else []; os.makedirs(out,exist_ok=True); cid='cbse'+re.match(r'c(\d+)',ch)[1]
FAKE={'app':'export const initializeApp=()=>({});','auth':"export const getAuth=()=>({});export class GoogleAuthProvider{setCustomParameters(){}};export const signInWithPopup=async()=>{};export const signOut=async()=>{};export const onAuthStateChanged=(a,cb)=>{setTimeout(()=>cb({uid:'u1',email:'t@example.com',displayName:'Test'}),0)};",
'firestore':"const U={name:'Test',email:'t@example.com',phone:'1',cls:'11',courses:['"+cid+"'],created:1,introSeen:true,acepoint:true};export const initializeFirestore=()=>({}),getFirestore=()=>({}),doc=(...a)=>({p:a.slice(1)}),collection=(...a)=>({p:a.slice(1)}),query=x=>x,where=()=>0,orderBy=()=>0,limit=()=>0;export const getDoc=async d=>({exists:()=>true,data:()=>({...U})});export const getDocs=async()=>({docs:[]});export const setDoc=async(d,v)=>{Object.assign(U,d.p.length==2?v:{})};export const addDoc=async()=>({id:'x'}),deleteDoc=async()=>{},updateDoc=async()=>{};export const onSnapshot=()=>()=>{};export const deleteField=()=>null,serverTimestamp=()=>0,increment=()=>0,arrayUnion=()=>0;"}
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Hd,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{srv.server_port}/index.html?app=1'
JS='''async([cid,chid,id])=>{ const ch=chapterOf(cid,chid),q=[...ch.ncert,...ch.exemplar].find(x=>x.id===id); ME.attempts=[]; ME.pending=null; if(typeof Q!=="undefined"&&Q){Q.active=false;clearInterval(Q.timerId)}
 await startQuiz({cid,chid,mode:'list',list:[q]}); clearInterval(WATCH); }'''
LAY='''async()=>{ const r=[]; const w=document.documentElement.clientWidth; await Promise.all([...document.querySelectorAll('#app img')].map(i=>{i.loading='eager';return i.complete?0:new Promise(f=>{i.onload=i.onerror=f})}));
 if(document.documentElement.scrollWidth>w+1) r.push('sideways scroll '+document.documentElement.scrollWidth);
 document.querySelectorAll('#app #qtext *,#app #opts *,#app #feedback *,#app .model *').forEach(e=>{const b=e.getBoundingClientRect(); if(b.width&&b.right>w+1) r.push('cut '+e.tagName+' '+e.textContent.slice(0,40))});
 document.querySelectorAll('#app img').forEach(i=>{ if(!i.closest('header')&&!i.naturalWidth) r.push('broken picture '+i.getAttribute('src')) });
 const t=document.getElementById('app').innerText; for(const m of t.matchAll(/\\^\\S*|\\bNaN\\b(?!₃)|undefined|\\[object|&[a-z]+;/g)) r.push('text '+m[0]); return [...new Set(r)].slice(0,5) }'''
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(); ids=None
    for nm,w,h in(('phone',390,844),('split',410,1100),('tablet',820,1180),('desktop',1280,900)):
        x=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5 if w<500 else 1); pg=x.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        def rt(r):
            u=r.request.url
            if u.startswith(U[:20]): return r.continue_()
            m=re.search(r'firebase-(app|auth|firestore)\.js',u); return r.fulfill(body=FAKE[m[1]],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}) if m else r.abort()
        pg.route('**/*',rt); pg.goto(U,wait_until='domcontentloaded'); pg.wait_for_timeout(1500); print(errs[:3],pg.url) if errs else 0; pg.wait_for_function('typeof ME!=="undefined"&&ME&&ME.courses',timeout=15000)
        pg.evaluate("document.documentElement.requestFullscreen=async()=>{};celebrate=()=>{}")
        if nm=='phone': print('homework typing',pg.evaluate("([c,h])=>{const L=chapterOf(c,h).ncert,r=hwParse(L.filter((q,i)=>i%9==0).map(hwKey).join(', '),L);return [r.out.map(q=>q.id).join(' '),r.bad,hwPickHTML(chapterOf(c,h),'ncert').includes('hwNums')]}",[cid,ch]))
        Qs=pg.evaluate("([c,h])=>{const x=chapterOf(c,h);return [...x.ncert,...x.exemplar].map(q=>({id:q.id,t:q.type||'mcq',a:q.answer,l:/List-I/.test(q.q),mp:!/List-I/.test(q.q)||!!matchParse(q.q),img:!!(q.img||q.aimg)}))}",[cid,ch])
        shots=set(ask) if ask else {q['id'] for i,q in enumerate(Qs) if q['l'] or i%(len(Qs)//6 or 1)==0}
        for q in Qs:
            r=[]; 
            if not q['mp']: r.append('match table not parsed')
            try:
                pg.evaluate(JS,[cid,ch,q['id']]); r+=pg.evaluate(LAY)
                if q['id'] in shots: pg.screenshot(path=f"{out}/{q['id']}_{nm}_q.png",full_page=True)
                if q['t']=='written': pg.evaluate("Q.wShow(null)")
                elif q['t']=='mcq': pg.evaluate("a=>answerQ((a+1)%4)",q['a'])
                else: pg.evaluate("()=>answerSel(true)")
                r+=pg.evaluate(LAY)
                if q['t']!='written' and not pg.query_selector('#feedback .feedback'): r.append('no solution shown')
                if q['id'] in shots: pg.evaluate("()=>document.querySelectorAll('.cheer,.pop').forEach(e=>e.remove())"); pg.screenshot(path=f"{out}/{q['id']}_{nm}_a.png",full_page=True)
            except Exception as e: r.append('FAIL '+str(e)[:160])
            if r or errs: bad+=1; print(nm,q['id'],r,errs[:2]); errs.clear()
        print(nm,len(Qs),'questions'); x.close()
    b.close()
print('DISPLAY OK' if not bad else f'{bad} DISPLAY PROBLEMS')
