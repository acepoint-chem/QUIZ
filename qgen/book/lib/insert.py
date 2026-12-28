# python3 lib/insert.py c11-1 : checks, puts ncert + exemplar into index.html (keeps qs, pyq and any existing question whose id is not rewritten)
import sys; from check import *
ch=sys.argv[1]; D,err,warn=check(ch); assert not err,err[:5]
p=ROOT+'index.html'; s=open(p,encoding='utf8').read(); dec=json.JSONDecoder(); T=json.load(open(f'{BOOK}/{ch}/meta.json',encoding='utf8'))['topics']
J=lambda a:"[\n      "+",\n      ".join(json.dumps(q,ensure_ascii=False) for q in a)+"\n    ]" if a else '[]'
assert s.count('{id:"%s", name:'%ch)==1; i=s.index('{id:"%s", name:'%ch); at=s.index('topics:',i)+7
old,e=dec.raw_decode(s,at); tops=old+[t for t in T if t not in old]; out=[s[:at],json.dumps(tops,ensure_ascii=False)]; pos=e
_,e=dec.raw_decode(s,s.index('qs:',pos)+3); out.append(s[pos:e]); pos=e
order={'S':0,'T':1,'N':2,'E':3}
for k in('ncert','exemplar'):
    a=s.index(k+':',pos)+len(k)+1; assert a-pos<20,(k,s[pos:a][:80]); have,e=dec.raw_decode(s,a); new={q['id'] for q in D[k]}
    L=[q for q in have if q['id'] not in new]+D[k]; L.sort(key=lambda q:(order[q['id'].split('-')[-1][0]],int(re.sub(r'\D','',q['id'].split('-')[-1]))))
    lf=f'{BOOK}/{ch}/live_fixes.json'   # fixes for questions written before this pipeline
    if os.path.exists(lf):
        by={q['id']:q for q in L}
        for x in json.load(open(lf,encoding='utf8')):
            q=by.get(x['id']); f=re.split(r'[.\[]',x['field'])[0]; f={'question':'q'}.get(f,f)
            if q and f in q:
                t=json.dumps(q[f],ensure_ascii=False); o=jt(x['old'])
                if t.count(o)==1 and jt(x['new']) not in t: q[f]=json.loads(t.replace(o,jt(x['new']))); print('live fix',x['id'],f)
    out+=[s[pos:a],J(L)]; pos=e; print(k,'was',len(have),'now',len(L))
out.append(s[pos:]); open(p,'w',encoding='utf8').write(''.join(out))
