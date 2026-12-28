import json,re,os
from common import T
from hx_ncert import N; from hx_ex import X; from hx_pyq import P; from hx_neet import E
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
    body=' '.join(str(q.get(k,'')) for k in('q','options','answer','explain','mistakes','traps','keywords'))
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
open(p,'w',encoding='utf8').write(s)
json.dump({'c12-6':D,'n16-halo npyq':E},open(R+'qgen/cbse12/questions.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in D.items()},'neet added',len(have))
