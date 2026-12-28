import re,glob,os,json,difflib
EN=re.compile(r'\b(the|of|and|is|in|to|for|with|following|which|what|write|give|reason|why|how|name|between|on|by|are|a|an|from|calculate|define|explain|or|when|reaction|identify|draw|assertion|state|structure)\b',re.I)
def pages(b):
    p='ocr/%s.txt'%b; ocr=len(EN.findall(open('txt/%s.txt'%b,errors='ignore').read()))<150; 
    t=open(p if ocr else 'txt/%s.txt'%b,encoding='utf8',errors='ignore').read()
    return ocr,t.split('\f')
def clean(b):
    ocr,P=pages(b); out=[]
    for i,p in enumerate(P):
        L=p.split('\n'); w=len(EN.findall(p)); 
        if w<14: continue
        if ocr:
            keep=[l for l in L if l.strip()]
        else:
            keep=[]
            for l in L:
                if not l.strip(): continue
                na=sum(ord(c)>0x8ff and not(0x2000<=ord(c)<0x2c00) for c in l)
                if na>2: continue
                keep.append(l)
        out.append('\n'.join(keep))
    return ocr,'\n'.join(out)
def seg(t):
    m=re.search(r'\n\s*S[EI]CTION\s*[-–—. ]*\s*A\b',t); 
    st=[x.start() for x in re.finditer(r'\n\s*SECTION\s*[-–—. ]*\s*A\b',t)]
    t0=t[st[-1]:] if st else t
    # last SECTION A heading that is followed by question 1
    cur=1; pos=[]; at=0
    while cur<=40:
        m=None
        for d in range(0,4):
            m=re.compile(r'(?:^|\n)[ \t|:.]{0,10}%d\s?[.,][ \t]*(?:\([a-zA-Z]\)|\(i\))?[ \t]*(?=\S)'%(cur+d)).search(t0,at)
            if m and (d==0): break
            if m: m=None if d else m
        if not m:
            cur+=1
            if cur>40: break
            continue
        pos.append((cur,m.start())); at=m.end(); cur+=1
    Q={}
    for (n,s),(n2,e) in zip(pos,pos[1:]+[(99,len(t0))]): Q[n]=t0[s:e].strip('\n')
    return Q
if __name__=='__main__':
    A={}
    for f in sorted(glob.glob('pdf/Q*.pdf')):
        b=os.path.basename(f)[:-4]; ocr,t=clean(b); Q=seg(t); A[b]=Q
        print(b,'ocr' if ocr else '',len(Q),'missing',[i for i in range(1,40) if i not in Q], 'long',[n for n,q in Q.items() if len(q)>2500])
    json.dump(A,open('seg.json','w'),ensure_ascii=False)
