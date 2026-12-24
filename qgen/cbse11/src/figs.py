from fig import *
NO2={'e':'NO<sub>2</sub>','w':'O<sub>2</sub>N'}
def H(svg,label=''): return ('h',svg,label)
def tx(x,y,s,a='middle',sz=15,fill='#000',w='400'):
    s=re.sub(r'_(\d)',r'<tspan baseline-shift="sub" font-size="70%">\1</tspan>',s)
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{fill}" font-weight="{w}" font-family="DejaVu Sans,Arial">{s}</text>'
def ln(a,b,c,d,w=1.7,col='#000',x=''): return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{w}" {x}/>'
def svg(w,h,b): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'
def tet(top,left,right,front):  # left = dashed, right = plain, front = wedge
    b=tx(75,14,top)+ln(70,19,70,42)+tx(70,59,'C')
    b+=''.join(ln(60-i*5,58+i*2.6-(1+i*.8),60-i*5+1.2,58+i*2.6+(1+i*.8),1.5) for i in range(5))+tx(33,78,left,'end')
    b+=ln(79,59,102,74)+tx(106,82,right,'start')+'<polygon points="67,63 52,88 61,92" fill="#000"/>'+tx(53,106,front)
    return svg(150,112,b)
def alk(a,b,c,d):  # a top-left, b bottom-left, c top-right, d bottom-right
    s=tx(62,55,'C')+tx(108,55,'C')+ln(70,47,100,47)+ln(70,52,100,52)+ln(56,41,42,24)+ln(56,59,42,76)+ln(114,41,128,24)+ln(114,59,128,76)
    return svg(170,96,s+tx(42,18,a,'end' if len(a)>2 else 'middle')+tx(42,90,b,'end' if len(b)>2 else 'middle')+tx(128,18,c,'start' if len(c)>2 else 'middle')+tx(128,90,d,'start' if len(d)>2 else 'middle'))
def sm(s): return s.replace('width="170" height="96"','width="130" height="73"',1)
def newman(ecl):
    b='<circle cx="75" cy="72" r="26" fill="#fff" stroke="#000" stroke-width="1.8"/>'
    for a in (90,210,330):
        x,y=math.cos(math.radians(a)),-math.sin(math.radians(a)); b+=ln(75,72,75+50*x,72+50*y)+tx(75+62*x,77+62*y,'H')
    for a in ((78,198,318) if ecl else (270,30,150)):
        x,y=math.cos(math.radians(a)),-math.sin(math.radians(a)); r=48; b+=ln(75+26*x,72+26*y,75+r*x,72+r*y,1.7,'#00427a')+tx(75+(r+13)*x+(9 if ecl and a==78 else 0),77+(r+13)*y,'H',fill='#00427a')
    return svg(152,150,b)
def saw(ecl):
    A=(48,130);Bk=(104,54); b=ln(*A,*Bk,2)
    for a in (90,210,330):
        x,y=math.cos(math.radians(a)),-math.sin(math.radians(a)); b+=ln(*A,A[0]+30*x,A[1]+30*y)+tx(A[0]+41*x,A[1]+5+41*y,'H')
    for a in ((90,210,330) if ecl else (270,30,150)):
        x,y=math.cos(math.radians(a)),-math.sin(math.radians(a)); b+=ln(*Bk,Bk[0]+30*x,Bk[1]+30*y,1.7,'#00427a')+tx(Bk[0]+41*x,Bk[1]+5+41*y,'H',fill='#00427a')
    return svg(156,176,b)
def res(forms,arrs,labs=None,bl=30):
    return [x for i,f in enumerate(forms) for x in ((['↔'] if i else [])+[S(f,(labs or [''] * 9)[i],arr=arrs[i] if i<len(arrs) else (),like=None if i==0 else forms[0],bl=bl)])]
B='#cfe4f7'
def flask(x,y,r=34): return f'<path d="M{x-8},{y-r-26} V{y-r+2} A{r},{r} 0 1 0 {x+8},{y-r+2} V{y-r-26}" fill="#fff" stroke="#000" stroke-width="1.8"/><path d="M{x-r+2},{y+6} A{r-2},{r-2} 0 0 0 {x+r-2},{y+6} Z" fill="{B}" stroke="#4a86c0"/>'
def fract():
    b=flask(70,290)+'<rect x="60" y="110" width="20" height="122" fill="#fff" stroke="#000" stroke-width="1.8"/>'
    b+=''.join(f'<circle cx="{66+(i%2)*8}" cy="{124+i*8}" r="3.6" fill="none" stroke="#777"/>' for i in range(13))
    b+='<path d="M62,110 V78 H78 V88 L112,100 M78,102 L108,113" fill="none" stroke="#000" stroke-width="1.8"/>'+ln(70,40,70,96,3.4,'#999')+'<circle cx="70" cy="97" r="4" fill="#c0392b"/>'
    b+='<g transform="rotate(19 108 106)"><rect x="112" y="92" width="150" height="28" rx="6" fill="#e6f2fb" stroke="#000" stroke-width="1.6"/><rect x="104" y="101" width="176" height="10" fill="#fff" stroke="#000" stroke-width="1.4"/></g>'
    b+=ln(132,102,140,80,1.6)+ln(236,166,230,188,1.6)+'<path d="M272,166 L292,190" stroke="#000" stroke-width="1.8" fill="none"/>'
    b+='<path d="M283,196 V222 L262,268 H322 L301,222 V196 Z" fill="#fff" stroke="#000" stroke-width="1.8"/><path d="M269,253 L263,267 H321 L315,253 Z" fill="'+B+'"/>'
    b+='<path d="M58,352 q12,-22 12,-24 q0,2 12,24 z" fill="#f39c12"/>'+tx(70,370,'heat',sz=12)
    for x,y,t,a in [(84,48,'thermometer','start'),(14,170,'fractionating','start'),(14,300,'B + C','start'),(148,82,'water out','start'),(222,206,'water in','middle'),(205,122,'condenser','start'),(292,288,'B collects first','middle')]:
        if t=='fractionating': b+=tx(90,172,'fractionating','start',12)+tx(90,187,'column','start',12)
        elif t=='B + C': b+=tx(112,300,'mixture of B and C','start',12)
        else: b+=tx(x,y,t,a,12)
    return svg(370,378,b)
def plate():
    b='<rect x="110" y="40" width="130" height="300" rx="14" fill="#fff" stroke="#000" stroke-width="2"/>'
    for i in range(5):
        y=92+i*48; L=i%2==0
        b+=f'<rect x="111" y="{y-9}" width="128" height="9" fill="{B}"/>'+ln(111,y,239,y,2)
        for x in (150,175,200): b+=f'<rect x="{x-4}" y="{y-13}" width="8" height="14" fill="#fff" stroke="#000" stroke-width="1.2"/><path d="M{x-9},{y-4} V{y-14} Q{x},{y-26} {x+9},{y-14} V{y-4}" fill="none" stroke="#00427a" stroke-width="2"/>'
        x=226 if L else 124; b+=f'<rect x="{x-5}" y="{y-13}" width="10" height="42" fill="{B}" stroke="#000" stroke-width="1.2"/>'
    ar='<marker id="m" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L8,4L0,8Z"/></marker>'
    A=lambda *p:ln(*p,1.8,'#000','marker-end="url(#m)"')
    b=ar+b+A(175,40,175,10)+A(50,318,108,318)+A(175,341,175,372)
    b+=tx(185,20,'vapour of low-boiling liquid','start',12)+tx(6,308,'hot vapour in','start',12)+tx(185,366,'high-boiling liquid','start',12)
    b+=tx(250,78,'bubble cap','start',12)+ln(248,74,212,76,1)+tx(250,140,'plate','start',12)+ln(248,137,238,139,1)+tx(250,116,'liquid flows','start',12)+tx(250,129,'down','start',12)+ln(248,113,232,108,1)
    return svg(370,382,b)
def allene():
    b=tx(120,75,'C')+tx(180,75,'C')+tx(240,75,'C')
    for x in (128,188): b+=ln(x,67,x+44,67)+ln(x,72,x+44,72)
    b+=ln(113,62,92,38)+ln(113,78,92,102)+tx(84,34,'H')+tx(84,116,'H')
    b+='<polygon points="248,76 280,94 274,102" fill="#000"/>'+tx(290,110,'H')+''.join(ln(249+i*6,62-i*4-(1+i*.7),251+i*6,62-i*4+(1+i*.7),1.5) for i in range(6))+tx(294,40,'H')
    b+=tx(120,140,'sp²',sz=13,fill='#00427a')+tx(180,140,'sp',sz=13,fill='#00427a')+tx(240,140,'sp²',sz=13,fill='#00427a')
    return svg(360,150,b)
COT='C1=CC=CC=CC=C1'; Ph='C1=CC=CC=C1'
ph=['OC1=CC=CC=C1','[OH+]=C1[CH-]C=CC=C1','[OH+]=C1C=C[CH-]C=C1','[OH+]=C1C=CC=C[CH-]1']
nb=['O=[N+]([O-])C1=CC=CC=C1','[O-][N+]([O-])=C1[CH+]C=CC=C1','[O-][N+]([O-])=C1C=C[CH+]C=C1','[O-][N+]([O-])=C1C=CC=C[CH+]1']
bz=['O=CC1=CC=CC=C1','[O-]C=C1[CH+]C=CC=C1','[O-]C=C1C=C[CH+]C=C1','[O-]C=C1C=CC=C[CH+]1']
bc=['[CH2+]C1=CC=CC=C1','C=C1[CH+]C=CC=C1','C=C1C=C[CH+]C=C1','C=C1C=CC=C[CH+]1']
k=16
FIG={
'c11-8-N03s':[[S('CC(C)O','(a) isopropyl alcohol',methyl=False),S('CC(C)C(C)C=O','(b) 2,3-dimethylbutanal',methyl=False)],[S('CCCC(=O)CCC','(c) heptan-4-one',methyl=False)]],
'c11-8-N04':[[S('CCCC1=CC=CC=C1','(a)',methyl=False),S('CCC(C)CC#N','(b)',methyl=False)],[S('CCC(C)CCC(C)C','(c)',methyl=False),S('CCC(Cl)(Br)CCCC','(d)',methyl=False)],[S('ClCCC=O','(e)',methyl=False),S('ClC(Cl)CO','(f)',methyl=False)]],
'c11-8-N07s':[[S('CC(C)(C)CC(C)C','(a) 2,2,4-trimethylpentane',methyl=False),S('O=CCCCCC=O','(c) hexanedial',methyl=False)],[S('OC(=O)CC(O)(C(=O)O)CC(=O)O','(b) citric acid')]],
'c11-8-N08':[[S('O=CC1=CC(*)=C(O)C=C1','(a)',lab={5:('OMe','MeO')}),S('*C=CC1=CC=CC=C1','(c)',lab={0:(NO2['e'],NO2['w'])})],[S('NC1=CC=C(C=C1)C(=O)OCCN(CC)CC','(b)')]],
'c11-8-N11a':['(a) Phenol',res(ph,[[(0,(0,1),k),((1,2),2,-k)],[(2,(2,3),-k),((3,4),4,-k)],[(4,(4,5),-k),((5,6),6,-k)]]),'(b) Nitrobenzene',res(nb,[[((3,4),(1,3),-k),((1,0),0,-k)],[((5,6),(4,5),k)],[((7,8),(6,7),k)]],bl=38)],
'c11-8-N11b':['(c) But-2-enal',res(['CC=CC=O','C[CH+]C=C[O-]'],[[((1,2),(2,3),-k),((3,4),4,-k)]]),'(d) Benzaldehyde',res(bz,[[((2,3),(1,2),-k),((0,1),0,-k)],[((4,5),(3,4),k)],[((6,7),(5,6),k)]])],
'c11-8-N11c':['(e) Benzyl cation',res(bc,[[((1,2),(0,1),-k)],[((3,4),(2,3),k)],[((5,6),(4,5),k)]]),'(f) But-2-enyl cation',res(['CC=C[CH2+]','C[CH+]C=C'],[[((1,2),(2,3),k)]],bl=42)],
'c11-8-N15':['(a)',[S('CCC(=O)CC'),'and',S('CCCC(C)=O')],'(b)',[H(sm(alk('D','H','H','D'))),'and',H(sm(alk('D','H','D','H')))],'(c)',[S('[H]C(=[OH+])O'),'and',S('[H][C+](O)O',like='[H]C(=[OH+])O')]],
'c11-8-N16s':['(a) Homolysis',[S('COOC',arr=[((1,2),1,26,1),((1,2),2,-26,1)],bl=52),'→','CH<sub>3</sub>O•','+','CH<sub>3</sub>O•'],'(b) Heterolysis: OH⁻ takes the H shown',[S('[H]CC(C)=O',arr=[((0,1),1,-k),(('o',0,-34,-4),0,-14)],txt=[(0,-66,5,'HO⁻')],bl=36),'→',S('[CH2-]C(C)=O'),'+ H<sub>2</sub>O'],'(c) Heterolysis',[S('CC(C)(C)Br',arr=[((1,4),4,k)]),'→',S('C[C+](C)C'),'+ Br⁻'],'(d) A π pair of the ring goes to E⁺',[S(Ph,arr=[((2,3),('o',2,46,8),-14)],txt=[(2,50,16,'E⁺')]),'&nbsp;&nbsp;&nbsp;→',S('*C1[CH+]C=CC=C1',lab={0:('E','E')})]],
'c11-8-E03':[[S('ClC1=C(*)C=C(C)C=C1',lab={3:(NO2['e'],NO2['w'])})]],
'c11-8-E17':[[H(tet('CH_3','Cl','H','Br'),'X')],[H(tet('CH_3','Cl','Br','H'),'A'),H(tet('CH_3','H','Br','Cl'),'B')],[H(tet('CH_3','Br','H','Cl'),'C'),H(tet('Br','Cl','H','CH_3'),'D')]],
'c11-8-E32':[[S('CCC(C)CC(C(=O)O)CCO',lab={8:('OH','HO')},bl=42)]],
'c11-8-E35s':[res(['CO[CH2+]','C[O+]=C'],[[(1,(1,2),k)]],['I','II (more stable)'])],
'c11-8-E36':[[S('[CH2+]C1=CCCCC1','P'),S('[CH2+]C1CCCCC1','Q')]],
'c11-8-E36s':['Resonance in P',res(['[CH2+]C1=CCCCC1','C=C1[CH+]CCCC1'],[[((1,2),(0,1),-k)]])],
'c11-8-E37':[[S(f'[C+]({Ph})({Ph}){Ph}')]],
'c11-8-E37s':[[S(f'[C+]({Ph})({Ph}){Ph}',arr=[((1,2),(0,1),-k)],bl=22),'↔',S(f'C(=C1[CH+]C=CC=C1)({Ph}){Ph}',like=f'[C+]({Ph})({Ph}){Ph}',bl=22)],['↔',S(f'C(=C1C=C[CH+]C=C1)({Ph}){Ph}',like=f'[C+]({Ph})({Ph}){Ph}',bl=22),'↔ ortho form'],'and the same for the other two rings'],
'c11-8-E40':[[S('CC(=O)C(CC)C(C)C=CC','(i)',methyl=False),S('*C1CCCC=C1','(ii)',methyl=False,lab={0:(NO2['e'],NO2['w'])})]],
'c11-8-E42s':['(i) Chloroethene',res(['C=CCl','[CH2-]C=[Cl+]'],[[(2,(1,2),k),((0,1),0,k)]]),'(ii) Buta-1,3-diene',res(['C=CC=C','[CH2+]C=C[CH2-]','[CH2-]C=C[CH2+]'],[[((0,1),(1,2),k),((2,3),3,k)]]),'(iii) Propenal',res(['C=CC=O','[CH2+]C=C[O-]'],[[((0,1),(1,2),k),((2,3),3,k)]])],
'c11-8-E46s':[[S('O=S(=O)=O',bl=44),'↔',S('[O-][S+](=O)=O',bl=44),'↔',S('[O-][S+2]([O-])=O',bl=44)]],
'c11-8-E49s':['CH₃COO⁻: equivalent structures',res(['CC(=O)[O-]','CC([O-])=O'],[[(3,(1,3),-k),((1,2),2,-k)]]),'CH₃COOH: charge separation',res(['CC(=O)O','CC([O-])=[OH+]'],[[(3,(1,3),-k),((1,2),2,-k)]])],
'c11-8-E61s':[[H(allene())],'The two CH₂ groups lie in planes at right angles'],
'c11-8-E64s':['Fractional distillation of B and C',[H(fract())]],
'c11-8-E65s':['Bubble plate fractionating column',[H(plate())]],
'c11-9-N02':[[S('CC=C(C)C','(a)'),S('C=CC#CC','(b)')],[S('C=CC=C','(c)',methyl=False),S('C=CCCC1=CC=CC=C1','(d)')],[S('CC1=CC=CC=C1O','(e)'),S('CCCCCC(CC(C)C)CCCC','(f)',bl=25)],[S('CC=CCC=CC(CC)CC=C','(g)')]],
'c11-9-N09s':[[H(alk('H_3C','H','CH_2CH_2CH_3','H'),'cis-hex-2-ene')],[H(alk('H_3C','H','H','CH_2CH_2CH_3'),'trans-hex-2-ene')]],
'c11-9-N12':[[S('C=C1C=CCC=C1','(i)'),S('C1=CCC=C1','(ii)'),S(COT,'(iii)')]],
'c11-9-N17s':['Kekulé structure I',[S('CC1=C(C)C=CC=C1'),'→',S('CC(=O)C(C)=O'),'+ 2',S('O=CC=O')],'Kekulé structure II',[S('CC1=CC=CC=C1C'),'→ 2',S('CC(=O)C=O'),'+',S('O=CC=O')]],
'c11-9-E18':[[S('[CH+]1C=C1','A',bl=46),S(COT,'B')],[S(f'{Ph}C1=CC=CC=C1','C'),S('[CH-]1C=C1','D',bl=46)]],
'c11-9-E23s':['Newman projections',[H(newman(0),'staggered'),H(newman(1),'eclipsed')],'Sawhorse projections',[H(saw(0),'staggered'),H(saw(1),'eclipsed')]],
'c11-9-E37':[[S('C1=CC=CC=N1','A'),S('C1=CC=CCC=C1','B'),S('[CH-]1C=CC=C1','C'),S('[CH+]1C=CC=C1','D')],[S('[CH+]1C=CC=CC=C1','E'),S('[CH+]1C=C1','F',bl=46),S('C1C=CC=CC=CC=C1','G')]],
'c11-9-E38':[[S('C1=CC=CC2=CCC=CC12','A'),S('N1C=CC=C1','B'),S('C=C1C=CC(=C)CC1','C')],[S('C1=CC=CC2=C1C=CC=C2','D'),S('C1=CC=CC2=C1CCC=C2','E'),S('C1=CC=CC=CC=CC=CC=CC=C1','F',bl=22)]],
'c11-9-E44':[[S(COT)]],
}
if __name__=='__main__': render(FIG,'/home/claude/quiz/img/cbse',sys.argv[1:] or None)
