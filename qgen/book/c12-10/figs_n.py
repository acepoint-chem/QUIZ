from fig import *
from PIL import ImageFont
import re,glob
import math
FF='font-family="DejaVu Sans,Arial"'; RD='#c0392b'; BL='#00427a'
_fp=(glob.glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True)+['DejaVuSans.ttf'])[0]
_f=ImageFont.truetype(_fp,150)
def H(s,label=''): return ('h',s,label)
tok=lambda s: re.findall(r'_\d+|\^[+–]|[^_^]',s)
def wd(s,sz=15): return sum(_f.getlength(t[1:] if t[0] in '_^' and len(t)>1 else t)*(.7 if t[0] in '_^' and len(t)>1 else 1) for t in tok(s))*sz/150
def tx(x,y,s,sz=15,a='start',col='#111',w=400):
    o=''
    for t in tok(s):
        if len(t)>1 and t[0] in '_^': d=4 if t[0]=='_' else -5; o+=f'<tspan dy="{d}" font-size="70%">{t[1:]}</tspan><tspan dy="{-d}">\u200b</tspan>'
        else: o+=t
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF} xml:space="preserve">{o}</text>'
def ln(a,b,c,d,col='#111',w=1.7,ds=''): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{ds}"' if ds else '')+'/>'
# A atoms {name:(x,y,text)} ('|' marks the letter that sits on x); B bonds (a,b,order,centre); order 0 = hydrogen bond
# R curved arrows (p,q,bend); L lone pairs (atom,side); C charges (atom,dx,dy,sign); T free text (x,y,text,colour)
def mk(A,B=(),R=(),L=(),C=(),T=(),N=(),X=(),pad=5,sc=1,sz=15):
    box={}; o=''; xs=[]; ys=[]
    def ext(*p):
        for x,y in p: xs.append(x); ys.append(y)
    for k,(x,y,t) in A.items():
        if not t: box[k]=None; ext((x,y)); continue
        pre,_,post=t.rpartition('|'); s=pre+post; x0=x-wd(pre,sz)-wd(post[0],sz)/2; x1=x0+wd(s,sz)
        box[k]=(x0-2,y-8.5,x1+2,y+(10 if '_' in s else 8.5)); o+=tx(x0,y+5.5,s,sz); ext((x0-1,y-9),(x1+1,y+11))
    def clip(k,x2,y2):
        x,y=A[k][:2]; b=box[k]
        if not b: return x,y
        dx,dy=x2-x,y2-y; t=1
        for d,lo,hi,p in((dx,b[0],b[2],x),(dy,b[1],b[3],y)):
            if d>1e-6: t=min(t,(hi-p)/d)
            elif d<-1e-6: t=min(t,(lo-p)/d)
        return x+dx*t,y+dy*t
    for b in B:
        a,c,n=b[0],b[1],b[2] if len(b)>2 else 1
        (x1,y1),(x2,y2)=clip(a,*A[c][:2]),clip(c,*A[a][:2]); D=math.hypot(x2-x1,y2-y1) or 1; nx,ny=-(y2-y1)/D,(x2-x1)/D
        if n==0: o+=ln(x1,y1,x2,y2,RD,2,'3 3')
        elif n==1: o+=ln(x1,y1,x2,y2)
        elif n==3:
            for q in(-3.4,0,3.4): o+=ln(x1+nx*q,y1+ny*q,x2+nx*q,y2+ny*q)
        elif len(b)>3:
            o+=ln(x1,y1,x2,y2); cx,cy=b[3]; s=1 if (cx-x1)*nx+(cy-y1)*ny>0 else -1; ux,uy=(x2-x1)/D,(y2-y1)/D; q=4.5*s; z=4
            o+=ln(x1+nx*q+ux*z,y1+ny*q+uy*z,x2+nx*q-ux*z,y2+ny*q-uy*z)
        else:
            for q in(-2.4,2.4): o+=ln(x1+nx*q,y1+ny*q,x2+nx*q,y2+ny*q)
    P=lambda p:(A[p][0],A[p][1]) if isinstance(p,str) else (A[p[0]][0]+p[1],A[p[0]][1]+p[2]) if isinstance(p[0],str) and len(p)==3 else ((A[p[0]][0]+A[p[1]][0])/2,(A[p[0]][1]+A[p[1]][1])/2) if isinstance(p[0],str) else p
    for k,side in L:
        x,y=A[k][:2]; dx,dy={'u':(0,-12),'d':(0,12),'l':(-11,0),'r':(11,0),'ul':(-9,-9),'ur':(9,-9),'dl':(-9,9),'dr':(9,9)}[side]; h=math.hypot(dx,dy); px,py=-dy/h*3,dx/h*3
        for s in(1,-1): o+=f'<circle cx="{x+dx+s*px:.1f}" cy="{y+dy+s*py:.1f}" r="1.6" fill="{BL}"/>'
        ext((x+dx*1.3,y+dy*1.3))
    for k,dx,dy,s in C:
        x,y=A[k][0]+dx,A[k][1]+dy; o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#fff" stroke="{RD}" stroke-width="1.2"/>'+ln(x-3.4,y,x+3.4,y,RD,1.5)+(ln(x,y-3.4,x,y+3.4,RD,1.5) if s=='+' else ''); ext((x-7,y-7),(x+7,y+7))
    for p,q,k in R:
        (x1,y1),(x2,y2)=P(p),P(q); dx,dy=x2-x1,y2-y1; h=math.hypot(dx,dy) or 1; nx,ny=-dy/h,dx/h; cx,cy=(x1+x2)/2+nx*k,(y1+y2)/2+ny*k; a_=math.atan2(y2-cy,x2-cx)
        hd=''.join(f'L{x2-7*math.cos(a_+t):.1f},{y2-7*math.sin(a_+t):.1f}' for t in(.45,-.45)); ext(((x1+x2)/2+nx*k*.6,(y1+y2)/2+ny*k*.6))
        o+=f'<path d="M{x1:.1f},{y1:.1f}Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{RD}" stroke-width="1.8"/><path d="M{x2:.1f},{y2:.1f}{hd}Z" fill="{RD}"/>'
    for x,y,s,*col in T: o+=tx(x,y,s,14,'middle',col[0] if col else '#111'); w=wd(s,14)/2; ext((x-w,y-13),(x+w,y+5))
    for x,y,s in N: o+=tx(x,y,s,11,'middle',BL,700); ext((x-4,y-9),(x+4,y+2))
    for s,p in X: o+=s; ext(*p)
    a,b,c,d=min(xs)-pad,min(ys)-pad,max(xs)+pad,max(ys)+pad
    return f'<svg width="{(c-a)*sc:.0f}" height="{(d-b)*sc:.0f}" viewBox="{a:.1f} {b:.1f} {c-a:.1f} {d-b:.1f}">{o}</svg>'
def ar(t='',t2='',w=0): return H(f'<div style="font-size:13px;text-align:center;line-height:16px;min-width:{w}px"><span>{t or "&nbsp;"}</span><br><span style="font-size:24px;line-height:17px">→</span><br><span>{t2 or "&nbsp;"}</span></div>')
def fm(s): return re.sub(r'\^([+–])',r'<sup>\1</sup>',re.sub(r'_(\d+)',r'<sub>\1</sub>',s))
f=lambda s: H(f'<span style="font-size:15px;white-space:nowrap">{fm(s)}</span>')
def lab(n,l): return H(fm(n),l)
FIG={}
F=lambda n,r: FIG.__setitem__("c12-10-"+n,r)
# ---- sugars. SG keeps (kind, name wanted, substituents) so that chk() at the end can test every chiral centre
SG=[]
G='CH_2|OH'; CO='|CH_2OH'
V6={4:(-55,0),5:(-29,-36),'O':(27,-36),1:(55,0),2:(29,36),3:(-29,36)}
V5={4:(-48,-6),'O':(0,-38),1:(48,-6),2:(30,34),3:(-30,34)}
W5={2:(-48,-6),'O':(0,-38),5:(48,-6),4:(30,34),3:(-30,34)}          # fructofuranose, C-2 on the left
glc=lambda c1=('H','OH'): {1:c1,2:('H','OH'),3:('OH','H'),4:('H','H|O'),5:(CO,'H')}
gal=lambda c1=('OH','H'): {**glc(c1),4:('H|O','H')}
AL,BE=('H','OH'),('OH','H')
frc=lambda c2=('HOH_2|C','H|O'): {2:c2,3:('H','OH'),4:('H|O','H'),5:('H',CO)}
rib=lambda c1=BE,o2='OH',c5='HOH_2|C': {1:c1,2:('H',o2),3:('H','OH'),4:(c5,'H')}
NP={1:(-12,4),2:(-9,12),3:(-9,12),4:(12,4),5:(-8,-6)}
# one Haworth ring; sub {carbon:(up,down)}; None = bond drawn elsewhere
def hw(sub,name,V=V6,cx=0,cy=0,p='',num=False,ls=21,np=NP):
    A,B,N={},[],[]
    if name: SG.append(('h',name,V,sub))
    for k,(x,y) in V.items(): A[f'{p}{k}']=(cx+x,cy+y,'O' if k=='O' else '')
    K=sorted(V,key=lambda k: math.atan2(V[k][1],V[k][0]))
    for i,k in enumerate(K): B.append((f'{p}{k}',f'{p}{K[(i+1)%len(K)]}'))
    for k,(u,d) in sub.items():
        for t,s in((u,-1),(d,1)):
            if t and t[0]!='*': A[f'{p}{k}{"ud"[s>0]}']=(cx+V[k][0],cy+V[k][1]+s*(ls+(3 if t!='H' and s<0 else 0)),t); B.append((f'{p}{k}',f'{p}{k}{"ud"[s>0]}'))
        if num: N.append((cx+V[k][0]+np[k][0],cy+V[k][1]+np[k][1],str(k)))
    return A,B,N
def HW(sub,name,label='',V=V6,num=False,sc=1,**k):
    A,B,N=hw(sub,name,V,num=num,**k); return H(mk(A,B,N=N,sc=sc),label)
def join(*u):
    A,B,N={},[],[]
    for a,b,n in u: A.update(a); B+=b; N+=n
    return A,B,N
# bridge between C-a of unit p and C-b of unit q. kind 'dd' both bonds down, 'ud' first up, second down
def br(A,B,a,b,kind,n='L'):
    x1,y1=A[a][:2]; x2,y2=A[b][:2]; m=(x1+x2)/2
    s=-1 if kind[0]=='u' else 1; t=-1 if kind[1]=='u' else 1
    A[n+'1']=(x1,y1+s*20,''); A[n+'2']=(x2,y2+t*20,''); A[n]=(m,(A[n+'1'][1]+A[n+'2'][1])/2,'O')
    B+=[(a,n+'1'),(n+'1',n),(n,n+'2'),(n+'2',b)]
D2=172
def malt(label='',num=True,free=False,sc=1):
    A,B,N=join(hw({**glc(),1:('H','*')},'aglc',p='a',num=num),hw({**glc(),4:('H','*')},'aglc',cx=D2,p='b',num=num)); br(A,B,'a1','b4','dd'); T=[]
    X=[]
    if free: T=[(D2+80,50,'free C-1',RD)]; X=[(f'<ellipse cx="{D2+62}" cy="21" rx="18" ry="12.5" fill="none" stroke="{RD}" stroke-width="1.6"/>',())]
    return H(mk(A,B,N=N,T=T,X=X,sc=sc),label)
def lact(label='',num=True,sc=1):
    A,B,N=join(hw({**gal(),1:('*','H')},'bgal',p='a',num=num),hw({**glc(BE),4:('H','*')},'bglc',cx=D2,p='b',num=num)); br(A,B,'a1','b4','ud'); return H(mk(A,B,N=N,sc=sc),label)
def sucr(label='',num=True,sc=1):
    A,B,N=join(hw({**glc(),1:('H','*')},'aglc',p='a',num=num),hw({**frc(('HOH_2|C','*'))},'bfru',W5,cx=D2,cy=6,p='b',num=num,np={2:(12,4),3:(-9,14),4:(9,14),5:(-12,4)})); br(A,B,'a1','b2','dd'); return H(mk(A,B,N=N,sc=sc),label)
def poly(kind,label=''):
    a=('H','*') if kind=='a' else ('*','H'); nm=kind+'glc'
    A,B,N=join(hw({**glc(a),4:('H','*')},nm,p='a',num=True),hw({**glc(a),4:('H','*')},nm,cx=D2,p='b',num=True)); br(A,B,'a1','b4','dd' if kind=='a' else 'ud')
    s=1 if kind=='a' else -1
    A['e1']=(D2+55,s*20,''); A['e2']=(D2+76,s*20,'O') ; A['e3']=(D2+96,s*20,''); A['f1']=(-55,20,''); A['f2']=(-76,20,'O'); A['f3']=(-96,20,'')
    B+=[('b1','e1'),('e1','e2'),('e2','e3'),('a4','f1'),('f1','f2'),('f2','f3')]
    return H(mk(A,B,N=N,T=[(D2/2,-38 if kind=='b' else 48,'β-link' if kind=='b' else 'α-link',RD)],sc=.98),label)
# Fischer projection: top, rows (left,right), bottom. K = C=O row is written as ('=','O')
def fi(top,rows,bot,name=None,label='',num=False,sc=1,col={}):
    if name: SG.append(('f',name,top,rows,bot))
    A,B,N={'t':(0,0,top)},[],[]; pr='t'; y=0
    for i,(l,r) in enumerate(rows):
        y+=27; k=f'c{i}'
        if l=='=': A[k]=(0,y,'C'); A[k+'r']=(30,y,'O'); B+=[(pr,k),(k,k+'r',2)]
        else: A[k]=(0,y,''); A[k+'l']=(-27,y,l if l=='H' else '|'.join([l[:-1],l[-1:]]) if l in('HO',) else l); A[k+'r']=(27,y,r); B+=[(pr,k),(k,k+'l'),(k,k+'r')]
        if num: N.append((7,y-4,str(i+2)))
        pr=k
    y+=27; A['z']=(0,y,bot); B.append((pr,'z'))
    if num: N=[(-14,2,'1')]*0+N
    return H(mk(A,B,N=N,sc=sc),label)
R_,L_=('H','OH'),('HO','H')
GL=[R_,L_,R_,R_]
glu=lambda label='',**k: fi('CHO',GL,'CH_2OH','Dglc',label,**k)
fru=lambda label='',**k: fi('CH_2OH',[('=','O'),L_,R_,R_],'CH_2OH','Dfru',label,**k)
F('T01s',['Many –OH groups: dissolves in water',[HW(glc(),'aglc','glucose: five –OH groups'),],'No –OH group: does not dissolve',[S('C1CCCCC1','cyclohexane'),S('C1=CC=CC=C1','benzene')]])
hyd=[ar('H<sub>2</sub>O','H<sup>+</sup> or enzyme')]
LH=[[lact('lactose')],[*hyd],[HW(gal(),'bgal','β-D-galactose'),'+',HW(glc(BE),'bglc','β-D-glucose')]]
SH=[[sucr('sucrose')],[*hyd],[HW(glc(),'aglc','α-D-glucose')],['+',HW(frc(),'bfru','β-D-fructose',V=W5)]]
F('T02s',LH)
AC='OCOCH_3'
SG.append(('h','aglc',V6,glc()))
def pentb():
    A,B,N=hw({1:('H','OAc'),2:('H','OAc'),3:('OAc','H'),4:('H','Ac|O'),5:('|CH_2OAc','H')},None); return H(mk(A,B),'glucose pentaacetate<br>(cyclic, no –CHO)')
F('T03s',['Open chain form has –CHO',[glu('D-glucose'),ar('NH<sub>2</sub>OH'),fi('CH=N–OH',GL,'CH_2OH',None,'glucose oxime')],'Pentaacetate is a ring (OAc = –O–COCH<sub>3</sub>)',[pentb(),ar('NH<sub>2</sub>OH'),f('no reaction')]])
# amino acid R-CH(NH2)-COOH : n = 'NH_2' or 'NH_3', c = 'OH' or 'O'
def aa(n='NH_2',c='OH',label='',R='R'):
    A={'r':(-36,0,R if len(R)==1 else R),'a':(0,0,'CH'),'n':(0,34,n),'c':(42,0,'C'),'o':(42,-32,'O'),'x':(76,0,c)}
    C=([('n',-15,-1,'+')] if n=='NH_3' else [])+([('x',12,-9,'–')] if c=='O' else [])
    return H(mk(A,[('r','a'),('a','n'),('a','c'),('c','o',2),('c','x')],C=C),label)
F('T04s',['Amino acid: salt-like dipolar ion',[aa(label='amino acid'),'⇌',aa('NH_3','O','zwitter ion')],'Halo acid: neutral molecule, no ionic charges',[aa('Cl','OH','α-chloro acid')]])
# nucleotide / nucleoside
def nu(base='Base',o2='OH',ph=False,label='',thy=False,sc=1,num=True):
    SG.append(('h','brib' if o2=='OH' else 'bdrib',V5,rib(o2=o2)))
    A,B,N=hw(rib((base if not thy else None,'H'),o2,None if ph else 'HOH_2|C'),None,V5); C=[]
    if num: N=[(35,1,'1′'),(20,31,'2′'),(-20,31,'3′'),(-34,1,'4′'),(-60,-44,'5′')] if ph else [(35,1,'1′'),(20,31,'2′'),(-20,31,'3′'),(-34,1,'4′'),(-48,-42,'5′')]
    if ph:
        A.update({'c5':(-48,-33,'H_2|C'),'po':(-90,-33,'O'),'P':(-120,-33,'P'),'p1':(-120,-63,'O'),'p2':(-120,-3,'O'),'p3':(-150,-33,'O')})
        B+=[('4','c5'),('c5','po'),('po','P'),('P','p1',2),('P','p2'),('P','p3')]; C=[('p2',12,-7,'–'),('p3',-11,-9,'–')]
    if thy:
        x,y=48,-66
        A.update({'n1':(x,y+26,'N'),'t2':(x+22.5,y+13,''),'n3':(x+22.5,y-13,'|NH'),'t4':(x,y-26,''),'t5':(x-22.5,y-13,''),'t6':(x-22.5,y+13,''),'o2':(x+45,y+26,'O'),'o4':(x,y-52,'O'),'me':(x-45,y-26,'H_3|C')})
        B+=[('1','n1'),('n1','t2'),('t2','n3'),('n3','t4'),('t4','t5'),('t5','t6',2,(x,y)),('t6','n1'),('t2','o2',2),('t4','o4',2),('t5','me')]
    return H(mk(A,B,N=N,C=C,sc=sc),label)
THY=S('CC1=CNC(=O)NC1=O','thymine (base)')
dr=lambda l='2-deoxy-D-ribose (sugar)',**k: HW(rib(o2='H'),'bdrib',l,V=V5,**k)
F('T07s',[[nu(o2='H',ph=True,thy=True,label='nucleotide of DNA with thymine')],[ar('H<sub>2</sub>O','hydrolysis')],[S('OP(O)(O)=O','phosphoric acid'),'+',dr()],['+',THY]])
F('N01s',['Aldohexose and ketohexose (6 carbons)',[glu('D-glucose'),fru('D-fructose')],'Aldopentose (5 carbons)',[fi('CHO',[R_]*3,'CH_2OH','Drib','D-ribose')]])
F('N02s',['Glucose: the ring opens and a –CHO group forms',[HW(glc(),'aglc','ring form'),'⇌',glu('open form')],'Maltose: C-1 of the second unit is free',[malt('reducing sugar',free=True)],'Sucrose: C-1 and C-2 are both locked in the link',[sucr('non-reducing sugar')]])
F('N04s',['Monosaccharides',[fi('CHO',[R_]*3,'CH_2OH','Drib','D-ribose'),fi('CHO',[('H','H'),R_,R_],'CH_2OH','Ddrib','2-deoxy-D-ribose')],[fi('CHO',[R_,L_,L_,R_],'CH_2OH','Dgal','D-galactose'),fru('D-fructose')],'Disaccharides',[malt('maltose')],[lact('lactose')]])
F('N05s',[[HW(glc(),'aglc','α-D-glucose',num=True),'+',HW(glc(),'aglc','α-D-glucose',num=True)],[ar('–H<sub>2</sub>O')],[malt('maltose: α(1→4) glycosidic linkage')]])
# branched chains of glucose units
def tree(paths,label,w=165,hh=120):
    o=''
    for q in paths:
        o+='<polyline points="'+' '.join(f'{x},{y}' for x,y in q)+'" fill="none" stroke="#111" stroke-width="1.6"/>'
    for q in paths:
        for (x1,y1),(x2,y2) in zip(q,q[1:]):
            n=max(1,round(math.hypot(x2-x1,y2-y1)/11))
            for i in range(n+1): o+=f'<circle cx="{x1+(x2-x1)*i/n:.1f}" cy="{y1+(y2-y1)*i/n:.1f}" r="4" fill="#f6b26b" stroke="#111" stroke-width=".8"/>'
    return H(f'<svg width="{w}" height="{hh}" viewBox="0 0 {w} {hh}">{o}</svg>',label)
def branch():
    A,B,N=join(hw({**glc(),1:('H','*'),2:('H','H|O')},'aglc',p='a',num=True),hw({**glc(),5:('*','H')},'aglc',cx=84,cy=145,p='b',num=True))
    A['O6']=(55,52,'O'); A['c6']=(55,82,'|CH_2'); B+=[('a1','O6'),('O6','c6'),('c6','b5')]; N.append((44,80,'6'))
    return H(mk(A,B,N=N,T=[(108,57,'α(1→6)',RD)],sc=.95),'a branch point')
F('N06s',['Each ball is one glucose unit',[tree([[(8,100),(151,100)],[(52,100),(74,78),(140,78)],[(107,78),(129,56),(151,56)]],'amylopectin (in starch):<br>fewer branches'),tree([[(8,105),(151,105)],[(30,105),(52,83),(74,83)],[(74,105),(96,83),(151,83)],[(52,83),(74,61),(96,61)],[(96,83),(118,61),(151,61)],[(74,61),(96,39),(118,39)],[(118,61),(140,39),(151,39)],[(96,39),(118,17),(151,17)]],'glycogen:<br>many more branches')],'The branches are joined through C-1 and C-6',[branch()]])
F('N07s',['(i) Sucrose',*SH,'(ii) Lactose',*LH])
F('N08s',['Starch (amylose part): α-D-glucose units',[poly('a')],'Cellulose: β-D-glucose units',[poly('b')]])
F('N09s',['(i)',[glu('D-glucose'),ar('HI','long heating'),lab('CH_3–(CH_2)_4–CH_3','n-hexane')],'(ii)',[glu('D-glucose'),ar('Br<sub>2</sub>','water'),fi('COOH',GL,'CH_2OH','Dgluconic','gluconic acid')],'(iii)',[glu('D-glucose'),ar('HNO<sub>3</sub>'),fi('COOH',GL,'COOH','Dglucaric','saccharic acid')]])
F('N10s',[[HW(glc(),'aglc','α-D-glucose (ring)',num=True)],['⇌'],[glu('open chain form (very little)')],['⇌'],[HW(glc(BE),'bglc','β-D-glucose (ring)',num=True)]])
am=lambda r,l,n='LS',top='COOH': fi(top,[('H_2|N','H')],r,n,l)
F('N11s',['Essential',[am('CH(CH_3)_2','L-valine'),am('(CH_2)_4–NH_2','L-lysine')],'Non-essential',[am('CH_3','L-alanine'),am('CH_2OH','L-serine')]])
# H2N-CH(R)-CO-NH-... drawn as a line
def pep(label):
    A={'n':(-46,0,'H_2|N'),'a':(0,0,'|CH_2'),'c':(48,0,'C'),'o':(48,-32,'O'),'N':(92,0,'N'),'h':(92,30,'H'),'b':(134,0,'|CH'),'m':(134,34,'|CH_3'),'k':(184,0,'|COOH')}
    r=f'<rect x="35" y="-46" width="70" height="90" rx="6" fill="none" stroke="{RD}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    return H(mk(A,[('n','a'),('a','c'),('c','o',2),('c','N'),('N','h'),('N','b'),('b','m'),('b','k')],X=[(r,((34,-47),(106,45)))],T=[(70,62,'peptide linkage',RD)]),label)
gly=H(mk({'n':(-46,0,'H_2|N'),'a':(0,0,'|CH_2'),'k':(50,0,'|COOH')},[('n','a'),('a','k')]),'glycine')
ala=H(mk({'n':(-46,0,'H_2|N'),'a':(0,0,'|CH'),'m':(0,34,'|CH_3'),'k':(50,0,'|COOH')},[('n','a'),('a','k'),('a','m')]),'alanine')
F('N12s',[[gly],['+',ala],[ar('–H<sub>2</sub>O')],[pep('glycylalanine (Gly-Ala), a dipeptide')]])
def helix(t=3,p=44,rx=52,hb=True,det=False,label=''):
    P=lambda q,cx=90:(cx+rx*math.cos(q),18+t*p-p*q/(2*math.pi)-11*math.sin(q)); f_=''; b_=''; n=60*t
    for i in range(n):
        q1,q2=2*math.pi*i/60,2*math.pi*(i+1)/60; (a,b),(c_,d)=P(q1),P(q2); fr=math.sin((q1+q2)/2)<0
        s=f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c_:.1f}" y2="{d:.1f}" stroke="{"#00427a" if fr else "#9db4c8"}" stroke-width="{6 if fr else 4}" stroke-linecap="round"/>'
        if fr: f_+=s
        else: b_+=s
    o=b_+f_
    for k in range(t-1):
        for a in((.6,.75,.9) if not det else (.75,)):
            x,y=P(2*math.pi*(k+a)); x2,y2=P(2*math.pi*(k+a+1))
            if det:
                m=(y+y2)/2; o+=ln(x,y-3,x,y-9)+tx(x,y-12,'C',14,'middle')+ln(x-2.5,y-25,x-2.5,y-31)+ln(x+2.5,y-25,x+2.5,y-31)+tx(x,y-33,'O',14,'middle')+tx(x,y2+20,'N',14,'middle')+ln(x,y2+3,x,y2+8)+ln(x,y2+22,x,y2+27)+tx(x,y2+39,'H',14,'middle')+ln(x,y-46,x,y2+42,RD,2.2,'3 3')
            else: o+=ln(x,y-4,x,y2+4,RD,2.2,'3 3')
    h=36+t*p
    return H(f'<svg width="{180}" height="{h}" viewBox="0 0 180 {h}">{o}</svg>',label)
def sheet(label):
    A,B={},[]; X=lambda i:i*48; s=48
    t1=[('|CHR',0),('C','O'),('N','H'),('|CHR',0),('C','O'),('N','H'),('|CHR',0)]; t2=[('|CHR',0),('N','H'),('C','O'),('|CHR',0),('N','H'),('C','O'),('|CHR',0)]
    for r,(tt,y0) in enumerate(((t1,0),(t2,118))):
        for i,(t,e) in enumerate(tt):
            up=(i%2==1) if r==0 else (i%2==0); y=y0+(-8 if up else 8); A[f'{r}{i}']=(X(i),y,t)
            if i: B.append((f'{r}{i-1}',f'{r}{i}'))
            if e: A[f'{r}{i}e']=(X(i),y+(-29 if up else 29),e); B.append((f'{r}{i}',f'{r}{i}e',2 if e=='O' else 1))
    B+=[('02e','12e',0),('04e','14e',0)]
    return H(mk(A,B),label)
hbn='red dots = hydrogen bonds'
F('N13s',['α-Helix',[helix(label='one chain coiled like a right-handed screw;<br>'+hbn)],'β-Pleated sheet',[sheet('two stretched chains side by side;<br>'+hbn)]])
F('N14s',[[helix(t=3,p=108,rx=66,det=True,label='C=O of one turn is hydrogen bonded to<br>N–H of the next turn')]])
def curve(P,col='#00427a',w=5): # smooth curve through points
    d=f'M{P[0][0]:.1f},{P[0][1]:.1f}'
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        d+=f'C{p1[0]+(p2[0]-p0[0])/6:.1f},{p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f},{p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
BLOB=[(30,75),(22,50),(38,28),(62,22),(84,32),(76,50),(52,46),(40,62),(54,78),(78,72),(98,56),(108,74),(92,94),(66,100),(44,92)]
def fib():
    o=''
    for k in range(3): o+=curve([(10+i*20,18+k*36+(4 if i%2 else -4)) for i in range(9)])
    for k in range(2):
        for x in(30,110): o+=ln(x,26+k*36,x,46+k*36,RD,2.2,'3 3')
        o+=ln(70,20+k*36,70,52+k*36,'#b8860b',2)+f'<rect x="54" y="{27+k*36}" width="32" height="17" fill="#fff"/>'+tx(70,40+k*36,'S–S',13,'middle','#7a5a00',700)
    return H(f'<svg width="180" height="108" viewBox="0 0 180 108">{o}</svg>','fibrous: parallel chains, thread-like<br>red dots = hydrogen bonds<br>S–S = disulphide bonds')
F('N15s',[[fib()],[H(f'<svg width="130" height="120" viewBox="0 0 130 120">{curve(BLOB)}</svg>','globular: chain coiled<br>into a ball')]])
F('N16s',['Acid is added: –COO<sup>–</sup> takes H<sup>+</sup>',[aa('NH_3','O','zwitter ion'),ar('H<sup>+</sup>'),aa('NH_3','OH','positive ion')],'Base is added: –NH<sub>3</sub><sup>+</sup> gives H<sup>+</sup>',[aa('NH_3','O','zwitter ion'),ar('OH<sup>–</sup>','–H<sub>2</sub>O'),aa('NH_2','O','negative ion')]])
CL=['#f6b26b','#93c47d','#6fa8dc','#e06666','#ffd966','#c27ba0']; SQ=[0,1,2,3,1,4,5,2,0,3,4,1,5,0,2]
def beads(P,w,h,label): return H(f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{curve(P,"#555",2)}'+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{CL[k]}" stroke="#111"/>' for (x,y),k in zip(P,SQ))+'</svg>',label)
F('N18s',['Each ball is one amino acid',[beads(BLOB,130,120,'native protein: folded, active')],[ar('heat','or change in pH')],[beads([(14+i*23,30+(9 if i%2 else -9)) for i in range(15)],350,60,'denatured protein: unfolded, not active;<br>same order of amino acids')]])
def chain():
    o=''
    for i in range(3):
        x=20+i*120
        o+=f'<rect x="{x}" y="62" width="56" height="28" rx="5" fill="#fff4c2" stroke="#111"/>'+tx(x+28,81,'Sugar',14,'middle')+ln(x+28,62,x+28,42)+f'<rect x="{x+4}" y="14" width="48" height="28" rx="5" fill="#f8d3d8" stroke="#111"/>'+tx(x+28,33,'Base',14,'middle')
        if i<2: o+=ln(x+56,76,x+76,76)+f'<circle cx="{x+88}" cy="76" r="13" fill="#f9c48a" stroke="#111"/>'+tx(x+88,81,'P',14,'middle')+ln(x+101,76,x+120,76)
    o+=ln(4,76,20,76)+ln(316,76,332,76)
    return H(f'<svg width="336" height="98" viewBox="0 0 336 98">{o}</svg>','P = phosphate')
F('N21s',['Part of a nucleic acid chain',[chain()]])
F('N22s',[[nu(label='nucleoside = base + sugar')],[ar('+ phosphate','at C-5′')],[nu(ph=True,label='nucleotide = base + sugar + phosphate')]])
def pair(gc,label):
    A,B={},[]; X=136 if gc else 134; a=(0,0); z=(X,0)
    v=lambda c,k:(c[0]+26*math.cos(math.radians(k)),c[1]-26*math.sin(math.radians(k)))
    A.update({'N3':(*v(a,0),'N'),'C4':(*v(a,60),''),'C5':(*v(a,120),''),'C6':(*v(a,180),''),'N1':(*v(a,240),'N'),'C2':(*v(a,300),''),'S':(-28,50,'sugar'),
      'O2':(26,45,'O'),'x4':(26,-45,'N' if gc else 'O'),
      'n1':(*v(z,180),'N'),'c6':(*v(z,120),''),'c5':(*v(z,60),''),'c4':(*v(z,0),''),'n3':(*v(z,300),'N'),'c2':(*v(z,240),''),
      'n7':(X+30.4,-41.8,'N'),'c8':(X+54,-31.3,''),'n9':(X+51.4,-5.4,'N'),'s':(X+66,22,'sugar'),'x6':(X-26,-45,'O' if gc else 'N')})
    B+=[('N3','C4',2,a) if gc else ('N3','C4'),('C4','C5'),('C5','C6',2,a),('C6','N1'),('N1','C2'),('C2','N3'),('C2','O2',2),('N1','S'),('C4','x4',1 if gc else 2),
        ('n1','c6') if gc else ('n1','c6',2,z),('c6','c5'),('c5','c4',2,z),('c4','n3'),('n3','c2',2,z),('c2','n1'),('c5','n7'),('n7','c8',2,(X+36,-22)),('c8','n9'),('n9','c4'),('n9','s'),('c6','x6',2 if gc else 1)]
    if gc:
        A.update({'h4':(55,-45,'H'),'H4':(12,-70,'H'),'h1':(X-55,0,'H'),'x2':(X-26,45,'N'),'h2':(X-55,45,'H'),'H2':(X-12,70,'H')})
        B+=[('x4','h4'),('x4','H4'),('h4','x6',0),('n1','h1'),('h1','N3',0),('c2','x2'),('x2','h2'),('x2','H2'),('h2','O2',0)]; T=[(0,-92,'cytosine (C)'),(X+20,-92,'guanine (G)')]
    else:
        A.update({'me':(-26,-45,'H_3|C'),'h3':(55,0,'H'),'h6':(X-55,-45,'H'),'H6':(X-12,-70,'H')})
        B+=[('C5','me'),('N3','h3'),('h3','n1',0),('x6','h6'),('x6','H6'),('h6','x4',0)]; T=[(0,-92,'thymine (T)'),(X+20,-92,'adenine (A)')]
    return H(mk(A,B,T=T),label)
F('N23s',['A pairs with T: two hydrogen bonds',[pair(0,'')],'G pairs with C: three hydrogen bonds',[pair(1,'')]])
F('N24s',['Sugar: see C-2′',[dr('in DNA: β-D-2-deoxyribose'),HW(rib(),'brib','in RNA: β-D-ribose',V=V5)],'The base that differs',[S('CC1=CNC(=O)NC1=O','thymine (DNA only)'),S('O=C1C=CNC(=O)N1','uracil (RNA only)')]])
# ---- test of every chiral centre that has been drawn: python3 figs_n.py
WANT=dict(aglc='1S 2R 3S 4S 5R',bglc='1R 2R 3S 4S 5R',bgal='1R 2R 3S 4R 5R',bfru='2R 3S 4S 5R',brib='1R 2R 3S 4R',bdrib='1R 3S 4R',
  Dglc='2R 3S 4R 5R',Dgal='2R 3S 4S 5R',Dfru='3S 4R 5R',Drib='2R 3R 4R',Ddrib='3S 4R',Dgluconic='2R 3S 4R 5R',Dglucaric='2R 3S 4S 5S',LS='2S')
def chk():
    from rdkit import Chem
    from rdkit.Geometry import Point3D
    g={'OH':'O','HO':'O','H':'[H]','CH_2OH':'CO','HOH_2C':'CO','CHO':'C=O','COOH':'C(=O)O','Base':'N','H_2N':'N','CH_3':'C','CH(CH_3)_2':'C(C)C','(CH_2)_4–NH_2':'CCCCN','*':'O'}
    done={}
    for x in SG:
        rw=Chem.RWMol(); pos=[]; no={}
        def add(sy,x_,y_): i=rw.AddAtom(Chem.Atom(sy)); pos.append((x_,-y_)); return i
        def bond(i,j,d=None,o=Chem.BondType.SINGLE):
            rw.AddBond(i,j,o)
            if d: rw.GetBondBetweenAtoms(i,j).SetBondDir(d)
        def sub(i,t,x_,y_,d):
            t=(t or 'Base').replace('|',''); q=Chem.MolFromSmiles(g[t],sanitize=False); base=None
            for a in q.GetAtoms(): k=add(a.GetSymbol(),x_*(1+.3*a.GetIdx()),y_*(1+.3*a.GetIdx())); base=k if base is None else base
            for b in q.GetBonds(): bond(base+b.GetBeginAtomIdx(),base+b.GetEndAtomIdx(),None,b.GetBondType())
            bond(i,base,d)
        W,D=Chem.BondDir.BEGINWEDGE,Chem.BondDir.BEGINDASH
        if x[0]=='h':
            V=x[2]; ids={k:add('O' if k=='O' else 'C',*p) for k,p in V.items()}; K=sorted(V,key=lambda k: math.atan2(V[k][1],V[k][0]))
            for i,k in enumerate(K): bond(ids[k],ids[K[(i+1)%len(K)]])
            for k,(u,d) in x[3].items():
                no[ids[k]]=k; a=math.atan2(V[k][1],V[k][0])
                sub(ids[k],CO if (k,u)==(5,'*') else u,V[k][0]+40*math.cos(a+.35),V[k][1]+40*math.sin(a+.35),W); sub(ids[k],d,V[k][0]+40*math.cos(a-.35),V[k][1]+40*math.sin(a-.35),D)
        else:
            _,nm,top,rows,bot=x; pr=None
            for i,(l,r) in enumerate(rows):
                y=(i+1)*30; c=add('C',0,y); no[c]=i+2
                if i==0: sub(c,top,.01,0.01,D if l!='=' else None)
                else: bond(c,pr)
                if l=='=': bond(c,add('O',30,y),None,Chem.BondType.DOUBLE)
                else: sub(c,l,-30,y,W); sub(c,r,30,y,W)
                pr=c
            sub(pr,bot,0.01,(len(rows)+1)*30,None if len(rows)>1 else D)
        m=rw.GetMol(); cf=Chem.Conformer(len(pos))
        for i,p in enumerate(pos): cf.SetAtomPosition(i,Point3D(*p,0))
        m.AddConformer(cf); Chem.SanitizeMol(m); Chem.AssignChiralTypesFromBondDirs(m); Chem.AssignStereochemistry(m,cleanIt=True,force=True)
        got=' '.join(sorted(f"{no[a.GetIdx()]}{a.GetProp('_CIPCode')}" for a in m.GetAtoms() if a.HasProp('_CIPCode')))
        done.setdefault((x[1],got),0); done[(x[1],got)]+=1
    for (n,gt),k in done.items(): print('ok ' if WANT[n]==gt else 'BAD',n,gt,'want',WANT[n],'x',k)
if __name__=='__main__': chk()
