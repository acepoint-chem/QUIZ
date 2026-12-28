# Karnataka 2nd PUC PYQs: one card per idea; asked = "26 Q32 wording|25 Q32 wording"
import re,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../cbse12/src'))
from common import c as c0
SB=str.maketrans('12','₁₂')
def c(s):
    s=s.replace('^5/3','⁵⁄³')
    return c0(re.sub(r'(?<![A-Za-z0-9_])((?:[MwnTk][12])+)(?![A-Za-z0-9])',lambda m:m[1].translate(SB),s))
CH=[]  # chapters in order
class Ch:
    def __init__(s,id_,name,topics): s.id,s.name,s.topics,s.L=id_,name,topics,[]; CH.append(s)
    def _(s,t,lv,asked,d,img,aimg):
        assert t in range(len(s.topics)); A=[]
        for x in asked.split('|'):
            y,n,*w=x.strip().split(' ',2); A.append([2000+int(y),n,c(w[0]) if w else ''])
        A.sort(key=lambda a:-a[0]); assert len({a[0] for a in A})==len(A),asked
        if len(A)>1: assert all(a[2] for a in A),asked
        o={'topic':s.topics[t],'level':{'e':'easy','m':'medium','h':'hard'}[lv],'year':A[0][0],'qno':A[0][1][1:],'asked':A}
        for k,v in d.items():
            if v in (None,[],''): continue
            o[k]=c(v) if k in('q','answer','explain') and isinstance(v,str) else [c(x) for x in v] if k in('options','keywords') else v
        if img: o['img']=[f'img/kar12/{i}.webp' for i in img.split()]
        if aimg: o['aimg']=[f'img/kar12/{i}.webp' for i in aimg.split()]
        s.L.append(o)
    def W(s,t,lv,mk,q,a,kw,asked,ex=None,img=None,aimg=None): s._(t,lv,asked,dict(type='written',marks=mk,q=q,answer=a,keywords=[k.strip() for k in kw.split(';')],explain=ex),img,aimg)
    def M(s,t,lv,q,o,a,ex,asked,fixed=None,time=None,img=None,aimg=None):
        o=[x.strip() for x in o.split('|')]; assert len(set(o))==4; k=sum(map(ord,q))%4; o=o[-k:]+o[:-k] if k else o; a=(a+k)%4; s._(t,lv,asked,dict(marks=1,q=q,options=o,answer=a,explain=ex,fixed=fixed,time=time),img,aimg)
