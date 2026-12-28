# Shared writer format for NCERT + Exemplar chapters. See ../BRIEF.md
import re,json,os
HERE=os.path.dirname(os.path.abspath(__file__)); BOOK=os.path.dirname(HERE); ROOT=os.path.dirname(os.path.dirname(BOOK))+'/'
EL='Cl|Br|Na|Ca|Mg|Fe|Al|Ag|Mn|Cu|Pb|Ba|Mo|Cr|Cs|Cd|Ce|Hg|He|Zn|Zr|Ni|Ne|Nb|Pd|Pt|Po|Pu|Pr|Si|Sn|Sb|Sr|Sc|Se|Co|Li|Be|As|Ar|Au|Kr|Xe|Rn|Ra|Rb|Ru|Rh|Te|Ti|Tl|Th|Ga|Ge|Gd|In|Ir|Os|La|Lu|Eu|Bi|H|C|N|O|F|S|P|B|D|I|K|V|W|U|Y|X|M|L|A|T|R|Q'
SUB=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'); SUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
HY=[('sp3d3','sp³d³'),('sp3d2','sp³d²'),('d2sp3','d²sp³'),('dsp3','dsp³'),('dsp2','dsp²'),('sp3d','sp³d'),('sp2','sp²'),('sp3','sp³')]
def c(s):
    for a,b in HY: s=s.replace(a,b)
    s=re.sub(r'S_?N([12])(?!\d)',lambda m:'S_N'+'①②'[int(m[1])-1],s)
    s=re.sub(r'\^(\d+[+-](?!\d)|[+-]\d+|\d+|[+-])',lambda m:m[1].translate(SUP),s)
    s=re.sub(r'((?:(?<![A-Za-z])|(?<=[A-Za-z]))(?:'+EL+r')|[)\]])(\d+)(?![spdf](?:[\^\s\d,)⁰¹²³⁴-⁹]|$)|\d)',lambda m:m[1]+m[2].translate(SUB),s)
    return s.replace('①','1').replace('②','2').replace('\u2060','')
IC=lambda x:[f'img/cbse/{i}.webp' for i in ([x] if isinstance(x,str) else x)]
AR4=['Both A and R are correct, and R explains A.','Both A and R are correct, but R does not explain A.','A is correct but R is incorrect.','A is incorrect but R is correct.']
class Bank:
    """b=Bank('c11-1','ncert') or Bank('c11-1','exemplar')"""
    def __init__(s,ch,kind):
        s.ch,s.kind,s.L=ch,kind,[]; s.meta=json.load(open(f'{BOOK}/{ch}/meta.json',encoding='utf8')); s.T=s.meta['topics']
    def _add(s,no,d,g,img,aimg):
        no=str(no); n=int(no.split('.')[-1])
        if s.kind=='ncert':
            pf,grp={'solved':('S','Solved examples'),'intext':('T','Intext'),'exercise':('N','Exercise')}[g]; paper={'S':'Solved example','T':'Intext','N':'Exercise'}[pf]
        else: pf,grp,paper='E','Exemplar '+g,f"Unit {s.meta['exemplar_unit']}"
        o={'id':f'{s.ch}-{pf}{n:02d}','group':grp,'qno':no,'paper':paper}
        for k,v in d.items():
            if v is None or v==[]: continue
            if k in('q','explain') or (k=='answer' and isinstance(v,str)): v=c(v)
            if k in('options','traps'): v=[c(x) for x in v]
            if k=='keywords': v=[c(x).replace('S_N','SN') for x in v]
            if k=='mistakes': v={a:c(b) for a,b in v.items()}
            o[k]=v
        if img: o['img']=IC(img)
        if aimg: o['aimg']=IC(aimg)
        s.L.append(o)
    # written answer. NCERT: g='solved' | 'intext' | 'exercise'. Exemplar: g='Short answer' | 'Long answer'
    def W(s,no,topic,level,marks,q,answer,keywords,explain,g=None,img=None,aimg=None):
        s._add(no,dict(topic=s.T[topic],level=level,type='written',q=q,answer=answer,marks=marks,keywords=keywords,explain=explain),g or('exercise' if s.kind=='ncert' else 'Short answer'),img,aimg)
    # single correct. mistakes = 3 lines for the wrong options, in option order
    def M(s,no,topic,level,q,options,answer,explain,mistakes,g='MCQ',fixed=None,time=None,img=None,aimg=None):
        w=[i for i in range(4) if i!=answer]; assert len(options)==4 and len(mistakes)==3,no
        s._add(no,dict(topic=s.T[topic],level=level,time=time,q=q,options=options,answer=answer,explain=explain,mistakes={str(i):m for i,m in zip(w,mistakes)},fixed=fixed),g,img,aimg)
    # more than one correct: answer = list of indexes
    def MU(s,no,topic,level,q,options,answer,explain,traps,time=90,fixed=None,img=None,aimg=None):
        assert len(options)==4,no
        s._add(no,dict(topic=s.T[topic],level=level,type='multi',time=time,q=q,options=options,answer=sorted(answer),explain=explain,traps=traps,fixed=fixed),'Multi-correct',img,aimg)
    # assertion-reason; o3 = replace the third option if the book uses another set (give all four in opts)
    def AR(s,no,topic,level,A,R,answer,explain,mistakes,opts=None,img=None):
        s.M(no,topic,level,f'Read the two statements.\nAssertion (A): {A}\nReason (R): {R}',opts or AR4,answer,explain,mistakes,g='Assertion–Reason',fixed=True,time=60,img=img)
    # matching: L1 -> P,Q,R..., L2 -> 1,2,3...; options are four full codes such as 'P-2, Q-1, R-4, S-3'
    def MT(s,no,topic,level,q,L1,L2,options,answer,explain,mistakes,time=90,img=None):
        s.M(no,topic,level,q+'\nList-I:\n'+'\n'.join(f'{x}. {y}' for x,y in zip('PQRSTUVW',L1))+'\nList-II:\n'+'\n'.join(f'{i+1}. {y}' for i,y in enumerate(L2))+'\nChoose the correct matching.',[re.sub(r'\b([P-W])-(?=\d)','\\1\u2011',o) for o in options],answer,explain,mistakes,time=time,g='Matching',img=img)
M_=str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻','01234567890123456789+-')
norm=lambda t: re.sub(r'\s+',' ',re.sub(r'[^a-z0-9+\-\s]',' ',str(t).lower().translate(M_))).strip()
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        k=[i]
        for j,y in enumerate(b,1): k.append(min(p[j]+1,k[-1]+1,p[j-1]+(x!=y)))
        p=k
    return p[-1]
def miss(text,k):
    n=' '+norm(text)+' '; W=n.split()
    ok=lambda w: any(x==w or ((t:=0 if re.search(r'\d',w) else 2 if len(w)>=9 else 1 if len(w)>=5 else 0) and abs(len(x)-len(w))<=t and lev(x,w)<=t) for x in W)
    return not any((an:=norm(a)) and (' '+an+' ' in n or all(ok(w) for w in an.split())) for a in k.split('/') if a.strip())

# text of a fix as it stands inside the JSON of the field ('"a", "b"' = whole list items)
def jt(t): return t if t.startswith('"') and t.endswith('"') and len(t)>2 else json.dumps(t,ensure_ascii=False)[1:-1]
