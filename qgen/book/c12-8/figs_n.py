from fig import *
from PIL import ImageFont
import re,glob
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
def mk(A,B=(),R=(),L=(),C=(),T=(),pad=5,sc=1,sz=15):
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
    a,b,c,d=min(xs)-pad,min(ys)-pad,max(xs)+pad,max(ys)+pad
    return f'<svg width="{(c-a)*sc:.0f}" height="{(d-b)*sc:.0f}" viewBox="{a:.1f} {b:.1f} {c-a:.1f} {d-b:.1f}">{o}</svg>'
# six-membered ring; sub {position 1-6: text or None}; dbl list of (i,j); db = positions with a double bond to the group
KA=[(1,2),(3,4),(5,6)]; KB=[(2,3),(4,5),(6,1)]
def ring(sub={},dbl=KB,db=(),cx=0,cy=0,r=24,p='',b=20,rot=0):
    A,B={},[]; V=lambda i,q:(cx+q*math.sin(math.radians(60*(i-1)+rot)),cy-q*math.cos(math.radians(60*(i-1)+rot)))
    for i in range(1,7): A[f'{p}{i}']=(*V(i,r),'')
    for i in range(1,7):
        j=i%6+1; B.append((f'{p}{i}',f'{p}{j}',2,(cx,cy)) if (i,j) in dbl or (j,i) in dbl else (f'{p}{i}',f'{p}{j}'))
    for i,t in sub.items():
        A[f'{p}s{i}']=(*V(i,r+b+(3 if i in(1,4) else 0)),t); B.append((f'{p}{i}',f'{p}s{i}',2 if i in db else 1))
    return A,B
def Ri(sub={},dbl=KB,label='',R=(),L=(),C=(),db=(),sc=1,**k):
    A,B=ring(sub,dbl,db,**k); return H(mk(A,B,R,L,C,sc=sc),label)
def cy(sub={},label='',dbl=(),**k): return Ri(sub,list(dbl),label,**k)
def ar(t='',t2='',w=0): return H(f'<div style="font-size:13px;text-align:center;line-height:16px;min-width:{w}px"><span>{t or "&nbsp;"}</span><br><span style="font-size:24px;line-height:17px">→</span><br><span>{t2 or "&nbsp;"}</span></div>')
def fm(s): return re.sub(r'\^([+–])',r'<sup>\1</sup>',re.sub(r'_(\d+)',r'<sub>\1</sub>',s))
f=lambda s: H(f'<span style="font-size:15px;white-space:nowrap">{fm(s)}</span>')
FIG={}
F=lambda n,r: FIG.__setitem__('c12-8-'+n,r)
Me='CH_3'; OH='OH'; NO='NO_2'; ON='O_2|N'; HO='H|O'; MeL='H_3|C'
Et='C_2H_5'
def quin(g,r2,db,ch=(),neg=None,n=None,lab='',top='O',db1=(1,),R=(),L=(),plus=False):
    A,B=ring({1:top,**g},db,db1); C=[]
    if n: # =N(O-)2 at position n
        x,y=A[f's{n}'][:2]; o=[(x+4,y-30),(x+27,y+13)] if n==2 else [(x-24,y+17),(x+24,y+17)]
        for i,(X,Y) in enumerate(o): A[f'n{i}']=(X,Y,'O'); B.append((f's{n}',f'n{i}')); C.append((f'n{i}',13,-7,'–') if n==2 or i else (f'n{i}',-13,-7,'–'))
        C.append((f's{n}',13,-6,'+') if n==2 and 0 else (f's{n}',13,-9,'+'))
    if neg:
        t=math.radians(60*(neg-1)); d=-11 if neg in g else 12; C.append((str(neg),d*math.sin(t),-d*math.cos(t),'–'))
    if top=='O' and not db1: C.append(('s1',14,-6,'–'))
    if plus: C.append(('s1',-15,-5,'+'))
    return H(mk(A,B,R,L,C),lab)

BZ='C1=CC=CC=C1'
# ring turned by 90 degrees: g = group on the right, l = group on the left ('|' marks the joined letter)
def Rr(g,label='',l=None,dbl=KB,sub=None,db=(),gx=50,sc=1):
    A,B=ring(sub or {},dbl,db,rot=90)
    if g: A['g']=(gx,0,g); B.append(('1','g',2 if 'g' in db else 1))
    if l: A['l']=(-gx,0,l); B.append(('4','l',2 if 'l' in db else 1))
    return H(mk(A,B,sc=sc),label)
cr=lambda g,label='',**k: Rr(g,label,dbl=[],**k)
def F_(n,*r): F(n,list(r))
q='?'
PCC=ar('PCC'); H3=lambda t='': ar('H<sub>3</sub>O<sup>+</sup>',t); KM=lambda: ar('KMnO<sub>4</sub>, KOH','heat')
F_('S01s','(i)',[S('CCCCCCO','hexan-1-ol',bl=24),PCC,S('CCCCCC=O','hexanal',bl=24)],'(ii)',[cy({1:OH},'cyclohexanol'),ar('CrO<sub>3</sub>','anhydrous'),cy({1:'O'},'cyclohexanone',db=(1,))],
 '(iii)',[Ri({1:Me,4:'F'},label='4-fluorotoluene'),ar('1. CrO<sub>2</sub>Cl<sub>2</sub>','2. H<sub>2</sub>O'),Ri({1:'CHO',4:'F'},label='4-fluoro-<br>benzaldehyde')],
 '(iv)',[f('CH_3–C≡N'),ar('1. DIBAL-H','2. H<sub>2</sub>O'),f('CH_3–CHO')],'(v)',[f('CH_2=CH–CH_2OH'),PCC,f('CH_2=CH–CHO')],'(vi)',[f('CH_3CH=CHCH_3'),ar('1. O<sub>3</sub>','2. Zn, H<sub>2</sub>O'),f('2CH_3–CHO')])
def bz(dbl,oc=2,pos=None,cp=False,R=(),lab=''):
    A,B=ring({1:'H|C'},dbl); 
    if pos: B=[b if b[:2]!=('1','s1') else ('1','s1',2) for b in B]
    A['o']=(34,-62,'O'); B.append(('s1','o',oc)); C=[]
    if oc==1: C.append(('o',12,-9,'–'))
    if cp: C.append(('s1',-1,-16,'+'))
    if pos: t=math.radians(60*(pos-1)); C.append((str(pos),12*math.sin(t),-12*math.cos(t),'+'))
    return H(mk(A,B,R,(),C),lab)
F_('S03s','Benzaldehyde: the ring sends electrons to the C=O group',[bz(KB),'↔',bz(KB,1,cp=True)],['↔',bz([(3,4),(5,6)],1,2),'↔',bz([(2,3),(5,6)],1,4)],['↔',bz([(2,3),(4,5)],1,6)],'Propanal: no such resonance',[S('CCC=O','')])
DN=lambda l,lab='':(l,lab)
def hz(left,label='',dbl=(),five=False):  # ring=N-NH-C6H3(NO2)2
    A,B=ring({},list(dbl),rot=90) if not five else ({},[])
    A={'L'+k:v for k,v in A.items()}; B=[('L'+b[0],'L'+b[1],*b[2:]) for b in B]
    return A,B
def dnp(left,B0,at,label,x=0):  # left atoms, bonds, atom joined to =N at x
    a,b=ring({},KB,rot=90,cx=x+112,p='r'); A={**left,**a,'n':(x,0,'N'),'nh':(x+44,0,'N|H'),'o':(x+112-37,-46,'O_2|N'),'p':(x+163,0,NO)}
    return H(mk(A,[*B0,(at,'n',2),('n','nh'),('nh','r4'),*b,('r5','o'),('r1','p')]),label)
Phl=lambda x=0,p='L',dbl=KB,**k: ring({},dbl,rot=90,cx=x,p=p,**k)
a,b_=Phl(-92)
acdnp=dnp({**a,'c':(-42,0,'C'),'m':(-42,-34,Me)},[*b_,('L1','c'),('c','m')],'c','2,4-DNP derivative (orange-red)')
F_('S04s','(A) is a ketone',[Rr('CO|CH_3'.replace('CO|','C|O'),'(A) acetophenone'),ar('2,4-DNP')],[acdnp],'(A) has a CH<sub>3</sub>CO– group',[Rr('C|OCH_3'),ar('I<sub>2</sub>','NaOH, heat')],[Rr('C|OONa','sodium<br>benzoate'),'+',H(fm('CHI_3'),'iodoform<br>(yellow)')],'Oxidation of (A)',[Rr('C|OCH_3'),ar('H<sub>2</sub>CrO<sub>4</sub>','heat'),Rr('C|OOH','(B) benzoic acid')])
nb=lambda g,l='': Ri({1:g,3:NO},label=l)
F_('S05s','(i)',[f('CH_3CH_2CH_2CH_2OH'),ar('CrO<sub>3</sub>','H<sub>2</sub>SO<sub>4</sub>'),f('CH_3CH_2CH_2COOH')],'(ii)',[Rr('C|H_2OH'),ar('HBr'),Rr('C|H_2Br'),ar('KCN')],[Rr('C|H_2CN'),H3('heat'),Rr('C|H_2COOH','phenylethanoic acid')],
 '(iii)',[nb('Br'),ar('CuCN','heat'),nb('CN','3-nitro-<br>benzonitrile')],[H3('heat'),nb('COOH','3-nitro-<br>benzoic acid')],'(iv)',[Ri({1:'COCH_3',4:Me}),ar('1. KMnO<sub>4</sub>, KOH','2. dil. H<sub>2</sub>SO<sub>4</sub>'),Ri({1:'COOH',4:'COOH'},label='benzene-1,4-<br>dicarboxylic acid')],
 '(v)',[cy({},'cyclohexene',dbl=[(2,3)]),ar('KMnO<sub>4</sub>, H<sub>2</sub>SO<sub>4</sub>','heat'),H(fm('HOOC–(CH_2)_4–COOH'),'hexane-1,6-dioic acid')],'(vi)',[f('CH_3CH_2CH_2CHO'),ar('Tollens’','reagent'),f('CH_3CH_2CH_2COO^–')],[H3(),f('CH_3CH_2CH_2COOH')])
F_('T01s',[S('COC(C)C=O','(i)'),S('CC(O)CC=O','(ii)')],[S('OC1CCCC1C=O','(iii)'),S('CC(=O)CCC=O','(iv)')],[S('CCC(C)C(=O)C(C)CC','(v)')],[Rr('C|OCH_3','(vi)',l='F')])
F_('T02','(i)',[Ri(),'+',S('CCC(=O)Cl'),ar('anhyd. AlCl<sub>3</sub>','CS<sub>2</sub>'),q],'(ii)',[f('(C_6H_5CH_2)_2Cd'),'+',f('2CH_3COCl'),ar(),q],'(iii)',[f('H_3C–C≡C–H'),ar('Hg<sup>2+</sup>','H<sub>2</sub>SO<sub>4</sub>'),q],'(iv)',[Ri({1:Me,4:NO}),ar('1. CrO<sub>2</sub>Cl<sub>2</sub>','2. H<sub>3</sub>O<sup>+</sup>'),q])
F_('T02s',[S('CCC(=O)'+BZ,'(i) 1-phenylpropan-1-one'),S('CC(=O)C'+BZ,'(ii) 1-phenylpropan-2-one')],[S('CC(C)=O','(iii) propanone'),Ri({1:'CHO',4:NO},label='(iv) 4-nitro-<br>benzaldehyde')])
SC=lambda: S('NC(=O)NN','')
cp=lambda l='': S('O=C1CCCC1',l)
A,B=ring({},KB,rot=90,p='r'); 
dn=H(mk({**A,'nh':(-54,0,'N|H'),'n2':(-94,0,'H_2|N'),'o':(-37,-46,'O_2|N'),'p':(51,0,NO)},[*B,('r4','nh'),('nh','n2'),('r5','o'),('r1','p')]))
F_('T05','(i)',[cp(),'+',f('H_2N–OH'),ar('H<sup>+</sup>'),q],'(ii)',[cy({1:'O'},db=(1,)),'+',dn],[ar(),q],'(iii)',[f('R–CH=CH–CHO'),'+',SC()],[ar('H<sup>+</sup>'),q],'(iv)',[S('CC(=O)'+BZ),'+',f('CH_3CH_2NH_2'),ar('H<sup>+</sup>'),q])
a,b_=Phl(-58,dbl=[])
F_('T05s',[S('ON=C1CCCC1','(i) cyclopentanone oxime')],[dnp({k:v for k,v in a.items()},b_,'L1','(ii) cyclohexanone 2,4-dinitrophenylhydrazone')],[H(mk({'a':(0,0,'R–CH=CH–C|H'),'n':(48,0,'N'),'h':(88,0,'N|H'),'c':(130,0,'C'),'o':(130,-34,'O'),'z':(170,0,'N|H_2')},[('a','n',2),('n','h'),('h','c'),('c','o',2),('c','z')]),'(iii) a semicarbazone')],[S('CCN=C(C)'+BZ,'(iv) an imine')])
F_('T06',[Rr('C|H_2CH_2COOH','(i)')],[S('CC(C)=CC(=O)O','(ii)'),S('CC1CCCC1C(=O)O','(iii)')],[Ri({1:'COOH',2:NO,4:NO,6:ON},label='(iv)')])
K=Rr('C|OOK'); Z=Rr('C|OOH','benzoic acid')
F_('T07s','(i)',[Rr('C|H_2CH_3'),KM(),K],[H3(),Z],'(ii)',[Rr('C|OCH_3'),KM(),K],[H3(),Z],'(iii)',[Rr('Br'),ar('Mg','dry ether'),Rr('M|gBr'),ar('CO<sub>2</sub>')],[Rr('C|OOMgBr'),H3(),Z],'(iv)',[Rr('C|H=CH_2'),KM(),K],[H3(),Z])
F_('T08','Pair (iv)',[Rr('C|OOH',l='F_3|C')],['and'],[Rr('C|OOH',l=MeL)])
dn24=H(mk({**A,'nh':(-54,0,'N|H'),'n2':(-94,0,'H_2|N'),'o':(-37,-46,'O_2|N'),'p':(51,0,NO)},[*B,('r4','nh'),('nh','n2'),('r5','o'),('r1','p')]))
eta=dnp({'c':(-36,0,'CH_3–C|H')},[],'c','')
F_('N01as','(i) Cyanohydrin',[S('CC=O'),ar('HCN'),S('CC(O)C#N')],'(ii) Acetal',[S('CC=O'),ar('2C<sub>2</sub>H<sub>5</sub>OH','dry HCl'),S('CCOC(C)OCC')],'(iii) Semicarbazone',[S('CC(C)=O'),'+',SC(),ar()],[S('CC(C)=NNC(N)=O')],'(iv) Aldol',[f('2CH_3CHO'),ar('dil. NaOH'),S('CC(O)CC=O')],'(v) Hemiacetal',[S('CC=O'),ar('C<sub>2</sub>H<sub>5</sub>OH','dry HCl'),S('CC(O)OCC')])
F_('N01bs','(vi) Oxime',[S('CC=O'),ar('NH<sub>2</sub>OH'),S('CC=NO')],'(vii) Ketal',[S('CC(C)=O'),'+',f('HOCH_2CH_2OH'),ar('dry HCl')],[S('CC1(C)OCCO1')],'(viii) Imine',[S('CC=O'),ar('NH<sub>3</sub>'),f('CH_3CH=NH')],'(ix) 2,4-DNP derivative',[f('CH_3CHO'),'+',dn24],['↓'],[eta],'(x) Schiff’s base',[S('O=C'+BZ),'+',Ri({1:'NH_2'}),ar()],[H(mk(*(lambda a,b:({**a[0],**b[0],'c':(50,0,'C|H'),'n':(92,0,'N')},a[1]+b[1]+[('L1','c'),('c','n',2),('n','q4')]))(Phl(0),ring({},KB,rot=90,cx=136,p='q'))))])
F_('N02s',[S('CC(C)CCC=O','(i)'),S('CCC(=O)C(CC)CCCl','(ii)')],[S('C/C=C/C=O','(iii)'),S('CC(=O)CC(C)=O','(iv)')],[H(mk({'a':(0,0,MeL),'b':(38,0,'C|H'),'c':(82,0,'C|H_2'),'d':(126,0,'C'),'e':(164,0,'C'),'f':(202,0,Me),'b1':(38,34,Me),'d1':(126,-34,Me),'d2':(126,34,Me),'o':(164,-34,'O')},[('a','b'),('b','c'),('c','d'),('d','e'),('e','f'),('b','b1'),('d','d1'),('d','d2'),('e','o',2)]),'(v)')],[H(mk({'a':(0,0,MeL),'b':(38,0,'C'),'b1':(38,-34,Me),'b2':(38,34,Me),'c':(76,0,'C|H_2'),'d':(120,0,'C|OOH')},[('a','b'),('b','b1'),('b','b2'),('b','c'),('c','d')]),'(vi)')],[Rr('C|HO','(vii)',l='OH|C')])
bp=lambda g1,g2,l: H(mk(*(lambda a,b:({**a[0],**b[0],'c':(45,-26,'C'),'o':(45,-60,'O'),**({'x':(-50,0,g1),'y':(140,0,g2)} if g1 else {})},a[1]+b[1]+[('L1','c'),('c','q4'),('c','o',2)]+([('L4','x'),('q1','y')] if g1 else [])))(Phl(0),ring({},KB,rot=90,cx=90,p='q'))),l)
F_('N03s',[S('CC(C)CC=O','(i)'),Rr('C|OCH_2CH_3','(ii)',l=ON)],[Rr('C|HO','(iii)',l=MeL),S('CC(=O)C=C(C)C','(iv)')],[S('CC(=O)CC(C)Cl','(v)'),S('OC(=O)CC(Br)C(C)'+BZ,'(vi)')],[bp(HO,OH,'(vii)')],[H(fm('CH_3–C≡C–CH=CH–COOH'),'(viii)')])
F_('N04',[S('O=CC1CCCC1','(v)',lab={0:('O','O')})])
a,b_=Phl(-92)
F_('N05s',[dnp({**a,'c':(-42,0,'C|H')},[*b_,('L1','c')],'c','(i)')],[S('ON=C1CC1','(ii)'),S('CC(OC)OC','(iii)')],[S('NC(=O)NN=C1CCC1','(iv)')],[S('CCCC1(CC)OCCO1','(v)'),S('OCOC','(vi)')])
CH=lambda g='C|HO',l='',**k: cr(g,l,**k)
F_('N06s','(i)',[CH(),ar('PhMgBr'),S('BrMgOC(C1CCCCC1)'.replace('BrMg','')+BZ,'',lab={0:('OMgBr','BrMgO')}),H3()],[S('OC(C1CCCCC1)'+BZ,'cyclohexyl(phenyl)methanol')],'(ii)',[CH(),ar('Tollens’','reagent'),H(mk(*(lambda a:({**a[0],'g':(50,0,'C|OO')},a[1]+[('1','g')]))(ring({},[],rot=90)),C=[('g',27,-9,'–')]),'cyclohexanecarboxylate ion')],
 '(iii)',[S('NC(=O)NN=CC1CCCCC1','semicarbazone')],'(iv)',[S('CCOC(OCC)C1CCCCC1','diethyl acetal')],'(v)',[CH('C|H_3','methylcyclohexane')])
F_('N07s','Aldol products',['(ii)',H(mk({'a':(0,0,'CH_3CH_2CH_2|C|H'.replace('|C|H','–C|H')),'a1':(0,34,Me),'b':(46,0,'C|H'),'b1':(46,-34,OH),'c':(90,0,'C'),'c1':(90,-34,Me),'c2':(90,34,'C|H_2CH_2CH_3'),'d':(128,0,'C|HO')},[('a','a1'),('a','b'),('b','b1'),('b','c'),('c','c1'),('c','c2'),('c','d')]))],['(v)',S('O=C1CCCCC1C2(O)CCCCC2'),ar('heat','–H<sub>2</sub>O'),S('O=C1CCCCC1=C2CCCCC2')],['(vi)',H(mk(*(lambda a,b:({**a[0],**b[0],'c':(48,0,'C'),'o':(48,-34,'O'),'d':(88,0,'C|H'),'d1':(88,34,Me),'e':(140,0,'C'),'e1':(140,-34,OH),'e2':(140,34,'C|_2H_5')},a[1]+b[1]+[('L1','c'),('c','o',2),('c','d'),('d','d1'),('d','e'),('e','e1'),('e','e2'),('e','q4')]))(Phl(0),ring({},KB,rot=90,cx=188,p='q'))))],['(vii)',S('O=CC('+BZ+')C(O)CC2=CC=CC=C2')],
 'Cannizzaro products',['(i)',f('CH_3OH'),'+',f('HCOONa')],['(iii)',Rr('C|H_2OH'),'+',Rr('C|OONa')],['(ix)',S('CCC(C)(C)CO'),'+',S('CCC(C)(C)C(=O)O','',lab={7:('ONa','NaO')})])
F_('N08s','(i)',[f('2CH_3CHO'),ar('dil. NaOH'),S('CC(O)CC=O','3-hydroxybutanal')],[ar('NaBH<sub>4</sub>'),S('CC(O)CCO','butane-1,3-diol')],'(ii)',[S('CC(O)CC=O','3-hydroxybutanal'),ar('heat','–H<sub>2</sub>O'),S('C/C=C/C=O','but-2-enal')],'(iii)',[S('C/C=C/C=O','but-2-enal'),ar('1. Tollens’','2. H<sub>3</sub>O<sup>+</sup>'),S('C/C=C/C(=O)O','but-2-enoic acid')])
F_('N09s','1. Propanal + propanal',[S('CCC=C(C)C=O','2-methylpent-2-enal')],'2. Butanal + butanal',[S('CCCC=C(CC)C=O','2-ethylhex-2-enal')],'3. Butanal (nucleophile) + propanal (electrophile)',[S('CCC=C(CC)C=O','2-ethylpent-2-enal')],'4. Propanal (nucleophile) + butanal (electrophile)',[S('CCCC=C(C)C=O','2-methylhex-2-enal')])
F_('N10s',[Ri({1:'CHO',2:Et},label='2-ethylbenzaldehyde'),ar('vigorous','oxidation'),Ri({1:'COOH',2:'COOH'},label='benzene-1,2-<br>dicarboxylic acid')])
F_('N11s',[S('CCCC(=O)OCCCC','(A) butyl butanoate')],['↓',f('dil. H_2SO_4')],[S('CCCC(=O)O','(B) butanoic acid'),'+',S('CCCCO','(C) butan-1-ol')])
fe=lambda: ar('Br<sub>2</sub>','FeBr<sub>3</sub>'); mg=lambda: ar('Mg','dry ether'); nit=lambda: ar('conc. HNO<sub>3</sub>','conc. H<sub>2</sub>SO<sub>4</sub>'); mecl=lambda: ar('CH<sub>3</sub>Cl','anhyd. AlCl<sub>3</sub>')
bn=lambda g,l='',n=False: Ri({1:g,4:NO} if n else {1:g},label=l)
F_('N14s','Benzoic acid from benzene',[Ri(),fe(),bn('Br'),mg(),bn('MgBr')],[ar('1. CO<sub>2</sub>','2. H<sub>3</sub>O<sup>+</sup>'),bn('COOH','benzoic acid')],'(i)',[bn('COOH'),ar('CH<sub>3</sub>OH','conc. H<sub>2</sub>SO<sub>4</sub>'),bn('COOCH_3','methyl benzoate')],'(ii)',[bn('COOH'),nit(),nb('COOH','m-nitrobenzoic acid')],
 '(iii)',[Ri(),mecl(),bn(Me,'toluene')],[nit(),bn(Me,'p-nitrotoluene',1)],[ar('1. KMnO<sub>4</sub>, KOH','2. H<sub>3</sub>O<sup>+</sup>'),bn('COOH','p-nitrobenzoic acid',1)],'(iv)',[bn(Me),ar('Br<sub>2</sub>','light'),bn('CH_2Br'),ar('KCN'),bn('CH_2CN')],[H3('heat'),bn('CH_2COOH','phenylacetic acid')],'(v)',[bn(Me,'p-nitrotoluene',1),ar('1. CrO<sub>2</sub>Cl<sub>2</sub>','2. H<sub>3</sub>O<sup>+</sup>'),bn('CHO','p-nitrobenzaldehyde',1)])
F_('N15as','(i)',[S('CC(C)=O'),ar('NaBH<sub>4</sub>'),S('CC(C)O')],[ar('conc. H<sub>2</sub>SO<sub>4</sub>','heat'),S('CC=C')],'(ii)',[Rr('C|OOH'),ar('SOCl<sub>2</sub>'),Rr('C|OCl')],[ar('H<sub>2</sub>','Pd–BaSO<sub>4</sub>'),Rr('C|HO')],'(iii)',[f('CH_3CH_2OH'),PCC,f('CH_3CHO'),ar('dil.','NaOH'),S('CC(O)CC=O')],'(iv)',[Ri(),ar('CH<sub>3</sub>COCl','anhyd. AlCl<sub>3</sub>'),bn('COCH_3')],[nit(),nb('COCH_3')],
 '(v)',[Rr('C|HO'),ar('1. PhMgBr','2. H<sub>3</sub>O<sup>+</sup>')],[S('OC('+BZ+')C2=CC=CC=C2'),ar('CrO<sub>3</sub>'),bp('','','')])
F_('N15bs','(vi)',[Rr('Br'),mg(),Rr('M|gBr')],[ar('1. CH<sub>3</sub>CHO','2. H<sub>3</sub>O<sup>+</sup>'),S('CC(O)'+BZ)],'(vii)',[Rr('C|HO'),ar('CH<sub>3</sub>CHO','dil. NaOH, heat'),Rr('C|H=CH–CHO')],[ar('H<sub>2</sub>','Ni'),Rr('C|H_2CH_2CH_2OH')],'(viii)',[Rr('C|HO'),ar('HCN'),S('OC(C#N)'+BZ)],[H3('heat'),S('OC(C(=O)O)'+BZ)],'(ix)',[bn('COOH'),nit(),nb('COOH')],[ar('1. B<sub>2</sub>H<sub>6</sub>','2. H<sub>3</sub>O<sup>+</sup>'),nb('CH_2OH')])
F_('N16s','(i) Acetylation',[Ri({1:OH,2:'COOH'},label='salicylic acid'),ar('(CH<sub>3</sub>CO)<sub>2</sub>O','H<sup>+</sup>'),H(mk(*(lambda a:({**a[0],'o':(0,-47,'O'),'c':(38,-68,'C'),'d':(38,-102,'O'),'m':(76,-68,Me)},a[1]+[('1','o'),('o','c'),('c','d',2),('c','m')]))(ring({2:'COOH'}))),'aspirin')],'(ii) Cannizzaro reaction',[H('<span style="font-size:19px;font-weight:600">2</span>'),Rr('C|HO'),ar('conc. NaOH')],[Rr('C|H_2OH','benzyl alcohol'),'+',Rr('C|OONa','sodium benzoate')],
 '(iii) Cross aldol condensation',[Rr('C|HO'),'+',f('CH_3CHO')],[ar('dil. NaOH','heat'),Rr('C|H=CH–CHO','3-phenylprop-2-enal')],'(iv) Decarboxylation',[f('CH_3COONa'),ar('NaOH, CaO','heat'),f('CH_4'),'+',f('Na_2CO_3')])
two=lambda g,h,l='': Ri({2:g,3:h},label=l)
oxo=lambda g,l='',C=(): H(mk(*(lambda a:({**a[0],'g':(50,0,g),'l':(-49,0,'O')},a[1]+[('1','g'),('4','l',2)]))(ring({},[],rot=90)),C=C),l)
F_('N17','(i)',[Rr('C|H_2CH_3'),KM(),q],'(ii)',[two('COOH','COOH'),ar('SOCl<sub>2</sub>','heat'),q],'(iii)',[f('C_6H_5CHO'),ar('H<sub>2</sub>NCONHNH<sub>2</sub>'),q],'(iv)',[Ri(),ar('?'),bp('','','')],'(v)',[oxo('C|HO'),ar('[Ag(NH<sub>3</sub>)<sub>2</sub>]<sup>+</sup>'),q],'(vi)',[two('CHO','COOH'),ar('NaCN, HCl'),q],'(vii)',[f('C_6H_5CHO'),'+',f('CH_3CH_2CHO'),ar('dil. NaOH','heat'),q],
 '(viii)',[f('CH_3COCH_2COOC_2H_5'),ar('1. NaBH<sub>4</sub>','2. H<sup>+</sup>'),q],'(ix)',[cr('O|H'),ar('CrO<sub>3</sub>'),q],'(x)',[cr('C|H_2',db=('g',)),ar('?'),cr('C|HO')],'(xi)',[q,ar('1. O<sub>3</sub>','2. Zn, H<sub>2</sub>O'),'2',cr('O',db=('g',))])
A,B=ring({2:'C|H',3:'COOH'}); x,y=A['s2'][:2]; A['s2']=(x,y,'C|H'); A.update(o=(x,y-34,OH),n=(x+44,y,'C|N')); B+=[('s2','o'),('s2','n')]
F_('N17s',[Rr('C|OOK','(i) potassium<br>benzoate'),two('COCl','COCl','(ii)')],[S('NC(=O)NN=C'+BZ,'(iii) a semicarbazone')],[H('<b>(iv)</b> &nbsp;'+fm('C_6H_5COCl')+', anhydrous '+fm('AlCl_3'))],[oxo('C|OO','(v)',C=[('g',27,-9,'–')]),H(mk(A,B),'(vi)')],[H('<b>(vii)</b> &nbsp;'+fm('C_6H_5–CH=C(CH_3)–CHO'))],[H('<b>(viii)</b> &nbsp;'+fm('CH_3CH(OH)CH_2COOC_2H_5'))],[cr('O','(ix) cyclohexanone',db=('g',))],[H('<b>(x)</b> &nbsp;1. '+fm('B_2H_6')+' &nbsp; 2. '+fm('H_2O_2')+', NaOH &nbsp; 3. PCC')],[S('C1CCCCC1=C2CCCCC2','(xi) cyclohexylidenecyclohexane')])
F_('N18s','Part (i)',[cy({1:'O'},'cyclohexanone:<br>C=O is open',db=(1,)),S('O=C1C(C)(C)CCCC1C','2,2,6-trimethylcyclohexanone:<br>C=O is crowded')],'Part (ii): semicarbazide',[H(mk({'z':(0,0,'H_2|N'),'c':(44,0,'C'),'o':(44,-34,'O'),'h':(84,0,'|NH'),'n':(128,0,'|NH_2')},[('z','c'),('c','o',2),('c','h'),('h','n')],[(('z',5,-10),(22,-4),-14),((49,-17),('o',9,-3),12)],L=[('z','u'),('h','d'),('n','u')],T=[(136,32,'this –NH_2 reacts',BL)]))])
F_('N19s',[S('CC(=O)CCC','pentan-2-one'),ar('vigorous','oxidation')],[f('CH_3COOH'),'+',f('CH_3CH_2COOH')])
def carb(up,l=''):
    A={'r':(0,0,'R'),'c':(36,0,'C'),'a':(62,-26,'O'),'b':(62,26,'O')}
    return H(mk(A,[('r','c'),('c','a',2 if up else 1),('c','b',1 if up else 2)],C=[('b' if up else 'a',13,-7,'–')]),l)
P0=lambda d,n=None: quin({},0,d,neg=n,db1=() if n is None else (1,))
F_('N20s','Carboxylate ion: two equal structures',[carb(1),'↔',carb(0)],'Phenoxide ion: five structures',[P0(KA),'↔',P0(KB)],['↔',P0([(3,4),(5,6)],2),'↔',P0([(2,3),(5,6)],4),'↔',P0([(2,3),(4,5)],6)],'In the last three, the negative charge is on carbon.')
