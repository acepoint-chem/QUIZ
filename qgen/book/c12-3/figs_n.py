import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
def H(h,label=''): return ('h',h,label)
import math
F='font-family="DejaVu Sans,Arial"'
def graph(pts,xr,yr,xt,yt,xl,yl,line=None,curve=False,ex=None,h=270,xf=str,yf=str):
    L,R,Tp,B=62,350,14,h-52
    X=lambda x:L+(x-xr[0])/(xr[1]-xr[0])*(R-L); Y=lambda y:B-(y-yr[0])/(yr[1]-yr[0])*(B-Tp)
    s=f'<svg width="360" height="{h}" viewBox="0 0 360 {h}" {F} font-size="13">'
    for x in xt: s+=f'<path d="M{X(x):.1f},{Tp}V{B}" stroke="#dde3ea"/><text x="{X(x):.1f}" y="{B+18}" text-anchor="middle">{xf(x)}</text>'
    for y in yt: s+=f'<path d="M{L},{Y(y):.1f}H{R}" stroke="#dde3ea"/><text x="{L-6}" y="{Y(y)+4.5:.1f}" text-anchor="end">{yf(y)}</text>'
    s+=f'<path d="M{L},{Tp}V{B}H{R}" fill="none" stroke="#111" stroke-width="1.6"/>'
    if line: (a,p),(c_,q)=line; s+=f'<path d="M{X(a):.1f},{Y(p):.1f}L{X(c_):.1f},{Y(q):.1f}" stroke="#00427a" stroke-width="2"/>'
    if curve:
        P=[(X(x),Y(y)) for x,y in pts]; d=f'M{P[0][0]:.1f},{P[0][1]:.1f}'
        for i in range(len(P)-1):
            a=P[max(i-1,0)];p=P[i];q=P[i+1];z=P[min(i+2,len(P)-1)]
            d+=f'C{p[0]+(q[0]-a[0])/6:.1f},{p[1]+(q[1]-a[1])/6:.1f} {q[0]-(z[0]-p[0])/6:.1f},{q[1]-(z[1]-p[1])/6:.1f} {q[0]:.1f},{q[1]:.1f}'
        s+=f'<path d="{d}" fill="none" stroke="#00427a" stroke-width="2"/>'
    if ex: s+=ex(X,Y,L,B)
    for x,y in pts: s+=f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.6" fill="#c0392b"/>'
    s+=f'<text x="{(L+R)/2}" y="{h-12}" text-anchor="middle" font-size="14">{xl}</text><text transform="translate(15 {(Tp+B)/2}) rotate(-90)" text-anchor="middle" font-size="14">{yl}</text></svg>'
    return s
sb=lambda t:f'<tspan dy="4" font-size="10">{t}</tspan><tspan dy="-4">&#8203;</tspan>'
N=f'[N{sb(2)}O{sb(5)}]'
t=list(range(0,3201,400)); c_=[1.63,1.36,1.14,.93,.78,.64,.53,.43,.35]; lg=[math.log10(x/100) for x in c_]
def half(X,Y,L,B): return f'<path d="M{L},{Y(.815):.1f}H{X(1500):.1f}V{B}" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="{X(1500)+8:.1f}" y="{B-9}" fill="#c0392b">t½ ≈ 1500 s</text><text x="{X(1500)+10:.1f}" y="{Y(.815)-4:.1f}" fill="#c0392b">0.815 (half)</text>'
def sl(X,Y,L,B): return f'<text x="{X(1750):.1f}" y="{Y(-1.95):.1f}" fill="#00427a">slope = –k ÷ 2.303</text>'
temp=[0,20,40,60,80]; K=[.0787,1.7,25.7,178,2140]; ar=[(1000/(273+a),math.log(k*1e-5)) for a,k in zip(temp,K)]
ln=lambda x:30.2933-12.10339*x
def sl2(X,Y,L,B): return f'<text x="{X(3.27):.1f}" y="{Y(-7.4):.1f}" fill="#00427a">slope = –E{sb("a")} ÷ R</text>'
FIG={
'c12-3-N15s':['Concentration against time',[H(graph(list(zip(t,c_)),(0,3400),(0,1.8),range(0,3201,800),[0,.4,.8,1.2,1.6],'t in s',f'10² × {N} in mol L⁻¹',curve=True,ex=half))],
  'log of concentration against time',[H(graph(list(zip(t,lg)),(0,3400),(-2.6,-1.7),range(0,3201,800),[-2.6,-2.4,-2.2,-2.0,-1.8],'t in s',f'log {N}',line=((0,-1.788),(3200,-2.456)),ex=sl,yf=lambda y:f'–{-y:.1f}'))]],
'c12-3-N22s':['ln k against 1/T',[H(graph(ar,(2.7,3.8),(-16,-2),[2.8,3.0,3.2,3.4,3.6,3.8],[-16,-14,-12,-10,-8,-6,-4,-2],'10³ × 1/T in K⁻¹','ln k',line=((2.76,ln(2.76)),(3.74,ln(3.74))),ex=sl2,h=310,yf=lambda y:f'–{-y}'))]],
}
