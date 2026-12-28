import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import re
F='font-family="DejaVu Sans,Arial"'
def H(x,l=''): return ('h',x,l)
def fx(s): return re.sub(r'_(\d)',r'<tspan dy="4" font-size="11">\1</tspan><tspan dy="-4">&#8203;</tspan>',s)
def t(x,y,s,a='middle',w=700,col='#111',z=16): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{col}" {F}>{fx(s)}</text>'
def ar(x,y1,y2): return f'<path d="M{x},{y1}V{y2-7}" stroke="#111" stroke-width="1.8" fill="none"/><path d="M{x},{y2}l-5,-9h10Z" fill="#111"/>'
def flow():
    L,R=90,262; s=t(176,18,'CuCO_3')+f'<path d="M176,26V44M{L},44H{R}" stroke="#111" stroke-width="1.8" fill="none"/>'
    s+=t(184,39,'heat','start',400,'#00427a',14)
    s+=ar(L,44,66)+ar(R,44,66)+t(L,84,'CuO')+t(R,84,'(D) gas')
    for x,y,lab in((L,92,'heat with CuS'),(L,162,'conc. HNO_3'),(L,232,'excess NH_3(aq)'),(R,92,'Ca(OH)_2(aq)'),(R,180,'more CO_2')):
        s+=ar(x,y,y+48)+t(x+9,y+28,lab,'start',400,'#00427a',13)
    s+=t(L,157,'(A)')+t(L,227,'(B)')+t(L,297,'(C)')+t(L,316,'deep blue solution',w=400,z=13)
    s+=t(R,157,'(E)')+t(R,174,'milky',w=400,z=13)+t(R,245,'Ca(HCO_3)_2')+t(R,263,'clear solution',w=400,z=13)
    return f'<svg width="360" height="324" viewBox="0 0 360 324">{s}</svg>'
FIG={'c12-4-E64':[[H(flow())]]}
