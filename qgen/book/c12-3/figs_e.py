import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import math
B,R,G='#0b6fb8','#c0392b','#1e8449'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,a='middle',sz=14,col='#111',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{col}" font-family="DejaVu Sans,Arial" {ex}>{s}</text>'
def vt(x,y,s,sz=14): return tx(x,y,s,sz=sz,ex=f'transform="rotate(-90 {x} {y})"')
def ln(x1,y1,x2,y2,col='#555',w=1.3,d=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def pl(P,col=B,w=2.4): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in P)}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def head(x,y,d,col): # small arrow head; d = u,d,l,r
    a={'u':'l-4,8 h8','d':'l-4,-8 h8','l':'l8,-4 v8','r':'l-8,-4 v8'}[d]; return f'<path d="M{x},{y} {a} z" fill="{col}"/>'
def svg(w,h,s): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def dbl(x,y1,y2,col): return ln(x,y1,x,y2,col,1.5)+head(x,y1,'u',col)+head(x,y2,'d',col)
# small graph 172 x 150, plot area x 36..166, y 8..118 ; f(u) for u in 0..1 gives 0..1
def pt(u,v): return 36+130*u,118-110*v
def small(yl,xl,curves,extra=''):
    s=ln(36,4,36,118,'#111',1.6)+ln(36,118,168,118,'#111',1.6)+vt(14,62,yl,13)+tx(100,138,xl,sz=13)
    for f,a,b,*c in curves: s+=pl([pt(a+(b-a)*i/60,f(a+(b-a)*i/60)) for i in range(61)],*(c or [B]))
    return svg(172,146,s+extra)
def lab(u,v,s,col=B): x,y=pt(u,v); return tx(f'{x:.0f}',f'{y:.0f}',s,sz=13,col=col)
four=lambda a: [[H(a[0],'Graph P'),H(a[1],'Graph Q')],[H(a[2],'Graph R'),H(a[3],'Graph S')]]
line=lambda m,c0: (lambda u: m*u+c0)
# energy diagram path
def hump(x0,xp,x1,yr,yp,yd): 
    a,b=xp-x0,x1-xp
    return f'M{x0},{yr} C{x0+.55*a},{yr} {xp-.45*a},{yp} {xp},{yp} C{xp+.45*b},{yp} {xp+.45*b},{yd} {x1},{yd}'
def path(d,col=B,dash=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def E4():
    s=ln(40,12,40,226,'#111',1.6)+ln(40,226,335,226,'#111',1.6)+vt(20,120,'Energy →')+tx(190,246,'Reaction coordinate →')
    s+=path(hump(60,170,285,190,38,115))+tx(170,26,'Activated complex')
    s+=ln(150,115,290,115)+ln(60,190,200,190)+dbl(170,40,113,R)+dbl(170,117,188,G)
    s+=tx(178,86,'E₁','start',15,R)+tx(178,160,'E₂','start',15,G)+tx(92,210,'Reactants')+tx(278,135,'Products')
    return svg(345,252,s)
def energy(yr,yd):  # 172 wide
    s=ln(30,8,30,150,'#111',1.6)+ln(30,150,170,150,'#111',1.6)+vt(16,80,'Energy →',13)+tx(98,168,'Reaction coordinate →','middle',13)
    s+=path(hump(38,95,155,yr,28,yd))+tx(95,20,'Activated complex','middle',13)+tx(36,yr+17,'Reactants','start',13)+tx(170,yd+17,'Products','end',13)
    return svg(178,174,s)
def E8():
    c,s_=.00045,.0125; V=lambda t: .82+s_*(t-40)-(.0002 if t<40 else c)*(t-40)**2 if t<53.9 else .82+s_*13.9-c*13.9**2
    T=lambda t:.82+s_*(t-40); X=lambda t:48+4.6*t; Y=lambda v:290-262*v
    s=ln(48,8,48,290,'#111',1.6)+ln(48,290,345,290,'#111',1.6)
    s+=pl([(X(t/2),Y(V(t/2))) for t in range(0,125)])
    s+=pl([(X(10),Y(T(10))),(X(55),Y(T(55)))],R,1.8)
    for t,v,n,dy in((20,T(20),'V₁',5),(30,T(30),'V₂',5),(40,V(40),'V₃',5),(50,V(50),'V₄',9),(50,T(50),'V₅',2)):
        s+=ln(48,Y(v),X(t),Y(v),'#777',1.1,'4 3')+tx(42,Y(v)+dy,n,'end',14)
        s+=f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="3" fill="{R if n!="V₄" else B}"/>'
    for t in(20,30,40,50): s+=ln(X(t),290,X(t),Y(max(T(t),V(t))),'#777',1.1,'4 3')+tx(X(t),307,t)
    s+=tx(42,305,'O','end')+tx(195,328,'Time in seconds →')+vt(13,150,'Volume of H₂ →')
    s+=tx(316,150,'curve',sz=14,col=B)+ln(312,137,X(53),Y(V(53))+3,B,1)+tx(314,205,'tangent','middle',14,R)+tx(314,222,'at 40 s','middle',14,R)+ln(284,196,X(36),Y(T(36))+4,R,1)
    return svg(350,335,s)
def E20():
    dec=lambda u:.10+.82*math.exp(-6*u); up=lambda u:.82*(1-math.exp(-6*u)); g=lambda u:.03+.0038*math.exp(5.3*u) 
    f=lambda c,e: small('Concentration →','Time →',c,e)
    a='#c0392b'
    return four([f([(dec,0,1),(g,0,1,a)],lab(.55,.22,'[A]')+lab(.80,.72,'[B]',a)),
     f([(line(.85,.03),0,1,a),(dec,0,1)],lab(.85,.20,'[A]')+lab(.62,.75,'[B]',a)),
     f([(dec,0,1),(up,0,1,a)],lab(.85,.20,'[A]')+lab(.85,.90,'[B]',a)),
     f([(dec,0,1,a),(up,0,1)],lab(.85,.20,'[B]',a)+lab(.85,.90,'[A]'))])
def E31():
    sq=lambda u:.62 if u<=.66 else .62-.6*min(1,(u-.66)/.03)
    dec=lambda u:.12+.80*math.exp(-3.5*u)
    return four([small('[Reactant] →','Time →',[(dec,0,.95)]),small('Reaction rate →','Time →',[(sq,0,.95)]),
     small('[Reactant] →','Time →',[(line(-.95,.88),0,.8)],lab(.70,.68,'slope = –k')),small('Reaction rate →','Time →',[(line(.95,0),0,.9)])])
def E32():
    return four([small('t½ →','[R]₀ →',[(lambda u:.6,0,.95)]),small('t½ →','[R]₀ →',[(line(-1,.88),0,.88)]),
     small('Product, [P] →','Time →',[(lambda u:.08+.85*math.exp(-6*u),0.02,.85)]),small('log ([R]₀ ÷ [R]) →','Time →',[(line(.95,0),0,.9)],lab(.74,.27,'slope =')+lab(.74,.12,'k ÷ 2.303'))])
def E53():
    return four([small('Rate →','Concentration →',[(line(1,0),0,.85)]),small('Rate →','Concentration →',[(lambda u:.75,0,.9)]),
     small('Concentration →','Time →',[(line(-1,.9),0,.85)]),small('log (conc.) →','Time →',[(line(-1,.9),0,.85)])])
def E6():
    f=lambda c: small('ln k →','1/T →',c)
    return four([f([(line(.75,.12),0,.85)]),f([(line(.95,0),0,.9)]),f([(lambda u:.8*(u-.14),.14,.95)]),f([(line(-1,.88),0,.88)])])
def E42():
    s=ln(48,10,48,190,'#111',1.6)+ln(48,190,310,190,'#111',1.6)+pl([(48,38),(250,165)])+tx(178,213,'Time, t →')+vt(26,100,'[A] →')+tx(215,60,'A → B','middle',15)
    return svg(320,220,s)
def MB(ea=True):
    f=lambda E,T: 2/math.sqrt(math.pi)*T**-1.5*math.sqrt(E)*math.exp(-E/T)
    X=lambda E:46+48*E; Y=lambda v:220-380*v; o=''
    Ea=3.2
    for T,col in((1.7,'#f1948a'),(1,'#7fb3d5')):
        P=[(X(Ea),220)]+[(X(Ea+i*.05),Y(f(Ea+i*.05,T))) for i in range(int((6.1-Ea)/.05)+1)]+[(X(6.1),220)]
        o+=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in P)}" fill="{col}" fill-opacity=".75"/>'
    for T,col in((1,B),(1.7,R)):
        o+=pl([(X(i*.03),Y(f(i*.03,T))) for i in range(0,204)],col); m=T/2
        o+=ln(X(m),220,X(m),Y(f(m,T)),col,1.2,'4 3')
    o+=ln(46,10,46,220,'#111',1.6)+ln(46,220,345,220,'#111',1.6)+ln(X(Ea),220,X(Ea),120,'#111',1.6)+tx(X(Ea),112,'Eₐ',sz=15)
    o+=tx(112,46,'lower temperature T₁','start',14,B)+tx(142,86,'higher temperature T₂','start',14,R)
    o+=tx(195,242,'Kinetic energy →')+vt(24,120,'Fraction of molecules →')
    return svg(350,250,o)
def E64s():
    s=ln(40,12,40,256,'#111',1.6)+ln(40,256,345,256,'#111',1.6)+vt(20,130,'Energy →')+tx(190,276,'Reaction coordinate →')
    s+=path(hump(58,180,310,160,40,215))+path(hump(58,180,310,160,98,215),G,'6 4')
    s+=tx(180,28,'without catalyst','middle',14,B)+tx(173,144,'with catalyst','middle',14,G)
    s+=tx(82,180,'Reactants')+tx(300,236,'Products')
    s+=ln(120,160,338,160,'#777',1.1,'4 3')+ln(310,215,338,215,'#777',1.1,'4 3')+dbl(328,162,213,R)+tx(320,193,'ΔH','end',15,R)
    return svg(350,282,s)
def E65s():
    V=lambda t:.10+.85*math.exp(-t/28); X=lambda t:52+4.2*t; Y=lambda v:235-225*v
    s=ln(52,8,52,235,'#111',1.6)+ln(52,235,345,235,'#111',1.6)+pl([(X(t),Y(V(t))) for t in range(0,69)])
    a,b,m=8,50,24; k=-(.85/28)*math.exp(-m/28)
    s+=ln(X(a),Y(V(a)),X(b),Y(V(b)),G,1.8,'7 4')+pl([(X(t),Y(V(m)+k*(t-m))) for t in(4,46)],R,1.8)
    for t,n in((a,'t₁'),(m,'t'),(b,'t₂')): s+=ln(X(t),235,X(t),Y(V(t)),'#777',1.1,'4 3')+tx(X(t),253,n)
    for t,n in((a,'[R]₁'),(b,'[R]₂')): s+=ln(52,Y(V(t)),X(t),Y(V(t)),'#777',1.1,'4 3')+tx(48,Y(V(t))+5,n,'end',13)
    s+=f'<circle cx="{X(m):.1f}" cy="{Y(V(m)):.1f}" r="3.5" fill="{R}"/>'
    s+=tx(150,40,'slope of chord','start',14,G)+tx(150,58,'gives average rate','start',14,G)+ln(148,50,X(14),Y(V(a)+(V(b)-V(a))*6/42)-3,G,1)
    s+=tx(196,100,'slope of tangent at t','start',14,R)+tx(196,118,'gives rate at t','start',14,R)+ln(193,112,X(27),Y(V(m)+k*3)-4,R,1)
    s+=tx(200,275,'Time →')+vt(13,170,'Concentration of R →')
    return svg(352,282,s)
def ball(x,y,r,t,col): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#333" stroke-width="1.2"/>'+tx(x,y+5,t,sz=14)
def E62s(ok):
    o=ball(38,40,17,'OH','#f5b7b1')+tx(61,28,'–','middle',16)+ln(68,40,104,40,'#111',1.6)+head(108,40,'r','#111')
    if ok: o+=ln(140,40,190,40,'#333',4)+ball(140,40,20,'CH₃','#d5d8dc')+ball(190,40,20,'Br','#edbb99')+tx(180,84,'OH⁻ strikes the C side → CH₃OH + Br⁻')
    else: o+=ln(140,40,190,40,'#333',4)+ball(140,40,20,'Br','#edbb99')+ball(190,40,20,'CH₃','#d5d8dc')+tx(180,84,'OH⁻ strikes the Br side → no product')
    return svg(350,92,o)
FIG={
'c12-3-E04':[[H(E4())]],
'c12-3-E06':E6(),
'c12-3-E08':[[H(E8())]],
'c12-3-E13':[[H(energy(75,122),'Graph P'),H(energy(122,75),'Graph Q')],[H(energy(105,105),'Graph R')]],
'c12-3-E20':E20(),
'c12-3-E31':E31(),
'c12-3-E32':E32(),
'c12-3-E42':[[H(E42())]],
'c12-3-E53':E53(),
'c12-3-E62s':['Proper orientation',[H(E62s(1))],'Improper orientation',[H(E62s(0))]],
'c12-3-E63s':[[H(MB())]],
'c12-3-E64s':[[H(E64s())]],
'c12-3-E65s':[[H(E65s())]],
}
