import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
FF='font-family="DejaVu Sans,Arial"'; RED,BLUE='#c0392b','#0b6fb8'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,a='middle',sz=13,c='#111',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{c}" {FF} {ex}>{s}</text>'
def up(s): return f'<tspan dy="-5" font-size="10">{s}</tspan>'
def dn(s): return f'<tspan dy="4" font-size="10">{s}</tspan>'
# ---- four graphs of E against log[Mg2+]
def g(d):
    x0,y0=36,122
    o=f'<path d="M{x0},8V{y0}H158" fill="none" stroke="#111" stroke-width="1.7"/><path d="M{x0-4},15L{x0},5L{x0+4},15ZM151,{y0-4}L162,{y0}L151,{y0+4}Z" fill="#111"/>'
    o+=f'<path d="M{x0-4},88H{x0+4}" stroke="#111" stroke-width="1.7"/>'+tx(x0-7,93,'E°','end')+tx(x0-9,26,'E','end')
    o+=f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'+tx(98,y0+20,f'log [Mg{up("2+")}<tspan dy="5">]</tspan>')
    return f'<svg width="166" height="148" viewBox="0 0 166 148">{o}</svg>'
FIG={'c12-2-E02':['Mg electrode: E against log [Mg<sup>2+</sup>]',
 [H(g('M36,122L136,32'),'Graph P'),H(g('M36,88L136,28'),'Graph Q')],[H(g('M36,88Q112,84 116,20'),'Graph R'),H(g('M36,88L112,118'),'Graph S')],'The axes cross at log [Mg<sup>2+</sup>] = 0']}
# ---- cells
def beaker(x,y,w,h,lv,col): return f'<rect x="{x}" y="{lv}" width="{w}" height="{y+h-lv}" fill="{col}"/><path d="M{x},{y}V{y+h}H{x+w}V{y}" fill="none" stroke="#111" stroke-width="2"/>'
def plate(x,y,h,col): return f'<rect x="{x}" y="{y}" width="12" height="{h}" fill="{col}" stroke="#111" stroke-width="1"/>'
def wire(*p): return '<polyline points="'+' '.join(f'{a},{b}' for a,b in p)+'" fill="none" stroke="#444" stroke-width="2"/>'
def bridge(x1,x2,y,b): return f'<path d="M{x1},{b}V{y}H{x2}V{b}" fill="none" stroke="#111" stroke-width="11" stroke-linejoin="round"/><path d="M{x1},{b+1}V{y}H{x2}V{b+1}" fill="none" stroke="#fdf1c7" stroke-width="8" stroke-linejoin="round"/>'
ZN,CU,AG='#aeb6bf','#c87941','#dfe6ee'; ZS,CS,AS='#e8eef3','#a9d8f5','#eaf4fb'
def two(l1,l2,r1,r2,rc,rs):
    return beaker(62,68,86,76,92,ZS)+beaker(212,68,86,76,92,rs)+bridge(130,230,66,122)+plate(78,56,72,ZN)+plate(270,56,72,rc)+tx(180,52,'Salt bridge')+tx(105,161,l1)+tx(105,178,l2)+tx(255,161,r1)+tx(255,178,r2)
def coupled(top,bottom,part):
    o=two('Zinc plate in',top[0],'Copper plate in',top[1],CU,CS)
    o+=wire((84,56),(84,26),(18,26),(18,232),(133,232),(133,246))+wire((276,56),(276,26),(342,26),(342,232),(227,232),(227,246))
    o+=beaker(104,254,152,72,274,'#e3edf2')
    if part: o+=f'<rect x="105" y="274" width="75" height="51" fill="{ZS}"/><rect x="180" y="274" width="75" height="51" fill="{CS}"/><path d="M180,262V325" stroke="#111" stroke-width="3" stroke-dasharray="5 4"/>'
    o+=plate(127,246,66,ZN if part else '#777')+plate(221,246,66,CU if part else '#777')+tx(98,264,'Electrode A','end')+tx(262,264,'Electrode B','start')
    for i,t in enumerate(bottom): o+=tx(180,344+17*i,t)
    if part: o+=tx(180,204,'Cell A',sz=14,c=BLUE,ex='font-weight="700"')
    h=350+17*(len(bottom)-1)
    return f'<svg width="360" height="{h}" viewBox="0 0 360 {h}">{o}</svg>'
S4=dn('4')+'<tspan dy="-4"> solution</tspan>'
FIG['c12-2-E36']=[[H(coupled(('ZnSO'+S4,'CuSO'+S4),['Electrolytic cell'],False))]]
Z2='Zn'+up('2+')+'<tspan dy="5">(aq)</tspan>'; C2='Cu'+up('2+')+'<tspan dy="5">(aq)</tspan>'; A1='Ag'+up('+')+'<tspan dy="5">(aq)</tspan>'
FIG['c12-2-E66']=[[H(coupled((Z2,C2),['Zinc in '+Z2+'  |  Copper in '+C2,'(dashed line = porous wall)','<tspan font-weight="700" font-size="14" fill="'+BLUE+'">Cell B</tspan>'],True))]]
def zag(sol):
    o=two('Zinc plate in',Z2,'Silver plate in',A1,AG,AS)
    o+=wire((84,56),(84,22),(276,22),(276,56))+f'<circle cx="180" cy="22" r="13" fill="#fff" stroke="#111" stroke-width="1.8"/>'+tx(180,27,'G')
    if sol:
        for x in(118,236): o+=f'<path d="M{x-14},22H{x+8}" stroke="{RED}" stroke-width="3"/><path d="M{x+4},15L{x+18},22L{x+4},29Z" fill="{RED}"/>'+tx(x+2,44,f'e{up("–")}',c=RED,sz=14)
        o+=tx(105,200,'ANODE (–)',c=RED)+tx(255,200,'CATHODE (+)',c=RED)+tx(105,218,'Zn is oxidised')+tx(255,218,f'Ag{up("+")}<tspan dy="5"> is reduced</tspan>')
    h=226 if sol else 186
    return f'<svg width="360" height="{h}" viewBox="0 0 360 {h}">{o}</svg>'
FIG['c12-2-E67']=[[H(zag(False))],'G = galvanometer']
FIG['c12-2-E67s']=['Electrons flow from zinc to silver in the wire',[H(zag(True))]]
