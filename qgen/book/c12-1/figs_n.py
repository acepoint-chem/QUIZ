import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
X=[0,.118,.234,.36,.508,.582,.645,.721]; AC=[0,54.9,110.1,202.4,322.7,405.9,454.1,521.1]; CH=[632.8,548.1,469.4,359.7,257.7,193.6,161.2,120.7]
px=lambda x:58+x*285; py=lambda p:372-p*0.44
T=lambda x,y,t,f='#111',a='middle',w=400,e='':f'<text x="{x}" y="{y}" font-size="13" font-family="DejaVu Sans,Arial" fill="{f}" text-anchor="{a}" font-weight="{w}" {e}>{t}</text>'
s='<svg xmlns="http://www.w3.org/2000/svg" width="360" height="420" viewBox="0 0 360 420">'
for p in range(0,801,100): s+=f'<path d="M{px(0)},{py(p):.1f}H{px(1)}" stroke="#ddd"/>'+T(px(0)-6,py(p)+4.5,p,a='end')
for i in range(0,11,2): s+=f'<path d="M{px(i/10):.1f},{py(0)}V{py(800)}" stroke="#ddd"/>'+T(f'{px(i/10):.1f}',py(0)+18,f'{i/10:.1f}')
s+=f'<rect x="{px(0)}" y="{py(800)}" width="285" height="352" fill="none" stroke="#333" stroke-width="1.5"/>'
C={'t':'#6a1b9a','a':'#1565c0','c':'#c0392b'}
for k,p,q in(('t',632.8,741.8),('a',0,741.8),('c',632.8,0)): s+=f'<path d="M{px(0)},{py(p):.1f}L{px(1)},{py(q):.1f}" stroke="{C[k]}" stroke-width="2"/>'
def sm(P):  # smooth curve through the points
    d=f'M{P[0][0]:.1f},{P[0][1]:.1f}'
    for i in range(len(P)-1):
        a,b,c,e=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        d+=f'C{b[0]+(c[0]-a[0])/6:.1f},{b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f},{c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f},{c[1]:.1f}'
    return d
for k,V in(('t',[a+c for a,c in zip(AC,CH)]),('a',AC),('c',CH)):
    P=[(px(x),py(v)) for x,v in zip(X,V)]
    s+=f'<path d="{sm(P)}" fill="none" stroke="{C[k]}" stroke-width="2" stroke-dasharray="6 4"/>'+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{C[k]}"/>' for x,y in P)
s+=T(px(.5),py(0)+40,'mole fraction of acetone, x(acetone)',w=700)+T(15,py(400),'vapour pressure / mm Hg',w=700,e=f'transform="rotate(-90 15 {py(400)})"')
s+=T(px(.52),py(712),'total',C['t'],w=700)+T(px(.89),py(495),'acetone',C['a'],w=700)+T(px(.84),py(250),'chloroform',C['c'],w=700)+'</svg>'
FIG={'c12-1-N37s':['Acetone + chloroform at 328 K',[('h',s,'')],'Solid lines: ideal (Raoult’s law)','Dashed curves with dots: measured values']}
