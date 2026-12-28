import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from fig import *
import math
FF='font-family="DejaVu Sans,Arial"'
RED,BLUE,GRN='#c0392b','#0b6fb8','#1e7d46'
W1,W2='#dff0fb','#a9d3ee'      # water, strong solution
def H(s,label=''): return ('h',s,label)
def sb(s): return re.sub(r'_(\w)',lambda m:f'<tspan baseline-shift="sub" font-size="72%">{m[1]}</tspan>',s)
def tx(x,y,s,a='middle',sz=14,c='#111',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{c}" {FF} {ex}>{sb(s)}</text>'
def ln(x1,y1,x2,y2,c='#111',w=1.8,ex=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {ex}/>'
def rc(x,y,w,h,f='none',c='none',sw=1.8): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>'
def pt(d,f='none',c='#111',w=1.8): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
def el(x,y,rx,ry,f='none',c='#111',w=1.8,ex=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{c}" stroke-width="{w}" {ex}/>'
def arw(x1,y1,x2,y2,c='#111',w=1.8,s=9):
    a=math.atan2(y2-y1,x2-x1); p=' '.join(f'{x2-s*math.cos(a+t):.1f},{y2-s*math.sin(a+t):.1f}' for t in(.42,-.42))
    return ln(x1,y1,x2-6*math.cos(a),y2-6*math.sin(a),c,w)+f'<polygon points="{x2:.1f},{y2:.1f} {p}" fill="{c}"/>'
def svg(w,h,o): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>'
FIG={}
# ---- E19 two chambers, membrane, two pistons
def e19():
    o=rc(20,100,150,110,W1)+rc(170,100,150,110,W2)+rc(75,62,40,40,W1)+rc(225,62,40,40,W2)
    o+=pt('M75,40 V100 H20 V210 H320 V100 H265 V40 M115,40 V100 H225 V40')
    o+=rc(75,56,40,9,'#666','#333',1)+rc(225,56,40,9,'#666','#333',1)
    o+=ln(170,100,170,210,RED,3,'stroke-dasharray="6 4"')
    o+=arw(95,26,95,54)+arw(245,26,245,54)+tx(95,18,'Piston A')+tx(245,18,'Piston B')
    o+=tx(170,70,'SPM',c=RED)+arw(170,75,170,97,RED)
    return svg(340,216,o+tx(95,150,'Fresh water')+tx(95,172,'(A)')+tx(245,140,'Concentrated')+tx(245,159,'NaCl solution')+tx(245,181,'(B)'))
FIG['c12-1-E19']=[[H(e19())]]
# ---- beaker
def beaker(x,y,w,h,lv,f=W1,c='#111'):
    return rc(x+1,y+lv,w-2,h-lv-1,f)+ln(x,y+lv,x+w,y+lv,BLUE,1.3)+pt(f'M{x-6},{y-3} L{x},{y+4} V{y+h} H{x+w} V{y-3}','none',c)
def e22():
    o=''
    for x0,n,s,f in((8,'A','Water',W1),(178,'B','2 M NaCl solution',W2)):
        o+=rc(x0,22,150,140,'none','#555',2)+rc(x0-3,12,156,10,'#bbb','#555',1.4)
        o+=beaker(x0+42,66,66,92,20,f)+tx(x0+75,54,n,sz=16)+tx(x0+75,182,s)
        o+=''.join(ln(x0+42,66+q,x0+52,66+q,'#777',1.2) for q in(30,45,60,75))
    return svg(338,192,o)
FIG['c12-1-E22']=[[H(e22())]]
# ---- E34 four graphs
def g34(n,d):
    o=pt('M30,8 V118 H140 V8')+pt(d,c=BLUE,w=2.4)+arw(16,52,16,34,w=1.5,s=7)+tx(16,68,'p')
    o+=arw(66,134,46,134,w=1.4,s=7)+tx(82,138,'x_1')+tx(82,156,'x_2')+arw(97,152,117,152,w=1.4,s=7)
    return H(svg(150,162,o),'Graph '+n)
FIG['c12-1-E34']=[[g34('P','M30,118 Q96,108 112,88 T140,58'),g34('Q','M30,68 L140,22')],[g34('R','M30,22 L140,68'),g34('S','M30,34 Q74,56 98,70 T140,118')]]
# ---- E59 raisin
def rais(x,y,rx,ry,wr):
    o=el(x,y,rx,ry,'#a8683a','#5b3216',2.4,'stroke-dasharray="5 2.5"')
    if wr: o+=''.join(pt(f'M{x+q},{y-ry*.6:.0f} q4,{ry*.6:.0f} -2,{ry*1.2:.0f}',c='#5b3216',w=1.3) for q in(-14,-4,7,16))
    return o
def e59a():
    o=beaker(108,24,128,150,26)+rais(172,112,30,16,1)
    o+=''.join(arw(*q,BLUE,2.2) for q in((116,112,138,112),(228,112,206,112),(172,70,172,92),(172,160,172,132)))
    o+=tx(50,60,'Water (H₂O)',sz=13)+arw(94,56,122,68,'#555',1.4,7)
    o+=tx(50,150,'Raisin with',sz=13)+tx(50,166,'sugar solution',sz=13)+arw(92,146,152,120,'#555',1.4,7)
    o+=tx(304,72,'Skin =',sz=13,c='#5b3216')+tx(304,88,'semipermeable',sz=13,c='#5b3216')+tx(304,104,'membrane',sz=13,c='#5b3216')+arw(251,84,197,101,'#555',1.4,7)
    return svg(362,180,o)
def e59b(): return svg(362,150,beaker(108,14,128,130,16)+rais(172,94,45,31,0))
FIG['c12-1-E59s']=['Start: water enters the raisin by osmosis',[H(e59a())],'After some time: the raisin is swollen',[H(e59b())]]
# ---- E61 egg in the bottle
SH_='#e8c9a0'; MB='#fff3cf'
def bk(egg,f=W1): return svg(140,112,beaker(26,12,88,94,20,f)+egg)
def bot(egg,liq=None):
    o=(pt('M41,62 V100 Q41,106 47,106 H93 Q99,106 99,100 V62 Z',liq,'none',0)+ln(41,62,99,62,BLUE,1.3)) if liq else ''
    return svg(140,112,o+pt('M58,6 V28 Q40,34 40,50 V100 Q40,107 47,107 H93 Q100,107 100,100 V50 Q100,34 82,28 V6')+egg)
def out(x,y,rx,ry,s): 
    k=16; P=[(-1,0),(1,0)]; o=''
    for dx,_ in P:
        a,b_=x+dx*(rx+3),x+dx*(rx+3+k); o+=arw(a,y,b_,y,BLUE,1.8,7) if s>0 else arw(b_,y,a,y,BLUE,1.8,7)
    return o
def egg(y,rx,ry,f,c='#7a5a2a',w=1.8): return el(70,y,rx,ry,f,c,w)
bub=''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fff" stroke="{BLUE}" stroke-width="1.1"/>' for x,y in((44,60),(52,48),(66,42),(82,46),(95,56),(100,70)))
L=lambda *a:'<br>'.join(a)
FIG['c12-1-E61s']=[
 [H(bk(egg(82,25,18,SH_,w=3.4)+bub),L('1. Egg in dilute HCl:','shell dissolves')),H(svg(140,112,egg(82,25,18,MB)),L('2. Egg with only its','membrane left'))],
 [H(bk(egg(84,24,17,MB)+out(70,84,24,17,1),W2),L('3. In hypertonic solution:','water leaves the egg')),H(bk(egg(94,15,9,MB),W2),L('4. The egg has','shrunk'))],
 [H(bot(egg(96,15,9,MB)),L('5. Small egg slides','into the bottle')),H(bot(egg(84,24,17,MB),W1),L('6. In hypotonic solution:','water enters, egg swells'))]]
