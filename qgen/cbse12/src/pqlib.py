"""CBSE PYQs of one chapter, clubbed by concept (used from c12-1 on). Same fields as hx_pyq_club.py.
asked string: '2026:56/5,56/7 C;2025:VI;2024:VI C'  C = Compartment, VI = paper for visually impaired candidates."""
import re
from common import Set,c
import common; common.kwfix=lambda x:x   # here '/' always separates accepted wordings; the first one is shown
class Chap:
    def __init__(s,cid,topics): s.cid=cid; s.T=topics; s.L=[]
    def ask(s,t):
        o=[]
        for y in t.split(';'):
            a,b=y.split(':')
            for p in b.split(','):
                p=p.strip(); comp=p.endswith(' C'); p=p[:-2] if comp else p
                o.append([int(a),('Visually impaired' if p=='VI' else p)+(' Compartment' if comp else '')])
        assert len(o)==len({tuple(x) for x in o}),t; assert o==sorted(o,key=lambda x:-x[0]),t
        return o
    def M(s,t,lv,asked,ways,q,o,a,ex,tr=None,fixed=None,img=None,aimg=None):
        assert len(o)==4==len(set(o)); s.L.append((t,lv,s.ask(asked),ways,dict(q=q,options=o,answer=a,explain=ex,traps=tr,marks=1,fixed=fixed),img,aimg))
    def W(s,t,lv,mk,asked,ways,q,a,kw,ex,img=None,aimg=None):
        kw=[(k.split('/')[0].replace('_','')+'/'+k) if '_' in k.split('/')[0] else re.sub(r'× 10-(\d)',r'× 10^-\1',k) for k in kw]   # key list shows no subscripts from _
        s.L.append((t,lv,s.ask(asked),ways,dict(type='written',q=q,answer=a,marks=mk,keywords=kw,explain=ex),img,aimg))
    def build(s):
        P=Set(); s.L.sort(key=lambda x:(-len(x[2]),-x[2][0][0]))
        for i,(t,lv,a,ways,d,img,aimg) in enumerate(s.L,1):
            assert t in s.T,t
            P.add(f'{s.cid}-R{i:02d}',dict(year=a[0][0],paper=a[0][1],topic=t,level=lv,asked=a,**d),img,aimg)
            if ways: P.L[-1]['ways']=[c(w) for w in ways]
        return P.L
