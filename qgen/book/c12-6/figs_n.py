from fig import *
FF='font-family="DejaVu Sans,Arial"'; RD='#c0392b'; BL='#00427a'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,sz=15,a='middle',col='#111',w=400):
    s=re.sub(r'_(\d+)',lambda m:f'<tspan dy="4" font-size="70%">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>',s)
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF}>{s}</text>'
def ln(a,b,c,d,col='#111',w=1.7): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}"/>'
def svg(w,h,b): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'
def wedge(x1,y1,x2,y2,hw=4.5):
    L=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/L*hw,(x2-x1)/L*hw
    return f'<path d="M{x1},{y1}L{x2+nx:.1f},{y2+ny:.1f}L{x2-nx:.1f},{y2-ny:.1f}Z" fill="#111"/>'
def dash(x1,y1,x2,y2,hw=4.5,n=7):
    L=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/L*hw,(x2-x1)/L*hw; o=''
    for i in range(1,n+1):
        t=i/n; x,y=x1+(x2-x1)*t,y1+(y2-y1)*t; o+=ln(x+nx*t,y+ny*t,x-nx*t,y-ny*t,w=1.5)
    return o
FIG={}
F=lambda n,r: FIG.__setitem__('c12-6-'+n,r)
F('S01s',[[S('CCCCCBr','(i) 1-bromopentane, 1°')],[S('CCCC(Br)C','(ii) 2-bromopentane, 2°'),S('CCC(Br)CC','(iii) 3-bromopentane, 2°')],
 [S('CC(C)CCBr','(iv) 1-bromo-<br>3-methylbutane, 1°'),S('CC(C)C(C)Br','(v) 2-bromo-<br>3-methylbutane, 2°')],
 [S('CC(C)(Br)CC','(vi) 2-bromo-<br>2-methylbutane, 3°'),S('CCC(C)CBr','(vii) 1-bromo-<br>2-methylbutane, 1°')],[S('CC(C)(C)CBr','(viii) 1-bromo-2,2-dimethylpropane, 1°')]])
# bromoalkenes: a top-left, b top-right, r = group below the CHBr carbon
def ba(a,b,r):
    s=ln(66,48,102,48)+ln(66,53,102,53)+ln(66,50,54,30)+ln(66,50,54,70)+ln(102,50,114,30)+ln(102,50,122,82)
    s+=tx(50,25,a)+tx(49,84,'H')+tx(118,25,b,a='start' if b!='H' else 'middle')
    return svg(178,132,s+ln(122,82,134,64)+tx(139,60,'H')+ln(122,82,144,82)+tx(158,87,'Br')+ln(122,82,111,102)+(tx(114,119,r,a='end') if r!='H' else tx(106,119,r)))
M='CH_3'; M2='H_3C'
F('S02',[[H(ba(M2,'H',M2),'(i)'),H(ba('H',M,M2),'(ii)')],[H(ba(M2,M,M2),'(iii)'),H(ba(M2,M,'H'),'(iv)')],[H(ba(M2,'H','H'),'(v)'),H(ba('H',M,'H'),'(vi)')]])
F('S03s',['2-Methylbutane',[S('CC(C)CC')],'Four monochloro products',[S('CC(C)CCCl','(i) 1-chloro-<br>3-methylbutane'),S('CC(C)C(C)Cl','(ii) 2-chloro-<br>3-methylbutane')],[S('CC(C)(Cl)CC','(iii) 2-chloro-<br>2-methylbutane'),S('CCC(C)CCl','(iv) 1-chloro-<br>2-methylbutane')]])
def ar(t,t2=''): return H(f'<div style="font-size:14px;text-align:center;line-height:17px"><span>{t}</span><br><span style="font-size:24px;line-height:18px">→</span><br><span>{t2}</span></div>')
F('S04s',['(i)',[S('C=CC1=CC=CC=C1'),ar('HBr'),S('CC(Br)C1=CC=CC=C1','1-bromo-1-phenylethane')],'(ii)',[S('CCC=C'),ar('HCl'),S('CCC(C)Cl','2-chlorobutane')],'(iii)',[S('C=CCC1=CC=CC=C1',bl=27),ar('HBr','peroxide'),S('BrCCCC1=CC=CC=C1','1-bromo-3-phenylpropane',bl=27)]])
F('S06',['Pair 1',[S('C1CCCCC1CCl'),'and',S('C1CCCCC1Cl')],'Pair 2',[S('CCCCI',methyl=False),'and',S('CCCCCl',methyl=False)]])
Ph='C1=CC=CC=C1'
F('S07s',['(i) Bromobutanes',[S('CCCCBr','1: 1°',bl=25),S('CC(C)CBr','2: 1°, branch on next C',bl=25)],[S('CCC(C)Br','3: 2°',bl=25),S('CC(C)(C)Br','4: 3°',bl=25)],
 '(ii) Benzylic bromides',[S('BrC'+Ph,'1: 1°, one phenyl',bl=25),S('CC(Br)'+Ph,'2: 2°, one phenyl',bl=25)],[S('BrC(C2=CC=CC=C2)'+Ph,'3: 2°, two phenyls',bl=25),S('CC(Br)(C2=CC=CC=C2)'+Ph,'4: 3°, two phenyls',bl=25)],'From 1 to 4: S<sub>N</sub>1 gets faster, S<sub>N</sub>2 gets slower'])
def tet(r,): # H up, CH3 dashed left, Br wedge lower left, r lower right
    return svg(150,120,ln(75,62,75,28)+tx(75,22,'H')+dash(75,62,46,56)+tx(28,61,'H_3C')+wedge(75,62,52,86)+tx(41,101,'Br')+ln(75,62,102,82)+tx(114,97,r))
c2=svg(170,125,wedge(58,60,46,32)+tx(40,26,'HO')+dash(58,60,78,38)+tx(86,34,'H')+ln(58,60,36,80)+tx(24,95,'H_3C')+ln(58,60,84,86)+ln(84,86,110,60)+ln(110,60,130,80)+tx(146,95,'CH_3'))
d3=svg(170,125,tx(20,60,'H_3C')+ln(38,48,58,30)+ln(58,30,84,56)+ln(84,56,110,30)+ln(110,30,130,48)+tx(149,60,'CH_3')+wedge(84,56,66,82)+tx(58,97,'H')+dash(84,56,102,82)+tx(114,97,'OH'))
F('S08',['Pair 1',[H(tet('OH'),'A'),H(tet('Br'),'B')],'Pair 2',[H(c2,'C'),H(d3,'D')],'Pair 3',[S('CC(Br)CC','E'),S('CCCCBr','F')]])
def ion(e,plus,dbl,cl=False): # chlorobenzene + E at carbon e (1-6); plus = carbon with +, cl = C=Cl(+) form
    cx,cy,R=60,92,30; V={i+1:(cx+R*math.sin(math.radians(60*i)),cy-R*math.cos(math.radians(60*i))) for i in range(6)}; o=''
    for i in range(1,7):
        j=i%6+1; o+=ln(*V[i],*V[j])
        if (i,j) in dbl:
            f=lambda p:(p[0]+(cx-p[0])*.18,p[1]+(cy-p[1])*.18); (a,b_),(c_,d)=f(V[i]),f(V[j]); k=.1; o+=ln(a+(c_-a)*k,b_+(d-b_)*k,c_-(c_-a)*k,d-(d-b_)*k)
    x,y=V[1]
    if cl: o+=ln(x-2.5,y,x-2.5,y-22)+ln(x+2.5,y,x+2.5,y-22)
    else: o+=ln(x,y,x,y-22)
    ty=y-27; o+=tx(x,ty,'Cl',15,col=BL,w=700)
    dt=lambda X,Y:f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="1.5" fill="{BL}"/>'
    for s in(-1,1): o+=dt(x+s*13,ty-8)+dt(x+s*13,ty-2)
    if cl: o+=tx(x+23,ty-8,'+',16,col=RD,w=700)
    else: o+=dt(x-3,ty-15)+dt(x+3,ty-15)
    a=math.radians(60*(e-1)); 
    for t,g in((-.5,'H'),(.5,'E')):
        X,Y=V[e]; dx,dy=math.sin(a+t),-math.cos(a+t); o+=ln(X,Y,X+dx*15,Y+dy*15)+tx(X+dx*24,Y+dy*24+5,g,14,w=700 if g=='E' else 400)
    if plus:
        X,Y=V[plus]; q=.5 if plus==1 else -.42
        PX,PY=(X+(cx-X)*.42,Y+(cy-Y)*.42) if plus==1 else (X+(cx-X)*q,Y+(cy-Y)*q)
        o+=f'<circle cx="{PX:.1f}" cy="{PY:.1f}" r="6.5" fill="#fff" stroke="{RD}" stroke-width="1.3"/>'+ln(PX-3.8,PY,PX+3.8,PY,RD,1.6)+ln(PX,PY-3.8,PX,PY+3.8,RD,1.6)
    h=158 if e==4 else 136; k=.88 if e==3 else 1
    return svg(125,h,o).replace(f'width="125" height="{h}"',f'width="{125*k:.0f}" height="{h*k:.0f}"',1)
o_=[(3,4),(5,6)]; p_=[(2,3),(5,6)]
F('S09s',['Attack at ortho: Cl can help',[H(ion(2,1,o_)),'↔',H(ion(2,None,o_,True))],'Attack at para: Cl can help',[H(ion(4,1,p_)),'↔',H(ion(4,None,p_,True))],
 'Attack at meta: + never on the C–Cl carbon',[H(ion(3,2,[(4,5),(6,1)])),H(ion(3,4,[(1,2),(5,6)])),H(ion(3,6,[(1,2),(4,5)]))]])
