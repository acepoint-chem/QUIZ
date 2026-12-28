import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import math
FF='font-family="DejaVu Sans,Arial"'
RED,BLUE='#c0392b','#0b6fb8'
def H(s,label=''): return ('h',s,label)
def sb(s): return re.sub(r'_(\w)',r'<tspan baseline-shift="sub" font-size="70%">\1</tspan>',s)
def tx(x,y,s,a='middle',sz=15,c='#111',ex=''): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" fill="{c}" {FF} {ex}>{sb(s)}</text>'
def ln(x1,y1,x2,y2,c='#111',w=1.7,ex=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {ex}/>'
def svg(w,h,o): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>'
def hw(l): t=re.sub(r'_(\w)',r'\1',l); return 5.4*len(t)+3-(3 if '_' in l else 0)
def edge(l,dx,dy): return min(hw(l)/abs(dx) if abs(dx)>1e-6 else 1e9,11/abs(dy) if abs(dy)>1e-6 else 1e9)
def bond(p,q,la,lb,k='-'):
    (x1,y1),(x2,y2)=p,q; L=math.hypot(x2-x1,y2-y1); dx,dy=(x2-x1)/L,(y2-y1)/L; e,f=edge(la,dx,dy),edge(lb,dx,dy)
    x1+=dx*e;y1+=dy*e;x2-=dx*f;y2-=dy*f; nx,ny=-dy,dx
    if k=='=': return ''.join(ln(x1+nx*t,y1+ny*t,x2+nx*t,y2+ny*t) for t in(-2.8,2.8))
    if k=='>': return f'<polygon points="{x1:.1f},{y1:.1f} {x2+nx*4.5:.1f},{y2+ny*4.5:.1f} {x2-nx*4.5:.1f},{y2-ny*4.5:.1f}" fill="#111"/>'
    if k=='/': return ''.join(ln(x1+(x2-x1)*i/5+nx*(1+i*.8),y1+(y2-y1)*i/5+ny*(1+i*.8),x1+(x2-x1)*i/5-nx*(1+i*.8),y1+(y2-y1)*i/5-ny*(1+i*.8),w=1.4) for i in range(6))
    return ln(x1,y1,x2,y2)
# ---- octahedron: t top, u bottom, p left-back, q right-back, r left-front, s right-front; en = pairs of positions joined by a chelate ring
P={'t':(85,16),'u':(85,152),'p':(32,60),'q':(138,60),'r':(32,108),'s':(138,108)}
def octa(M,L,en=(),col=None,w=170,sh=None):
    K={'t':'-','u':'-','p':'/','q':'/','r':'>','s':'>'}; o=''; C=(85,84); sh=(w-170)/2 if sh is None else sh
    for k,(x,y) in P.items(): o+=bond(C,(x,y),M,L[k],K[k])
    o+=tx(85,89.5,M)
    for k,(x,y) in P.items(): o+=tx(x,y+5.5,L[k],c=RED if L[k]==col else '#111')
    for a,b in en:
        (x1,y1),(x2,y2)=P[a],P[b]; mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=mx-85,my-84; n=math.hypot(dx,dy); dx,dy=dx/n,dy/n
        side=abs(x1-x2)<1
        def st(x,y,X,Y):   # start of the ring line, at the outer edge of N
            d=math.hypot(X-x,Y-y); ux,uy=(X-x)/d*.35+dx,(Y-y)/d*.35+dy; m=math.hypot(ux,uy); return x+ux/m*11,y+uy/m*11
        a1,b1=st(x1,y1,x2,y2),st(x2,y2,x1,y1); bl=30 if side else 34
        o+=f'<path d="M{a1[0]:.1f},{a1[1]:.1f}Q{mx+dx*bl:.1f},{my+dy*bl:.1f} {b1[0]:.1f},{b1[1]:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>'
        o+=tx(mx+dx*(bl*.5+(17 if side else 22)),my+dy*(bl*.5+(13 if side else 15))+5,'en',sz=13,c=BLUE)
    return svg(w,168,f'<g transform="translate({sh},0)">{o}</g>')
D=lambda **k: k
CIS1=octa('Co',D(t='N',u='N',p='N',r='N',q='Cl',s='Cl'),[('t','p'),('u','r')],'Cl',150,-6)
CIS2=octa('Co',D(t='N',u='N',q='N',s='N',p='Cl',r='Cl'),[('t','q'),('u','s')],'Cl',150,-14)
TR=octa('Co',D(t='Cl',u='Cl',p='N',q='N',r='N',s='N'),[('p','r'),('q','s')],'Cl',w=190)
EN1=octa('Co',D(t='N',u='N',p='N',q='N',r='N',s='N'),[('t','p'),('u','r'),('q','s')],None,162,-14)
EN2=octa('Co',D(t='N',u='N',p='N',q='N',r='N',s='N'),[('t','q'),('u','s'),('p','r')],None,162,6)
MIR=svg(12,160,ln(6,6,6,154,'#888',1.6,'stroke-dasharray="5 4"'))
W1,W2='H_2O','OH_2'
CRC=octa('Cr',D(t='Cl',u=W2,p=W1,q=W2,r=W1,s='Cl'),col='Cl'); CRT=octa('Cr',D(t='Cl',u='Cl',p=W1,q=W2,r=W1,s=W2),col='Cl')
A5,A6='H_3N','NH_3'
SA=octa('Co',D(t='OSO_3',u=A6,p=A5,q=A6,r=A5,s=A6),col='OSO_3'); SB=octa('Co',D(t='Cl',u=A6,p=A5,q=A6,r=A5,s=A6),col='Cl')
# ---- boxes with arrows ----
def ar(x,y1,y2,c='#111'):
    s=1 if y2>y1 else -1; return ln(x,y1,x,y2,c,1.5)+f'<path d="M{x-3},{y2-s*5}L{x},{y2}L{x+3},{y2-s*5}" fill="none" stroke="{c}" stroke-width="1.4"/>'
def box(x,y,e,c='#111',w=22,f='#fff',a='#111'):  # x = left edge, y = centre
    o=f'<rect x="{x}" y="{y-11}" width="{w}" height="22" fill="{f}" stroke="{c}" stroke-width="1.4"/>'; m=x+w/2
    if e==1: o+=ar(m,y+7,y-7,a)
    if e==2: o+=ar(m-4.5,y+7,y-7,a)+ar(m+4.5,y-7,y+7,a)
    return o
def boxes(x,y,L,c='#111',w=22,f='#fff',a='#111'): return ''.join(box(x+i*w,y,e,c,w,f,a) for i,e in enumerate(L))
def lab(x,y,s,g,c,sz=15): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" {FF}>{s}<tspan baseline-shift="sub" font-size="70%">{g}</tspan></text>'
def dbl(x,y1,y2,c='#555'):
    return ln(x,y1+2,x,y2-2,c,1.4)+f'<path d="M{x-4},{y1+8}L{x},{y1+1}L{x+4},{y1+8}M{x-4},{y2-8}L{x},{y2-1}L{x+4},{y2-8}" fill="none" stroke="{c}" stroke-width="1.4"/>'
def split(free,t,e,gap,note=''):  # full diagram: ion before splitting -> e_g above, t_2g below
    h=gap+34; ye=16; yt=ye+gap; ym=ye+gap*.6; x=172
    o=boxes(4,ym,free)+ln(114,ym,x-3,ye,'#888',1.3,'stroke-dasharray="4 3"')+ln(114,ym,x-3,yt,'#888',1.3,'stroke-dasharray="4 3"')
    o+=boxes(x+11,ye,e,RED)+boxes(x,yt,t,BLUE)+lab(x+72,ye+5,'e','g',RED)+lab(x+72,yt+5,'t','2g',BLUE)
    o+=dbl(x+112,ye,yt)+lab(x+122,(ye+yt)/2+5,'Δ','o','#333')+tx(59,ym-20,'3d',sz=14)
    return svg(330,h,o)
def small(t,e,gap,big=130):  # t2g/eg only, for two side by side; big = common height
    y2=big-14; y1=y2-gap; o=boxes(16,y1,e,RED)+boxes(5,y2,t,BLUE)+lab(76,y1+5,'e','g',RED)+lab(76,y2+5,'t','2g',BLUE)
    if gap>40: o+=dbl(38,y1+12,y2-12)+lab(46,(y1+y2)/2+5,'Δ','o','#333')
    return svg(115,big,o)
# ---- valence bond boxes: 3d, 4s, 4p, 4d ; h = ligand pairs shown blue in the hybrid set ----
def vb(d,nd,name,outer=False):  # d: list of metal electrons in 3d (None = used by a ligand pair)
    w=19; o=''; F='#d9ecfa'; X=[4,4+5*w+8,4+6*w+16,4+9*w+24]; y=40
    def put(x,e): return box(x,y,2,BLUE,w,F,BLUE) if e is None else box(x,y,e,'#111',w)
    for i,e in enumerate(d): o+=put(X[0]+i*w,e)
    o+=put(X[1],None)
    for i in range(3): o+=put(X[2]+i*w,None)
    last=X[2]+3*w; first=X[1]
    if outer:
        for i in range(5): o+=put(X[3]+i*w,None if i<2 else 0)
        last=X[3]+2*w; o+=tx(X[3]+2.5*w,22,'4d',sz=14)
    if nd: first=X[0]+(5-nd)*w
    o+=tx(X[0]+2.5*w,22,'3d',sz=14)+tx(X[1]+w/2,22,'4s',sz=14)+tx(X[2]+1.5*w,22,'4p',sz=14)
    o+=f'<path d="M{first+1},56v6H{last-1}v-6" fill="none" stroke="{RED}" stroke-width="1.6"/>'+f'<text x="{(first+last)/2}" y="79" text-anchor="middle" font-size="14" fill="{RED}" {FF}>{name}</text>'
    return svg(X[3]+5*w+4 if outer else last+6,84,o)

# ---- octahedral and tetrahedral splitting of the same ion ----
def octtet():
    ym=110; g=135; o=''; f=lambda x:boxes(x,ym,[0]*5,w=17)
    o+=f(134)+tx(176,ym+32,'d orbitals',sz=13)+tx(176,ym+47,'before splitting',sz=13)
    yt=ym+g*.4; ye=ym-g*.6
    o+=boxes(46,ye,[0]*2,RED,17)+boxes(38,yt,[0]*3,BLUE,17)+lab(86,ye-14,'e','g',RED)+lab(92,yt+5,'t','2g',BLUE)
    d='stroke-dasharray="4 3"'; o+=ln(132,ym,82,ye,'#888',1.2,d)+ln(132,ym,91,yt-8,'#888',1.2,d)
    G=g*4/9; y2=ym-G*.4; y1=ym+G*.6
    o+=boxes(258,y2,[0]*3,BLUE,17)+boxes(266,y1,[0]*2,RED,17)+lab(277,y2-20,'t','2',BLUE)+lab(280,y1+30,'e','',RED)
    o+=ln(221,ym,256,y2,'#888',1.2,d)+ln(221,ym,264,y1,'#888',1.2,d)
    o+=dbl(20,ye,yt)+lab(26,(ye+yt)/2+5,'Δ','o','#333')+dbl(326,y2,y1)+lab(333,(y1+y2)/2+5,'Δ','t','#333')
    o+=tx(63,210,'Octahedral',ex='font-weight="700"')+tx(290,210,'Tetrahedral',ex='font-weight="700"')
    return svg(360,218,o)
# ---- ambidentate ligands ----
def nitro():
    M,N,a,b=(22,60),(78,60),(112,20),(112,100); return svg(135,120,bond(M,N,'M','N')+bond(N,a,'N','O','=')+bond(N,b,'N','O')+tx(22,65.5,'M')+tx(78,65.5,'N',c=RED)+tx(112,25.5,'O')+tx(112,105.5,'O')+tx(127,98,'–',sz=14))
def nito():
    M,O,N,b=(18,60),(66,60),(108,60),(142,24); return svg(165,120,bond(M,O,'M','O')+bond(O,N,'O','N')+bond(N,b,'N','O','=')+tx(18,65.5,'M')+tx(66,65.5,'O',c=RED)+tx(108,65.5,'N')+tx(142,29.5,'O'))
def scn(a,b,c_):
    X=[(18,20),(62,20),(104,20),(146,20)]; L=['M',a,b,c_]
    if a=='S': o=bond(X[0],X[1],'M','S')+bond(X[1],X[2],'S','C')+''.join(ln(113,20+q,137,20+q) for q in(-4,0,4))
    else: o=bond(X[0],X[1],'M','N')+bond(X[1],X[2],'N','C','=')+bond(X[2],X[3],'C','S','=')
    return svg(165,40,o+''.join(tx(x,25.5,l,c=RED if i==1 else '#111') for i,((x,_),l) in enumerate(zip(X,L))))
C='c12-5-'
FIG={
C+'E07s':['Geometrical isomers of [Cr(H<sub>2</sub>O)<sub>4</sub>Cl<sub>2</sub>]<sup>+</sup>',[H(CRC,'cis'),H(CRT,'trans')]],
C+'E08s':['Same metal, same ligands',[H(octtet())],'Δ<sub>t</sub> = (4/9) Δ<sub>o</sub>'],
C+'E21s':['[Co(en)<sub>3</sub>]<sup>3+</sup> and its mirror image',[H(EN1),H(MIR),H(EN2)],'cis-[Co(en)<sub>2</sub>Cl<sub>2</sub>]<sup>+</sup> and its mirror image',[H(CIS1),H(MIR),H(CIS2)],'In each pair, the two forms do not superimpose.'],
C+'E26s':['cis form: two mirror images that do not superimpose',[H(CIS1),H(MIR),H(CIS2)],'trans form: has planes of symmetry, so optically inactive',[H(TR)],'Here M = Co, AA = en, X = Cl'],
C+'E27s':['[MnCl<sub>4</sub>]<sup>2–</sup>: Mn<sup>2+</sup> is 3d<sup>5</sup>',[H(vb([1]*5,0,'sp³'))],'Black arrows = electrons of Mn<sup>2+</sup><br>Blue arrows = lone pairs from Cl<sup>–</sup>'],
C+'E28s':['Co<sup>3+</sup> (3d<sup>6</sup>)',[H(small([2,1,1],[1,1],50),'Weak field: Δ<sub>o</sub> &lt; P'),H(small([2,2,2],[0,0],98),'Strong field: Δ<sub>o</sub> &gt; P')]],
C+'E30s':['[CoF<sub>6</sub>]<sup>3–</sup> &nbsp; Co<sup>3+</sup>, d<sup>6</sup>, weak field',[H(split([2,1,1,1,1],[2,1,1],[1,1],62))],'[Fe(CN)<sub>6</sub>]<sup>4–</sup> &nbsp; Fe<sup>2+</sup>, d<sup>6</sup>, strong field',[H(split([2,1,1,1,1],[2,2,2],[0,0],104))],'[Cu(NH<sub>3</sub>)<sub>6</sub>]<sup>2+</sup> &nbsp; Cu<sup>2+</sup>, d<sup>9</sup>',[H(split([2,2,2,2,1],[2,2,2],[2,1],78))]],
C+'E31s':['Fe<sup>3+</sup> (3d<sup>5</sup>)',[H(small([1,1,1],[1,1],50),'[Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup><br>5 unpaired'),H(small([2,2,1],[0,0],98),'[Fe(CN)<sub>6</sub>]<sup>3–</sup><br>1 unpaired')]],
C+'E33s':['Both octahedral, both Co<sup>3+</sup> (3d<sup>6</sup>)',[H(small([2,1,1],[1,1],50),'[CoF<sub>6</sub>]<sup>3–</sup><br>4 unpaired'),H(small([2,2,2],[0,0],98),'[Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup><br>0 unpaired')]],
C+'E35s':['Nitrite ion, NO<sub>2</sub><sup>–</sup>',[H(nitro(),'nitrito-N'),H(nito(),'nitrito-O')],'Thiocyanate ion, SCN<sup>–</sup>',[H(scn('S','C','N'),'thiocyanato-S'),H(scn('N','C','S'),'thiocyanato-N')],'The red atom is the donor atom.'],
C+'E46s':['[CoF<sub>6</sub>]<sup>3–</sup> &nbsp; Co<sup>3+</sup>, d<sup>6</sup>, weak field',[H(split([2,1,1,1,1],[2,1,1],[1,1],62))],'[Co(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> &nbsp; Co<sup>2+</sup>, d<sup>7</sup>, weak field',[H(split([2,2,1,1,1],[2,2,1],[1,1],62))],'[Co(CN)<sub>6</sub>]<sup>3–</sup> &nbsp; Co<sup>3+</sup>, d<sup>6</sup>, strong field',[H(split([2,1,1,1,1],[2,2,2],[0,0],104))]],
C+'E46bs':['[FeF<sub>6</sub>]<sup>3–</sup> &nbsp; Fe<sup>3+</sup>, d<sup>5</sup>, weak field',[H(split([1,1,1,1,1],[1,1,1],[1,1],62))],'[Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> &nbsp; Fe<sup>2+</sup>, d<sup>6</sup>, weak field',[H(split([2,1,1,1,1],[2,1,1],[1,1],62))],'[Fe(CN)<sub>6</sub>]<sup>4–</sup> &nbsp; Fe<sup>2+</sup>, d<sup>6</sup>, strong field',[H(split([2,1,1,1,1],[2,2,2],[0,0],104))]],
C+'E47s':['[Mn(CN)<sub>6</sub>]<sup>3–</sup> &nbsp; Mn<sup>3+</sup>, 3d<sup>4</sup>',[H(vb([2,1,1,None,None],2,'d²sp³'))],'[Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> &nbsp; Co<sup>3+</sup>, 3d<sup>6</sup>',[H(vb([2,2,2,None,None],2,'d²sp³'))],'[Cr(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> &nbsp; Cr<sup>3+</sup>, 3d<sup>3</sup>',[H(vb([1,1,1,None,None],2,'d²sp³'))],'[FeCl<sub>6</sub>]<sup>4–</sup> &nbsp; Fe<sup>2+</sup>, 3d<sup>6</sup>',[H(vb([2,1,1,1,1],0,'sp³d²',outer=True))],'Black arrows = metal electrons, blue arrows = ligand pairs'],
C+'E48s':[[H(SA,'A: complex ion of [Co(NH<sub>3</sub>)<sub>5</sub>(SO<sub>4</sub>)]Cl')],[H(SB,'B: complex ion of [Co(NH<sub>3</sub>)<sub>5</sub>Cl]SO<sub>4</sub>')]],
C+'E50s':['Same metal, same ligands',[H(octtet())],'Δ<sub>t</sub> = (4/9) Δ<sub>o</sub>'],
}
