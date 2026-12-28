import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,a='middle',sz=14,c='#111',ex=''): return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" font-size="{sz}" fill="{c}" font-family="DejaVu Sans,Arial" {ex}>{s}</text>'
V=[('Li',520),('Be',899),('B',801),('C',1086),('N',1402),('O',1314),('F',1681),('Ne',2080)]
X=lambda z: 62+z*28; Y=lambda v: 270-(v-500)*0.12
def graph(n,lab):
    o=''
    for v in range(500,2501,100):
        L=6 if v%500 else 9; o+=f'<line x1="{62-L}" y1="{Y(v)}" x2="62" y2="{Y(v)}" stroke="#333" stroke-width="1.2"/>'
        if v%500==0: o+=tx(50,Y(v)+5,v,'end',13)+(f'<line x1="62" y1="{Y(v)}" x2="352" y2="{Y(v)}" stroke="#ddd" stroke-width="1"/>' if v>500 else '')
    for z in range(1,11): o+=f'<line x1="{X(z)}" y1="270" x2="{X(z)}" y2="276" stroke="#333" stroke-width="1.2"/>'+tx(X(z),291,z,sz=13)
    o+='<path d="M62,22V270H354" fill="none" stroke="#333" stroke-width="1.6"/>'
    P=[(X(i+3),Y(v)) for i,(e,v) in enumerate(V[:n])]
    o+='<polyline points="'+' '.join(f'{x},{y:.1f}' for x,y in P)+'" fill="none" stroke="#0b6fb8" stroke-width="2.2"/>'+''.join(f'<circle cx="{x}" cy="{y:.1f}" r="4" fill="#0b6fb8"/>' for x,y in P)
    if lab:
        D={'Li':(-9,-6,'end'),'Be':(-4,-12,'middle'),'B':(4,20,'middle'),'C':(9,10,'start'),'N':(-8,-10,'middle'),'O':(8,18,'start'),'F':(-9,-3,'end'),'Ne':(-10,2,'end')}
        for (e,v),(x,y) in zip(V,P): dx,dy,a=D[e]; o+=tx(x+dx,y+dy,f'<tspan font-weight="700">{e}</tspan> {v}',a,13)
    o+=tx(208,314,'Atomic number (Z)')+tx(0,0,'First ionisation enthalpy (kJ mol⁻¹)',ex='transform="translate(12 148) rotate(-90)"',sz=13)
    return f'<svg width="360" height="322" viewBox="0 0 360 322">{o}</svg>'
FIG={
'c11-3-E27':[[H(graph(3,False))]],
'c11-3-E27s':[[H(graph(8,True))]],
'c11-3-E38':[[H(graph(8,True))]],
}
