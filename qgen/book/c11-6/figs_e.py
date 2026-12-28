import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import math
FF='font-family="DejaVu Sans,Arial"'; RED,BLUE='#c0392b','#0b6fb8'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,a='middle',sz=14,c='#111',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{c}" {FF} {ex}>{s}</text>'
def graph(curves):
    x0,y0=48,150; o=f'<path d="M{x0},12V{y0}H292" fill="none" stroke="#111" stroke-width="1.8"/><path d="M{x0-5},20L{x0},8L{x0+5},20ZM284,{y0-5}L296,{y0}L284,{y0+5}Z" fill="#111"/>'
    for a,z,c in curves:   # start and final heights
        P=' '.join(f'{x0+t*230:.1f},{y0-(z+(a-z)*math.exp(-6*t)):.1f}' for t in [i/60 for i in range(61)])
        o+=f'<polyline points="{P}" fill="none" stroke="{c}" stroke-width="2.6"/>'
    o+=tx(170,y0+22,'Time →')+tx(0,0,'Concentration →',ex=f'transform="translate({x0-16},82) rotate(-90)"')
    return f'<svg width="310" height="180" viewBox="0 0 310 180">{o}</svg>'
FIG={'c11-6-E42':[[H(graph([(118,36,BLUE)]),'Graph P')],[H(graph([(0,84,RED)]),'Graph Q')],[H(graph([(118,46,BLUE),(0,78,RED)]),'Graph R')]]}
k=lambda s:f'<div style="font:17px DejaVu Sans,Arial;line-height:2.1">{s}</div>'
i='<i>{}</i>'.format
FIG['c11-6-E53s']=['Solubility and solubility product',
 [H(k('A<sub>x</sub>B<sub>y</sub>(s) ⇌ x A<sup>p+</sup>(aq) + y B<sup>q–</sup>(aq)'))],
 [H(k('[A<sup>p+</sup>] = xS &nbsp;&nbsp; [B<sup>q–</sup>] = yS'))],
 [H(k('K<sub>sp</sub> = [A<sup>p+</sup>]<sup>x</sup> [B<sup>q–</sup>]<sup>y</sup><br>K<sub>sp</sub> = (xS)<sup>x</sup> (yS)<sup>y</sup><br><b>K<sub>sp</sub> = x<sup>x</sup> · y<sup>y</sup> · S<sup>(x+y)</sup></b>'))]]
