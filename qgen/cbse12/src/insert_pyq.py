"""Puts official CBSE PYQs into index.html (only the pyq list and missing topic names; ncert, exemplar, practice stay). Usage: python3 insert_pyq.py c12-1 sol_pyq [c12-6 hx_official …]"""
import sys,json,re,os,importlib
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')+'/'; p=R+'index.html'; s=open(p,encoding='utf8').read(); dec=json.JSONDecoder()
def key(seg,k):
    m=re.search(r'"?\b%s"?\s*:\s*(?=\[)'%k,seg); a=m.end(); v,b=dec.raw_decode(seg,a); return a,b,v
J=lambda a:"[\n      "+",\n      ".join(json.dumps(q,ensure_ascii=False) for q in a)+"\n    ]"
args=sys.argv[1:]
for cid,mod in zip(args[::2],args[1::2]):
    P=importlib.import_module(mod).P
    m=re.search(r'\{"?id"?:\s*"%s"'%re.escape(cid),s); i=m.start(); n=re.search(r'\{"?id"?:\s*"c1[0-2]-\d+", ?"?name',s[i+10:]); e=i+10+n.start() if n else s.index('\n  ]',i); seg=s[i:e]
    # pyq first (it is last in the chapter), then topics
    ks=[x for x in re.finditer(r'\bpyq"?\s*:\s*(?=\[)',seg)]; a=ks[-1].end(); old,b=dec.raw_decode(seg,a); seg=seg[:a]+J(P)+seg[b:]
    a,b,t=key(seg,'topics'); t+=[x for x in dict.fromkeys(q['topic'] for q in P) if x not in t]; seg=seg[:a]+json.dumps(t,ensure_ascii=False)+seg[b:]
    s=s[:i]+seg+s[e:]; print(cid,'pyq',len(old),'->',len(P),'topics',len(t))
    json.dump(P,open(R+f'qgen/cbse12/{cid}-pyq.json','w'),ensure_ascii=False,indent=1)
open(p,'w',encoding='utf8').write(s)
