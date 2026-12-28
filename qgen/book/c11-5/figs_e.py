import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import math
FF='font-family="DejaVu Sans,Arial"'
RED,BLUE,GRN,G='#c0392b','#0b6fb8','#1e7d46','#777'
def H(s,label=''): return ('h',s,label)
def sb(s):
    f=lambda m:f'<tspan baseline-shift="sub" font-size="72%">{m[1]}</tspan>'
    return re.sub(r'_(\w)',f,re.sub(r'_\{([^}]*)\}',f,s))
def tx(x,y,s,a='middle',sz=15,c='#111',ex=''): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" fill="{c}" {FF} {ex}>{sb(s)}</text>'
def ln(x1,y1,x2,y2,c='#111',w=1.7,ex=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {ex}/>'
def ds(x1,y1,x2,y2,c=G): return ln(x1,y1,x2,y2,c,1.3,'stroke-dasharray="5 4"')
def hd(x,y,a,c,s=10): p=' '.join(f'{x-s*math.cos(a+t):.1f},{y-s*math.sin(a+t):.1f}' for t in(.42,-.42)); return f'<polygon points="{x:.1f},{y:.1f} {p}" fill="{c}"/>'
def arw(x1,y1,x2,y2,c='#111',w=1.8): a=math.atan2(y2-y1,x2-x1); return ln(x1,y1,x2-6*math.cos(a),y2-6*math.sin(a),c,w)+hd(x2,y2,a,c)
def dbl(x,y1,y2,c=RED): return arw(x,(y1+y2)/2,x,y1,c)+arw(x,(y1+y2)/2,x,y2,c)
def svg(w,h,o): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>'
def poly(P,c='none',f='none',w=2.2): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in P)}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
def ax(x0,y0,w,h,xl='Volume',yl='Pressure'):
    return arw(x0,y0,x0+w,y0)+arw(x0,y0,x0,y0-h)+tx(x0+w/2,y0+42,xl+' →')+tx(0,0,yl+' →',ex=f'transform="translate({x0-42:.0f},{y0-h/2:.0f}) rotate(-90)"')
def cv(f,a,b,n=60): return [(a+(b-a)*i/n,f(a+(b-a)*i/n)) for i in range(n+1)]
FIG={}
# ---- E8 : reversible and irreversible compression
def e8(kind):
    x0,y0=66,220; f=lambda x:y0-11500/(x-x0+22); Vf,Vi=x0+50,x0+215; o=''
    if kind: 
        st=[Vf,x0+88,x0+140,Vi]; P=[]
        for a,b in zip(st,st[1:]): o+=f'<rect x="{a}" y="{f(a):.1f}" width="{b-a}" height="{y0-f(a):.1f}" fill="#fbdcc4" stroke="{RED}" stroke-width="1.6"/>'
        o+=poly(cv(f,x0+40,x0+240),BLUE)
    else: o+=poly([(Vf,y0)]+cv(f,Vf,Vi)+[(Vi,y0)],'none','#cfe6f7')+ds(Vf,f(Vf),Vf,y0)+ds(Vi,f(Vi),Vi,y0)+poly(cv(f,x0+40,x0+240),BLUE); 
    if not kind: x=x0+120; a=math.atan2(f(x-3)-f(x+3),-6); o+=hd(x,f(x),a,BLUE,13)
    else: o+=arw(x0+205,f(x0+140)-14,x0+160,f(x0+140)-14,RED)
    return svg(330,270,o+ax(x0,y0,255,205)+tx(Vf,y0+18,'V_f')+tx(Vi,y0+18,'V_i'))
FIG['c11-5-E08s']=['Reversible: area under the curve',[H(e8(0))],'Irreversible (3 steps): larger area',[H(e8(1))]]
# ---- E31 cycle
def e31():
    x0,y0=66,240; a,b=x0+55,x0+220; f=lambda x:y0-10600/(x-x0+4); y1,y2=f(a),f(b); o=poly(cv(f,a,b),BLUE)+ln(b,y2,a,y2,BLUE,2.2)+ln(a,y2,a,y1,BLUE,2.2)
    x=x0+110; o+=hd(x,f(x),math.atan2(f(x+3)-f(x-3),6),BLUE,13)+hd((a+b)/2-8,y2,math.pi,BLUE,13)+hd(a,(y1+y2)/2-6,-math.pi/2,BLUE,13)
    return svg(330,290,o+ax(x0,y0,250,225)+tx(a,y1-8,'1',c=RED,sz=17)+tx(b+13,y2+5,'2',c=RED,sz=17)+tx(a-13,y2+6,'3',c=RED,sz=17))
FIG['c11-5-E31']=[[H(e31())]]
# ---- E45 cylinder and graph
def cyl():
    L,R,o=80,230,''
    def piston(y,c,fl,da=''): return f'<rect x="{L+2}" y="{y}" width="{R-L-4}" height="14" fill="{fl}" stroke="{c}" stroke-width="1.6" {da}/><rect x="{(L+R)/2-9}" y="{y-44}" width="18" height="44" fill="{fl}" stroke="{c}" stroke-width="1.6" {da}/>'
    o+=f'<rect x="{L}" y="169" width="{R-L}" height="111" fill="#e3f1fb"/>'+piston(65,G,'#f6f6f6','stroke-dasharray="5 4"')+piston(155,BLUE,'#cfe0ec')
    o+=ln(L,40,L,280,w=2.4)+ln(R,40,R,280,w=2.4)+ln(L,280,R,280,w=2.4)+arw(185,15,185,60,RED,2.2)+tx(195,30,'p_{ext}','start',c=RED)
    o+=tx(R+10,85,'V_I (start)','start')+tx(R+10,174,'V_{II} (end)','start')+tx((L+R)/2,232,'ideal gas')
    return svg(340,290,o)
FIG['c11-5-E45']=[[H(cyl())]]
def e45s():
    x0,y0=66,230; a,b,t=x0+65,x0+195,y0-150
    o=f'<rect x="{a}" y="{t}" width="{b-a}" height="{y0-t}" fill="#cfe6f7" stroke="{BLUE}" stroke-width="1.8"/>'+ds(x0,t,a,t)+arw(b,t,(a+b)/2-10,t,BLUE,2.4)
    o+=tx(x0-8,t+5,'p_{ext}','end')+tx(a-2,t-9,'A',c=RED)+tx(b+2,t-9,'B',c=RED)+tx((a+b)/2,t+62,'Area =',sz=14)+tx((a+b)/2,t+84,'p_{ext}(V_I – V_{II})',sz=14)
    return svg(330,280,o+arw(x0,y0,x0+250,y0)+arw(x0,y0,x0,y0-205)+tx(a,y0+19,'V_{II}')+tx(b,y0+19,'V_I')+tx(x0+125,y0+42,'Volume →')+tx(0,0,'Pressure →',ex=f'transform="translate({x0-50},{y0-70}) rotate(-90)"'))
FIG['c11-5-E45s']=[[H(e45s())]]
# ---- E46 reversible compression
def isoth(o,la,lb,pa,pb,x0=76,y0=230,ext='',k=9000,sh=8):
    a,b=x0+45,x0+200; f=lambda x:y0-k/(x-x0+sh)
    base=ds(x0,f(a),a,f(a))+ds(x0,f(b),b,f(b))+ds(a,f(a),a,y0)+ds(b,f(b),b,y0)+poly(cv(f,x0+36,x0+235),BLUE)
    return svg(340,280,o(a,b,f,y0)+base+arw(x0,y0,x0+250,y0)+arw(x0,y0,x0,y0-215)+tx(a,y0+19,la)+tx(b,y0+19,lb)+tx(x0-7,f(a)+5,pa,'end')+tx(x0-7,f(b)+5,pb,'end')+tx(x0+125,y0+42,'Volume →')+tx(0,0,'Pressure →',ex=f'transform="translate({x0-42},{y0-105}) rotate(-90)"'))
def o46(a,b,f,y0): x=a+45; return poly([(a,y0)]+cv(f,a,b)+[(b,y0)],'none','#cfe6f7')+hd(x,f(x),math.atan2(f(x-3)-f(x+3),-6),BLUE,13)+tx(a+18,y0-16,'area = w','start',sz=14)+tx(b+6,f(b)-10,'start','start',sz=13,c=RED)+tx(a+9,f(a)+2,'end','start',sz=13,c=RED)
FIG['c11-5-E46s']=[[H(isoth(o46,'V_f','V_i','p_f','p_i'))]]
# ---- E62
def o62(a,b,f,y0):
    x=a+30
    return f'<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#fbdcc4"/><line x1="0" y1="0" x2="0" y2="8" stroke="{RED}" stroke-width="1.6"/></pattern></defs>'+poly([(a,f(b))]+cv(f,a,b),'none','#cfe6f7')+f'<rect x="{a}" y="{f(b):.1f}" width="{b-a}" height="{y0-f(b):.1f}" fill="url(#h)"/>'+hd(x,f(x),math.atan2(f(x+3)-f(x-3),6),BLUE,13)+tx(a+58,f(a)+28,'isothermal curve','start',sz=13,c=BLUE)+tx(a+26,f(b)-10,'1',c=BLUE,sz=16)
def key(): return svg(340,52,f'<rect x="14" y="4" width="22" height="15" fill="#cfe6f7" stroke="{BLUE}"/><rect x="14" y="31" width="22" height="15" fill="#fbdcc4" stroke="{RED}"/>'+''.join(ln(x,46,x+11 if x<30 else 36,31 if x<30 else 38,RED,1.3) for x in(14,20,25))+tx(44,17,'area 1: extra work if reversible','start',sz=14)+tx(44,44,'area 2: work against constant p_f','start',sz=14))
FIG['c11-5-E62s']=[[H(isoth(o62,'V_i','V_f','p_i','p_f'))],[H(key())]]
# ---- E47 two energy diagrams, E48
def lev(up,yl,xl,l1,l2,mid,w=340):
    x0,y0=66,220; A,B=(165,70) if up else (70,165)
    o=ln(x0,A,x0+85,A,BLUE,3)+ln(x0+150,B,x0+250,B,BLUE,3)+(ds(x0+85,A,x0+205,A) if up else ds(x0+85,A,x0+190,A))+ds(x0,B,x0+150,B)
    X=x0+180; o+=(arw(X,A,X,B,RED,2.2))
    for i,t in enumerate(mid): o+=tx(X+9,112+i*18,t,'start',sz=13,c=RED)
    o+=tx(x0+8,A-9 if not up else A+20,l1,'start',sz=14)+tx(x0+155,B-9 if up else B+20,l2,'start',sz=14)
    return svg(w,265,o+arw(x0,y0,x0+262,y0)+arw(x0,y0,x0,y0-200)+tx(x0+125,y0+32,xl+' →')+tx(0,0,yl+' →',ex=f'transform="translate({x0-38},{y0-95}) rotate(-90)"'))
FIG['c11-5-E47s']=['(a) Stone thrown up to the roof',[H(lev(1,'Potential energy','Height','On the ground','On the roof',['energy given','to the stone']))],'(b) Formation of HCl(g)',[H(lev(0,'Enthalpy, H','Reaction coordinate','½H₂ + ½Cl₂','HCl',['Δ_rH° =','–92.32','kJ mol⁻¹']))]]
def e48():
    s=lev(1,'Enthalpy, H','Reaction coordinate','Reactants','Products',['Δ_rH: net','heat absorbed'])
    return s.replace('</svg>',tx(60,170,'H_r','end')+tx(60,75,'H_p','end')+'</svg>').replace('translate(28,','translate(22,')
FIG['c11-5-E48']=[[H(e48())]]
# ---- E49
def e49():
    x0,y0=76,240; X=lambda v:x0+v*7.6; Y=lambda p:y0-p*90; o=poly([(X(v),Y(24.8/v)) for v in [12.4+i*.2 for i in range(63)]],BLUE,w=2.4)
    x=X(16.6); o+=hd(x,Y(24.8/16.6),math.atan2(Y(24.8/17)-Y(24.8/16.2),X(17)-X(16.2)),BLUE,13)
    for v,p in((12.4,2),(24.8,1)): o+=ds(x0,Y(p),X(v),Y(p))+ds(X(v),Y(p),X(v),y0)+f'<circle cx="{X(v):.1f}" cy="{Y(p)}" r="4" fill="{RED}"/>'+tx(x0-8,Y(p)+5,f'{p}.0','end')+tx(X(v),y0+19,f'{v}')
    return svg(345,290,o+arw(x0,y0,x0+250,y0)+arw(x0,y0,x0,y0-225)+tx(X(12.4)+8,Y(2)-6,'State (1)','start',sz=14)+tx(X(24.8)-4,Y(1)-11,'State (2)','start',sz=14)+tx(x0+125,y0+42,'V (L) →')+tx(0,0,'p (bar) →',ex=f'transform="translate({x0-46},{y0-115}) rotate(-90)"'))
FIG['c11-5-E49']=[[H(e49())]]
# ---- E60 Born-Haber
def e60():
    o='';L=lambda x1,x2,y,t,a=None: ln(x1,y,x2,y,BLUE,2.6)+tx((x1+x2)/2 if a is None else a,y-7,t,sz=13)
    y=dict(el=330,s=285,i=165,b=125,x=215 if 0 else 200,n=430)
    o+=L(10,350,y['el'],'')+tx(15,y['el']-7,'Na(s) + ½Cl₂(g)','start',sz=13)
    o+=L(10,180,y['s'],'')+tx(15,y['s']-7,'Na(g) + ½Cl₂(g)','start',sz=13)
    o+=L(10,215,y['i'],'')+tx(15,y['i']-7,'Na⁺(g) + e⁻ + ½Cl₂(g)','start',sz=13)
    o+=L(10,350,85,'')+tx(15,78,'Na⁺(g) + e⁻ + Cl(g)','start',sz=13)
    o+=L(215,350,y['x'],'')+tx(217,y['x']+18,'Na⁺(g) + Cl⁻(g)','start',sz=13)
    o+=L(10,350,y['n'],'')+tx(15,y['n']+18,'NaCl(s)','start',sz=13)
    def st(x,a,b,t,up=1,c=RED,sd='start'): return arw(x,a,x,b,c)+tx(x+(8 if sd=='start' else -8),(a+b)/2+5,t,sd,13,c)
    o+=st(150,330,285,'1: +108.4')+st(150,285,165,'2: +496')+st(172,165,85,'3: +121')+st(245,85,200,'4: –348.6',c=GRN)+st(60,330,430,'–411.2 (formation)',c=GRN)+st(342,430,200,'Lattice: +788',sd='end')
    return svg(360,455,o).replace('height="455" viewBox="0 0 360 455"','height="400" viewBox="0 55 360 400"')
FIG['c11-5-E60s']=['Born–Haber cycle for NaCl (kJ mol⁻¹)',[H(e60())]]
