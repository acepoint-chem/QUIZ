import re
EL='Cl|Br|Na|Ca|Mg|Fe|Al|Ag|Mn|Cu|Pb|Ba|Mo|Cr|Hg|Zn|Ni|Pd|Pt|Si|Sn|H|C|N|O|F|S|P|B|D|I|K|V|R|X'
SUB=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'); SUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
def c(s):
    s=re.sub(r'\^(\d+[+-](?!\d)|[+-]\d+|\d+|[+-])',lambda m:m[1].translate(SUP),s)
    return re.sub(r'((?:'+EL+r')|[)\]])(\d+)',lambda m:m[1]+m[2].translate(SUB),s)
class Bank:
    def __init__(s,ch,topics,unit): s.ch,s.T,s.unit,s.n,s.e=ch,topics,unit,[],[]
    def _add(s,no,d,g,img,aimg):
        ncert='.' in no; L=s.n if ncert else s.e
        base={'id':f"{s.ch}-{'N' if ncert else 'E'}{int(no.split('.')[-1]):02d}",'group':'Exercise' if ncert else 'Exemplar '+g,'qno':no}
        for k,v in d.items():
            if v is None or v==[]: continue
            if k in('q','answer','explain') and isinstance(v,str): v=c(v)
            if k in('options','traps','keywords'): v=[c(x) for x in v]
            if k=='mistakes': v={a:c(b) for a,b in v.items()}
            base[k]=v
        if img: base['img']=[f'img/cbse/{img}.webp']
        if aimg: base['aimg']=[f'img/cbse/{x}.webp' for x in ([aimg] if isinstance(aimg,str) else aimg)]
        base['paper']='Exercise' if ncert else s.unit
        L.append(base)
    def W(s,no,t,lv,mk,q,a,kw,ex,img=None,aimg=None,g=None):
        s._add(no,dict(topic=s.T[t],level=lv,type='written',q=q,answer=a,marks=mk,keywords=kw,explain=ex),g or('Long answer' if '.' in no or int(no)>=(61 if s.ch=='c11-8' else 48) else 'Short answer'),img,aimg)
    def M(s,no,t,lv,q,o,a,ex,mis,fixed=None,img=None,aimg=None,time=60,g='MCQ'):
        time=None if lv=='easy' and time<=60 else max(time,90); w=[i for i in range(4) if i!=a]; assert len(o)==4 and len(mis)==3,no
        s._add(no,dict(topic=s.T[t],level=lv,time=time,q=q,options=o,answer=a,explain=ex,mistakes={str(i):m for i,m in zip(w,mis)},fixed=fixed),g,img,aimg)
    def MU(s,no,t,lv,q,o,a,ex,tr,img=None,aimg=None):
        s._add(no,dict(topic=s.T[t],level=lv,type='multi',time=90,q=q,options=o,answer=a,explain=ex,traps=tr),'Multi-correct',img,aimg)
    def NU(s,no,t,lv,q,a,r,ex,tr,time=180):
        s._add(no,dict(topic=s.T[t],level=lv,type='num',time=time,q=q,answer=a,range=r,explain=ex,traps=tr),'Numerical',None,None)
    def AR(s,no,t,lv,A,R,a,ex,mis,o3='Both A and R are incorrect.',img=None):
        s.M(no,t,lv,f'Read the two statements.\nAssertion (A): {A}\nReason (R): {R}',['Both A and R are correct, and R explains A.','Both A and R are correct, but R does not explain A.',o3,'A is incorrect but R is correct.'],a,ex,mis,fixed=True,img=img,time=60,g='Assertion–Reason')
