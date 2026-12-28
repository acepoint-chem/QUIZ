from fig import *
FF='font-family="DejaVu Sans,Arial"'; BL,RD='#00427a','#c0392b'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,sz=15,a='middle',col='#111',w=400):
    s=re.sub(r'_(\d+)',lambda m:f'<tspan dy="4" font-size="70%">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>',s)
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF}>{s}</text>'
def ln(a,b,c,d,col='#111',w=1.7): return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{w}"/>'
def svg(w,h,b): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'
def alk(a,b,c,d): # a top-left, b bottom-left, c top-right, d bottom-right
    s=tx(62,55,'C')+tx(108,55,'C')+ln(71,47,99,47)+ln(71,52,99,52)+ln(56,41,43,25)+ln(56,60,43,76)+ln(114,41,127,25)+ln(114,60,127,76)
    return svg(170,98,s+tx(48,18,a,a='end')+tx(48,91,b,a='end')+tx(122,18,c,a='start')+tx(122,91,d,a='start'))
def con(ch,nums,down={},x0=26,step=56,y=34,side=None): # condensed chain; blue = parent chain with its numbers in red
    b=''; n=len(ch)
    for i,g in enumerate(ch):
        x=x0+i*step; inp=nums[i] is not None; b+=tx(x,y,g,14,col=BL if inp else '#111',w=700 if inp else 400)
        if i<n-1: b+=ln(x+16 if g!='CH' else x+13,y-5,x+step-(16 if ch[i+1]!='CH' else 13),y-5,BL if inp and nums[i+1] is not None else '#111',2 if inp and nums[i+1] is not None else 1.5)
        if inp: b+=tx(x,y-18,str(nums[i]),13,col=RD)
    for i,(gs,ns) in down.items():
        x=x0+i*step; yy=y
        for g,m in zip(gs,ns):
            b+=ln(x,yy+6,x,yy+22,BL if m else '#111',2 if m else 1.5)+tx(x,yy+36,g,14,col=BL if m else '#111',w=700 if m else 400)
            if m: b+=tx(x-24,yy+36,str(m),13,col=RD)
            yy+=36
    return svg(x0*2+(n-1)*step,y+8+36*max([len(v[0]) for v in down.values()] or [0]),b)
def D(smi,label='',bl=30): # RDKit layout (keeps C–C≡C–C straight), drawn at once
    rdDepictor.SetPreferCoordGen(False); g=mol(smi,bl=bl); rdDepictor.SetPreferCoordGen(True); return H(g,label)
def ttb(): # tetra-tert-butylmethane, longest chain blue
    b=''; Y=150; X=[24,92,160,228,296]; B=dict(col=BL,w=700)
    for i in range(4): b+=ln(X[i]+(16 if i==0 else 9),Y-5,X[i+1]-(16 if i==3 else 9),Y-5,BL,2)
    for i,g in enumerate(['CH_3','C','C','C','CH_3']): b+=tx(X[i],Y,g,14,**B)+tx(X[i]+(0 if i in(0,4) else 13),Y-14,str(i+1),12,col=RD)
    for x in(92,228): b+=ln(x,Y-18,x,Y-34)+tx(x,Y-39,'CH_3',14)+ln(x,Y+5,x,Y+21)+tx(x,Y+35,'CH_3',14)
    for t in(-1,1):
        y=Y+t*74; b+=ln(160,Y+(5 if t>0 else -18),160,y+(-14 if t>0 else 5))+tx(160,y,'C',14)+ln(150,y-5,132,y-5)+tx(116,y,'CH_3',14)+ln(170,y-5,188,y-5)+tx(205,y,'CH_3',14)
        b+=ln(160,y+(5 if t>0 else -14),160,y+(21 if t>0 else -30))+tx(160,y+(35 if t>0 else -35),'CH_3',14)
    return svg(320,270,b)
def ar(t,t2=''): return H(f'<div style="font-size:13px;text-align:center;line-height:16px"><span>{t}</span><br><span style="font-size:22px;line-height:18px">→</span><br><span>{t2}</span></div>')
FIG={}
F=lambda n,r: FIG.__setitem__('c11-9-'+n,r)
F('S01s',[[S('CCCCCC','hexane')],[S('CC(C)CCC','2-methylpentane'),S('CCC(C)CC','3-methylpentane')],[S('CC(C)C(C)C','2,3-dimethylbutane'),S('CC(C)(C)CC','2,2-dimethylbutane')]])
al=['CCCCC{}','CC({})CCC','CCC({})CC','CC(C)CC{}','CCC(C)C{}','CC(C)({})CC','CC(C)C(C){}','CC(C)(C)C{}']
nm=['pentan-1-ol','pentan-2-ol','pentan-3-ol','3-methylbutan-1-ol','2-methylbutan-1-ol','2-methylbutan-2-ol','3-methylbutan-2-ol','2,2-dimethylpropan-1-ol']
def grp(i): # red star marks the open bond
    s=al[i].format('*'); k=[a.GetAtomicNum() for a in Chem.MolFromSmiles(s).GetAtoms()].index(0)
    return S(s,'–C<sub>5</sub>H<sub>11</sub> group',bl=25,lab={k:('–','–')},txt=[(k,-6,9,f'<tspan fill="{RD}" font-size="22" font-weight="700">*</tspan>')])
for part,rng in(('S02s',range(4)),('S02t',range(4,8))): F(part,[r for i in rng for r in(f'({["i","ii","iii","iv","v","vi","vii","viii"][i]})',[grp(i),'→',S(al[i].format('O'),nm[i],bl=25)])]+['Red star = open bond of the group'])
F('S03s',[[D('CC(C)(C)CC(C)(C)C','(i) 2,2,4,4-tetramethylpentane',bl=42)],[S('CCC(C)(C)CC','(ii) 3,3-dimethylpentane')],[H(ttb(),'(iii) 3,3-di-tert-butyl-2,2,4,4-tetramethylpentane')]])
F('S04s',[[S('CCC(C)C(C)(C)C(C)CC','(i) 3,4,4,5-tetramethylheptane',bl=34)],[S('CC(C)CCC(C)C','(ii) 2,5-dimethylhexane',bl=34)]])
F('S05s',['(i) Drawn from the name “2-ethylpentane”',[H(con(['CH_3','CH','CH_2','CH_2','CH_3'],[None,3,4,5,6],{1:(['CH_2','CH_3'],[2,1])}),'correct name: 3-methylhexane')],
 '(ii) Drawn from the name “5-ethyl-3-methylheptane”',[H(con(['CH_3','CH_2','CH','CH_2','CH','CH_2','CH_3'],[7,6,5,4,3,2,1],{2:(['CH_3'],[0]),4:(['C_2H_5'],[0])},x0=22,step=54),'correct name: 3-ethyl-5-methylheptane')],'Blue: longest chain. Red: correct numbers.'])
q7=['CC(C)C=CCC=CC(C)CC','C=CC=CC=CC=C','C=C(CCC)CCC','CCCCC(C)C=C(CC)CC(C)C']
F('S07',[[D(s,l,bl=36) if l=='(iv)' else S(s,l,bl=29,methyl=l!='(ii)')] for s,l in zip(q7,['(i)','(ii)','(iii)','(iv)'])])
F('S09s',[[S('C=CCCC','(a) pent-1-ene'),S('CC=CCC','(b) pent-2-ene')],[S('C=C(C)CC','(c) 2-methylbut-1-ene'),S('CC(C)=CC','(d) 2-methylbut-2-ene')],[S('CC(C)C=C','(e) 3-methylbut-1-ene')]])
E_='C_2H_5'; M='CH_3'
F('S10s',['(i) CHCl=CHCl',[H(alk('H','Cl','H','Cl'),'cis-1,2-dichloroethene'),H(alk('H','Cl','Cl','H'),'trans-1,2-dichloroethene')],'(ii) C<sub>2</sub>H<sub>5</sub>C(CH<sub>3</sub>)=C(CH<sub>3</sub>)C<sub>2</sub>H<sub>5</sub>',[H(alk(M,E_,M,E_),'cis-<br>3,4-dimethylhex-3-ene'),H(alk(M,E_,E_,M),'trans-<br>3,4-dimethylhex-3-ene')]])
F('S11s',['No cis–trans forms',[H(alk(M,M,'H',E_),'(i) two CH<sub>3</sub> on one carbon'),H(alk('H','H','Br','Br'),'(ii) two H and two Br')],'(iii) cis and trans forms',[H(alk('C_6H_5','H','CH_3','H'),'cis'),H(alk('C_6H_5','H','H','CH_3'),'trans')],'(iv) cis and trans forms',[H(alk(M,'H',M,'Cl'),'cis'),H(alk(M,'H','Cl',M),'trans')]])
F('S12s',['Hex-1-ene + HBr',[S('C=CCCCC')],'(i) no peroxide',[S('CC(Br)CCCC','2-bromohexane')],'(ii) with peroxide',[S('BrCCCCCC','1-bromohexane')]])
F('S13s',[[D('C#CCCCC','(a) hex-1-yne'),D('CC#CCCC','(b) hex-2-yne')],[D('CCC#CCC','(c) hex-3-yne'),D('C#CC(C)CC','(d) 3-methylpent-1-yne')],[D('C#CCC(C)C','(e) 4-methylpent-1-yne'),D('CC#CC(C)C','(f) 4-methylpent-2-yne')],[D('C#CC(C)(C)C','(g) 3,3-dimethylbut-1-yne')]])
fm=lambda s: H(f'<span style="font-size:16px;font-weight:600;color:{BL}">'+re.sub(r'(?<=[A-Za-z)])(\d+)',r'<sub>\1</sub>',s)+'</span>')
F('S14s',[[fm('CH3COOH'),ar('NaOH'),fm('CH3COONa')],[ar('soda lime','heat'),fm('CH4'),ar('Cl<sub>2</sub>','light'),fm('CH3Cl')],[ar('Na','dry ether'),fm('CH3–CH3'),ar('Cl<sub>2</sub>','light'),fm('CH3CH2Cl')],[ar('alc. KOH','heat'),fm('CH2=CH2'),ar('Br<sub>2</sub>'),fm('BrCH2CH2Br')],[ar('alc. KOH'),fm('CH2=CHBr'),ar('NaNH<sub>2</sub>'),fm('HC≡CH')],[ar('red-hot iron tube','873 K'),S('C1=CC=CC=C1','benzene')]])
