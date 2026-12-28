import re,glob,os,json,difflib,collections
import seg
A=json.load(open('seg.json'))
def segocr(b):
    t=open('ocr2/%s.txt'%b,encoding='utf8',errors='ignore').read().split('\f'); out=[]
    for p in t:
        if len(seg.EN.findall(p))<14: continue
        out.append('\n'.join(l for l in p.split('\n') if l.strip()))
    return seg.seg('\n'.join(out))
def ser(b):
    m=re.match(r'(Q\d{4}C?)__56-?(B|[1-7SC])(?:-(B|[1-7S]))?',b); s=m[2]
    if '-B' in b: s='B'
    st=re.search(r'56-(?:[1-7SC])-(\d)',b); return m[1][1:],s,(st[1] if st else '')
JUNK=re.compile(r'(?m)^\s*(\{\}|\[\]|.*\[? ?P\.? ?T\.? ?O.*|\W*56[/(]\S+.*|.*Page \d+.*|.*Q\.? ?P\.? ?Code.*|\W+)$\n?')
def clean(q):
    q=re.sub(r'\n[^\n]*(SE[CG]T[I1]ON\s*[-–—. ]*\s*[A-E]\b)[\s\S]*$','',q); q=re.split(r'\n[^\n]*(?:For )?Questions? (?:number|No)',q)[0]
    q=JUNK.sub('',q); return re.sub(r'[ \t]{2,}',' ',q).strip()
PT=re.compile(r'(?:(?<=\n)|(?<=^)|(?<=\) ))\s*(?=\((?:[a-e]|[A-E]|i{1,3}|iv|v|vi{0,3}|I{1,3}|IV|V|1|2|3|G|Gi|Gii|@|b\+)\)\s)')
def parts(n,q,y):
    mcq=n<=(18 if y.startswith('2023') else 0 if y.startswith('2022') else 16)
    if mcq: return [q]
    out=[]
    for blk in re.split(r'\n\s*OR\s*\n',q):
        ps=[p.strip() for p in PT.split(blk) if p.strip()]
        lead=ps[0] if len(ps)>1 else ''
        if len(ps)==1: out.append(ps[0]); continue
        for p in ps: out.append(p)
    return [p for p in out if len(p)>9]
import bank_k; K=bank_k.K
W=lambda q:re.sub(r'[^a-z0-9]+',' ',q.lower()).split()
def score(t):
    s={k:len(v.findall(t)) for k,v in K.items()}; return {k:v for k,v in s.items() if v}
if __name__=='__main__':
    B=[]
    for b in sorted(A):
        o=segocr(b) if os.path.exists('ocr2/%s.txt'%b) else {}
        y,s,st=ser(b)
        for n in range(1,36):
            q=A[b].get(str(n)); o1=o.get(n)
            q=clean(q) if q else ''; o1=clean(o1) if o1 else ''
            hindi=len(re.findall(r"[$`~]|H\$|h¡|Ho\$",q))>2 or len(q)<25
            use=o1 if (hindi and o1) else q
            if not use and o1: use=o1
            if not use: continue
            whole=score(use+' '+o1)
            for p in parts(n,use,y): B.append(dict(y=y,s=s,set=st,n=n,p=p,o=o1 if (len(o1)<700 and p==use) else '',k=score(p) or {},w0=whole))
    # cluster
    C=[]; idx=collections.defaultdict(set)
    for r in B:
        w=W(r['p']); sw=set(w); r['w']=w; best=None;bs=0
        cand=collections.Counter(c for t in sw if len(t)>3 for c in idx[t])
        for ci,_ in cand.most_common(25):
            t=set(C[ci][0]['w']); j=len(sw&t)/len(sw|t)
            if j>.6 and j>bs and difflib.SequenceMatcher(None,w,C[ci][0]['w'],autojunk=False).ratio()>.7: best=ci;bs=j
        if best is None: C.append([r]); best=len(C)-1
        else: C[best].append(r)
        if len(C[best])==1:
            for t in sw:
                if len(t)>3: idx[t].add(best)
    for c in C:
        for r in c: r.pop('w')
    json.dump(C,open('pc.json','w'),ensure_ascii=False)
    print(len(B),'parts',len(C),'distinct')
