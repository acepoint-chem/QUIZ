import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import random,math
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,a='middle',sz=15): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" font-family="DejaVu Sans,Arial">{s}</text>'
def dots(rad,n,R,seed):  # rad(r,rnd) -> accept probability; density per area
    r_=random.Random(seed); o=''; k=0
    while k<n:
        x,y=r_.uniform(-R,R),r_.uniform(-R,R); d=math.hypot(x,y)
        if d<R and r_.random()<rad(d): o+=f'<circle cx="{80+x:.1f}" cy="{80+y:.1f}" r="1" fill="#0b6fb8"/>'; k+=1
    return o
s1=lambda d: math.exp(-d/13)
def s2(d):  # psi^2 of 2s, node at 24 px; outer lobe drawn stronger so that it can be seen
    u=d/12; f=(2-u)**2*math.exp(-u)/4
    return f if d<24 else min(1,2.6*f)
def orb(f,n,R,seed): return f'<svg width="160" height="160" viewBox="0 0 160 160">{dots(f,n,R,seed)}</svg>'
box=lambda x,y,t: f'<rect x="{x}" y="{y}" width="44" height="40" fill="none" stroke="#000" stroke-width="1.6"/>'+tx(x+22,y+28,t,sz=21)
W=36; L=1.0
def wave():
    # one wavelength = 160 px, crest at x=90
    p=' '.join(f'{x},{100-55*math.cos(2*math.pi*(x-90)/160):.1f}' for x in range(50,331,2))
    ar=lambda x,d: f'<path d="M{x},28 l{7*d},-4 v8 z" fill="#c0392b"/>'
    return f'''<svg width="350" height="175" viewBox="0 0 350 175"><line x1="30" y1="100" x2="345" y2="100" stroke="#555" stroke-width="1.3"/>
<polyline points="{p}" fill="none" stroke="#0b6fb8" stroke-width="2.4"/>
<line x1="90" y1="20" x2="90" y2="100" stroke="#c0392b" stroke-width="1.3"/><line x1="130" y1="20" x2="130" y2="100" stroke="#c0392b" stroke-width="1.3"/>
<line x1="90" y1="28" x2="130" y2="28" stroke="#c0392b" stroke-width="1.3"/>{ar(90,1)}{ar(130,-1)}{tx(110,13,'2.16 pm')}</svg>'''
FIG={
'c11-2-E03':[[H(orb(s1,900,72,3),'1s'),H(orb(s2,1500,78,5),'2s')]],
'c11-2-E23s':['Oxygen, Z = 8',[H('<svg width="330" height="75" viewBox="0 0 330 75">'+box(10,5,'↑↓')+box(84,5,'↑↓')+box(158,5,'↑↓')+box(202,5,'↑')+box(246,5,'↑')+tx(32,66,'1s²')+tx(106,66,'2s²')+tx(224,66,'2p⁴')+'</svg>')]],
'c11-2-E36':[[H(wave())]],
}
