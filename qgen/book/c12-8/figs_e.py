from fig import *
FF='font-family="DejaVu Sans,Arial"'; RD='#c0392b'; BL='#00427a'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,sz=15,a='middle',col='#111',w=400,ex=''):
    s=re.sub(r'_(\d+)',lambda m:f'<tspan dy="4" font-size="70%">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>',s)
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF} {ex}>{s}</text>'
def ln(a,b,c,d,col='#111',w=1.7,ex=''): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}" {ex}/>'
def svg(w,h,b): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'
def head(x,y,an,col,n=8):
    p=''.join(f'L{x-n*math.cos(an+t):.1f},{y-n*math.sin(an+t):.1f}' for t in(.42,-.42)); return f'<path d="M{x:.1f},{y:.1f}{p}Z" fill="{col}"/>'
def cur(x1,y1,cx,cy,x2,y2): return f'<path d="M{x1},{y1}Q{cx},{cy} {x2},{y2}" fill="none" stroke="{RD}" stroke-width="1.8"/>'+head(x2,y2,math.atan2(y2-cy,x2-cx),RD)
def arw(x1,y,x2,col='#111'): return ln(x1,y,x2-5,y,col)+head(x2,y,0,col)
def eq(x1,y,x2): return ln(x1,y-3,x2-2,y-3)+ln(x2-9,y-8,x2-1,y-3)+ln(x1+2,y+3,x2,y+3)+ln(x1+1,y+3,x1+9,y+8)
def lp(x,y,v=False): return ''.join(f'<circle cx="{x+(0 if v else s)}" cy="{y+(s if v else 0)}" r="1.6" fill="{BL}"/>' for s in(-3,3))
def pl(x,y,s='+',c=RD): return tx(x,y,s,15,col=c,w=700)
def ar(t,t2=''): return H(f'<div style="font-size:14px;text-align:center;line-height:18px"><span>{t}</span><div style="line-height:0;margin:3px 0"><svg width="58" height="12" viewBox="0 0 58 12">{arw(2,6,56)}</svg></div><span>{t2}</span></div>')
L=lambda t: H(f'<div style="font-size:16px;font-weight:700;color:{BL}">{t}</div>')
FIG={}
F=lambda n,r: FIG.__setitem__('c12-8-'+n,r)
# <CHO> style tokens inside a SMILES = one atom with a printed group label
TK={'CHO':('CHO','OHC'),'COOH':('COOH','HOOC'),'NO2':('NO<sub>2</sub>','O<sub>2</sub>N'),'CH2OH':('CH<sub>2</sub>OH','HOCH<sub>2</sub>'),'CH2CHO':('CH<sub>2</sub>CHO','OHCCH<sub>2</sub>'),'CH2CH3':('CH<sub>2</sub>CH<sub>3</sub>','CH<sub>3</sub>CH<sub>2</sub>'),
 'OK':('O<sup>-</sup>K<sup>+</sup>','<sup>+</sup>K<sup>-</sup>O'),'COOK':('COO<sup>-</sup>K<sup>+</sup>','<sup>+</sup>K<sup>-</sup>OOC'),'ONa':('O<sup>-</sup>Na<sup>+</sup>','<sup>+</sup>Na<sup>-</sup>O'),'CHCl2':('CHCl<sub>2</sub>','Cl<sub>2</sub>HC')}
def G(smi,label='',**k):
    t=re.findall(r'<(\w+)>',smi); m=Chem.MolFromSmiles(re.sub(r'<\w+>','[At]',smi),sanitize=False)
    i=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='At']
    return S(re.sub(r'<\w+>','C',smi),label,lab={a:TK[x] for a,x in zip(i,t)},**k)
def B(top,o='',m='',p=''):
    g=lambda s:f'({s})' if s else ''
    return f'{top}C1=C{g(o)}C{g(m)}=C{g(p)}C=C1'
Ph='C1=CC=CC=C1'
F('E04',[[S('O=C(O'+Ph+')'+Ph.replace('1','2'))]])
F('E06',[[G('CC1(<CHO>)CCCCC1','P'),G(B('<CHO>'),'Q')],[L('R: HCHO'),L('S: CH<sub>3</sub>CHO')]])
b_=24
F('E07',[[L('P'),G(B('<OK>',p='<CHO>'),bl=b_)],[L('Q'),G(B('<COOK>'),bl=b_),'+',G(B('<CH2OH>'),bl=b_)],[L('R'),G(B('<COOK>',p='<OK>'),bl=b_),'+',G(B('<OK>',p='<OK>'),bl=b_)],[L('S'),G(B('<COOK>'),bl=b_),'+',G(B('<OK>'),bl=b_)]])
F('E13',[[G('C<CHO>','P'),G(B('<CHO>'),'Q')],[S('CC(C)=O','R'),G('CC(C)(C)<CHO>','S')]])
# tetrahedral intermediates
def tet(l,r):
    o=tx(75,20,'Nu')+ln(75,26,75,62)+ln(75,62,107,62)+tx(116,67,'O')+pl(129,58,'–')
    for i in range(6): t=i/6; x,y=70-26*t,60-9*t; h=1.2+3.2*t; o+=ln(x+.3*h,y-h,x-.3*h,y+h,w=1.5)
    o+=tx(34,52,l,16,ex='font-style="italic"')+'<path d="M75,62L60,88L51,82Z" fill="#111"/>'+tx(46,100,r,16,ex='font-style="italic"')
    return svg(145,108,o)
def flat(l,r):
    o=ln(40,30,104,86)+ln(40,86,104,30)+tx(30,32,l,16,ex='font-style="italic"')+tx(30,97,r,16,ex='font-style="italic"')+tx(118,32,'Nu')+tx(114,97,'O')+pl(127,88,'–')
    return svg(145,108,o)
def co():
    I='font-style="italic"'
    return svg(130,84,tx(24,24,'a',16,ex=I)+tx(24,76,'b',16,ex=I)+ln(33,24,60,45)+ln(33,68,60,45)+ln(60,42,92,42)+ln(60,48,92,48)+tx(102,51,'O'))
F('E18',['Carbonyl compound (A)',[H(co())],'Drawings of the intermediate',[H(tet('a','b'),'P'),H(tet('b','a'),'Q')],[H(flat('a','b'),'R'),H(flat('b','a'),'S')]])
F('E21',[[G('<CHO>C=C'+Ph,'(a)'),G('<CHO>C1CCCCC1','(b)')],[G('CCC(=O)C<CHO>','(c)')],[G('CC=C<CHO>','(d)')]])
F('E22s',[[G('CCC(=O)'+Ph.replace('CC=C1','C(<NO2>)C=C1') if 0 else 'CCC(=O)C1=CC=C(<NO2>)C=C1','(a) 4-nitropropiophenone')],[G('OC1CCCC1<CHO>','(b)'),G(B('<CH2CHO>'),'(c)')]])
F('E23',[[G('<CHO><CHO>','(a)')],[G(B('<CHO>',p='<CHO>'),'(b)'),G(B('Br',m='<CHO>'),'(c)')]])
F('E24s',[[S(B('C'),'toluene'),ar('2Cl<sub>2</sub>','sunlight'),G(B('<CHCl2>'),'benzal chloride')],[ar('H<sub>2</sub>O','373 K'),G(B('<CHO>'),'benzaldehyde')]])
F('E25s',[[S(Ph,'benzene'),'+',S('ClC(=O)'+Ph,'benzoyl chloride')],[ar('anhydrous','AlCl<sub>3</sub>'),S('O=C('+Ph+')'+Ph.replace('1','2'),'benzophenone')]])
KET=S('CC(C)C(=O)CC(C)C','2,5-dimethylhexan-3-one',txt=[(1,-4,-10,'2'),(3,-4,21,'3'),(5,-4,21,'4')],bl=36)
F('E26s',[[KET],'Bond C-2 to C-3 breaks',[S('CC(C)=O','propan-2-one'),'+',G('CC(C)C<COOH>','3-methylbutanoic acid')],'Bond C-3 to C-4 breaks',[G('CC(C)<COOH>','2-methylpropanoic acid<br>(from both parts)')]])
def four():
    o=tx(18,55,'CH_3')+tx(72,55,'CH')+tx(120,55,'CH')+tx(163,55,'C')+tx(207,55,'CHO')
    for a,b in((35,59),(84,107),(132,154),(172,188)): o+=ln(a,50,b,50)
    for x,y,t in((68,1,'CH_3'),(115,0,'OH'),(163,0,'CH_3'),(163,1,'CH_3')): o+=(ln(x,60,x,74)+tx(x+5,90,t)) if y else (ln(x,40,x,27)+tx(x+5,21,t))
    return svg(226,98,o)
F('E28s',['Cross products',[G('CCC(O)C(C)(C)<CHO>','1. 3-hydroxy-2,2-<br>dimethylpentanal'),G('CC(C)C=C(C)<CHO>','2. 2,4-dimethyl-<br>pent-2-enal')],'Self products',[G('CCC=C(C)<CHO>','3. 2-methyl-<br>pent-2-enal'),H(four(),'4. 3-hydroxy-2,2,4-<br>trimethylpentanal')]])
# R-C(=O)-O type drawings: up/dn = (double bond?, charge, H?, lone pairs)
def acid(u,d,arrows=''):
    o=tx(16,65,'R')+ln(26,60,46,60)+tx(56,65,'C')
    def bond(x1,y1,x2,y2,two):
        a=math.atan2(y2-y1,x2-x1); nx,ny=-math.sin(a)*2.7,math.cos(a)*2.7
        return ln(x1+nx,y1+ny,x2+nx,y2+ny)+ln(x1-nx,y1-ny,x2-nx,y2-ny) if two else ln(x1,y1,x2,y2)
    o+=bond(63,51,79,33,u[0])+tx(88,30,'O')+bond(64,69,79,85,d[0])+tx(89,98,'O')
    if u[1]: o+=pl(101,20,u[1])
    if d[1]: o+=pl(98,82,d[1])
    if d[2]: o+=ln(98,93,113,93)+tx(122,98,'H')
    return svg(135,112,o+arrows)
F('E32s',[[H(acid((1,'',0),(0,'',1),lp(89,106)+cur(84,107,58,108,66,84)+cur(76,45,102,52,97,34)),'I'),'↔',H(acid((0,'–',0),(1,'+',1)),'II')],'The C=O carbon is less positive because<br>the OH oxygen shares its lone pair'])
F('E34s',['Carboxylate ion: two equal forms',[H(acid((1,'',0),(0,'–',0)).replace('x="98.0" y="82.0"','x="102.0" y="90.0"')),'↔',H(acid((0,'–',0),(1,'',0)))],'The negative charge is shared by two O atoms'])
F('E33s',[[L('CH<sub>3</sub>Br'),ar('Mg','dry ether'),H('<div style="font-size:17px;font-weight:700;color:'+BL+'">CH<sub>3</sub>MgBr</div>')],'A = methylmagnesium bromide',[ar('(1) CO<sub>2</sub>','(2) H<sub>2</sub>O'),S('CC(=O)O','B = ethanoic acid')],[ar('CH<sub>3</sub>OH, H<sup>+</sup>','heat'),S('CC(=O)OC','C = methyl ethanoate')]])
F('E35s',[[S('CC(C)(C)O','A = 2-methylpropan-2-ol')],[G('CC(C)(C)<ONa>','B = sodium tert-butoxide')],[S('CC(C)(C)OC','C = 2-methoxy-2-methylpropane')]])
F('E36s',[[S(Ph,'benzene'),ar('CH<sub>3</sub>COCl','AlCl<sub>3</sub>'),S('CC(=O)'+Ph,'acetophenone')],[ar('Zn–Hg','conc. HCl'),G(B('<CH2CH3>'),'ethylbenzene')]])
F('E47s',[[S('CC=C(C)C','A = 2-methylbut-2-ene'),ar('(1) O<sub>3</sub>','(2) Zn, H<sub>2</sub>O')],[G('C<CHO>','B = ethanal'),'+',S('CC(C)=O','C = propanone')]])
F('E48s',[[S('CC(=O)'+Ph,'A = acetophenone'),ar('2,4-DNP'),G('CC(=NNC1=C(<NO2>)C=C(<NO2>)C=C1)C2=CC=CC=C2','2,4-dinitrophenylhydrazone',bl=26)],['A',ar('(1) I<sub>2</sub>, NaOH','(2) H<sup>+</sup>'),L('CHI<sub>3</sub> (B)'),'+',G(B('<COOH>'),'C')],['A',ar('KMnO<sub>4</sub>, H<sup>+</sup>','heat'),G(B('<COOH>'),'C = benzoic acid')]])
def hcn():
    M='<tspan dy="-5" font-size="80%">–</tspan>'
    o=tx(4,18,'Step 1 (slow): CN'+M+'<tspan dy="4"> attacks the carbon</tspan>',a='start',col=BL,w=600)
    y=80
    o+=tx(16,y+5,'NC')+lp(32,y,True)+pl(31,y-10,'–')
    o+=tx(88,y+5,'C')+ln(97,y-3,117,y-3)+ln(97,y+3,117,y+3)+tx(127,y+5,'O')+ln(84,y-9,72,y-25)+tx(66,y-29,'C_2H_5')+ln(84,y+10,74,y+24)+tx(68,y+37,'H')
    o+=cur(37,y,56,y-14,79,y-1)+cur(107,y-8,118,y-30,128,y-11)
    o+=eq(150,y,180)
    def ad(x,end): 
        q=tx(x,y+5,'C')+ln(x,y-10,x,y-24)+tx(x+6,y-29,'CN')+ln(x-9,y,x-24,y)+tx(x-48,y+5,'C_2H_5')+ln(x,y+9,x,y+23)+tx(x,y+37,'H')+ln(x+9,y,x+24,y)
        return q+tx(x+25,y+5,end,a='start')
    o+=ad(262,'O'+M)
    y=205
    o+=tx(4,143,'Step 2 (fast): the ion takes H'.rstrip()+'<tspan dy="-5" font-size="75%">+</tspan><tspan dy="5"> from HCN</tspan>',a='start',col=BL,w=600)
    o+=ad(80,'O'+M)+tx(163,y+5,'+ HCN')
    y=290
    o+=eq(4,y,34)+ad(110,'OH')+tx(170,y+5,'+ CN'+M,a='start')
    o+=tx(110,y+58,'cyanohydrin',14,w=600)
    return svg(350,352,o)
F('E49s',[[H(hcn())]])
F('E50s',['With NaHSO<sub>3</sub>',[G('C<CHO>','ethanal (A)'),ar('NaHSO<sub>3</sub>'),S('CC(O)S','white solid',lab={3:('SO<sub>3</sub>Na','NaO<sub>3</sub>S')})],[S('CC(C)=O','propanone (B)'),ar('NaHSO<sub>3</sub>'),S('CC(C)(O)S','white solid',lab={4:('SO<sub>3</sub>Na','NaO<sub>3</sub>S')})]])
