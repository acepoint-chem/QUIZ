from fig import *
from math import atan2,cos,sin,sqrt
FF='font-family="DejaVu Sans,Arial"'; BL,RD='#00427a','#c0392b'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,sz=14,a='middle',col='#111',w=400,ex=''):
    s=re.sub(r'_(\{[^}]*\}|\w)',lambda m:f'<tspan dy="4" font-size="70%">{m[1].strip("{}")}</tspan><tspan dy="-4">\u200b</tspan>',s)
    s=re.sub(r'\^(\{[^}]*\}|\S)',lambda m:f'<tspan dy="-5" font-size="70%">{m[1].strip("{}")}</tspan><tspan dy="5">\u200b</tspan>',s)
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {ex} {FF}>{s}</text>'
def ln(x1,y1,x2,y2,col='#111',w=1.7,dash=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def arr(x1,y1,x2,y2,col=RD,w=1.8,h=8):
    a=atan2(y2-y1,x2-x1); p=' '.join(f'{x2-h*cos(a+t):.1f},{y2-h*sin(a+t):.1f}' for t in(.42,-.42))
    return ln(x1,y1,x2-h*.7*cos(a),y2-h*.7*sin(a),col,w)+f'<polygon points="{x2:.1f},{y2:.1f} {p}" fill="{col}"/>'
def svg(w,h,s): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
YL='Λ_m (S cm^2 mol^{–1})'; XL='√c (mol L^{–1})^{½}'
def plot(pts,x1,y0,y1,xt,yt,ic,sl,note,xe,nx,ny):
    L,R,TP,B=62,340,14,236; X=lambda x:L+(R-L)*x/x1; Y=lambda y:B-(B-TP)*(y-y0)/(y1-y0); o=ln(L,TP,L,B)+ln(L,B,R,B)
    for t in xt: o+=ln(X(t),B,X(t),B+5)+tx(f'{X(t):.1f}',B+20,f'{t:g}',13)
    for t in yt: o+=ln(L-5,Y(t),L,Y(t))+tx(L-8,f'{Y(t)+5:.1f}',f'{t:g}',13,'end')+(ln(L,Y(t),R,Y(t),'#dfe6ec',1) if t>y0 else '')
    s=pts[0][0]
    o+=ln(X(0),Y(ic),X(s),Y(ic-sl*s),RD,1.8,'5 4')+ln(X(s),Y(ic-sl*s),X(xe),Y(ic-sl*xe),RD,2)
    for x,y in pts: o+=f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="{BL}"/>'
    o+=arr(nx-4,ny-5,X(0)+5,Y(ic)-1,BL,1.4,7)+tx(nx,ny,note,14,'start',BL,700)
    o+=tx((L+R)/2,B+42,XL)+tx(14,(TP+B)/2,YL,14,ex=f'transform="rotate(-90 14 {(TP+B)/2})"')
    return svg(350,286,o)
kcl=[(sqrt(c),l) for c,l in((.000198,148.61),(.000309,148.29),(.000521,147.81),(.000989,147.09))]
nacl=[(sqrt(c),l) for c,l in((.001,123.7),(.01,118.5),(.02,115.75),(.05,111.06),(.1,106.74))]
def cell():
    o=''
    for x,c in((30,'#e3eef7'),(210,'#f1f1f1')):
        o+=f'<rect x="{x}" y="150" width="110" height="90" fill="{c}"/><path d="M{x},118V240H{x+110}V118" fill="none" stroke="#111" stroke-width="1.8"/>'+ln(x,150,x+110,150,'#6a8fae',1.2)
    o+='<path d="M107,205V100H243V205" fill="none" stroke="#111" stroke-width="17"/><path d="M107,204V100H243V204" fill="none" stroke="#fdeecb" stroke-width="13.6"/>'+tx(175,86,'salt bridge',13)
    for x,c in((52,'#9aa5b1'),(284,'#d5dade')): o+=f'<rect x="{x}" y="80" width="14" height="135" fill="{c}" stroke="#111" stroke-width="1.3"/>'
    o+='<path d="M59,80V32H157M193,32H291V80" fill="none" stroke="#111" stroke-width="1.7"/><circle cx="175" cy="32" r="18" fill="#fff" stroke="#111" stroke-width="1.7"/>'+tx(175,38,'V',16,w=700)
    o+=arr(84,20,132,20)+tx(106,13,'e^–',14,col=RD)+arr(218,20,266,20)+tx(240,13,'e^–',14,col=RD)
    o+=tx(44,100,'Zn',14,'end',w=700)+tx(306,100,'Ag',14,'start',w=700)+tx(44,74,'–',20,'end',BL,700)+tx(306,74,'+',18,'start',BL,700)
    o+=tx(85,230,'Zn^{2+}(aq)',14)+tx(265,230,'Ag^+(aq)',14)
    o+=tx(85,262,'Anode',14,w=700)+tx(265,262,'Cathode',14,w=700)+tx(85,282,'Zn → Zn^{2+} + 2e^–',13)+tx(265,282,'2Ag^+ + 2e^– → 2Ag',13)
    return svg(350,290,o)
def sw():
    o=ln(48,14,48,230)+ln(48,230,335,230)+ln(48,52,300,92,BL,2.2)
    o+=f'<path d="M58,24C64,150 84,196 300,212" fill="none" stroke="{RD}" stroke-width="2.2"/>'
    o+=tx(215,54,'strong electrolyte (KCl)',14,col=BL,w=700)+tx(228,150,'weak electrolyte (CH_3COOH)',14,col=RD,w=700)+tx(42,57,'Λ°_m',13,'end',BL)
    return svg(350,262,o+tx(190,253,XL)+tx(14,140,YL,14,ex='transform="rotate(-90 14 140)"'))
FIG={
'c12-2-S06s':['Λ<sub>m</sub> of KCl against √c at 298 K',[H(plot(kcl,.036,146.6,150.2,(0,.01,.02,.03),(147,148,149,150),149.83,87.45,'Λ°_m = 149.8',.034,110,34))]],
'c12-2-N03s':['Zinc–silver galvanic cell',[H(cell())]],
'c12-2-N07s':['Change of Λ<sub>m</sub> with concentration',[H(sw())]],
'c12-2-N10s':['Λ<sub>m</sub> of NaCl against √c at 298 K',[H(plot(nacl,.34,104,128,(0,.1,.2,.3),(105,110,115,120,125),124.75,59.04,'Λ°_m ≈ 125',.33,125,37))]],
}
