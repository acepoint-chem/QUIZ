import re
M=str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻','01234567890123456789+-')
norm=lambda t: re.sub(r'\s+',' ',re.sub(r'(^|\s)-(?=\s|$)',' ',re.sub(r'[^a-z0-9+\-\s]',' ',re.sub(r'-(?=[a-z(=])',' ',re.sub('[–−]','-',str(t).lower().translate(M)))))).strip()
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def miss(text,k):
    n=' '+norm(text)+' '; W=n.split()
    near=lambda x,w: not re.search(r'(ol|al|one|[aey]ne|oic|amine|amide|ate|ite|ide|yl|molecular)$',w) or (x[-3:]==w[-3:] and x[:5]==w[:5])
    ok=lambda w: any(x==w or ((t:=2 if len(w)>=9 else 1 if len(w)>=5 else 0) and abs(len(x)-len(w))<=t and near(x,w) and lev(x,w)<=t) for x in W)
    alts=[a.strip() for a in k.split('/') if a.strip()]
    return not any((an:=norm(a)) and (' '+an+' ' in n or all(ok(w) for w in an.split())) for a in alts)
if __name__=='__main__':
    from hx_ncert import N; from hx_ex import X; from hx_pyq_club import P
    for q in N.L+X.L+P.L:
        for k in q.get('keywords',[]):
            if miss(q['answer'].replace('S_N','SN'),k): print(q['id'],'|',k)
