import json,sys,re
C=json.load(open('clusters.json')); k=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
S=[(i,c) for i,c in enumerate(C) if any(k in r['k'] for r in c)]
print(len(S))
for i,c in S[a:b]:
    r=c[0]; w=sorted({f"{x['y']}-{x['s']}{'/'+x['set'] if x['set'] else ''}Q{x['n']}" for x in c})
    q=re.sub(r'\n\s*\n+','\n',r['q']); q=re.sub(r' {2,}',' ',q)
    if len(q)>900 and k not in('all',):
        pass
    print(f"#{i} {' '.join(w)}\n{q[:1500]}\n")
