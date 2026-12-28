from fig import *
FF='font-family="DejaVu Sans,Arial"'; RD='#c0392b'; BL='#00427a'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,sz=15,a='middle',col='#111',w=400):
    s=re.sub(r'_(\d+)',lambda m:f'<tspan dy="4" font-size="70%">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>',s)
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF}>{s}</text>'
def ln(a,b,c,d,col='#111',w=1.7,ex=''): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}" {ex}/>'
def svg(w,h,b): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'
def hb(a,b,c,d): return ln(a,b,c,d,BL,1.8,'stroke-dasharray="4 3"')
def head(x,y,an,col,n=8): 
    p=''.join(f'L{x-n*math.cos(an+t):.1f},{y-n*math.sin(an+t):.1f}' for t in(.42,-.42)); return f'<path d="M{x:.1f},{y:.1f}{p}Z" fill="{col}"/>'
def cur(x1,y1,cx,cy,x2,y2): return f'<path d="M{x1},{y1}Q{cx},{cy} {x2},{y2}" fill="none" stroke="{RD}" stroke-width="1.8"/>'+head(x2,y2,math.atan2(y2-cy,x2-cx),RD)
def arw(x1,y,x2,col='#111'): return ln(x1,y,x2-5,y,col)+head(x2,y,0,col)
def eq(x1,y,x2): return ln(x1,y-3,x2-2,y-3)+ln(x2-9,y-8,x2-1,y-3)+ln(x1+2,y+3,x2,y+3)+ln(x1+1,y+3,x1+9,y+8)
def lp(x,y,v=False): return ''.join(f'<circle cx="{x+(0 if v else s)}" cy="{y+(s if v else 0)}" r="1.6" fill="{BL}"/>' for s in(-3,3))
def pl(x,y,s='+',c=RD): return tx(x,y,s,15,col=c,w=700)
def ring(cx,cy,R=24):   # flat Kekule ring, vertices at top and bottom
    V=[(cx+R*math.sin(math.radians(60*i)),cy-R*math.cos(math.radians(60*i))) for i in range(6)]; o=''
    for i in range(6):
        p,q=V[i],V[(i+1)%6]; o+=ln(*p,*q)
        if i%2==0:
            f=lambda z:(z[0]+(cx-z[0])*.2,z[1]+(cy-z[1])*.2); a,b=f(p),f(q); k=.1; o+=ln(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,b[0]-(b[0]-a[0])*k,b[1]-(b[1]-a[1])*k)
    return o
def ar(t,t2=''): return H(f'<div style="font-size:14px;text-align:center;line-height:18px"><span>{t}</span><div style="line-height:0;margin:3px 0"><svg width="58" height="12" viewBox="0 0 58 12">{arw(2,6,56)}</svg></div><span>{t2}</span></div>')

FIG={}
F=lambda n,r: FIG.__setitem__('c12-7-'+n,r)
# ring structures: substituent 1 on top. x = other group: (pos, smiles)
def B(top,o='',m='',p=''):
    g=lambda s:f'({s})' if s else ''
    return f'{top}C1=C{g(o)}C{g(m)}=C{g(p)}C=C1'
F('E06',[[S(B('O'),'(A)'),S(B('OC'),'(B)')],[S(B('OC',m='C'),'(C)'),S(B('O',m='C'),'(D)')]])
F('E07',[[S('CC(Cl)CCC(O)C')]])
F('E09',[[S('CC(C)OC')]])


def nit(top,pos,label,**k):   # NO2 drawn as one label: use a dummy N atom
    s=B(top,**{pos:'N'}); m=Chem.MolFromSmiles(s,sanitize=False); i=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='N'][0]
    return S(s,label,lab={i:('NO<sub>2</sub>','O<sub>2</sub>N')},**k)
F('E14',[[S(B('O'),'(a)'),nit('O','p','(b)'),S(B('O',m='OC'),'(c)')],[nit('O','m','(d)'),S(B('O',p='OC'),'(e)')]])
F('E15',[[S(B('OC'),'(a)'),nit('OC','p','(b)'),S(B('OC',p='Cl'),'(c)')]])
L=lambda t: H(f'<div style="font-size:16px;font-weight:700;color:{BL}">{t}</div>')
F('E18',[[L('P'),S(B('Cl')),ar('(1) NaOH, 623 K, 300 atm','(2) H<sub>2</sub>O, H<sup>+</sup>')],[L('Q'),S(B('N')),ar('(1) NaNO<sub>2</sub>, HCl, 273–278 K','(2) H<sub>2</sub>O, warm')],
 [L('R'),S('C1=CC=CC=C1'),ar('(1) oleum','(2) NaOH, heat  (3) H<sup>+</sup>')],[L('S'),S(B('Cl')),ar('(1) aqueous NaOH, 298 K, 1 atm','(2) HCl')]])
Ph='C1=CC=CC=C1'
F('E21',[[S('OCC'+Ph,'P'),S('OC'+Ph,'Q')],[S('CC(O)'+Ph,'R'),S('CC(O)C'+Ph,'S')]])
F('E22s',['Propane-1,2,3-triol (glycerol)',[S('OCC(O)CO')]])
F('E23',[[S('CC(C)C(O)C(CC)C(C)O','(A)')],[S('COC1CCCC(N)C1','(B)',lab={7:('NO<sub>2</sub>','O<sub>2</sub>N')})]])
F('E24',[[H(svg(300,95,tx(20,35,'CH_3')+ln(38,30,56,30)+tx(76,35,'CH_2')+ln(96,30,114,30)+tx(122,35,'C')+ln(130,27,158,27)+ln(130,33,158,33)+tx(166,35,'C')+ln(174,30,192,30)+tx(206,35,'OH')+ln(122,40,122,60)+tx(127,76,'CH_3')+ln(166,40,166,60)+tx(185,76,'CH_2OH')))]])
F('E27',[[S('CC=CC(O)C'),ar('?'),S('CC=CC(=O)C')]])
# H bonding in nitrophenols
def onp():
    o=ring(75,85,30); 
    o+=ln(75,55,75,34)+tx(75,29,'O')+ln(83,24,97,24)+tx(104,29,'H')           # OH on top vertex
    x,y=75+30*math.sin(math.radians(60)),85-15
    o+=ln(x,y,120,59)+tx(128,60,'N',a='middle')+ln(130,46,137,34)+ln(134,48,141,36)      # N=O up
    o+=tx(145,31,'O')+ln(137,58,152,66)+tx(160,75,'O')+hb(111,25,137,26)
    return svg(185,125,o+tx(142,58,'+',12,col=RD)+tx(172,68,'–',13,col=RD))
def pnp():
    o=''
    for k in(0,1):
        X=12+k*200; o+=tx(X,55,'O')+ln(X+8,50,X+24,50)
        R=24; cx=X+48; cy=50; V=[(cx+R*math.cos(math.radians(60*i)),cy+R*math.sin(math.radians(60*i))) for i in range(6)]
        for i in range(6):
            p,q=V[i],V[(i+1)%6]; o+=ln(*p,*q)
            if i%2==0:
                f=lambda z:(z[0]+(cx-z[0])*.2,z[1]+(cy-z[1])*.2); a,b=f(p),f(q); o+=ln(*a,*b)
        o+=ln(X+72,50,X+88,50)+tx(X+97,55,'N')+tx(X+108,46,'+',12,col=RD)+ln(X+94,42,X+86,26)+ln(X+99,40,X+91,24)+tx(X+84,20,'O')+ln(X+102,60,X+110,74)+tx(X+115,88,'O')+tx(X+127,82,'–',13,col=RD)
    o+=ln(12,60,12,76)+tx(12,91,'H')
    o+=ln(206,56,186,72)+tx(179,81,'H')+hb(172,78,146,82)
    return svg(345,100,o)
F('E31s',['o-Nitrophenol: H bond inside one molecule',[H(onp())],'p-Nitrophenol: H bonds between molecules',[H(pnp())]])
F('E33s',[[S(B('O')),ar('3Br<sub>2</sub>','water'),S('OC1=C(Br)C=C(Br)C=C1Br','2,4,6-tribromophenol<br>(white precipitate)')]])
F('E36s',[[H(svg(130,78,ring(32,50)+ln(52.8,38,66,30)+tx(80,33,'N_2',a='middle')+pl(94,23)+tx(110,33,'Cl')+pl(123,24,'–')),'benzenediazonium<br>chloride'),ar('H<sub>2</sub>O','warm'),S(B('O'),'phenol')],[H('<div style="font-size:15px">other products: N<sub>2</sub> + HCl</div>')]])
F('E39s',[[S('CC(C)=O','propan-2-one'),ar('CH<sub>3</sub>MgBr','dry ether'),S('CC(C)(C)O','adduct',lab={4:('OMgBr','BrMgO')})],[ar('H<sub>2</sub>O, H<sup>+</sup>'),S('CC(C)(C)O','2-methylpropan-2-ol<br>(tert-butyl alcohol)')]])
F('E40s',[[S('CCCCO','butan-1-ol'),S('CCC(C)O','butan-2-ol',txt=[(2,-5,24,f'<tspan fill="{RD}" font-size="22" font-weight="700">*</tspan>')])],[S('CC(C)CO','2-methylpropan-1-ol'),S('CC(C)(C)O','2-methylpropan-2-ol')],'* chiral carbon'])
# resonance forms: ring with O on top; dbl = ring double bonds (0 = top carbon), neg = carbon with the minus sign, n = nitro at the bottom
def rf(top,dbl,neg=None,co=False,n=None,w=100):
    cx,cy,R=w/2,72,26; o=''; V=[(cx+R*math.sin(math.radians(60*i)),cy-R*math.cos(math.radians(60*i))) for i in range(6)]
    for i in range(6):
        p,q=V[i],V[(i+1)%6]; o+=ln(*p,*q)
        if i in dbl:
            f=lambda z:(z[0]+(cx-z[0])*.2,z[1]+(cy-z[1])*.2); a,b=f(p),f(q); o+=ln(a[0]+(b[0]-a[0])*.1,a[1]+(b[1]-a[1])*.1,b[0]-(b[0]-a[0])*.1,b[1]-(b[1]-a[1])*.1)
    x,y=V[0]
    o+=(ln(x-2.6,y,x-2.6,y-16)+ln(x+2.6,y,x+2.6,y-16)) if co else ln(x,y,x,y-16)
    o+=tx(x,y-20,'O')
    if 'H' in top: o+=tx(x+11,y-20,'H')
    if '+' in top: o+=pl(x-1,y-34)
    if '-' in top: o+=pl(x+12,y-28,'–')
    if neg is not None:
        a,b=V[neg]; t=math.radians(60*neg); q=14 if not(n and neg==3) else 0
        o+=pl(a+math.sin(t)*q,b-math.cos(t)*q+5,'–') if q else pl(a+13,b+3,'–')
    if n:
        x,y=V[3]; ny=y+30; o+=(ln(x-2.6,y,x-2.6,y+17)+ln(x+2.6,y,x+2.6,y+17)) if n=='=' else ln(x,y,x,y+17)
        o+=tx(x,ny+1,'N')+pl(x+11,ny-7,'+')
        for sg in(-1,1):
            two=n=='-' and sg<0; X=x+sg*28; Y=ny+16
            for d in((-2.6,2.6) if two else (0,)): o+=ln(x+sg*8+d*.45,ny+d*.9,X-sg*9+d*.45,Y-7+d*.9)
            o+=tx(X,Y+4,'O')
            if not two: o+=pl(X+sg*11,Y-5,'–')
    return svg(w,148 if n else 116,o)
F('E41s',[[H(rf('H',(0,2,4)),'I'),'↔',H(rf('H+',(2,4),1,True),'II')],['↔',H(rf('H+',(1,4),3,True),'III'),'↔',H(rf('H+',(1,3),5,True),'IV')],'II to IV: C=O<sup>+</sup> bond (partial double bond character);<br>negative charge at the ortho and para carbons'])
F('E53s',['p-Nitrophenoxide ion',[H(rf('-',(0,2,4),n='-')),'↔',H(rf('',(1,4),3,True,n='-'))],['↔',H(rf('',(1,4),None,True,n='='))],'Last form: the negative charge of the ring is on an<br>oxygen of the NO<sub>2</sub> group'])
# hydration of propene
PS='<tspan dy="-5" font-size="75%">+</tspan><tspan dy="5">\u200b</tspan>'
def hyd():
    o=tx(4,18,'Step 1: the double bond takes H^+'.replace('^+',PS),a='start',col=BL,w=600)
    o+=tx(20,62,'CH_3')+ln(37,57,49,57)+tx(61,62,'CH')+ln(74,54,92,54)+ln(74,60,92,60)+tx(108,62,'CH_2')+tx(134,62,'+')+tx(152,62,'H')+ln(159,57,175,57)+tx(192,62,'OH_2')+pl(204,45)
    o+=cur(83,49,115,18,150,46)+cur(167,53,174,32,185,46)
    o+=eq(218,57,244)+tx(262,62,'CH_3')+ln(279,57,289,57)+tx(300,62,'CH')+pl(306,45)+ln(312,57,322,57)+tx(340,62,'CH_3')+tx(340,86,'+ H_2O',14)
    y=125
    o+=tx(4,y,'Step 2: water attacks the carbocation',a='start',col=BL,w=600)
    o+=tx(20,y+52,'CH_3')+ln(37,y+47,49,y+47)+tx(61,y+52,'CH')+pl(66,y+34)+ln(74,y+47,86,y+47)+tx(103,y+52,'CH_3')+tx(130,y+52,'+')+tx(162,y+52,'H_2O')+lp(171,y+34)
    o+=cur(171,y+27,120,y-2,75,y+30)
    o+=eq(196,y+47,222)+tx(243,y+72,'CH_3')+ln(261,y+67,273,y+67)+tx(285,y+72,'CH')+ln(297,y+67,309,y+67)+tx(326,y+72,'CH_3')+ln(284,y+57,284,y+43)+tx(289,y+38,'OH_2')+pl(281,y+23)
    y=230
    o+=tx(4,y,'Step 3: loss of H^+ to water'.replace('^+',PS),a='start',col=BL,w=600)
    o+=tx(20,y+66,'CH_3')+ln(37,y+61,49,y+61)+tx(61,y+66,'CH')+ln(74,y+61,86,y+61)+tx(103,y+66,'CH_3')+ln(60,y+51,60,y+38)+tx(65,y+33,'OH_2')+pl(57,y+18)+tx(130,y+50,'+ H_2O',14,a='start')
    o+=eq(190,y+45,216)+tx(243,y+66,'CH_3')+ln(261,y+61,273,y+61)+tx(285,y+66,'CH')+ln(297,y+61,309,y+61)+tx(326,y+66,'CH_3')+ln(284,y+51,284,y+38)+tx(290,y+33,'OH')+tx(284,y+92,'propan-2-ol + H_3O<tspan dy="-5" font-size="75%">+</tspan>',14)
    return svg(362,330,o)
F('E43s',[[H(hyd())]])
def co2():
    o=tx(40,45,'O')+tx(100,45,'C')+tx(160,45,'O')
    for a,b in((49,91),(109,151)): o+=ln(a,37,b,37)+ln(a,43,b,43)
    o+=arw(92,65,48,RD).replace('','') if 0 else ln(92,65,53,65,RD,2)+head(48,65,math.pi,RD)+ln(108,65,147,65,RD,2)+head(152,65,0,RD)
    return svg(200,80,o)
def eth():
    o=tx(90,38,'O')+tx(38,86,'R')+tx(142,86,'R')+ln(80,42,46,74)+ln(100,42,134,74)+lp(83,18)+lp(98,18)
    def a(x1,y1,x2,y2,c): return ln(x1,y1,x2-4*math.cos(math.atan2(y2-y1,x2-x1)),y2-4*math.sin(math.atan2(y2-y1,x2-x1)),c,2)+head(x2,y2,math.atan2(y2-y1,x2-x1),c)
    o+=a(42,62,70,36,RD)+a(138,62,110,36,RD)+a(170,80,170,28,BL)+tx(180,60,'net',14,a='start',col=BL)
    return svg(215,100,o)
F('E44s',['O=C=O: the two bond dipoles cancel',[H(co2())],'R–O–R: the two bond dipoles add up',[H(eth())]])

SAL='OC1=CC=CC=C1C(=O)O'
F('E46s',[[S(B('O'),'phenol'),ar('NaOH'),S(B('[O-]'),'phenoxide ion')],[ar('(1) CO<sub>2</sub>','(2) H<sup>+</sup>'),S(SAL,'2-hydroxybenzoic acid<br>(salicylic acid)')],[ar('(CH<sub>3</sub>CO)<sub>2</sub>O','H<sup>+</sup>'),S('CC(=O)OC1=CC=CC=C1C(=O)O','aspirin')]])
F('E50s',[[S('CC(C)(C)[O-]','base'),'+',S('CC(C)(C)Br','3° halide')],[ar('elimination'),S('C=C(C)C','2-methylpropene'),'+',S('CC(C)(C)O')],['+',H('<span style="font-size:15px">Br<sup>–</sup></span>')]])
def ang(l,r,t,lonely=True):
    o=tx(80,40,'O')+tx(26,92,l)+tx(134,92,r)+ln(71,43,42,76)+ln(89,43,120,76)+lp(72,20)+lp(89,20)
    return svg(160,125,o+f'<path d="M66,56Q80,68 95,56" fill="none" stroke="{RD}" stroke-width="1.8"/>'+tx(80,82,t,14,col=RD,w=600))
F('E51s',[[H(ang('H_3C','H','108.9°'),'methanol'),H(ang('H_3C','CH_3','111.7°'),'methoxymethane')],'Tetrahedral angle: 109.5°'])
def wat():
    o=tx(60,60,'R')+ln(68,55,86,55)+tx(95,60,'O')+ln(99,63,112,78)+tx(118,92,'H')
    o+=hb(126,87,166,87)+tx(176,92,'O')+ln(182,79,194,66)+tx(200,64,'H')+ln(183,94,196,104)+tx(203,115,'H')
    o+=hb(94,42,94,24)+tx(94,20,'H')+ln(102,15,118,15)+tx(127,20,'O')+ln(135,19,150,30)+tx(157,42,'H')
    return svg(230,125,o)
F('E52s',['Hydrogen bonds (dashed) between R–OH and water',[H(wat())]])
F('E57',[[S(B('C',o='O'),'P'),S(B('O',o='O'),'Q'),S(B('O',m='O'),'R')],[S(B('O',p='O'),'S'),S(B('CO'),'T'),S(B('CCO'),'U')]])
def pr(n,smi,t): return H(f'<div style="display:flex;align-items:center;gap:5px;font-size:15px;width:172px"><b style="color:{BL}">{n}.</b>'+(mol(smi,bl=24).replace('margin:0 auto','') if smi else '')+f'<span style="white-space:nowrap">{t}</span></div>')
MI,MO='+ CH<sub>3</sub>I','+ CH<sub>3</sub>OH'
F('E58',['List-I: ethers',[S('COC','P',bl=26),S('CC(C)OC','Q',bl=26)],[S('CC(C)(C)OC','R',bl=28),S(B('CO'),'S',bl=26)],'List-II: products',
 [pr(1,B('O'),MI),pr(2,'CC(C)(C)I',MO)],[pr(3,B('I'),MO),pr(4,'','CH<sub>3</sub>OH + CH<sub>3</sub>I')],[pr(5,'CC(C)O',MI),pr(6,'CC(C)I',MO)],[pr(7,'CC(C)(C)O',MI)]])
F('E63',[[S('CC(C)OCCC')]])
def hi():
    o=tx(4,18,'Step 1: the ether takes H^+ from HI'.replace('^+',PS),a='start',col=BL,w=600)
    Y=25
    o+=ring(30,75+Y)+ln(50.8,63+Y,64,55+Y)+tx(73,57+Y,'O')+lp(73,39+Y)+ln(82,52+Y,96,52+Y)+tx(114,57+Y,'CH_3')+tx(143,57+Y,'+')+tx(163,57+Y,'H')+ln(170,52+Y,184,52+Y)+tx(191,57+Y,'I')
    o+=cur(76,33+Y,120,2+Y,159,40+Y)+cur(177,57+Y,184,78+Y,191,64+Y)
    o+=eq(204,65+Y,228)+ring(262,75+Y)+ln(282.8,63+Y,294,55+Y)+tx(303,57+Y,'O')+pl(314,44+Y)+ln(303,40+Y,303,28+Y)+tx(303,24+Y,'H')+ln(312,52+Y,324,52+Y)+tx(341,57+Y,'CH_3')+tx(318,95+Y,'+ I<tspan dy="-5">–</tspan>')
    y=170
    o+=tx(4,y,'Step 2: iodide attacks the methyl carbon',a='start',col=BL,w=600)
    o+=ring(30,y+75)+ln(50.8,y+63,64,y+55)+tx(73,y+57,'O')+pl(61,y+44)+ln(73,y+40,73,y+30)+tx(73,y+26.5,'H',14)+ln(82,y+52,104,y+52)+tx(122,y+57,'CH_3')+tx(172,y+57,'I<tspan dy="-5">–</tspan>')+lp(162,y+52,True)
    o+=cur(157,y+60,139,y+88,118,y+64)+cur(94,y+47,93,y+26,82,y+42)
    o+=arw(192,y+65,226)+ring(262,y+75)+ln(282.8,y+63,296,y+55)+tx(310,y+57,'OH')+tx(318,y+95,'+ CH_3I')
    return svg(366,280,o)
F('E71s',[[H(hi())]])
F('E72s',['In CS<sub>2</sub> (solvent of low polarity)',[S(B('O')),ar('Br<sub>2</sub> in CS<sub>2</sub>','273 K'),S(B('O',p='Br'),'major')],['+',S(B('O',o='Br'),'minor')],'In water',[S(B('O')),ar('3Br<sub>2</sub>','water'),S('OC1=C(Br)C=C(Br)C=C1Br','2,4,6-tribromophenol')]])
F('E73s',[[S(SAL,'salicylic acid'),'+',S('CC(=O)OC(C)=O','ethanoic anhydride')],[ar('H<sup>+</sup>'),S('CC(=O)OC1=CC=CC=C1C(=O)O','aspirin'),'+',S('CC(=O)O','ethanoic acid')]])
