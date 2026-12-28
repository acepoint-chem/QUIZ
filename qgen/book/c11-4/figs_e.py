import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import math
FF='font-family="DejaVu Sans,Arial"'
def H(s,label=''): return ('h',s,label)
def sb(s): return re.sub(r'_(\w)',r'<tspan baseline-shift="sub" font-size="70%">\1</tspan>',s)
def tx(x,y,s,a='middle',sz=15,c='#111',ex=''): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" fill="{c}" {FF} {ex}>{sb(s)}</text>'
def ln(x1,y1,x2,y2,c='#111',w=1.7,ex=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {ex}/>'
def arw(x1,y1,x2,y2,c='#c0392b',w=2):
    a=math.atan2(y2-y1,x2-x1); p=' '.join(f'{x2-9*math.cos(a+t):.1f},{y2-9*math.sin(a+t):.1f}' for t in(.42,-.42))
    return ln(x1,y1,x2-6*math.cos(a),y2-6*math.sin(a),c,w)+f'<polygon points="{x2:.1f},{y2:.1f} {p}" fill="{c}"/>'
def svg(w,h,o): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>'
RED,BLUE='#c0392b','#0b6fb8'
# atoms {name:(x,y,label)}; bonds 'a-b' 'a=b' 'a#b' 'a>b' wedge (narrow at a) 'a/b' hash; lp [(atom,angle deg up=90,n)]; fc [(atom,dx,dy,text)]
def lw(w,h,at,bonds,lp=(),fc=(),ex='',size=16):
    o=''
    def hw(l): t=re.sub(r'_(\w)',r'\1',l); return 6*len(t)+3-(3 if '_' in l else 0)
    def edge(a,dx,dy):
        l=at[a][2]
        if not l: return 0
        A,B=hw(l),10; return min(A/abs(dx) if dx else 1e9,B/abs(dy) if dy else 1e9)
    for b in bonds:
        a,k,c=re.match(r'(\w+)([-=#>/])(\w+)',b).groups(); (x1,y1,_),(x2,y2,_)=at[a],at[c]; L=math.hypot(x2-x1,y2-y1); dx,dy=(x2-x1)/L,(y2-y1)/L; e,f=edge(a,dx,dy),edge(c,dx,dy)
        x1+=dx*e;y1+=dy*e;x2-=dx*f;y2-=dy*f; nx,ny=-dy,dx
        if k in '-=#':
            for q in {'-':[0],'=':[-2.8,2.8],'#':[-4.5,0,4.5]}[k]: o+=ln(x1+nx*q,y1+ny*q,x2+nx*q,y2+ny*q)
        elif k=='>': o+=f'<polygon points="{x1:.1f},{y1:.1f} {x2+nx*4.5:.1f},{y2+ny*4.5:.1f} {x2-nx*4.5:.1f},{y2-ny*4.5:.1f}" fill="#111"/>'
        else:
            for i in range(6): t=i/5; q=1+t*4; X,Y=x1+(x2-x1)*t,y1+(y2-y1)*t; o+=ln(X+nx*q,Y+ny*q,X-nx*q,Y-ny*q,w=1.4)
    for a,(x,y,l) in at.items(): o+=tx(x,y+5.5,l,sz=size)
    for a,an,n in lp:
        x,y,l=at[a]; t=math.radians(an); dx,dy=math.cos(t),-math.sin(t); r=min((hw(l)+4)/abs(dx) if abs(dx)>1e-6 else 1e9,14/abs(dy) if abs(dy)>1e-6 else 1e9); X,Y=x+dx*r,y+dy*r; nx,ny=-dy,dx
        for q in([-3.4,3.4] if n==2 else [0]): o+=f'<circle cx="{X+nx*q:.1f}" cy="{Y+ny*q:.1f}" r="1.9" fill="{BLUE}"/>'
    for a,dx,dy,t in fc: x,y,_=at[a]; o+=tx(x+dx,y+dy,t,sz=13,c=RED,ex='font-weight="700"')
    return svg(w,h,o+ex)
def lobe(x,y,an,c='#cfe6f7'):  # lone-pair lobe from atom centre (x,y)
    t=math.radians(an); X,Y=x+26*math.cos(t),y-26*math.sin(t); a=-an; o=f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="15" ry="9" fill="{c}" stroke="{BLUE}" transform="rotate({a} {X:.1f} {Y:.1f})"/>'
    nx,ny=math.sin(t),math.cos(t)
    for q in(-3.5,3.5): o+=f'<circle cx="{X+nx*q+3*math.cos(t):.1f}" cy="{Y+ny*q-3*math.sin(t):.1f}" r="1.9" fill="{BLUE}"/>'
    return o
def arc(x,y,r,a1,a2,t,tr=None,c=RED):
    p=lambda a,r=r:(x+r*math.cos(math.radians(a)),y-r*math.sin(math.radians(a))); (x1,y1),(x2,y2)=p(a1),p(a2); m=p((a1+a2)/2,tr or r+16)
    return f'<path d="M{x1:.1f},{y1:.1f}A{r},{r} 0 0 {0 if a2>a1 else 1} {x2:.1f},{y2:.1f}" fill="none" stroke="{c}" stroke-width="1.4"/>'+tx(m[0],m[1]+5,t,sz=13,c=c)
# ---- shapes ----
def bent(X,A,ang,w=150,lone=2,lx=54,h=104):
    x,y=w/2,44; t=math.radians(ang/2); dx,dy=lx*math.sin(t),lx*math.cos(t)
    ex=(lobe(x,y,58)+lobe(x,y,122) if lone else '')+arc(x,y,22,270-ang/2,270+ang/2,f'{ang}°',38)
    return lw(w,h,{'a':(x,y,X),'b':(x-dx,y+dy,A),'c':(x+dx,y+dy,A)},['a-b','a-c'],ex=ex)
def pyr(X,A,w=150,lp=True): return lw(w,112,{'a':(75,46,X),'b':(26,68,A),'c':(66,100,A),'d':(124,68,A)},['a-b','a>c','a/d'],ex=lobe(75,46,90) if lp else '')
def tet(X,A,w=150): return lw(w,120,{'a':(75,56,X),'t':(75,12,A),'b':(24,76,A),'c':(66,108,A),'d':(124,76,A)},['a-t','a-b','a>c','a/d'])
def tri(X,A,w=150): return lw(w,108,{'a':(75,52,X),'t':(75,12,A),'b':(34,86,A),'c':(116,86,A)},['a-t','a-b','a-c'],ex=arc(75,52,18,210,330,'120°',36))
def lin(X,A,k='-',w=150,lp=False): return lw(w,60,{'a':(75,30,X),'b':(22,30,A),'c':(128,30,A)},['a'+k+'b','a'+k+'c'],lp=[('b',90,2),('b',270,2),('c',90,2),('c',270,2)] if lp else [],ex=tx(75,58,'180°',sz=13,c=RED))
def tbp(X,A,lens=False): 
    ex=tx(92,18,'axial','start',13,RED)+tx(150,56,'equatorial','start',13,BLUE) if lens else ''
    return lw(225 if lens else 170,170,{'a':(75,84,X),'t':(75,12,A),'u':(75,158,A),'b':(18,84,A),'c':(122,108,A),'d':(122,60,A)},['a-t','a-u','a-b','a>c','a/d'],ex=ex)
def octa(X,A): return lw(170,160,{'a':(85,80,X),'t':(85,12,A),'u':(85,150,A),'p':(28,60,A),'q':(142,60,A),'r':(28,102,A),'s':(142,102,A)},['a-t','a-u','a/p','a/q','a>r','a>s'])
def sqp(X,A): return lw(170,140,{'a':(85,80,X),'t':(85,12,A),'p':(28,58,A),'q':(142,58,A),'r':(28,104,A),'s':(142,104,A)},['a-t','a/p','a/q','a>r','a>s'],ex=lobe(85,80,270))
# ---- resonance of XO3 ----
def xo3(X,dbl,chg,fcx='',w=150,lab=None):
    P={'t':(75,16),'b':(28,92),'c':(122,92)}; at={'a':(75,62,X)}; at.update({k:(x,y,'O') for k,(x,y) in P.items()})
    ang={'t':[0,90,180],'b':[120,210,300],'c':[60,330,240]}; bo=['a'+('=' if k==dbl else '-')+k for k in P]; lp=[];fc=[]
    for k in P:
        if k==dbl: lp+=[(k,{'t':30,'b':150,'c':30}[k],2),(k,{'t':150,'b':270,'c':270}[k],2)]
        else: lp+=[(k,a,2) for a in({'t':[0,90,180],'b':[110,200,290],'c':[70,340,250]}[k])]; fc.append((k,*{'t':(26,-6),'b':(-14,26),'c':(16,26)}[k],'–1'))
    if fcx: fc.append(('a',22,-2,fcx))
    return lw(w,124,at,bo,lp,fc)
def ozone(d):
    at={'a':(70,34,'O'),'b':(24,72,'O'),'c':(116,72,'O')}
    lp=[('a',90,2)]; fc=[('a',22,-8,'+1')]
    for k in 'bc':
        s=1 if k=='c' else -1
        A=[0,90,270] if k=='c' else [180,90,270]
        if k==d: lp+=[(k,45 if k=='c' else 135,2),(k,270 ,2)]
        else: lp+=[(k,(60 if k=='c' else 120),2),(k,(340 if k=='c' else 200),2),(k,(255 if k=='c' else 285),2)]; fc.append((k,s*20,30,'–1'))
    return lw(140,106,at,['a='+d,'a-'+('c' if d=='b' else 'b')],lp,fc)
# ---- MO diagram ----
def box(x,y,e,c='#111'):
    o=f'<rect x="{x-13}" y="{y-11}" width="26" height="22" fill="#fff" stroke="{c}" stroke-width="1.4"/>'
    if e==1: o+=arw2(x,y+7,y-7)
    if e==2: o+=arw2(x-5,y+7,y-7)+arw2(x+5,y-7,y+7)
    return o
def arw2(x,y1,y2):
    s=1 if y2>y1 else -1; return ln(x,y1,x,y2,w=1.5)+f'<path d="M{x-3},{y2-s*5}L{x},{y2}L{x+3},{y2-s*5}" fill="none" stroke="#111" stroke-width="1.4"/>'
def mo(name,atom,p,occ,n2=False,s2=True):
    # occ: dict sg,pi,pis,sgs lists ; p: electrons in the three 2p boxes of the atom
    C=180; Y={'ss':34,'ps':84,'ao':122,'A':162,'B':210,'s*':270,'as':296,'s':330}
    yp,ys=(Y['B'],Y['A']) if n2 else (Y['A'],Y['B']); o=''
    G='stroke-dasharray="4 3"'
    def link(y,hwd):
        r=''
        for sx,ex_ in((92,C-hwd),(268,C+hwd)): r+=ln(sx,Y['ao'],ex_,y,'#aaa',1.1,G)
        return r
    o+=link(Y['ss'],13)+link(Y['ps'],37)+link(yp,37)+link(ys,13)
    for y in(Y['s*'],Y['s']): o+=ln(66,Y['as'],C-13,y,'#aaa',1.1,G)+ln(294,Y['as'],C+13,y,'#aaa',1.1,G)
    for x0,sg in((14,1),(268,1)):
        for i,e in enumerate(p): o+=box(x0+13+i*26,Y['ao'],e)
    o+=box(53,Y['as'],2)+box(307,Y['as'],2)+tx(53,Y['ao']+28,'2p')+tx(307,Y['ao']+28,'2p')+tx(53,Y['as']+28,'2s')+tx(307,Y['as']+28,'2s')
    HL='paint-order="stroke" stroke="#fff" stroke-width="4"'
    L=lambda x,y,s,c: tx(x,y-19,s,sz=13,c=c,ex=HL)
    o+=box(C,Y['ss'],occ['ss'],RED)+L(C,Y['ss'],'σ*2p_z',RED)
    for i,x in enumerate((C-24,C+24)):
        o+=box(x,Y['ps'],occ['ps'][i],RED)+box(x,yp,occ['p'][i],BLUE)
        o+=L(x,Y['ps'],'π*2p_'+'xy'[i],RED)+L(x,yp,'π2p_'+'xy'[i],BLUE)
    o+=box(C,ys,occ['sg'],BLUE)+L(C,ys,'σ2p_z',BLUE)+box(C,Y['s*'],2,RED)+L(C,Y['s*'],'σ*2s',RED)+box(C,Y['s'],2,BLUE)+L(C,Y['s'],'σ2s',BLUE)
    o+=tx(53,372,atom+' atom',ex='font-weight="700"')+tx(C,372,name,ex='font-weight="700"')+tx(307,372,atom+' atom',ex='font-weight="700"')
    return svg(360,380,o)
def ladder(name,occ,n2=False):  # 2p part only
    Y={'ss':34,'ps':84,'A':134,'B':184}; yp,ys=(Y['B'],Y['A']) if n2 else (Y['A'],Y['B']); C=80; o=''
    o+=box(C,Y['ss'],occ['ss'],RED)+tx(C,Y['ss']-19,'σ*2p_z',sz=13,c=RED)
    for i,x in enumerate((C-26,C+26)): o+=box(x,Y['ps'],occ['ps'][i],RED)+box(x,yp,occ['p'][i],BLUE)+tx(x,Y['ps']-19,'π*2p_'+'xy'[i],sz=13,c=RED)+tx(x,yp-19,'π2p_'+'xy'[i],sz=13,c=BLUE)
    o+=box(C,ys,occ['sg'],BLUE)+tx(C,ys-19,'σ2p_z',sz=13,c=BLUE)
    return svg(160,202,o)
O_=lambda sg,p,ps,ss=0: dict(sg=sg,p=p,ps=ps,ss=ss)
# ---- rings ----
def ring(n,cx,cy,r,dbl,rot=30):
    P={f'{n}{i}':(cx+r*math.cos(math.radians(rot+60*i)),cy-r*math.sin(math.radians(rot+60*i)),'') for i in range(6)}; o=''
    for i in range(6):
        (x1,y1,_),(x2,y2,_)=P[f'{n}{i}'],P[f'{n}{(i+1)%6}']; o+=ln(x1,y1,x2,y2)
        if i in dbl: f=lambda x,y,X,Y:(x+(cx-x)*.17+(X-x)*.1,y+(cy-y)*.17+(Y-y)*.1); a,b=f(x1,y1,x2,y2),f(x2,y2,x1,y1); o+=ln(*a,*b)
    return P,o
def naph():
    r=34; d=r*math.cos(math.radians(30)); A,o=ring('a',150-d,90,r,{1,3,5}); B,q=ring('b',150+d,90,r,{0,4}); at={**A,**B}
    bo=[]
    for n,cx,idx in(('a',150-d,(1,2,3,4)),('b',150+d,(0,1,4,5))):
        for i in idx: x,y,_=at[f'{n}{i}']; k=f'H{n}{i}'; at[k]=(cx+(x-cx)*1.95,90+(y-90)*1.95,'H'); bo.append(f'{n}{i}-{k}')
    return lw(300,180,at,bo,ex=o+q)
def onp(hb):
    A,o=ring('a',62,80,32,{1,3,5}); at=dict(A); at.update(N=(124,46,'N'),O=(124,8,'O'),M=(164,64,'O'),P=(124,114,'O'),h=(160,98,'H')); 
    ex=o+(ln(163,74,161,88,RED,2,'stroke-dasharray="3 3"')+tx(170,86,'H-bond','start',12,RED) if hb else '')
    return lw(222,128,at,['a0-N','N=O','N-M','a5-P','P-h'],fc=[('M',14,-6,'–'),('N',-12,-8,'+')],ex=ex)
def pnp(): 
    A,o=ring('a',70,86,32,{1,3,5},30); at=dict(A); at.update(N=(70,30,'N'),O=(34,12,'O'),M=(106,12,'O'),P=(70,142,'OH'))
    return lw(140,154,at,['a1-N','N=O','N-M','a4-P'],fc=[('M',15,-4,'–'),('N',14,14,'+')],ex=o)
def pchain():
    o='';W=370
    def unit(x):
        A,q=ring('a',x+48,40,20,{1,3,5},0); at=dict(A); at.update(H=(x+4,62,'H'),O=(x+4,34,'O'),N=(x+98,40,'N'),p=(x+126,18,'O'),m=(x+126,62,'O'))
        return lw(W,84,at,['a3-O','O-H','a0-N','N=p','N-m'],ex=q+tx(x+98,28,'+',sz=12,c=RED)+tx(x+140,58,'–',sz=12,c=RED),size=14)
    u=[re.sub(r'^<svg[^>]*>|</svg>$','',unit(x)) for x in(10,200)]
    return svg(W,84,u[0]+u[1]+ln(147,62,196,62,RED,2,'stroke-dasharray="4 4"')+tx(171,80,'H-bond',sz=12,c=RED))
# ---- special pictures ----
def ell(x,y,rx,ry,c,rot=0,op=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" fill-opacity="{op}" stroke="#444" stroke-width="1" transform="rotate({rot} {x} {y})"/>'
PB,PK='#8ec7ee','#f6a5c6'
def ov(a):
    o=ln(60,8,60,142,w=1.2)+ell(60,45,16,29,PB)+ell(60,105,16,29,PK)+tx(60,42,'+')+tx(60,116,'–')+tx(62,158,'p_x')
    if a: o=ln(16,75,150,75,w=1.2)+tx(160,80,'z')+o+ell(84,75,24,24,PB,op=.75)+tx(90,80,'+')+tx(118,58,'s','start')
    else: o=ln(16,75,166,75,w=1.2)+tx(174,80,'z')+o+ln(98,120,160,30,w=1.2)+ell(142,54,13,27,PB,35)+ell(114,96,13,27,PK,35)+tx(146,54,'+')+tx(110,108,'–')+tx(90,132,'p_y')
    return svg(184,164,o)
def nod():
    d='stroke-dasharray="5 4"'; V=lambda x: ln(x,8,x,92,RED,1.8,d); Z=lambda x1,x2: ln(x1,50,x2,50,RED,1.8,d); n=lambda x: f'<circle cx="{x}" cy="50" r="2.6" fill="#111"/>'
    a=svg(165,96,ell(52,50,25,25,PB)+ell(113,50,25,25,PK)+tx(40,55,'+')+tx(126,55,'–')+n(52)+n(113)+V(82.5))
    b=svg(190,96,ell(25,50,20,13,PK)+ell(65,50,18,13,PB)+ell(125,50,18,13,PK)+ell(165,50,20,13,PB)+tx(22,55,'–')+tx(66,55,'+')+tx(125,55,'–')+tx(168,55,'+')+V(46)+V(95)+V(144.5)+n(46)+n(144.5))
    c=svg(165,96,ell(82,26,52,16,PB)+ell(82,74,52,16,PK)+tx(82,31,'+')+tx(82,79,'–')+Z(4,160)+n(50)+n(114))
    e=svg(190,96,''.join(ell(x,y,17,18,k,r) for x,y,k,r in((48,27,PB,-20),(48,73,PK,20),(142,27,PK,20),(142,73,PB,-20)))+tx(46,31,'+')+tx(46,79,'–')+tx(144,31,'–')+tx(144,79,'+')+Z(6,184)+V(95)+n(58)+n(132))
    return [[H(a,'σ*1s: 1 plane'),H(b,'σ*2p<sub>z</sub>: 3 planes')],[H(c,'π2p<sub>x</sub>: 1 plane'),H(e,'π*2p<sub>y</sub>: 2 planes')],'Black dots = nuclei, dashed red lines = nodal planes (seen from the side)']
def dip(k):
    if k=='CO2': return lw(190,96,{'a':(95,24,'C'),'b':(28,24,'O'),'c':(162,24,'O')},['a=b','a=c'],ex=arw(82,48,34,48)+arw(108,48,156,48)+tx(95,84,'μ = 0',c='#111'))
    if k=='NF3': g=pyr('N','F'); ex=arw(64,62,38,76)+arw(82,64,77,88)+arw(88,43,114,56)+arw(98,40,98,8,BLUE)+arw(172,34,172,64,'#111',2.6)+tx(164,88,'small μ')
    else: g=lw(150,126,{'a':(75,60,'C'),'t':(75,14,'H'),'b':(26,82,'Cl'),'c':(66,114,'Cl'),'d':(124,82,'Cl')},['a-t','a-b','a>c','a/d']); ex=arw(88,18,88,46)+arw(62,75,42,84)+arw(82,78,77,102)+arw(90,59,114,70)+arw(172,34,172,90,'#111',2.6)+tx(172,110,'net μ')
    return svg(200,126,re.sub(r'^<svg[^>]*>|</svg>$','',g)+ex)
def curve():
    X=lambda r:56+(r-30)*1.0; Y=lambda e:70-e*0.3; o=''
    pts=[]; 
    for i in range(0,281):
        r=47+i*.98
        e=435.8*((1-math.exp(-0.0194*(r-74)))**2-1)
        if e<190: pts.append((X(r),Y(e)))
    o+=ln(56,Y(0),350,Y(0),'#999',1.2,'stroke-dasharray="4 4"')+arw(56,232,56,10,'#333',1.6)+arw(56,232,354,232,'#333',1.6)
    o+='<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f'" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
    xm,ym=X(74),Y(-435.8); o+=ln(xm,ym,xm,232,RED,1.3,'stroke-dasharray="4 3"')+ln(56,ym,xm,ym,RED,1.3,'stroke-dasharray="4 3"')+f'<circle cx="{xm}" cy="{ym:.1f}" r="4" fill="{RED}"/>'
    o+=tx(50,Y(0)+5,'0','end',13)+tx(51,ym+5,'–435.8','end',13)+tx(xm,248,'74',sz=13)+tx(118,ym+4,'H_2 molecule (most stable)','start',13,RED)+tx(346,62,'H + H far apart','end',13)+tx(214,268,'Distance between nuclei (pm)',sz=14)
    return svg(360,276,o+tx(66,20,'Energy (kJ mol⁻¹)','start',13))
def ionic():
    a=svg(350,56,tx(22,34,'Na')+f'<circle cx="38" cy="28" r="2" fill="{RED}"/>'+tx(56,34,'+')+dots(92,28,'Cl',7)+arw(122,28,152,28,'#111',1.6)+tx(188,34,'[Na]')+tx(212,24,'+',sz=14,c=RED)+tx(246,34,'[','middle',22)+dots(272,28,'Cl',8)+tx(298,34,']','middle',22)+tx(310,22,'–',sz=15,c=RED))
    b=svg(350,56,tx(22,34,'H')+f'<circle cx="38" cy="28" r="2" fill="{RED}"/>'+tx(56,34,'+')+dots(92,28,'Cl',7)+arw(122,28,152,28,'#111',1.6)+tx(192,34,'H')+dots(222,28,'Cl',8)+tx(250,34,'or  H–Cl','start'))
    return a,b
def dots(x,y,l,n):
    o=tx(x,y+6,l); P=[(x-4,y-13,0),(x+4,y-13,0),(x+17,y-4,0),(x+17,y+4,0),(x-4,y+14,0),(x+4,y+14,0)]
    P+=[(x-16,y,0)] if n==7 else [(x-16,y-4,1),(x-16,y+4,0)]
    return o+''.join(f'<circle cx="{a}" cy="{b}" r="2" fill="{RED if q else BLUE}"/>' for a,b,q in P)
def hyb():
    P=[(75,16),(28,92),(122,92)]; o=''
    for x,y in P:
        L=math.hypot(x-75,y-62); dx,dy=(x-75)/L,(y-62)/L; s,e=13,L-13
        o+=ln(75+dx*s-dy*2.6,62+dy*s+dx*2.6,75+dx*e-dy*2.6,62+dy*e+dx*2.6)+ln(75+dx*s+dy*2.6,62+dy*s-dx*2.6,75+dx*e+dy*2.6,62+dy*e-dx*2.6,ex='stroke-dasharray="4 3"')
    return lw(150,124,{'a':(75,62,'C'),'t':(75,16,'O'),'b':(28,92,'O'),'c':(122,92,'O')},[],fc=[('t',28,0,'–⅔'),('b',0,28,'–⅔'),('c',0,28,'–⅔')],ex=o)
PO4=lw(170,160,{'a':(85,78,'P'),'t':(85,22,'O'),'u':(85,136,'O'),'l':(28,78,'O'),'r':(142,78,'O')},['a=t','a-u','a-l','a-r'],
  [('t',20,2),('t',160,2)]+[('u',x,2) for x in(0,180,270)]+[('l',x,2) for x in(90,180,270)]+[('r',x,2) for x in(0,90,270)],[('u',26,-6,'–1'),('l',-10,-24,'–1'),('r',14,-24,'–1')])
HNO3=lw(200,120,{'h':(18,72,'H'),'o':(62,72,'O'),'n':(108,72,'N'),'t':(150,34,'O'),'b':(150,108,'O')},['h-o','o-n','n=t','n-b'],[('o',90,2),('o',270,2),('t',100,2),('t',0,2),('b',60,2),('b',330,2),('b',250,2)],[('n',-2,-18,'+1'),('b',32,-6,'–1')])
NO2=lw(150,96,{'n':(75,34,'N'),'l':(26,70,'O'),'r':(124,70,'O')},['n=l','n-r'],[('n',90,1),('l',135,2),('l',270,2),('r',60,2),('r',340,2),('r',255,2)],[('n',22,-8,'+1'),('r',24,28,'–1')])
H2SO4=lw(230,160,{'s':(115,78,'S'),'t':(115,22,'O'),'u':(115,136,'O'),'l':(66,78,'O'),'r':(164,78,'O'),'g':(20,78,'H'),'h':(210,78,'H')},['s=t','s=u','s-l','s-r','l-g','r-h'],[('t',20,2),('t',160,2),('u',340,2),('u',200,2),('l',90,2),('l',270,2),('r',90,2),('r',270,2)])
E45=lw(350,96,{'a':(26,62,'CH'),'b':(76,62,'C'),'c':(126,62,'C'),'o':(126,16,'O'),'d':(184,62,'CH_2'),'e':(242,62,'C'),'p':(270,20,'O'),'q':(296,62,'OH')},['a#b','b-c','c=o','c-d','d-e','e=p','e-q'])
def star(at,bo,st,w,h=44):
    return lw(w,h,at,bo,ex=''.join(tx(at[a][0]+dx,at[a][1]+dy,'★',sz=12,c=RED) for a,dx,dy in st))
r1=lambda ls,y,x0=30,st=62:{f'c{i}':(x0+i*st,y,l) for i,l in enumerate(ls)}
S64=[
 H(star({**r1(['CH_2','CH','C','O','H'],64),'o':(154,20,'O')},['c0=c1','c1-c2','c2-c3','c3-c4','c2=o'],[('c0',0,-14),('c2',-15,-10)],300,80),'(a)'),
 H(star(r1(['CH_3','CH_2','OH'],30),['c0-c1','c1-c2'],[('c1',-4,-14)],184),'(b)'),
 H(star({**r1(['CH_3','CH_2','C','H'],64),'o':(154,20,'O')},['c0-c1','c1-c2','c2-c3','c2=o'],[('c2',16,-10)],240,80),'(c)'),
 H(star(r1(['CH_3','CH','CH','CH_3'],30),['c0-c1','c1=c2','c2-c3'],[('c0',-4,-14)],246),'(d)'),
 H(star(r1(['CH_3','C','CH'],30),['c0-c1','c1#c2'],[('c1',0,-14)],184),'(e)')]
ETH=lw(170,110,{'a':(58,54,'C'),'b':(112,54,'C'),'p':(24,20,'H'),'q':(24,88,'H'),'r':(146,20,'H'),'s':(146,88,'H')},['a=b','a-p','a-q','b-r','b-s'],ex=arc(58,54,17,132,228,'120°',34))
ETY=lw(180,50,{'a':(66,24,'C'),'b':(114,24,'C'),'p':(20,24,'H'),'q':(160,24,'H')},['a#b','a-p','b-q'])
N2=mo('N₂',"N",(1,1,1),O_(2,(2,2),(0,0)),True); F2=mo('F₂','F',(2,2,1),O_(2,(2,2),(2,2))); NE2=mo('Ne₂','Ne',(2,2,2),O_(2,(2,2),(2,2),2))
i1,i2=ionic(); C='c11-4-'
FIG={
C+'E05s':['One Lewis structure of PO₄³⁻',[H(PO4)],'Red numbers = formal charges'],
C+'E06s':['One Lewis structure of NO₃⁻',[H(xo3('N','t',0,'+1'))],'Red numbers = formal charges'],
C+'E08':[[H(naph())]],
C+'E31s':[[H(bent('S','H',92),'H₂S: bent'),H(pyr('P','Cl'),'PCl₃: trigonal pyramidal')],'Blue lobes = lone pairs'],
C+'E32s':['2p part of the energy level diagram',[H(ladder('',O_(2,(2,2),(1,0))),'O₂⁺'),H(ladder('',O_(2,(2,2),(2,1))),'O₂⁻')]],
C+'E33s':[[H(sqp('Br','F'),'BrF₅: square pyramidal')],'Blue lobe = lone pair'],
C+'E34':[[H(onp(0),'(I)'),H(pnp(),'(II)')]],
C+'E34s':['(I) Hydrogen bond inside one molecule',[H(onp(1))],'(II) Hydrogen bonds between molecules',[H(pchain())]],
C+'E35':[[H(ov(1),'(a)'),H(ov(0),'(b)')]],
C+'E36s':[[H(tbp('P','Cl'),'PCl₅: 5 bond pairs'),H(sqp('I','F'),'IF₅: 5 bond pairs + 1 lone pair')],'Blue lobe = lone pair'],
C+'E37s':[[H(bent('O','H',104.5),'Water'),H(bent('O','CH_3',111.7,w=170),'Dimethyl ether')]],
C+'E38s':[[H(HNO3,'HNO₃')],[H(NO2,'NO₂'),H(H2SO4,'H₂SO₄')],'Red numbers = formal charges. All other atoms have zero.'],
C+'E41s':[[H(bent('O','H',104.5),'H₂O: bent'),H(lin('C','O','='),'CO₂: linear')],[H(ETY,'C₂H₂: linear, 180°')]],
C+'E42s':['Ionic: Na gives one electron to Cl',[H(i1)],'Covalent: H and Cl share one pair',[H(i2)]],
C+'E44s':['Resonance structures of CO₃²⁻',[H(xo3('C','t',0)),'↔',H(xo3('C','b',0))],['↔',H(xo3('C','c',0))],'Resonance hybrid',[H(hyb())]],
C+'E45':[[H(E45)]],
C+'E46s':[[H(lin('Be','Cl'),'BeCl₂: linear')],[H(bent('O','H',104.5),'H₂O'),H(lw(150,104,{'a':(75,44,'O'),'b':(34,79,'H'),'c':(116,79,'Cl')},['a-b','a-c'],ex=lobe(75,44,58)+lobe(75,44,122)),'HOCl')],[H(lw(150,104,{'a':(75,44,'O'),'b':(32,79,'Cl'),'c':(118,79,'Cl')},['a-b','a-c'],ex=lobe(75,44,58)+lobe(75,44,122)),'Cl₂O')],'The last three are bent (non-linear)'],
C+'E48s':['Ozone, O₃',[H(ozone('b')),'↔',H(ozone('c'))],'Nitrate ion, NO₃⁻',[H(xo3('N','t',0,'+1')),'↔',H(xo3('N','b',0,'+1'))],['↔',H(xo3('N','c',0,'+1'))]],
C+'E49s':[[H(tri('B','Cl'),'BCl₃: trigonal planar'),H(tet('C','H'),'CH₄: tetrahedral')],[H(lin('C','O','='),'CO₂: linear'),H(pyr('N','H'),'NH₃: trigonal pyramidal')]],
C+'E60s':[[H(dip('CO2'),'CO₂')],[H(dip('NF3'),'NF₃'),H(dip('CHCl3'),'CHCl₃')],'Red = bond moments, blue = lone pair moment, black = resultant. Each arrow points to the negative end.'],
C+'E61as':[[H(N2)]],C+'E61bs':[[H(F2)]],C+'E61cs':[[H(NE2)]],
C+'E62s':[[H(curve())]],
C+'E63s':[[H(tbp('P','Cl',True),'PCl₅: sp³d')],[H(octa('S','F'),'SF₆: sp³d²')]],
C+'E64':[[x] for x in S64],
C+'E64s':[[H(tet('C','H'),'sp³: CH₄, 109.5°'),H(ETH,'sp²: C₂H₄')],[H(ETY,'sp: C₂H₂, 180°')]],
C+'E66s':nod(),
}
