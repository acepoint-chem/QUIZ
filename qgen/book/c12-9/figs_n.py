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
def out(i,q): t=math.radians(60*(i-1)); return (q*math.sin(t),-q*math.cos(t))
FIG={}
F=lambda n,r: FIG.__setitem__('c12-9-'+n,r)
NH='NH_2'; NO='NO_2'; HN='H_2|N'; DZ='N_2^+Cl^–'; Me='CH_3'; Ph='C1=CC=CC=C1'; SN='Sn / HCl'; DI=('NaNO<sub>2</sub> + HCl','273–278 K')
B=lambda g,l='',**k: Ri({1:g},label=l,**k)
def lab(n,l): return H(fm(n),l)
# scheme: start, then (above, below, product)...; first row holds n0 steps, the others n
def Z(st,*k,n0=1,n=2):
    R=[[st]]; m=n0
    for a,b,p in k:
        if m==0: R.append([]); m=n
        R[-1]+=[ar(a,b),p]; m-=1
    return R
# resonance of aniline with curved arrows
def resoN(g='NH_2'):
    m=lambda i,q=28:(q*math.sin(math.radians(60*(i-.5))),-q*math.cos(math.radians(60*(i-.5))))
    I=quin({},0,KA,top=g,db1=(),L=[('s1','l')],R=[((-14,-46),(-4,-36),7),((14,-24),out(2,31),-12)])
    II=quin({},0,[(3,4),(5,6)],neg=2,top=g,plus=True,R=[((28,-7),m(2),-9),((14,24),out(4,30),-12)])
    III=quin({},0,[(2,3),(5,6)],neg=4,top=g,plus=True,R=[((-7,31),m(4),-9),((-26,2),out(6,30),-14)])
    IV=quin({},0,[(2,3),(4,5)],neg=6,top=g,plus=True,R=[((-20,-23),(-10,-26),-8),((4,-29),(11,-37),7)])
    V=quin({},0,KB,top=g,db1=(),L=[('s1','l')])
    lb=lambda x,s:('h',x[1],s)
    return [[lb(I,'I'),'↔',lb(II,'II'),'↔',lb(III,'III')],['↔',lb(IV,'IV'),'↔',lb(V,'V')]]
# resonance of the benzenediazonium ion
def dz(db,pos=None,lab=''):
    A,Bd=ring({1:'N'},db,(1,) if pos else ()); A['n']=(36,-47,'N'); Bd.append(('s1','n',2 if pos else 3)); C=[('s1',0,-17,'+')]
    if pos: x,y=out(pos,37 if pos==4 else 36); C+=[(str(pos),x-A[str(pos)][0],y-A[str(pos)][1],'+'),('n',2,-17,'–')]
    return H(mk(A,Bd,L=[('n','ur'),('n','dr')][0:0]+([('n','r'),('n','d')] if pos else [('n','r')]),C=C),lab)
def hbN(n=3,gap=88):
    A,Bd={},[]
    for i in range(n):
        s=-1 if i%2==0 else 1; x=i*gap
        A.update({f'n{i}':(x,0,'N'),f'h{i}':(x+34,0,'H'),f'r{i}':(x,s*34,'R'),f'k{i}':(x,-s*34,'H')}); Bd+=[(f'n{i}',f'h{i}'),(f'n{i}',f'r{i}'),(f'n{i}',f'k{i}')]
    for i in range(n-1): Bd.append((f'h{i}',f'n{i+1}',0))
    return mk(A,Bd)
PI=lambda r,l='',**k: S(f'O=C1{r}C(=O)C2=CC=CC=C12',l,**k)
AZ=lambda g,l='': S(f'{g}C1=CC=C(C=C1)/N=N/C1=CC=CC=C1',l,bl=26)
AC=lambda sub={},l='': Ri({1:'NHCOCH_3',**sub},label=l)
T3={1:NH,2:'Br',4:'Br',6:'B|r'}
nap=lambda g: S('C12=CC=CC=C1C=CC=C2'+g,'')
F('S01s',['(i) Ammonia and chloroethane',*Z(lab('C_2H_5Cl','chloroethane'),('NH<sub>3</sub>','',lab('C_2H_5NH_2','ethanamine (1°)')),('C<sub>2</sub>H<sub>5</sub>Cl','',lab('(C_2H_5)_2NH','N-ethylethanamine (2°)')),('C<sub>2</sub>H<sub>5</sub>Cl','',lab('(C_2H_5)_3N','N,N-diethylethanamine (3°)')),('C<sub>2</sub>H<sub>5</sub>Cl','',lab('(C_2H_5)_4N^+Cl^–','quaternary ammonium salt')),n=1),
 '(ii) Ammonia and benzyl chloride',[B('CH_2Cl','benzyl chloride'),ar('NH<sub>3</sub>'),B('CH_2NH_2','benzylamine')],[ar('2CH<sub>3</sub>Cl'),S('CN(C)CC1=CC=CC=C1','N,N-dimethylphenyl-<br>methanamine')]])
F('S02s',['(i)',[lab('CH_3CH_2Cl','chloroethane'),ar('ethanolic','NaCN'),lab('CH_3CH_2C≡N','propanenitrile')],[ar('LiAlH<sub>4</sub>'),lab('CH_3CH_2CH_2NH_2','propan-1-amine')],'(ii)',[B('CH_2Cl','benzyl chloride'),ar('ethanolic','NaCN'),B('CH_2CN','phenylethanenitrile')],[ar('H<sub>2</sub> / Ni'),S('NCCC1=CC=CC=C1','2-phenylethanamine')]])
F('S03s',['(i)',[S('CCCC(N)=O','butanamide'),ar('Br<sub>2</sub>','NaOH'),S('CCCN','propan-1-amine')],'(ii)',[S('NC(=O)'+Ph,'benzamide'),ar('Br<sub>2</sub>','NaOH'),B(NH,'aniline<br>(benzenamine)')]])
F('S04s',['Aniline: the lone pair of N spreads into the ring',*resoN()])
F('S05s',[[Ri({1:Me,4:NO},label='4-nitrotoluene'),ar('Br<sub>2</sub>','FeBr<sub>3</sub>'),Ri({1:Me,2:'Br',4:NO},label='2-bromo-<br>4-nitrotoluene')],[ar(SN),Ri({1:Me,2:'Br',4:NH}),ar(*DI),Ri({1:Me,2:'Br',4:DZ})],[ar('H<sub>3</sub>PO<sub>2</sub>','H<sub>2</sub>O'),Ri({1:Me,2:'Br'},label='2-bromotoluene'),ar('KMnO<sub>4</sub>, OH<sup>–</sup>','then H<sup>+</sup>'),Ri({1:'COOH',2:'Br'},label='2-bromobenzoic<br>acid')]])
F('T01',[[S('NC1=CC=CC2=CC=CC=C12','(i)'),S('CN(C)C1=CC=CC2=CC=CC=C12','(ii)')],[lab('(C_2H_5)_2CHNH_2','(iii)'),lab('(C_2H_5)_2NH','(iv)')]])
F('T02s',['Primary (1°)',[S('CCCCN','butan-1-amine'),S('CCC(C)N','butan-2-amine')],[S('CC(C)CN','2-methylpropan-<br>1-amine'),S('CC(C)(C)N','2-methylpropan-<br>2-amine')],'Secondary (2°)',[S('CCCNC','N-methylpropan-<br>1-amine'),S('CC(C)NC','N-methylpropan-<br>2-amine')],[S('CCNCC','N-ethylethanamine')],'Tertiary (3°)',[S('CCN(C)C','N,N-dimethyl-<br>ethanamine')]])
N1=[B('','benzene') if 0 else Ri({},label='benzene'),ar('conc. HNO<sub>3</sub>','conc. H<sub>2</sub>SO<sub>4</sub>'),B(NO,'nitrobenzene')]
F('T03s',['(i)',N1,[ar(SN),B(NH,'aniline')],'(ii)',N1,[ar(SN),B(NH),ar('2CH<sub>3</sub>I','base'),B('N(CH_3)_2','N,N-dimethyl-<br>aniline')],'(iii)',[f('Cl–(CH_2)_4–Cl'),ar('ethanolic','NaCN'),f('NC–(CH_2)_4–CN')],[ar('H<sub>2</sub> / Ni'),lab('H_2N–(CH_2)_6–NH_2','hexane-1,6-diamine')]])
F('T05s',['(i)',[lab('CH_3CH_2CH_2NH_3^+Cl^–','propan-1-aminium chloride')],'(ii)',[lab('(C_2H_5)_3NH^+Cl^–','N,N-diethylethanaminium chloride')]])
F('T06s',[[B(NH,'aniline'),ar('CH<sub>3</sub>I'),B('NHCH_3','N-methylaniline')],[ar('CH<sub>3</sub>I'),B('N(CH_3)_2','N,N-dimethylaniline')],[ar('CH<sub>3</sub>I'),B('N^+(CH_3)_3 I^–','N,N,N-trimethyl-<br>anilinium iodide')]])
F('T07s',[[B(NH,'aniline'),'+',B('COCl','benzoyl chloride')],[ar('base','–HCl'),S('O=C(NC1=CC=CC=C1)C1=CC=CC=C1','N-phenylbenzamide<br>(benzanilide)')]])
F('T08s',['1° amines: N<sub>2</sub> gas with HNO<sub>2</sub>',[S('CCCN','propan-1-amine'),S('CC(C)N','propan-2-amine')],'2° and 3° amines: no N<sub>2</sub> gas',[S('CCNC','N-methylethanamine'),S('CN(C)C','N,N-dimethyl-<br>methanamine')]])
F('T09s',['(i)',[Ri({1:Me,3:NH},label='3-methylaniline'),ar(*DI),Ri({1:Me,3:DZ})],[ar('HBF<sub>4</sub>'),Ri({1:Me,3:'N_2^+BF_4^–'})],[ar('NaNO<sub>2</sub>','Cu, heat'),Ri({1:Me,3:NO},label='3-nitrotoluene')],'(ii)',[B(NH,'aniline'),ar('Br<sub>2</sub>','water'),Ri(T3,label='2,4,6-tribromo-<br>aniline')],[ar(*DI),Ri({**T3,1:DZ})],[ar('H<sub>3</sub>PO<sub>2</sub>','H<sub>2</sub>O'),Ri({2:'Br',4:'Br',6:'B|r'},label='1,3,5-tribromo-<br>benzene')]])
F('N01s',['Primary (1°)',[S('CC(C)N','(i)'),S('CCCN','(ii)')],[S('CC(C)(C)N','(iv)'),Ri({1:NH,3:'Br'},label='(vii)')],'Secondary (2°)',[S('CNC(C)C','(iii)'),B('NHCH_3','(v)')],'Tertiary (3°)',[S('CCN(C)CC','(vi)')]])
F('N02s',['Carbylamine test on a 1° amine',[B(NH,'aniline'),ar('CHCl<sub>3</sub>','KOH, heat'),B('NC','phenyl isocyanide<br>(foul smell)')],'Azo dye test on an aromatic 1° amine',[B(NH,'aniline'),ar(*DI),B(DZ)],[ar('phenol','OH<sup>–</sup>'),AZ('O','orange azo dye')]])
an=lambda g,l='',C=(): H(mk(*ring({1:g}),C=C),l)
F('N03s',['(i), (ii) Aniline: the lone pair spreads into the ring',*resoN(),'(iv) In strong acid',[B(NH,'aniline<br>o, p-directing'),ar('H<sup>+</sup>'),B('NH_3^+','anilinium ion<br>m-directing')],'(v) With the catalyst',[B(NH),'+',f('AlCl_3'),ar(),B('N^+H_2–AlCl_3^–','ring is deactivated')],
 '(vi) Benzenediazonium ion',[dz(KA),'↔',dz([(3,4),(5,6)],2)],['↔',dz([(2,3),(5,6)],4),'↔',dz([(2,3),(4,5)],6)]])
s_=lambda a,b,p:(a,b,f(p))
hof=('Br<sub>2</sub>','KOH'); am=('NH<sub>3</sub>','heat'); ox=('K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>','H<sup>+</sup>'); n2=('NaNO<sub>2</sub>','HCl'); hy=('H<sub>2</sub>O','H<sup>+</sup>')
F('N05as',['(i)',*Z(f('CH_3COOH'),s_(*am,'CH_3CONH_2'),s_(*hof,'CH_3NH_2')),'(ii)',*Z(f('C_5H_11CN'),s_(*hy,'C_5H_11COOH'),s_(*am,'C_5H_11CONH_2'),s_(*hof,'C_5H_11NH_2'),n=1),'(iii)',*Z(f('CH_3OH'),s_('PCl<sub>5</sub>','','CH_3Cl'),s_('NaCN','','CH_3CN'),s_(*hy,'CH_3COOH')),
'(iv)',*Z(f('C_2H_5NH_2'),s_(*n2,'C_2H_5OH'),s_(*ox,'CH_3COOH'),s_(*am,'CH_3CONH_2'),s_(*hof,'CH_3NH_2'))])
F('N05bs',['(v)',*Z(f('CH_3COOH'),s_('LiAlH<sub>4</sub>','then H<sub>2</sub>O','C_2H_5OH'),s_('PCl<sub>5</sub>','','C_2H_5Cl'),s_('NaCN','','C_2H_5CN'),s_(*hy,'C_2H_5COOH')),
 '(vi)',*Z(f('CH_3NH_2'),s_(*n2,'CH_3OH'),s_('PCl<sub>5</sub>','','CH_3Cl'),s_('NaCN','','CH_3CN'),s_('H<sub>2</sub> / Ni','','C_2H_5NH_2')),'(vii)',*Z(f('CH_3NO_2'),s_(SN,'','CH_3NH_2'),s_('CHCl<sub>3</sub>','KOH, heat','CH_3NC'),s_('H<sub>2</sub> / Ni','','(CH_3)_2NH')),
 '(viii)',*Z(f('C_2H_5COOH'),s_(*am,'C_2H_5CONH_2'),s_(*hof,'C_2H_5NH_2'),s_(*n2,'C_2H_5OH'),s_(*ox,'CH_3COOH'))])
SO=lambda r,l='',**k: S(f'{r}S(=O)(=O)'+Ph,l,**k)
F('N06s',['Primary amine',[SO('Cl','benzenesulphonyl<br>chloride'),'+',f('C_2H_5NH_2')],[ar('–HCl'),SO('CCN','N-ethylbenzene-<br>sulphonamide')],[ar('NaOH'),lab('C_6H_5SO_2–N^––C_2H_5  Na^+','soluble salt')],'Secondary amine',[SO('Cl'),'+',f('(C_2H_5)_2NH')],[ar('–HCl'),SO('CCN(CC)','N,N-diethylbenzene-<br>sulphonamide')],[ar('NaOH'),f('no change (stays insoluble)')],'Tertiary amine',[SO('Cl'),'+',f('(C_2H_5)_3N')],[ar('×'),f('no sulphonamide')]])
F('N07as',['(i) Carbylamine reaction',[B(NH),ar('CHCl<sub>3</sub>','KOH, heat'),B('NC','phenyl isocyanide')],'(ii) Diazotisation',[B(NH),ar(*DI),B(DZ,'benzenediazonium<br>chloride')],'(iii) Hofmann bromamide reaction',[S('NC(=O)'+Ph,'benzamide'),ar('Br<sub>2</sub>','NaOH'),B(NH,'aniline')],'(iv) Coupling',[B(DZ),'+',B('OH','phenol')],[ar('OH<sup>–</sup>'),AZ('O','p-hydroxyazobenzene<br>(orange dye)')]])
F('N07bs',['(v) Ammonolysis',[f('C_2H_5Cl'),'+',f('NH_3'),ar('373 K','sealed tube'),lab('C_2H_5NH_2','ethanamine')],'(vi) Acetylation',[B(NH,'aniline'),ar('(CH<sub>3</sub>CO)<sub>2</sub>O','pyridine'),S('CC(=O)N'+Ph,'acetanilide')],'(vii) Gabriel phthalimide synthesis',[PI('N','phthalimide'),ar('KOH'),PI('[N-]'),f('K^+')],[ar('R–X','heat'),S('CN1C(=O)C2=CC=CC=C2C1=O','N-alkylphthalimide',lab={0:('R','R')})],[ar('NaOH (aq)'),S('[O-]C(=O)C1=CC=CC=C1C([O-])=O','disodium phthalate',lab={0:('ONa','NaO'),10:('ONa','NaO')}),'+',lab('R–NH_2','1° amine')]])
F('N08as',['(i) Nitrobenzene to benzoic acid',[B(NO),ar(SN),B(NH)],[ar(*DI),B(DZ),ar('CuCN','KCN'),B('CN')],[ar('H<sub>2</sub>O / H<sup>+</sup>','heat'),B('COOH','benzoic acid')],
 '(ii) Benzene to m-bromophenol',[Ri({}),ar('conc. HNO<sub>3</sub>','conc. H<sub>2</sub>SO<sub>4</sub>'),B(NO),ar('Br<sub>2</sub>','FeBr<sub>3</sub>'),Ri({1:NO,3:'Br'})],[ar(SN),Ri({1:NH,3:'Br'}),ar(*DI),Ri({1:DZ,3:'Br'})],[ar('H<sub>2</sub>O','warm'),Ri({1:'OH',3:'Br'},label='m-bromophenol')],
 '(iii) Benzoic acid to aniline',[B('COOH'),ar(*am),B('CONH_2'),ar(*hof),B(NH,'aniline')],
 '(iv) Aniline to 2,4,6-tribromofluorobenzene',[B(NH),ar('Br<sub>2</sub>','water'),Ri(T3)],[ar(*DI),Ri({**T3,1:DZ})],[ar('HBF<sub>4</sub>'),Ri({**T3,1:'N_2^+BF_4^–'})],[ar('heat','–N<sub>2</sub>, –BF<sub>3</sub>'),Ri({**T3,1:'F'},label='2,4,6-tribromo-<br>fluorobenzene')]])
F('N08bs',['(v) Benzyl chloride to 2-phenylethanamine',[B('CH_2Cl'),ar('ethanolic','NaCN'),B('CH_2CN')],[ar('H<sub>2</sub> / Ni'),S('NCC'+Ph,'2-phenylethanamine')],'(vi) Chlorobenzene to p-chloroaniline',[B('Cl'),ar('conc. HNO<sub>3</sub>','conc. H<sub>2</sub>SO<sub>4</sub>'),Ri({1:'Cl',4:NO}),ar(SN),Ri({1:'Cl',4:NH},label='p-chloro-<br>aniline')],
 '(vii) Aniline to p-bromoaniline',[B(NH),ar('(CH<sub>3</sub>CO)<sub>2</sub>O','pyridine'),AC()],[ar('Br<sub>2</sub>','CH<sub>3</sub>COOH'),AC({4:'Br'}),ar('H<sub>2</sub>O','H<sup>+</sup> or OH<sup>–</sup>'),Ri({1:NH,4:'Br'},label='p-bromo-<br>aniline')],
 '(viii) Benzamide to toluene',[B('CONH_2'),ar(*hof),B(NH),ar(*DI),B(DZ)],[ar('H<sub>3</sub>PO<sub>2</sub>','H<sub>2</sub>O'),Ri({}),ar('CH<sub>3</sub>Cl','anhyd. AlCl<sub>3</sub>'),B(Me,'toluene')],
 '(ix) Aniline to benzyl alcohol',[B(NH),ar(*DI),B(DZ),ar('CuCN','KCN'),B('CN')],[ar('H<sub>2</sub>O / H<sup>+</sup>','heat'),B('COOH'),ar('LiAlH<sub>4</sub>','then H<sub>2</sub>O'),B('CH_2OH','benzyl alcohol')]])
q=lambda n,st,*k: [n,[f(st)]+[x for (a,b),l in zip(k,'ABC') for x in(ar(a,b),l)]]
F('N09',[*q('(i)','CH_3CH_2I',('NaCN',''),('OH<sup>–</sup>','partial<br>hydrolysis'),('NaOH','+ Br<sub>2</sub>')),*q('(ii)','C_6H_5N_2Cl',('CuCN',''),('H<sub>2</sub>O','H<sup>+</sup>'),('NH<sub>3</sub>','heat')),*q('(iii)','CH_3CH_2Br',('KCN',''),('LiAlH<sub>4</sub>',''),('HNO<sub>2</sub>','0 °C')),
 *q('(iv)','C_6H_5NO_2',('Fe / HCl',''),('NaNO<sub>2</sub>','HCl, 273 K'),('H<sub>2</sub>O / H<sup>+</sup>','heat')),*q('(v)','CH_3COOH',('NH<sub>3</sub>','heat'),('NaOBr',''),('NaNO<sub>2</sub>','HCl')),*q('(vi)','C_6H_5NO_2',('Fe / HCl',''),('HNO<sub>2</sub>','273 K'),('C<sub>6</sub>H<sub>5</sub>OH',''))])
F('N09s',['(i)',[S('CCC#N','A'),S('CCC(N)=O','B'),S('CCN','C')],'(ii)',[B('CN','A'),B('COOH','B'),B('CONH_2','C')],'(iii)',[S('CCC#N','A'),S('CCCN','B'),S('CCCO','C')],'(iv)',[B(NH,'A'),B(DZ,'B'),B('OH','C')],'(v)',[S('CC(N)=O','A'),lab('CH_3–NH_2','B'),lab('CH_3–OH','C')],'(vi)',[B(NH,'A'),B(DZ,'B')],[AZ('O','C')]])
F('N10s',[[B('COOH','A: benzoic acid'),ar('NH<sub>3</sub>','heat'),B('CONH_2','B: benzamide')],[ar('Br<sub>2</sub>','KOH, heat'),B(NH,'C: aniline (C<sub>6</sub>H<sub>7</sub>N)')]])
F('N11s',[[B('NC','(i) phenyl isocyanide'),Ri({},label='(ii) benzene')],['(iii)',B('NH_3^+HSO_4^–'),ar('453–473 K'),Ri({1:NH,4:'SO_3H'},label='sulphanilic acid')],[Ri({},label='(iv) benzene'),Ri(T3,label='(v) 2,4,6-tribromo-<br>aniline')],[S('CC(=O)N'+Ph,'(vi) acetanilide'),B(NO,'(vii) nitrobenzene')]])
F('N12s',['Alkyl halide: S<sub>N</sub>2 takes place',[PI('[N-]','phthalimide ion'),'+',f('R–X'),ar(),S('CN1C(=O)C2=CC=CC=C2C1=O','',lab={0:('R','R')})],'Aryl halide: no reaction',[PI('[N-]','phthalimide ion'),'+',B('X','aryl halide'),ar('×')]])
F('N13s',['(i) Aromatic 1° amine: stable diazonium salt',[B(NH,'aniline'),ar(*DI),B(DZ,'benzenediazonium<br>chloride')],'(ii) Aliphatic 1° amine: alcohol and N<sub>2</sub>',[f('C_2H_5NH_2'),ar(*n2),f('[C_2H_5N_2^+Cl^–]')],[ar('H<sub>2</sub>O'),lab('C_2H_5OH','ethanol'),'+',f('N_2'),'+',f('HCl')]])
F('N14s',['(ii) Primary amine: hydrogen bonds join the molecules',[H(hbN(),'red dots = hydrogen bond')],'Tertiary amine: no H on N, so no hydrogen bond',[H(mk({'n':(0,0,'N'),'a':(-32,22,'R'),'b':(32,22,'R'),'c':(0,-34,'R')},[('n',k) for k in 'abc'],L=[('n','d')]))],'(iii) Aniline: the lone pair spreads into the ring',*resoN()])
