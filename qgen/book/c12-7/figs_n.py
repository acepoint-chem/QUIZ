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
F=lambda n,r: FIG.__setitem__('c12-7-'+n,r)
Me='CH_3'; OH='OH'; NO='NO_2'; ON='O_2|N'; HO='H|O'; MeL='H_3|C'
Et='C_2H_5'
F('S01',[[S('CC(Cl)C(C)C(C)CO','(i)')],[S('CC(C)OCC','(ii)')],[Ri({1:OH,2:Me,6:MeL},label='(iii)'),cy({1:NO,2:'OC_2H_5'},'(iv)')]])
F('S02s',['(a)',[S('CCCC=O','butanal',bl=26),ar('H<sub>2</sub>','catalyst'),S('CCCCO','butan-1-ol',bl=26)],'(b)',[S('CC=C','propene'),ar('H<sub>2</sub>O','dil. H<sub>2</sub>SO<sub>4</sub>'),S('CC(C)O','propan-2-ol')],
 '(c)',[S('CC(C)=O','propanone'),ar('CH<sub>3</sub>MgBr'),S('CC(C)(C)O','',lab={4:('OMgBr','BrMgO')})],[ar('H<sub>2</sub>O'),S('CC(C)(C)O','2-methylpropan-2-ol')]])
F('S05s',['(a) One –NO<sub>2</sub> group',[Ri({1:OH,3:Me,4:NO},label='3-methyl-4-nitrophenol'),Ri({1:OH,3:Me,6:ON},label='5-methyl-2-nitrophenol')],'(b) Two –NO<sub>2</sub> groups',[Ri({1:OH,3:Me,4:NO,6:ON},label='5-methyl-2,4-dinitrophenol')],
 '(c) Para product',[Ri({1:'OCHO'},label='phenyl<br>methanoate'),ar('nitration'),Ri({1:'OCHO',4:NO},label='4-nitrophenyl<br>methanoate')]])
# carbon with three CH3 groups; g = text of the 4th group on the right
def tb(g,x=0,y=0,l=MeL,p='',gx=36): 
    A={p+'c':(x,y,'C'),p+'u':(x,y-32,Me),p+'d':(x,y+32,Me),p+'l':(x-36,y,l),p+'g':(x+gx,y,g)}
    return A,[(p+'c',p+k) for k in 'udlg']
Tb=lambda g,label='',**k: H(mk(*tb(g,**k)),label)
F('S06',['The proposed reaction',[f('C_2H_5ONa'),'+',Tb('Cl')],['↓'],[Tb('OC_2H_5','tert-butyl ethyl ether'),'+',f('NaCl')]])
A,B=tb('Cl'); A.update(d=(0,32,'CH_2'),h=(0,64,'H'),e=(-85,64,'C_2H_5|O')); B.append(('d','h'))
F('S06s',['(i) What really happens: elimination',[H(mk(A,B,[(('e',15,-1),('h',-8,-1),-14),(('d','h'),('c','d'),-16),(('c','g'),('g',4,-9),-16)],L=[('e','u'),('e','d'),('e','r')],C=[('e',17,-14,'–')])),'→'],[H(mk({'a':(0,0,'C'),'u':(0,-32,Me),'d':(0,32,Me),'g':(40,0,'CH_2')},[('a','u'),('a','d'),('a','g',2)]),'2-methylpropene'),'+',f('C_2H_5OH'),'+',f('Cl^–')],
 '(ii) The right pair',[Tb('ONa'),'+',f('CH_3CH_2Cl')],['↓'],[Tb('OC_2H_5','tert-butyl ethyl ether'),'+',f('NaCl')]])
PhO=lambda: H(mk(*(lambda a,b:({**a[0],**b[0],'c':(48,0,'CH_2'),'o':(88,0,'O')},a[1]+b[1]+[('1','c'),('c','o'),('o','q4')]))(ring(rot=90),ring(cx=134,p='q',rot=90))),'(iii)')
F('S07',[[S('CCC(C)COCC','(i)')],[S('CCCOC(C)(C)CC','(ii)')],[PhO()]])
R1=lambda g,l='': H(mk(*(lambda a:({**a[0],'c':(50,0,g)},a[1]+[('1','c')]))(ring(rot=90))),l)
F('S07s',['(i)',[S('CCC(C)CO','2-methylbutan-1-ol'),'+',S('CCI','iodoethane')],'(ii)',[S('CCCO','propan-1-ol'),'+',S('CC(C)(I)CC','2-iodo-<br>2-methylbutane')],'(iii)',[R1('CH_2I','(iodomethyl)benzene'),'+',R1(OH,'phenol')]])
F('T01',[[S('CC(C)(C)CO','(i)'),S('C=CCO','(ii)')],[S('CCCO','(iii)'),S('CC(O)C1=CC=CC=C1','(iv)')],[S('CC(O)CC1=CC=CC=C1','(v)')],[S('CC(C)(O)C=CC1=CC=CC=C1'.replace('C=CC1','/C=C/C1'),'(vi)')]])
F('T03',[[S('CCC(CCl)C(CO)C(C)C','(i)')],[S('CC(C)CC(O)C(C)CO','(ii)')],[cy({1:OH,3:'Br'},'(iii)'),S('C=CC(O)CCC','(iv)')],[S('CC(C)=C(Br)CO','(v)')]])
F('T04',[[S('CC(C)CO','(i)'),cy({1:'CH_2OH'},'(ii)')]])
F('T04s',['(i)',[S('CC(C)Cl','',lab={3:('MgBr','BrMg')}),ar('HCHO'),S('CC(C)CO','',lab={4:('OMgBr','BrMgO')})],[ar('H<sub>2</sub>O'),S('CC(C)CO','2-methylpropan-1-ol'),'+',f('Mg(OH)Br')],'(ii)',[cy({1:'MgBr'}),ar('HCHO'),cy({1:'CH_2OMgBr'})],[ar('H<sub>2</sub>O'),cy({1:'CH_2OH'},'cyclohexylmethanol'),'+',f('Mg(OH)Br')]])
es=lambda g,l='',db=(): H(mk(*(lambda a:({**a[0],'k':(90,-22,'C'),'o':(90,11,'O'),'m':(124,-22,'OCH_3')},a[1]+[('s2','k'),('k','o',2),('k','m')]))(ring({1:g,2:'CH_2'},[],db))),l)
F('T05',['(i)',[S('CC=C'),ar('H<sub>2</sub>O / H<sup>+</sup>'),'?'],'(ii)',[es('O',db=(1,)),ar('NaBH<sub>4</sub>'),'?'],'(iii)',[S('CCC(C)C=O'),ar('NaBH<sub>4</sub>'),'?']])
F('T05s',[[S('CC(C)O','(i) propan-2-ol')],[es(OH,'(ii) only the ketone C=O is reduced')],[S('CCC(C)CO','(iii) 2-methylbutan-1-ol')]])
F('T06s',['(i) From butan-1-ol',[S('CCCCCl','1-chlorobutane'),S('CCCCBr','1-bromobutane')],'(ii) From 2-methylbutan-2-ol',[S('CCC(C)(C)Cl','2-chloro-<br>2-methylbutane'),S('CCC(C)(C)Br','2-bromo-<br>2-methylbutane')]])
F('T07s',['(i)',[H(mk(*(lambda a:({**{k:v for k,v in a[0].items()},'m':(-16,-48,MeL),'h':(16,-48,OH)},a[1]+[('1','m'),('1','h')]))(ring({},[])))),ar('H<sup>+</sup>','–H<sub>2</sub>O'),cy({1:Me},'1-methylcyclohexene',dbl=[(1,2)])],
 '(ii) A hydride shift gives the more stable cation',
 [f('CH_3CH_2CH_2CH_2OH'),ar('H<sup>+</sup>','–H<sub>2</sub>O')],[H(mk({'a':(0,0,'CH_3CH_2|CH'),'h':(0,-32,'H'),'b':(52,0,'CH_2')},[('a','b'),('a','h')],[(('a','h'),('b',-2,-10),-14)],C=[('b',0,-20,'+')]),'1° carbocation'),ar('H<sup>–</sup> shift'),H(mk({'a':(0,0,'CH_3CH_2|CH'),'b':(52,0,'CH_3')},[('a','b')],C=[('a',0,-19,'+')]),'2° carbocation')],
 [ar('–H<sup>+</sup>'),S('C/C=C/C','but-2-ene (major)'),'+',S('CCC=C','but-1-ene')]])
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
o_={2:NO}; p_={4:NO}
F('T08s',['Ortho: 2-nitrophenoxide ion',[quin(o_,0,KA,db1=()),'↔',quin(o_,0,[(3,4),(5,6)],neg=2),'↔',H(quin({2:'N'},0,[(3,4),(5,6)],n=2,db1=(1,2))[1])],['↔',quin(o_,0,[(2,3),(5,6)],neg=4),'↔',quin(o_,0,[(2,3),(4,5)],neg=6)],
 'Para: 4-nitrophenoxide ion',[quin(p_,0,KA,db1=()),'↔',quin(p_,0,[(3,4),(5,6)],neg=2),'↔',quin(p_,0,[(2,3),(5,6)],neg=4)],['↔',H(quin({4:'N'},0,[(2,3),(5,6)],n=4,db1=(1,4))[1]),'↔',quin(p_,0,[(2,3),(4,5)],neg=6)]])
RT=[[Ri({1:OH},label='phenol'),ar('CHCl<sub>3</sub>','aq. NaOH'),Ri({1:'ONa',2:'CHCl_2'}),ar('NaOH')],[Ri({1:'ONa',2:'CHO'}),ar('H<sup>+</sup>'),Ri({1:OH,2:'CHO'},label='2-hydroxybenzaldehyde<br>(salicylaldehyde)')]]
KO=[[Ri({1:OH},label='phenol'),ar('NaOH'),Ri({1:'ONa'},label='sodium phenoxide')],[ar('(1) CO<sub>2</sub>','(2) H<sup>+</sup>'),Ri({1:OH,2:'COOH'},label='2-hydroxybenzoic acid<br>(salicylic acid)')]]
F('T09s',['(i) Reimer–Tiemann reaction',*RT,'(ii) Kolbe’s reaction',*KO])
sk=lambda smi,i,t,rv,l='',**k: S(smi,l,lab={i:(t,rv)},**k)
F('T10s',['Step 1: make the alkoxide',[S('CCC(C)C(C)O','3-methylpentan-2-ol'),ar('Na'),sk('CCC(C)C(C)O',6,'ONa','NaO')],'Step 2: make the 1° halide',[f('CH_3CH_2OH'),ar('HBr'),f('CH_3CH_2Br')],'Step 3: join them (S<sub>N</sub>2)',[sk('CCC(C)C(C)O',6,'ONa','NaO'),'+',f('CH_3CH_2Br')],[ar('–NaBr'),S('CCC(C)C(C)OCC','2-ethoxy-3-methylpentane')]])
F('T11',['Set (i)',[Ri({1:'Br',4:NO}),'+',f('CH_3ONa')],'Set (ii)',[Ri({1:'ONa',4:NO}),'+',f('CH_3Br')]])
F('T11s',[[Ri({1:'ONa',4:NO}),'+',f('CH_3Br'),ar('–NaBr'),Ri({1:'OCH_3',4:NO},label='1-methoxy-<br>4-nitrobenzene')]])
OE='OC_2H_5'
F('T12',['(i)',[S('CCCOC'),'+',f('HBr'),ar(),'?'],'(ii)',[Ri({1:OE}),'+',f('HBr'),ar(),'?'],'(iii)',[Ri({1:OE}),ar('conc. HNO<sub>3</sub>','conc. H<sub>2</sub>SO<sub>4</sub>'),'?'],'(iv)',[Tb(OE),ar('HI'),'?']])
F('T12s',['(i)',[S('CCCO','propan-1-ol'),'+',f('CH_3Br')],'(ii)',[Ri({1:OH},label='phenol'),'+',f('C_2H_5Br')],'(iii)',[Ri({1:OE,4:NO},label='1-ethoxy-4-nitro-<br>benzene (major)'),Ri({1:OE,2:NO},label='1-ethoxy-2-nitro-<br>benzene (minor)')],'(iv)',[Tb('I','2-iodo-2-methylpropane'),'+',f('C_2H_5OH')]])
F('N01',[[H(mk({'a':(0,0,MeL),'b':(40,0,'CH'),'c':(85,0,'CH'),'d':(130,0,'C'),'e':(168,0,Me),'b1':(40,34,Me),'c1':(85,34,OH),'d1':(130,34,Me),'d2':(130,-34,Me)},[('a','b'),('b','c'),('c','d'),('d','e'),('b','b1'),('c','c1'),('d','d1'),('d','d2')]),'(i)')],[S('CC(O)CC(O)C(CC)CC','(ii)')],[S('CC(O)C(C)O','(iii)'),S('OCC(O)CO','(iv)')],[Ri({1:Me,2:OH},label='(v)'),Ri({1:Me,4:OH},label='(vi)')],[Ri({1:Me,3:OH,4:Me},label='(vii)'),Ri({1:Me,2:OH,3:Me},label='(viii)')],
 [S('COCC(C)C','(ix)'),Ri({1:OE},label='(x)')],[H(mk(*(lambda a:({**a[0],'o':(50,0,'O|(CH_2)_6CH_3')},a[1]+[('1','o')]))(ring(rot=90))),'(xi)')],[S('CCOC(C)CC','(xii)')]])
F('N02s',[[S('CC(C)(O)CC','(i)'),S('CC(O)CC1=CC=CC=C1','(ii)')],[S('CC(C)(O)CC(C)(O)CCO','(iii)'),Ri({1:OH,2:Et,3:Et},label='(iv)')],[S('CCCOCC','(v)'),S('CC(OCC)C(C)CC','(vi)')],[cy({1:'CH_2OH'},'(vii)'),S('CCC(O)(CC)C1CCCCC1','(viii)')],[S('OC1CC=CC1','(ix)'),S('OCCC(CC)CCl','(x)')]])
F('N03s',['Primary (1°)',[S('CCCCCO','pentan-1-ol'),S('CCC(C)CO','2-methylbutan-1-ol')],[S('CC(C)CCO','3-methylbutan-1-ol'),S('CC(C)(C)CO','2,2-dimethyl-<br>propan-1-ol')],'Secondary (2°)',[S('CCCC(C)O','pentan-2-ol'),S('CCC(O)CC','pentan-3-ol')],[S('CC(C)C(C)O','3-methylbutan-2-ol')],'Tertiary (3°)',[S('CCC(C)(C)O','2-methylbutan-2-ol')]])
hb=lambda G,gap=84: mk({k:v for i,(g,s) in enumerate(G) for k,v in {f'o{i}':(i*gap,0,'O'),f'h{i}':(i*gap+34,0,'H'),f'r{i}':(i*gap,s*34,g)}.items()},[(f'o{i}',f'h{i}') for i in range(len(G))]+[(f'o{i}',f'r{i}') for i in range(len(G))]+[(f'h{i}',f'o{i+1}',0) for i in range(len(G)-1)])
F('N04s',['Propan-1-ol: molecules held by hydrogen bonds',[H(hb([('C_3H_7',-1),('C_3H_7',1),('C_3H_7',-1)]),'red dots = hydrogen bond')],'Butane: only weak van der Waals forces',[S('CCCC'),S('CCCC')]])
F('N05s',['Alcohol (R–OH) and water',[H(hb([('R',-1),('H',1),('R',-1)]),'red dots = hydrogen bond')]])
F('N06s',['Step 1: B–H adds to C=C',[f('CH_3–CH=CH_2'),'+',f('H–BH_2')],['↓'],[f('CH_3–CH_2–CH_2–BH_2')],['↓',f('two more CH_3CH=CH_2')],[H(fm('(CH_3CH_2CH_2)_3B'),'tripropylborane')],'Step 2: oxidation',[ar('3H<sub>2</sub>O<sub>2</sub>','OH<sup>–</sup>'),H(fm('3CH_3CH_2CH_2OH'),'propan-1-ol'),'+',f('B(OH)_3')]])
F('N07s',[[Ri({1:OH,2:Me},label='2-methylphenol<br>(o-cresol)'),Ri({1:OH,3:Me},label='3-methylphenol<br>(m-cresol)')],[Ri({1:OH,4:Me},label='4-methylphenol<br>(p-cresol)')]])
# N08: hydrogen bonds in the nitrophenols
A,B=ring({2:'O',3:'N'},KB); A['s2']=(46,-30,'O'); A['s3']=(46,30,'N'); A.update(h=(78,-18,'H'),o=(78,12,'O'),m=(46,62,'O')); B+=[('s2','h'),('s3','o',2),('s3','m'),('h','o',0)]
oo=H(mk(A,B,C=[('s3',-13,8,'+'),('m',14,-6,'–')]),'2-nitrophenol: H bond inside one molecule')
A,B=ring({1:'O',4:'N'},KB,rot=90,p='a'); A2,B2=ring({1:'O',4:'N'},KB,rot=90,p='b',cx=212)
A.update(A2); B+=B2
A.update(h=(76,0,'H'),o1=(212-72,0,'x')); 
del A['o1']
A.update(ah=(47+26,0,'H'),bh=(212+47+26,0,'H')); del A['h']
for k,c_ in(('a',0),('b',212)): A[k+'o']=(c_-47-24,0,'O') if k=='b' else (-47-25,-25,'O'); A[k+'m']=(c_-47-0,-32,'O') if k=='b' else (-47-25,25,'O')
B+=[('as1','ah'),('bs1','bh'),('as4','ao',2),('as4','am'),('bs4','bo',2),('bs4','bm'),('ah','bo',0)]
F('N08s',[[oo],[H(mk(A,B,C=[('as4',2,-14,'+'),('am',-13,-3,'–'),('bs4',6,15,'+'),('bm',14,-5,'–')],sc=.95),'4-nitrophenol: H bonds join the molecules')]])
F('N09s',[[S('CC(C)C1=CC=CC=C1','cumene',bl=28),ar('O<sub>2</sub>','air'),S('CC(C)(OO)C1=CC=CC=C1','cumene hydroperoxide',bl=28)],[ar('H<sup>+</sup>','H<sub>2</sub>O'),Ri({1:OH},label='phenol'),'+',S('CC(C)=O','propanone<br>(acetone)')]])
F('N10s',[[Ri({1:'Cl'},label='chlorobenzene'),ar('NaOH, 623 K','300 atm'),Ri({1:'ONa'},label='sodium<br>phenoxide'),ar('HCl'),Ri({1:OH},label='phenol')]])
F('N11s',['Step 1: C=C takes H<sup>+</sup> (slow)',[H(mk({'a':(0,0,'H_2|C'),'b':(46,0,'CH_2'),'h':(100,-26,'H'),'o':(138,-26,'O'),'x':(138,-58,'H'),'y':(170,-26,'H')},[('a','b',2),('h','o'),('o','x'),('o','y')],[((23,-5),('h',-9,-2),-24),(('h','o'),('o',-4,10),14)],C=[('o',12,-13,'+')])),'⇌'],[H(mk({'a':(0,0,MeL),'b':(40,0,'CH_2')},[('a','b')],C=[('b',2,-17,'+')])),'+',f('H_2O')],
 'Step 2: water attacks the carbocation',[H(mk({'a':(0,0,MeL),'b':(40,0,'CH_2'),'o':(110,0,'OH_2')},[('a','b')],[(('o',-14,-3),('b',22,-4),14)],L=[('o','l'),('o','u')],C=[('b',2,-17,'+')])),'⇌',H(mk({'a':(0,0,'CH_3|CH_2'),'o':(56,0,'O'),'h':(56,-30,'H'),'k':(92,0,'H')},[('a','o'),('o','h'),('o','k')],C=[('o',12,-13,'+')]))],
 'Step 3: loss of H<sup>+</sup>',[H(mk({'a':(0,0,'CH_3|CH_2'),'o':(56,0,'O'),'h':(56,-30,'H'),'k':(94,0,'H'),'w':(142,-26,'OH_2')},[('a','o'),('o','h'),('o','k')],[(('w',-14,0),('k',9,-6),10),(('o','k'),('o',5,10),-14)],L=[('w','l'),('w','u')],C=[('o',12,-13,'+')])),'⇌'],[H(fm('CH_3CH_2OH'),'ethanol'),'+',f('H_3O^+')]])
F('N12s',[[Ri({},label='benzene'),ar('conc. H<sub>2</sub>SO<sub>4</sub>','heat'),Ri({1:'SO_3H'},label='benzene-<br>sulphonic acid')],[ar('NaOH'),Ri({1:'SO_3Na'}),ar('molten NaOH','heat'),Ri({1:'ONa'},label='sodium<br>phenoxide')],[ar('dil. H<sub>2</sub>SO<sub>4</sub>'),Ri({1:OH},label='phenol')]])
F('N13s',['(i)',[Ri({1:'CH=CH_2'},label='phenylethene<br>(styrene)'),ar('H<sub>2</sub>O','H<sup>+</sup>'),S('CC(O)C1=CC=CC=C1','1-phenylethanol')],'(ii)',[cy({1:'CH_2Br'},'(bromomethyl)-<br>cyclohexane'),ar('aq. NaOH','S<sub>N</sub>2'),cy({1:'CH_2OH'},'cyclohexyl-<br>methanol')],'(iii)',[S('CCCCCBr','1-bromopentane',bl=26),ar('aq. NaOH','S<sub>N</sub>2'),S('CCCCCO','pentan-1-ol',bl=26)]])
F('N14s',[[Ri({1:OH}),'+',f('Na'),ar(),Ri({1:'ONa'}),'+',f('½H_2')],[Ri({1:OH}),'+',f('NaOH'),ar(),Ri({1:'ONa'}),'+',f('H_2O')]])
F('N15s',['–NO<sub>2</sub> takes up the negative charge',[quin(o_,0,KA,db1=()),'↔',H(quin({2:'N'},0,[(3,4),(5,6)],n=2,db1=(1,2))[1])],'–OCH<sub>3</sub> gives electrons to the ring',[H(quin({2:'OCH_3'},0,KA,db1=(),L=[('s2','u')])[1],'no extra place for the negative charge')]])
# resonance of phenol / anisole with arrows
def out(i,q): t=math.radians(60*(i-1)); return (q*math.sin(t),-q*math.cos(t))
def reso(g):
    m=lambda i,j,q=28:tuple(q*z for z in(math.sin(math.radians(60*(i-.5))),-math.cos(math.radians(60*(i-.5)))))  # outside the middle of bond i-j
    O=(0,-47); t2=(-3,-34)
    I=quin({},0,KA,top=g,db1=(),L=[('s1','l'),('s1','u')],R=[((-14,-46),(-4,-36),7),((14,-24),out(2,31),-12)])
    II=quin({},0,[(3,4),(5,6)],neg=2,top=g,L=[('s1','u')],plus=True,R=[((28,-7),m(2,3),-9),((14,24),out(4,30),-12)])
    III=quin({},0,[(2,3),(5,6)],neg=4,top=g,L=[('s1','u')],plus=True,R=[((-7,31),m(4,5),-9),((-26,2),out(6,30),-14)])
    IV=quin({},0,[(2,3),(4,5)],neg=6,top=g,L=[('s1','u')],plus=True,R=[((-20,-23),(-10,-26),-8),((4,-29),(11,-37),7)])
    V=quin({},0,KB,top=g,db1=(),L=[('s1','l'),('s1','u')])
    lb=lambda x,s:('h',x[1],s)
    return [[lb(I,'I'),'↔',lb(II,'II'),'↔',lb(III,'III')],['↔',lb(IV,'IV'),'↔',lb(V,'V')]]
F('N16s',[*reso(OH),'II, III and IV: extra electron density at the ortho and para carbons'])
F('N29s',[*reso('OCH_3'),'II, III and IV: extra electron density at the ortho and para carbons'])
F('N17s',['(i)',[f('CH_3CH_2CH_2OH'),ar('alk. KMnO<sub>4</sub>'),f('CH_3CH_2COO^–')],[ar('H<sup>+</sup>'),H(fm('CH_3CH_2COOH'),'propanoic acid')],'(ii)',[Ri({1:OH}),ar('Br<sub>2</sub> in CS<sub>2</sub>','273 K'),Ri({1:OH,4:'Br'},label='4-bromo-<br>phenol<br>(major)'),Ri({1:OH,2:'Br'},label='2-bromo-<br>phenol<br>(minor)')],
 '(iii)',[Ri({1:OH}),ar('dil. HNO<sub>3</sub>','298 K'),Ri({1:OH,2:NO},label='2-nitro-<br>phenol'),Ri({1:OH,4:NO},label='4-nitro-<br>phenol')],'(iv)',*RT])
F('N18s',['(i) Kolbe’s reaction',*KO,'(ii) Reimer–Tiemann reaction',*RT,'(iii) Williamson synthesis',[f('C_2H_5ONa'),'+',f('CH_3I'),ar(),H(fm('C_2H_5OCH_3'),'methoxyethane'),'+',f('NaI')],'(iv) Two ethers',[H(fm('CH_3–O–C_2H_5'),'unsymmetrical'),H(fm('C_2H_5–O–C_2H_5'),'symmetrical')]])
oh2=lambda R=(),pre='CH_3|CH_2':mk({'a':(0,0,pre),'o':(56,0,'O'),'h':(56,-30,'H'),'k':(90,0,'H')},[('a','o'),('o','h'),('o','k')],R,C=[('o',12,-13,'+')])
F('N19s',['Step 1: –OH takes H<sup>+</sup> (fast)',[H(mk({'a':(0,0,'CH_3|CH_2'),'o':(56,0,'OH'),'h':(130,0,'H')},[('a','o')],[(('o',4,-15),('h',-3,-11),-18)],L=[('o','u'),('o','d')],C=[('h',9,-12,'+')])),'⇌'],[H(oh2())],'Step 2: water leaves (slow)',[H(oh2([((28,0),(50,10),12)])),'⇌'],[H(mk({'a':(0,0,MeL),'b':(40,0,'CH_2')},[('a','b')],C=[('b',2,-17,'+')])),'+',f('H_2O')],
 'Step 3: H<sup>+</sup> is lost and C=C forms',[H(mk({'h':(0,-34,'H'),'a':(0,0,'H_2|C'),'b':(48,0,'CH_2')},[('a','b'),('a','h')],[((0,-17),(24,-3),-12)],C=[('b',3,-17,'+')])),'⇌',f('CH_2=CH_2'),'+',f('H^+')]])
F('N20s',['(i)',[S('CC=C','propene'),ar('H<sub>2</sub>O','H<sup>+</sup>'),S('CC(C)O','propan-2-ol')],'(ii)',[Ri({1:'CH_2Cl'},label='benzyl chloride'),ar('aq. NaOH','heat'),Ri({1:'CH_2OH'},label='benzyl alcohol')],'(iii)',[f('CH_3CH_2MgCl'),ar('HCHO'),f('CH_3CH_2CH_2OMgCl')],[ar('H<sub>2</sub>O'),H(fm('CH_3CH_2CH_2OH'),'propan-1-ol')],
 '(iv)',[f('CH_3MgBr'),'+',S('CC(C)=O','propanone'),ar(),sk('CC(C)(C)O',4,'OMgBr','BrMgO')],[ar('H<sub>2</sub>O'),S('CC(C)(C)O','2-methylpropan-2-ol')]])
F('N23',[[S('CCOCC(C)C','(i)'),S('COCCCl','(ii)')],[Ri({1:'OCH_3',4:NO},label='(iii)'),S('CCCOC','(iv)')],[H(mk(*(lambda a:({**a[0],'m':(-16,-48,MeL),'h':(16,-48,Me)},a[1]+[('1','m'),('1','h')]))(ring({4:OE},[]))),'(v)'),Ri({1:OE},label='(vi)')]])
F('N24s',['(i)',[f('CH_3CH_2CH_2ONa'),'+',f('CH_3CH_2CH_2Br')],[ar('–NaBr'),S('CCCOCCC','1-propoxypropane')],'(ii)',[Ri({1:'ONa'}),'+',f('C_2H_5Br'),ar('–NaBr'),Ri({1:OE},label='ethoxybenzene')],'(iii)',[Tb('ONa'),'+',f('CH_3Br')],[ar('–NaBr'),Tb('OCH_3','2-methoxy-2-methylpropane')],'(iv)',[f('CH_3CH_2ONa'),'+',f('CH_3Br'),ar('–NaBr'),S('CCOC','1-methoxyethane')]])
F('N25s',['3° halide: an alkene forms, not an ether',[Tb('Br'),'+',f('CH_3ONa')],[ar(),S('CC(=C)C','2-methylpropene'),'+',f('CH_3OH'),'+',f('NaBr')],'Aryl halide: no reaction',[Ri({1:'Br'},label='bromobenzene'),'+',f('CH_3ONa'),ar('×')]])
F('N26s',['Step 1: –OH takes H<sup>+</sup>',[f('CH_3CH_2CH_2OH'),'+',f('H^+'),'⇌'],[H(oh2(pre='CH_3CH_2|CH_2'))],'Step 2: S<sub>N</sub>2 attack by a second alcohol',[H(mk({'q':(0,0,'CH_3CH_2CH_2|O'),'qh':(0,32,'H'),'a':(92,0,'CH_2'),'e':(92,34,'CH_2CH_3'),'o':(150,0,'O'),'h':(150,-30,'H'),'k':(182,0,'H')},[('q','qh'),('a','e'),('a','o'),('o','h'),('o','k')],[((12,-8),('a',-9,-6),-18),(('a','o'),('o',-3,10),12)],L=[('q','u'),('q','r')],C=[('o',12,-13,'+')]))],
 ['↓'],[H(mk({'q':(0,0,'CH_3CH_2CH_2|O'),'h':(0,32,'H'),'a':(36,0,'CH_2CH_2CH_3')},[('q','h'),('q','a')],L=[('q','u')],C=[('q',13,-13,'+')])),'+',f('H_2O')],'Step 3: loss of H<sup>+</sup>',[H(fm('CH_3CH_2CH_2–O–CH_2CH_2CH_3'),'1-propoxypropane'),'+',f('H^+')]])
F('N28s',['(i)',[S('CCCOCCC'),'+',f('HI'),ar('heat')],[S('CCCO','propan-1-ol'),'+',S('CCCI','1-iodopropane')],'(ii)',[Ri({1:'OCH_3'}),'+',f('HI'),ar('heat'),Ri({1:OH},label='phenol'),'+',f('CH_3I')],'(iii)',[Ri({1:'CH_2OC_2H_5'}),'+',f('HI'),ar('heat')],[Ri({1:'CH_2I'},label='benzyl iodide'),'+',f('C_2H_5OH')]])
F('N30s',['Step 1: O takes H<sup>+</sup>',[H(mk({'a':(0,0,MeL),'o':(42,0,'O'),'b':(84,0,Me),'h':(42,-58,'H'),'i':(86,-58,'I')},[('a','o'),('o','b'),('h','i')],[((40,-17),(38,-47),-10),((60,-58),('i',-4,-11),-14)],L=[('o','u'),('o','d')])),'⇌'],[H(mk({'a':(0,0,MeL),'o':(42,0,'O'),'b':(84,0,Me),'h':(42,-32,'H')},[('a','o'),('o','b'),('h','o')],L=[('o','d')],C=[('o',13,-13,'+')])),'+',f('I^–')],
 'Step 2: I<sup>–</sup> attacks a CH<sub>3</sub> group (S<sub>N</sub>2)',[H(mk({'x':(-66,0,'I'),'a':(0,0,'H_3|C'),'o':(46,0,'O'),'b':(88,0,Me),'h':(46,-32,'H')},[('a','o'),('o','b'),('h','o')],[(('x',4,10),(-3,12),14),((23,0),(43,11),12)],C=[('o',13,-13,'+'),('x',8,-12,'–')])),ar()],[f('CH_3I'),'+',f('CH_3OH')],'With more HI, the alcohol also reacts',[f('CH_3OH'),'+',f('HI'),ar(),f('CH_3I'),'+',f('H_2O')]])
AN=lambda: Ri({1:'OCH_3'})
an2=lambda g,a,b:[[ar('',''),Ri({1:'OCH_3',4:g},label=a+'<br>(major)'),'+',Ri({1:'OCH_3',2:g},label=b+'<br>(minor)')]]
F('N31s',['(i)',[AN(),'+',f('CH_3Cl'),ar('anhyd. AlCl<sub>3</sub>','CS<sub>2</sub>')],an2(Me,'4-methoxytoluene','2-methoxytoluene')[0][1:],'(ii)',[AN(),ar('conc. HNO<sub>3</sub>','conc. H<sub>2</sub>SO<sub>4</sub>')],an2(NO,'4-nitroanisole','2-nitroanisole')[0][1:],'(iii)',[AN(),ar('Br<sub>2</sub>','in CH<sub>3</sub>COOH')],an2('Br','4-bromoanisole','2-bromoanisole')[0][1:],
 '(iv)',[AN(),'+',f('CH_3COCl'),ar('anhyd. AlCl<sub>3</sub>')],an2('COCH_3','4-methoxy-<br>acetophenone','2-methoxy-<br>acetophenone')[0][1:]])
mc=lambda l='': H(mk(*(lambda a:({**a[0],'m':(-16,-48,MeL),'h':(16,-48,OH)},a[1]+[('1','m'),('1','h')]))(ring({},[]))),l)
F('N32',[[mc('(i)'),S('CCCC(C)(O)CCC','(ii)')],[S('CCCC(C)O','(iii)'),S('CCC(C)(O)C1CCCCC1','(iv)')]])
w=lambda: ar('H<sub>2</sub>O','H<sup>+</sup>')
F('N32s',['(i)',[cy({1:Me},'1-methyl-<br>cyclohexene',dbl=[(1,2)]),w(),mc('1-methyl-<br>cyclohexanol')],'(ii)',[S('CCCC(C)=CCC','4-methylhept-3-ene',bl=26),w(),S('CCCC(C)(O)CCC','4-methylheptan-4-ol',bl=26)],'(iii)',[S('CCCC=C','pent-1-ene'),w(),S('CCCC(C)O','pentan-2-ol')],'(iv)',[S('CC=C(C)C1CCCCC1','2-cyclohexylbut-2-ene',bl=26),w(),S('CCC(C)(O)C1CCCCC1','2-cyclohexylbutan-2-ol',bl=26)]])
def c4(x3,x2,R=(),C=(),h=False,ex=(),B=()):  # CH3-C3-C2-CH3 with groups
    A={'a':(0,0,MeL),'c3':(42,0,'C'),'c2':(88,0,'C'),'d':(128,0,Me),'m':(42,32,Me)}; b=[('a','c3'),('c3','c2'),('c2','d'),('c3','m')]
    for k,t in x3.items(): A['p'+k]=(42,{'u':-32}[k],t); b.append(('c3','p'+k))
    for k,t in x2.items(): A['q'+k]=(88,{'u':-32,'d':32}[k],t); b.append(('c2','q'+k))
    A.update(dict(ex)); return H(mk(A,b+list(B),R,C=C))
F('N33',[[c4({'u':'H'},{'u':'H','d':OH})],['↓','HBr'],[c4({'u':'Br'},{'u':'H','d':'H'})]])
F('N33s',['Step 1: –OH takes H<sup>+</sup>',[c4({'u':'H'},{'u':'H','d':'OH_2'},C=[('qd',-13,-8,'+')])],'Step 2: water leaves, 2° carbocation forms',[c4({'u':'H'},{'u':'H','d':'OH_2'},R=[((88,17),(97,24),-7)],C=[('qd',-13,-8,'+')]),ar('–H<sub>2</sub>O')],[c4({'u':'H'},{'u':'H'},C=[('c2',0,18,'+')])],
 'Step 3: H<sup>–</sup> shifts from C-3 to C-2',[c4({'u':'H'},{'d':'H'},R=[((42,-17),('c2',-4,-10),-16)],C=[('c2',10,-15,'+')]),ar('1,2-shift')],[c4({},{'u':'H','d':'H'},C=[('c3',0,-19,'+')])],
 'Step 4: Br<sup>–</sup> joins the 3° carbocation',[c4({},{'u':'H','d':'H'},R=[((30,-46),('c3',-5,-9),-10)],C=[('c3',14,-15,'+'),('br',12,-12,'–')],ex=[('br',(24,-54,'Br'))]),ar()],[c4({'u':'Br'},{'u':'H','d':'H'})],'2-bromo-2-methylbutane'])
