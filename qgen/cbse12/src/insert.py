import json,re,os
from common import T
from hx_ncert import N; from hx_ex import X; from hx_pyq_club import P; from hx_neet import E
R='/home/claude/quiz/'; p=R+'index.html'; s=open(p,encoding='utf8').read()
D={'ncert':N.L,'exemplar':X.L,'pyq':P.L}
# ---- checks
ids=[q['id'] for L in D.values() for q in L]+[q['id'] for q in E]; assert len(ids)==len(set(ids))
bad=[]
for q in [q for L in D.values() for q in L]+E:
    txt=json.dumps(q,ensure_ascii=False)
    for im in q.get('img',[])+q.get('aimg',[]): assert os.path.exists(R+im),im
    if q.get('type')=='written': assert q['marks'] and q['keywords']
    else:
        assert len(q['options'])==4==len(set(q['options'])),q['id']
        a=q['answer']; assert (all(0<=i<4 for i in a) if isinstance(a,list) else 0<=a<4)
    body=' '.join(str(q.get(k,'')) for k in('q','options','answer','explain','mistakes','traps','keywords','ways'))
    for m in re.finditer(r'(?:Cl|Br|Na|H|C|N|O|F|P|S|I|K|\)|\])\d|\^|->|\.\.(?!\.)|\bsp[23]\b|undefined|₁ and|S_N[^12]',body):
        if not re.search(r'S_N[12]$',body[max(0,m.start()-2):m.end()]): bad.append((q['id'],body[max(0,m.start()-15):m.end()+12]))
print('suspect',len(bad),bad[:40])
J=lambda a:"[\n      "+",\n      ".join(json.dumps(q,ensure_ascii=False) for q in a)+"\n    ]"
i=s.index('{id:"c12-6", name:'); e=s.index('\n    {id:"c12-7"',i); seg=s[i:e]
dec=json.JSONDecoder(); a=seg.index('topics:')+7; old,a2=dec.raw_decode(seg,a); k=seg.index('qs:',a2)+3; _,k2=dec.raw_decode(seg,k)
s=s[:i]+seg[:a]+json.dumps(old+[t for t in T if t not in old],ensure_ascii=False)+seg[a2:k2]+''.join(', %s:%s'%(n,J(L)) for n,L in D.items())+'},'+s[e:]
# NEET: add only what is not there yet
have=[q for q in E if f'"id":"{q["id"]}"' not in s and f'"id": "{q["id"]}"' not in s]
i=s.index('{id:"n16-halo"'); k=re.compile(r'"?npyq"?:\s*\[').search(s,i); nx=re.compile(r'\bid"?:\s*"n17-oxy"').search(s,i); assert k.start()<nx.start()
k=k.end()
s=s[:k]+''.join(json.dumps(q,ensure_ascii=False)+', ' for q in have)+s[k:]
o='[q.year, q.paper, "Q" + q.qno].filter(Boolean)'
if o in s: s=s.replace(o,'[q.year, q.paper, q.qno && "Q" + q.qno].filter(Boolean)')
if 'const askedHTML' not in s:
    def rep(a,b):
        global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    rep('const aImgs = q => (q.aimg||[]).length ?',"""// Clubbed past-paper questions: asked:[[year, paper], ...] = every paper that tested this idea, ways:[...] = the other forms it was asked in
const askedYears = q => { const m = new Map(); q.asked.forEach(([y]) => m.set(y, (m.get(y)||0) + 1)); return [...m].map(([y,n]) => y + (n > 1 ? " ×" + n : "")).join(", "); };
const askedHTML = q => !(q.asked||[]).length ? "" : `<div class="askd"><b>🔁 Asked ${q.asked.length === 1 ? "once" : q.asked.length + " times"} in CBSE</b> <span>${esc(askedYears(q))}</span></div>`;
const waysHTML = q => !(q.asked||[]).length ? "" : `<div class="ways">${(q.ways||[]).length ? `<b>Also asked in these ways</b><ul>${q.ways.map(w => `<li>${fx(w)}</li>`).join("")}</ul>` : ""}<div class="muted small">Papers: ${esc([...new Set(q.asked.map(a => a[0]))].map(y => y + ": " + q.asked.filter(a => a[0] === y).map(a => a[1]).join(", ")).join(" · "))}</div></div>`;
const aImgs = q => aPics(q) + waysHTML(q);
const aPics = q => (q.aimg||[]).length ?""")
    rep('${qImgs(q)}</div>` : "");\n// Tap a question image','${qImgs(q)}</div>` : "") + askedHTML(q);\n// Tap a question image')
    rep('SRCNAME[q.src] + (q.year ? " " + q.year : "") + (q.paper ?','SRCNAME[q.src] + (q.asked ? "" : q.year ? " " + q.year : "") + (q.paper && !q.asked ?')
    rep('const hwNo = q => PYQ_PFX[q.src] ?','const hwNo = q => q.asked ? (q.asked.length === 1 ? "Asked once" : "Asked " + q.asked.length + " times") + " · " + askedYears(q) : PYQ_PFX[q.src] ?')
    rep('.model{margin-top:8px;','.askd{display:inline-block;margin-top:10px;background:#fff6e0;border:1px solid #f0d48a;color:#6b4a00;border-radius:10px;padding:6px 11px;font-size:13.5px;font-weight:500;line-height:1.45}.askd b{font-weight:700;margin-right:4px}\n.ways{margin-top:10px;background:#fff6e0;border:1px solid #f0d48a;border-radius:10px;padding:10px 12px;font-size:14px;color:#222;white-space:normal}.ways ul{margin:6px 0 8px;padding-left:18px}.ways li{margin:5px 0}\n.model{margin-top:8px;')
open(p,'w',encoding='utf8').write(s)
json.dump({'c12-6':D,'n16-halo npyq':E},open(R+'qgen/cbse12/questions.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in D.items()},'neet added',len(have))
