from fig import *
FF='font-family="DejaVu Sans,Arial"'; RD='#c0392b'; BL='#00427a'
def H(s,label=''): return ('h',s,label)
def fmt(s):
    s=re.sub(r'_(\d+)',lambda m:f'<tspan dy="4" font-size="70%">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>',s)
    return re.sub(r'\^([+–])',lambda m:f'<tspan dy="-6" font-size="80%">{m[1]}</tspan><tspan dy="6">\u200b</tspan>',s)
def tx(x,y,s,sz=15,a='middle',col='#111',w=400): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF}>{fmt(s)}</text>'
def tw(s): # width of a label
    n=0
    for m in re.finditer(r'[_^](.)|(.)',s): n+=7.5 if m[1] else {'I':5,'C':10.5,'N':11.5,'O':12,'H':11.5}.get(m[2],10)
    return n
def ln(a,b,c,d,col='#111',w=1.7): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}"/>'
def ar(t,t2='',w=58): return H(f'<div style="font-size:14px;text-align:center;line-height:18px"><span>{t}</span><div style="line-height:0;margin:3px 0"><svg width="{w}" height="12" viewBox="0 0 {w} 12">{ln(2,6,w-7,6)}<path d="M{w-2},6L{w-10},2.6L{w-10},9.4Z" fill="#111"/></svg></div><span>{t2}</span></div>')
# ring: sub = {position 1-6 clockwise from the top: label, attached atom first}; dbl = double bonds by first position; sp3 = {pos:(label,label)}
def rg(sub={},label='',dbl=(1,3,5),sp3={},plus=(),exo=(),R=23):
    o='';X=[-R*.87-2,R*.87+2];Y=[-R-2,R+2]
    V={i+1:(R*math.sin(math.radians(60*i)),-R*math.cos(math.radians(60*i))) for i in range(6)}
    for i in V:
        p,q=V[i],V[i%6+1]; o+=ln(*p,*q)
        if i in dbl:
            f=lambda z:(z[0]*.79,z[1]*.79); a,b=f(p),f(q); k=.1; o+=ln(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,b[0]-(b[0]-a[0])*k,b[1]-(b[1]-a[1])*k)
    def bond(i,t,ang,L=14,two=False):
        nonlocal o
        x,y=V[i]; u,v=math.sin(ang),-math.cos(ang); 
        for d in((-2.4,2.4) if two else (0,)): o+=ln(x+v*d,y-u*d,x+u*L+v*d,y+v*L-u*d)
        ex,ey=x+u*(L+3),y+v*(L+3); W=tw(t)
        if abs(u)<.3:
            f=tw(t[0])/2; tx0=ex-f; o+=tx(tx0,ey if v<0 else ey+12,t,a='start'); X.extend((tx0,tx0+W)); Y.extend((ey-13,ey+17))
        elif u>0: o+=tx(ex,ey+5+(2 if v>.3 else -2 if v<-.3 else 0),t,a='start'); X.append(ex+W); Y.extend((ey-13,ey+12))
        else:
            t={'NO_2':'O_2N','CH_3':'H_3C','NH_2':'H_2N'}.get(t,t); o+=tx(ex,ey+5+(2 if v>.3 else -2 if v<-.3 else 0),t,a='end'); X.append(ex-W); Y.extend((ey-13,ey+12))
    for i,t in sub.items(): bond(i,t,math.radians(60*(i-1)),two=i in exo)
    for i,(a,b) in sp3.items(): bond(i,a,math.radians(60*(i-1)-32),17); bond(i,b,math.radians(60*(i-1)+32),17)
    for i in plus: x,y=V[i]; o+=tx(x*1.42,y*1.42+5,'+',16,col=RD,w=700); X.append(x*1.42+(8 if x>0 else -8)); Y.append(y*1.42+8)
    x0,x1,y0,y1=min(X)-2,max(X)+2,min(Y),max(Y)
    return H(f'<svg width="{x1-x0:.0f}" height="{y1-y0:.0f}" viewBox="{x0:.1f} {y0:.1f} {x1-x0:.1f} {y1-y0:.1f}">{o}</svg>',label)
T=lambda t,l='': H(f'<div style="font-size:16px">{t}</div>',l)
L=lambda t: H(f'<div style="font-size:16px;font-weight:700;color:{BL}">{t}</div>')
Q=lambda t: H(f'<div style="font-size:19px;font-weight:700;color:{RD}">{t}</div>')
FIG={}
F=lambda n,r: FIG.__setitem__('c12-9-'+n,r)
D='N_2^+Cl^–'; AC='NHCOCH_3'; N0='NaNO<sub>2</sub> + HCl'; K0='273–278 K'; Cy=()
AA=('(CH<sub>3</sub>CO)<sub>2</sub>O','pyridine'); NIT=('conc. HNO<sub>3</sub> +','conc. H<sub>2</sub>SO<sub>4</sub>'); HY=('H<sub>2</sub>O, H<sup>+</sup>',''); BA=('Br<sub>2</sub>','CH<sub>3</sub>COOH'); HP=('H<sub>3</sub>PO<sub>2</sub>','H<sub>2</sub>O')
PIP='C1CCNCC1'

F('E04',[[rg({1:'NH_2'},'P'),S(PIP,'Q')],[rg({1:'NH_2'},'R',Cy),T('CH<sub>3</sub>–NH<sub>2</sub>','S')]])
F('E13',[[rg({1:'NH_2'},'I'),rg({1:'NH_2',4:'NO_2'},'II'),rg({1:'NH_2',4:'CH_3'},'III')]])
F('E18',[[T('CH<sub>3</sub>–NH<sub>2</sub>','P'),S('CNC','Q')],[S('CN(C)C','R'),rg({1:'NH_2'},'S')]])
F('E23',[[rg({1:'NH_2'},'P'),rg({1:'NH_2'},'Q',Cy)],[rg({1:'OH'},'R'),rg({1:'OH'},'S',Cy)]])
F('E24',[[rg({1:'NH_2'},'P'),T('NH<sub>3</sub>','Q')],[S('C1=CNC=C1','R'),S('C1CCNC1','S')]])
F('E32',['Reaction',[rg({1:AC}),ar(*BA),Q('?')],'Structures',[rg({1:AC,4:'Br'},'P'),rg({1:AC,2:'Br'},'Q')],[rg({1:AC,3:'Br'},'R'),rg({1:AC,2:'Br',4:'Br',6:'Br'},'S')]])
F('E33',[[rg({1:'NH_2^+'},'P',(3,5),{2:('H','Br')},exo=(1,)),rg({1:'NH_2'},'Q',(4,6),{2:('H','Br')},plus=(3,))],[rg({1:'NH_2^+'},'R',(2,5),{4:('Br','H')},exo=(1,)),rg({1:'NH_2'},'S',(4,6),{3:('H','Br')},plus=(2,))]])
F('E35',[[L('P'),S('CCCl'),T('+ 2NH<sub>3</sub>'),ar('')],[S('CCN'),T('+ NH<sub>4</sub>Cl')],[L('Q'),S('CC(C)(C)Cl'),ar('aq. KOH'),S('C=C(C)C')],[L('R'),rg({2:'Cl'},'',Cy),ar('alc. KOH'),rg({},'',(2,))],[L('S'),S('CCCN'),ar('HNO<sub>2</sub>','0 °C'),S('CC(C)(C)O')]])
F('E42',[[rg({1:'CH_3',3:'NO_2',4:'NH_2'}),ar('(i) '+N0+', '+K0,'(ii) H<sub>3</sub>PO<sub>2</sub>, H<sub>2</sub>O',90),Q('A')]])
MN=lambda l:rg({1:'CH_3',3:'NO_2'},l)
F('E42s',[[rg({1:'CH_3',3:'NO_2',4:'NH_2'}),ar(N0,K0),rg({1:'CH_3',3:'NO_2',4:D},'diazonium salt')],[ar(*HP),MN('A: 3-nitrotoluene<br>(m-nitrotoluene)')]])
F('E45s',['The lone pair of N is shared with C=O',[S('CC(=O)NC1=CC=CC=C1'),'↔',S('CC([O-])=[NH+]C1=CC=CC=C1')]])
F('E49s',[[rg({1:'NH_2'},'aniline'),ar('Br<sub>2</sub>','in CS<sub>2</sub>')],[rg({1:'NH_2',4:'Br'},'4-bromoaniline'),'+',rg({1:'NH_2',2:'Br'},'2-bromoaniline')]])
F('E51s',[[S('C=CCN','prop-2-en-1-amine (allyl amine)')]])
F('E52',[[rg({1:'N(CH_3)_2'})]])
F('E53s',[[S('CCNC','Z: N-methylethanamine'),'+',T('C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl')],[ar(''),S('CCN(C)S(=O)(=O)C1=CC=CC=C1','N-ethyl-N-methylbenzenesulphonamide<br>(no H on N)')]])
AZ=lambda y='',l='':S(f'OC1=CC=C(N=NC2=CC=C{y}C=C2)C=C1',l)
F('E55',[[rg({1:'OH'}),'+',rg({1:D}),ar('OH<sup>–</sup>'),Q('?')]])
F('E55s',[[rg({1:'OH'},'phenol'),'+',rg({1:D},'benzenediazonium<br>chloride')],[ar('OH<sup>–</sup>'),AZ(l='p-hydroxyazobenzene (orange dye)')]])
F('E56s',[[rg({1:'NH_2'},'aniline'),'+',T('HCl'),ar(''),rg({1:'NH_3^+Cl^–'},'anilinium chloride<br>(soluble in water)')]])
CA=S('NC(=O)C1CCCCC1')
F('E57',[[CA,ar('?'),S('CNC1CCCCC1')]])
F('E57s',[[CA,ar('Br<sub>2</sub>','KOH'),rg({1:'NH_2'},'',Cy)],[ar('CHCl<sub>3</sub>','alc. KOH, heat'),rg({1:'NC'},'isocyanide',Cy),ar('H<sub>2</sub>','Pd')],[S('CNC1CCCCC1','N-methylcyclohexanamine')]])
F('E58',[[S('O=C1CCCCC1CCCl'),ar('KCN')],[Q('A'),ar('H<sub>2</sub> / Pd'),Q('B')]])
F('E58s',[[S('O=C1CCCCC1CCC#N','A: 3-(2-oxocyclohexyl)propanenitrile')],[S('O=C1CCCCC1CCCN','B: 2-(3-aminopropyl)cyclohexan-1-one')]])
F('E59s',['(i) Toluene to p-toluidine',[rg({1:'CH_3'}),ar(*NIT),rg({1:'CH_3',4:'NO_2'}),ar('Fe','HCl'),rg({1:'CH_3',4:'NH_2'},'p-toluidine')],'(ii) Diazonium salt to p-toluic acid',[rg({1:'CH_3',4:D}),ar('CuCN','KCN'),rg({1:'CH_3',4:'CN'})],[ar(*HY),rg({1:'CH_3',4:'COOH'},'p-toluic acid')]])
F('E60s',['(i) Nitrobenzene to acetanilide',[rg({1:'NO_2'}),ar('Sn','HCl'),rg({1:'NH_2'})],[ar(*AA),rg({1:AC},'acetanilide')],'(ii) Acetanilide to p-nitroaniline',[rg({1:AC}),ar(*NIT),rg({1:AC,4:'NO_2'})],[ar(*HY),rg({1:'NH_2',4:'NO_2'},'p-nitroaniline')]])
F('E61s',[[rg({1:D,4:'NO_2'},'reacts first'),'+',rg({1:'OH'})],[ar('OH<sup>–</sup>'),S('OC1=CC=C(N=NC2=CC=C(N)C=C2)C=C1','4-hydroxy-4′-nitroazobenzene',lab={11:('NO<sub>2</sub>','O<sub>2</sub>N')})]])
Br3={1:'NO_2',3:'Br',4:'Br',5:'Br'}
F('E62',[[rg({1:'NO_2',4:'NH_2'},'p-nitroaniline'),ar('?'),rg(Br3,'3,4,5-tribromo-<br>nitrobenzene')]])
DB=lambda t:rg({1:'NO_2',3:'Br',4:t,5:'Br'})
F('E62s',[[rg({1:'NO_2',4:'NH_2'}),ar(*BA),DB('NH_2')],[ar(N0,K0),DB(D)],[ar('CuBr','HBr'),rg(Br3,'3,4,5-tribromonitrobenzene')]])
F('E63',[[rg(),ar('?'),rg({1:'NO_2',4:'NH_2'},'p-nitroaniline')]])
F('E63s',[[rg(),ar(*NIT),rg({1:'NO_2'}),ar('Sn','HCl'),rg({1:'NH_2'})],[ar(*AA),rg({1:AC}),ar(*NIT)],[rg({1:AC,4:'NO_2'}),ar(*HY),rg({1:'NH_2',4:'NO_2'},'p-nitroaniline')]])
F('E64',[[rg({1:'NH_2'},'aniline'),ar('?'),rg({1:'NO_2',3:'Br'},'m-bromo-<br>nitrobenzene')]])
F('E64s',[[rg({1:'NH_2'}),ar(N0,K0),rg({1:D}),ar('HBF<sub>4</sub>')],[rg({1:'N_2^+BF_4^–'}),ar('NaNO<sub>2</sub>','Cu, heat'),rg({1:'NO_2'})],[ar('Br<sub>2</sub>','FeBr<sub>3</sub>, heat'),rg({1:'NO_2',3:'Br'},'m-bromonitrobenzene')]])
F('E65',['(i)',[rg({1:'NH_2'}),ar('?'),rg({1:'NO_2',3:'Br',5:'Br'})],'(ii)',[rg({1:'NH_2'}),ar('?'),DB('I')]])
F('E65s',['Common steps',[rg({1:'NH_2'}),ar(*AA),rg({1:AC}),ar(*NIT)],[rg({1:AC,4:'NO_2'}),ar(*HY),rg({1:'NH_2',4:'NO_2'})],[ar(*BA),DB('NH_2'),ar(N0,K0),DB(D)],'(i) Last step',[L('salt'),ar(*HP),rg({1:'NO_2',3:'Br',5:'Br'})],'(ii) Last step',[L('salt'),ar('KI','warm'),DB('I')]])
F('E75s',[[S('CC=CC','A: but-2-ene'),ar('HCl'),S('CCC(C)Cl','B: 2-chlorobutane')],[ar('NH<sub>3</sub>'),S('CCC(C)N','C: butan-2-amine')],[ar(N0,'H<sub>2</sub>O'),S('CCC(C)O','D: butan-2-ol',txt=[(2,-5,24,f'<tspan fill="{RD}" font-size="22" font-weight="700">*</tspan>')])],'* chiral carbon'])
F('E76s',[[rg({1:'NH_2'},'A: aniline'),rg({1:'NH_3^+Cl^–'},'B: anilinium<br>chloride'),rg({1:'NC'},'C: phenyl<br>isocyanide')],[S('O=S(=O)(C1=CC=CC=C1)NC1=CC=CC=C1','D: N-phenylbenzenesulphonamide')],[rg({1:D},'E: benzenediazonium<br>chloride')],[AZ(l='F: p-hydroxyazobenzene')]])
M=lambda p,o=None,l='':rg({1:'CH_3',4:p,**({3:o} if o else {})},l)
F('E77',[[M('NO_2'),ar('1'),M('NH_2'),ar(*AA),M(AC)],[ar('HNO<sub>3</sub>','H<sub>2</sub>SO<sub>4</sub>'),Q('2'),ar('3'),M('NH_2','NO_2')],[ar('NaNO<sub>2</sub>','HCl'),Q('4'),ar('5'),MN('')]])
F('E77s',[[M('NO_2'),ar('Sn / HCl','(1)'),M('NH_2'),ar(*AA),M(AC)],[ar('HNO<sub>3</sub>','H<sub>2</sub>SO<sub>4</sub>'),M(AC,'NO_2','(2)'),ar('H<sub>2</sub>O, H<sup>+</sup>','(3)')],[M('NH_2','NO_2'),ar('NaNO<sub>2</sub>','HCl'),M(D,'NO_2','(4)')],[ar('H<sub>3</sub>PO<sub>2</sub>, H<sub>2</sub>O','(5)'),MN('3-nitrotoluene')]])
