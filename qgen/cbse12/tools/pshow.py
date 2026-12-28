import json,sys,re
C=json.load(open('pc.json')); k=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); L=int(sys.argv[4]) if len(sys.argv)>4 else 420
def best(c):
    r=c[0]; s=r['k'] or r['w0']; return max(s,key=s.get) if s else None
S=[]
for i,c in enumerate(C):
    s={}
    for r in c:
        for x,v in (r['k'] or {}).items(): s[x]=max(s.get(x,0),v)
    if not s: s=c[0]['w0']
    if s and s.get(k,0)==max(s.values()): S.append((i,c))
print(len(S))
for i,c in S[a:b]:
    w={}
    for x in c: w.setdefault(x['y']+'-'+x['s'],set()).add(x['set']+'Q'+str(x['n']))
    q=re.sub(r'\s+',' ',c[0]['p'])
    print('#%d'%i,' '.join(f"{k}:{'+'.join(sorted(v))}" for k,v in w.items()),'|',q[:L]+(' …' if len(q)>L else ''))
