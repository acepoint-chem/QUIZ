import sys,os,math
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../../cbse12/src'))
from fig import page
T=lambda x,y,t,a='middle',s=15,f='#111',w='':f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" fill="{f}" font-weight="{w or 400}">{t}</text>'
def sb(t): # H_2 -> subscript, ^ -> superscript (one char or {..})
    import re
    t=re.sub(r'_(\{[^}]*\}|.)',lambda m:f'<tspan dy="4" font-size="11">{m[1].strip("{}")}</tspan><tspan dy="-4">&#8203;</tspan>',t)
    return re.sub(r'\^(\{[^}]*\}|.)',lambda m:f'<tspan dy="-6" font-size="11">{m[1].strip("{}")}</tspan><tspan dy="6">&#8203;</tspan>',t)
L=lambda x1,y1,x2,y2,c='#111',w=1.8,d='':f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {("stroke-dasharray='%s'"%d) if d else ""}/>'
def wedge(x1,y1,x2,y2,k=5):
    a=math.atan2(y2-y1,x2-x1);p=lambda s:f'{x2+s*k*math.sin(a):.1f},{y2-s*k*math.cos(a):.1f}'
    return f'<polygon points="{x1},{y1} {p(1)} {p(-1)}" fill="#111"/>'
def hash_(x1,y1,x2,y2,n=6,k=5):
    a=math.atan2(y2-y1,x2-x1);o=''
    for i in range(1,n+1):
        f=i/n;x,y=x1+(x2-x1)*f,y1+(y2-y1)*f;o+=L(round(x+k*f*math.sin(a),1),round(y-k*f*math.cos(a),1),round(x-k*f*math.sin(a),1),round(y+k*f*math.cos(a),1),w=1.5)
    return o
svg=lambda w,h,b:f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Arial,DejaVu Sans">{b}</svg>'
def oct_(m,lig,col=None):  # top,bottom, back-left, back-right, front-left, front-right
    col=col or {}; P=[(80,22),(80,158),(28,62),(132,62),(28,118),(132,118)]; o=''
    for i,(x,y) in enumerate(P):
        sx,sy=80+(x-80)*.18,90+(y-90)*.18; ex,ey=80+(x-80)*.72,90+(y-90)*.72
        o+=L(sx,sy,ex,ey) if i<2 else hash_(sx,sy,ex,ey) if i<4 else wedge(sx,sy,ex,ey)
        o+=T(x,y+(0 if i==0 else 10 if i==1 else 5),sb(lig[i]),'middle' if i<2 else 'end' if i in(2,4) else 'start',f=col.get(lig[i],'#111'),w=600) if i<2 else T(x+(8 if i in(2,4) else -8),y+5,sb(lig[i]),'end' if i in(2,4) else 'start',f=col.get(lig[i],'#111'),w=600)
    return o+T(80,96,m,w=700)
F={}
h=lambda s,l='':('h',s,l)
# --- SHE
b='<path d="M70 122V250Q70 262 82 262H258Q270 262 270 250V122" fill="none" stroke="#111" stroke-width="2"/><path d="M71 150H269V250Q269 261 258 261H82Q71 261 71 250Z" fill="#dcebfa"/>'
b+='<path d="M150 40V205Q150 235 128 235M190 40V205Q190 235 212 235" fill="none" stroke="#111" stroke-width="2"/>'+L(150,40,190,40)+L(170,10,170,205,'#555',2.5)+'<rect x="157" y="205" width="26" height="34" fill="#444"/>'
b+='<path d="M190 85H262" stroke="#111" stroke-width="2"/><path d="M190 101H262" stroke="#111" stroke-width="2"/><path d="M262 93H232" stroke="#c0392b" stroke-width="2.2"/><path d="M226 93l10-5v10z" fill="#c0392b"/>'
for x,y in((140,222),(133,205),(203,222),(209,204),(141,188),(200,186)): b+=f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="#1f5fbf"/>'
b+=T(180,18,'Platinum wire','start')+T(272,98,sb('H_2 gas, 1 bar'),'start',14)+T(-20,180,'Platinum foil','start',13)+T(-20,196,'coated with','start',13)+T(-20,212,'Pt black','start',13)+L(36,208,156,222,'#888',1.2)+T(170,284,sb('H^+ solution (1 M), 298 K'))
F['she']=[[h(svg(368,292,f'<g transform="translate(22 0)">{b}</g>'),'Standard hydrogen electrode: Pt(s) | H<sub>2</sub>(g, 1 bar) | H<sup>+</sup>(aq, 1 M)')]]
# --- Lambda vs root c
b=L(50,15,50,215)+L(50,215,310,215)+'<path d="M56 25C62 150 90 188 300 200" fill="none" stroke="#c0392b" stroke-width="2.6"/>'+T(180,240,'√c')+T(24,115,sb('Λ_m'))+T(215,120,'Acetic acid (weak electrolyte)',s=13)
F['lambda']=[[h(svg(330,250,b),'Λ<sub>m</sub> rises steeply as the concentration comes close to zero')]]
# --- isomers
R={'NO_2':'#c0392b'}
F['facmer']=[[h(svg(160,185,oct_('Co',['NO_2','NH_3','NH_3','NO_2','NH_3','NO_2'],R)),'<b>fac</b>: three NO<sub>2</sub> on one face'),h(svg(160,185,oct_('Co',['NO_2','NO_2','NH_3','NO_2','NH_3','NH_3'],R)),'<b>mer</b>: three NO<sub>2</sub> in one plane')]]
def en(a,b,bulge):
    (x1,y1),(x2,y2)=a,b; mx,my=(x1+x2)/2+bulge[0],(y1+y2)/2+bulge[1]
    return f'<path d="M{x1} {y1}Q{mx} {my} {x2} {y2}" fill="none" stroke="#1f5fbf" stroke-width="2.4"/>'+T((x1+x2)/2+bulge[0]*.5+(14 if bulge[0]>0 else -14),(y1+y2)/2+bulge[1]*.5+(16 if bulge[1] else 5),'en',f='#1f5fbf',w=700)
def comp(cl):
    P=dict(t=(90,28),b=(90,162),bl=(40,68),br=(140,68),fl=(40,122),fr=(140,122));o=''
    for k,(x,y) in P.items():
        sx,sy=90+(x-90)*.18,95+(y-95)*.18;ex,ey=90+(x-90)*.78,95+(y-95)*.78
        o+=L(sx,sy,ex,ey) if k in'tb' else hash_(sx,sy,ex,ey) if k[0]=='b' else wedge(sx,sy,ex,ey)
        o+=T(x,y+5,'Cl' if k in cl else 'N',f='#c0392b' if k in cl else '#1f5fbf',w=700)
    return o+T(90,101,'Co',w=700)
cis=comp(['t','fr'])+en((76,166),(28,128),(-26,22))+en((44,54),(136,54),(0,30-60) if 0 else (-0,-0)) if 0 else None
cis=comp(['t','br'])+en((102,166),(148,132),(26,24))+en((30,112),(30,78),(-34,0))
tr=comp(['t','b'])+en((30,112),(30,78),(-34,0))+en((150,112),(150,78),(34,0))
F['cistrans']=[[h(svg(185,185,f'<g transform="translate(6 0)">{cis}</g>'),'<b>cis</b>: Cl–Co–Cl = 90° (optically active)'),h(svg(190,185,f'<g transform="translate(6 0)">{tr}</g>'),'<b>trans</b>: Cl–Co–Cl = 180° (optically inactive)')]]
# --- VBT boxes
def boxes(rows):
    o='';y=6
    for lab,gs in rows:
        o+=T(4,y+14,lab,'start',13,w=700); y+=22; x=4
        for nm,els,cl in gs:
            for e in els:
                o+=f'<rect x="{x}" y="{y}" width="25" height="26" fill="{ "#fde9e6" if e=="xx" else "#fff"}" stroke="#111"/>'
                o+=T(x+12.5,y+19,{'2':'↑↓','1':'↑','0':'','xx':'××'}[e],s=15,f='#c0392b' if e=='xx' else '#111'); x+=25
            o+=T(x-25*len(els)/2,y+42,nm,s=12); x+=10
        y+=54
    return svg(365,y,o)
F['vbt1']=[[h(boxes([('Co³⁺ ion (3d⁶)',[('3d',['2','1','1','1','1'],0),('4s',['0'],0),('4p',['0']*3,0)]),('[Co(NH₃)₆]³⁺',[('3d',['2','2','2','xx','xx'],0),('4s',['xx'],0),('4p',['xx']*3,0)])]),'×× = lone pair from NH<sub>3</sub> in six d<sup>2</sup>sp<sup>3</sup> hybrid orbitals')]]
F['vbt2']=[[h(boxes([('Co³⁺ ion (3d⁶)',[('3d',['2','1','1','1','1'],0),('4s',['0'],0),('4p',['0']*3,0)]),('[CoF₆]³⁻',[('3d',['2','1','1','1','1'],0),('4s',['xx'],0),('4p',['xx']*3,0),('4d (two used)',['xx']*2,0)])]),'×× = lone pair from F<sup>−</sup> in six sp<sup>3</sup>d<sup>2</sup> hybrid orbitals; four unpaired electrons remain')]]
F['vbt3']=[[h(boxes([('Ni²⁺ ion (3d⁸)',[('3d',['2','2','2','1','1'],0),('4s',['0'],0),('4p',['0']*3,0)]),('[Ni(CN)₄]²⁻',[('3d',['2','2','2','2','xx'],0),('4s',['xx'],0),('4p',['xx','xx','0'],0)])]),'×× = lone pair from CN<sup>−</sup> in four dsp<sup>2</sup> hybrid orbitals')]]
# --- splitting
lv=lambda x,y,n,c='#111':''.join(L(x+i*24,y,x+i*24+19,y,c,3) for i in range(n))
b=lv(8,190,5)+T(66,212,'d orbitals',s=12)+T(66,226,'(free ion)',s=12)+lv(128,130,5,'#666')+T(186,150,'spherical field',s=12)+lv(262,60,2,'#c0392b')+T(285,34,sb('e_g'),w=700)+T(285,50,'d(x²–y²), d(z²)',s=11)+lv(250,185,3,'#1f5fbf')+T(285,206,sb('t_{2g}'),w=700)+T(285,222,'d(xy), d(yz), d(xz)',s=11)
b+=L(250,130,322,130,'#888',1.2,'4,3')+L(128,190,122,190,'#aaa',1)+L(246,128,262,62,'#aaa',1)+L(246,132,250,183,'#aaa',1)+L(330,62,330,128,'#111',1.4)+L(330,132,330,183,'#111',1.4)+T(350,100,sb('0.6Δ_o'),s=12)+T(350,162,sb('0.4Δ_o'),s=12)+L(8,20,8,170,'#111',1.4)+'<path d="M8 12l-4 10h8z"/>'+T(16,30,'Energy','start',12)
F['split']=[[h(svg(375,232,b),'Splitting of d orbitals in an octahedral crystal field')]]
# --- SN2
def ch3(x,y,lft,rgt,dash=False,flip=1):
    o=T(x,y+5,'C',w=700); d=flip
    if dash: o+=L(x-46,y,x-10,y,'#c0392b',2,'5,4')+L(x+10,y,x+46,y,'#c0392b',2,'5,4')+L(x,y-10,x,y-30)+wedge(x-4,y+9,x-16,y+30,4)+hash_(x+4,y+9,x+18,y+26,5,4)+T(x,y-34,'H',s=13)+T(x-20,y+43,'H',s=13)+T(x+27,y+38,'H',s=13)
    else:
        o+=L(x+10*d,y,x+30*d,y)+L(x-4*d,y-10,x-14*d,y-28)+wedge(x-7*d,y+8,x-20*d,y+22,4)+hash_(x-10*d,y+2,x-28*d,y+4,5,4)+T(x-18*d,y-32,'H',s=13)+T(x-26*d,y+35,'H',s=13)+T(x-37*d,y+9,'H',s=13)
    return o
b=T(24,75,sb('HO^–'),f='#1f5fbf',w=700)+ch3(98,70,0,0)+T(142,75,'Cl',f='#c0392b',w=700)+'<path d="M160 70H182" stroke="#111" stroke-width="1.8"/><path d="M190 70l-10-5v10z"/>'
b2=T(66,75,'HO',f='#1f5fbf',w=700)+ch3(128,70,0,0,True)+T(188,75,'Cl',f='#c0392b',w=700)+'<path d="M40 22H34V122H40M216 22H222V122H216" fill="none" stroke="#111" stroke-width="1.6"/>'+T(230,30,'–','start')
b3='<path d="M4 70H26" stroke="#111" stroke-width="1.8"/><path d="M34 70l-10-5v10z"/>'+T(66,75,'HO',f='#1f5fbf',w=700)+ch3(110,70,0,0,False,-1)+T(186,75,sb('+  Cl^–'),f='#c0392b',w=700)
F['sn2']=[[h(svg(195,120,b),'OH<sup>−</sup> attacks from the back')],[h(svg(245,130,b2),'Transition state (five groups around C)')],[h(svg(220,120,b3),'Methanol: configuration inverted')]]
# --- manganate, H2SO3, HClO4
def dbl(x1,y1,x2,y2,g=3):
    a=math.atan2(y2-y1,x2-x1);sx,sy=g*math.sin(a),-g*math.cos(a);return L(x1+sx,y1+sy,x2+sx,y2+sy)+L(x1-sx,y1-sy,x2-sx,y2-sy)
def tet(c,top,l,m,r):
    o=T(90,86,c,w=700); o+=(dbl if top[1] else L)(90,68,90,38)+T(90,30,top[0],w=600)
    o+=(dbl if l[1] else L)(78,88,50,108)+T(36,120,l[0],w=600)
    if m: o+=(dbl(86,95,80,122) if m[1] else wedge(87,94,80,122,4))+T(78,140,sb(m[0]),w=600)
    o+=(dbl if r[1] else L)(102,88,130,108)+T(136,120,sb(r[0]),'start' if len(r[0])>1 else 'middle',w=600); return svg(190,150,o)
F['mno4']=[[h(tet('Mn',('O',1),('O',1),('O^–',0),('O^–',0)),'Manganate ion, MnO<sub>4</sub><sup>2−</sup>: tetrahedral')]]
F['hclo4']=[[h(tet('Cl',('O',1),('O',1),('O',1),('OH',0)),'Perchloric acid, HClO<sub>4</sub>')]]
o=T(90,86,'S',w=700)+T(90,66,'••',s=16)+dbl(80,90,52,108)+T(38,122,'O',w=600)+wedge(88,95,82,122,4)+T(82,140,'OH',w=600)+L(101,88,130,108)+T(144,122,'OH',w=600)
F['h2so3']=[[h(svg(190,150,o),'Sulphurous acid, H<sub>2</sub>SO<sub>3</sub>: pyramidal, one lone pair on S')]]
# --- Co2(CO)8
A,B=(110,95),(230,95); o=T(*(A[0],101),'Co',w=700)+T(B[0],101,'Co',w=700)+L(126,95,214,95)
o+=L(120,82,158,48)+L(220,82,182,48)+T(170,46,'C',w=600)+dbl(170,30,170,20,2.5)+T(170,14,'O',s=14,w=600)+L(120,108,158,142)+L(220,108,182,142)+T(170,155,'C',w=600)+dbl(170,160,170,170,2.5)+T(170,184,'O',s=14,w=600)
for x,sg in((110,-1),(230,1)):
    for dy in(-46,0,46): o+=L(x+sg*16,95+dy*.25,x+sg*46,95+dy*.82)+T(x+sg*52,95+dy+5,'OC' if sg<0 else 'CO','end' if sg<0 else 'start',w=600)
F['co2co8']=[[h(svg(340,195,o),'Octacarbonyldicobalt(0): two bridging CO, six terminal CO')]]
# --- racemic butan-2-ol
def ch(f):
    p=lambda x:60+f*(x-60); return T(60,75,'C',w=700)+L(60,58,60,34)+T(60,28,sb('C_2H_5'),w=600)+L(p(50),76,p(26),94)+T(p(14),108,sb('CH_3'),w=600)+wedge(p(63),82,p(72),108,4)+T(p(76),124,'OH',f='#c0392b',w=600)+hash_(p(70),74,p(96),86,5,4)+T(p(106),95,'H',w=600)
F['racemic']=[[h(svg(125,135,ch(1)),'one enantiomer (50%)'),'|',h(svg(125,135,ch(-1)),'mirror image (50%)')],'(±)-Butan-2-ol: equal amounts of the two']
# --- Haworth
def ring6(x,y,subs,num=False):
    P=dict(C4=(0,38),C5=(30,2),O=(84,2),C1=(114,38),C2=(84,74),C3=(30,74)); q=lambda k:(x+P[k][0],y+P[k][1]); o=''
    for a,b_ in(('C4','C5'),('C5','O'),('O','C1')): o+=L(*q(a),*q(b_))
    o+=f'<polygon points="{x},{y+38} {x+28},{y+77} {x+32},{y+71}" /><polygon points="{x+114},{y+38} {x+86},{y+77} {x+82},{y+71}"/>'+L(x+29,y+74,x+85,y+74,w=6)
    o+=f'<circle cx="{x+84}" cy="{y+2}" r="9" fill="#fff"/>'+T(x+84,y+7,'O',w=700)
    for k,(u,d) in subs.items():
        cx,cy=q(k)
        if u: o+=L(cx,cy,cx,cy-20)+T(cx,cy-(29 if '_' in u else 24),sb(u),s=13)
        if d: o+=L(cx,cy,cx,cy+20)+T(cx,cy+33,sb(d),s=13)
    return o
g1=ring6(20,46,dict(C1=('H',''),C2=('H','OH'),C3=('OH','H'),C4=('H','OH'),C5=('CH_2OH','H')))
g2=ring6(205,46,dict(C1=('H','OH'),C2=('H','OH'),C3=('OH','H'),C4=('H',''),C5=('CH_2OH','H')))
br=lambda x1,y1,x2,y2,yo:L(x1,y1,x1,yo)+L(x1,yo,(x1+x2)/2-9,yo)+L((x1+x2)/2+9,yo,x2,yo)+L(x2,yo,x2,y2)+T((x1+x2)/2,yo+5,'O',f='#c0392b',w=700)
F['maltose']=[[h(svg(345,185,g1+g2+br(134,84,205,84,122)+T(146,80,'1',s=11,f='#1f5fbf')+T(194,80,'4',s=11,f='#1f5fbf')+T(77,178,'α-D-glucose (I)',s=12)+T(262,178,'α-D-glucose (II)',s=12)),'Maltose: α-1,4-glycosidic linkage')]]
def fru(x,y):
    P=dict(C2=(0,34),O=(50,0),C5=(100,34),C4=(80,76),C3=(20,76));q=lambda k:(x+P[k][0],y+P[k][1])
    o=L(*q('C2'),*q('O'))+L(*q('O'),*q('C5'))+f'<polygon points="{x},{y+34} {x+17},{y+78} {x+23},{y+74}"/><polygon points="{x+100},{y+34} {x+83},{y+78} {x+77},{y+74}"/>'+L(x+19,y+76,x+81,y+76,w=6)+f'<circle cx="{x+50}" cy="{y}" r="9" fill="#fff"/>'+T(x+50,y+5,'O',w=700)
    for k,(u,d) in dict(C2=('CH_2OH',''),C3=('H','OH'),C4=('OH','H'),C5=('H','CH_2OH')).items():
        cx,cy=q(k)
        if u:o+=L(cx,cy,cx,cy-20)+T(cx,cy-(29 if '_' in u else 24),sb(u),s=13)
        if d:o+=L(cx,cy,cx,cy+20)+T(cx-(4 if k=='C5' else 0),cy+33,sb(d),'start' if k=='C5' else 'middle',13)
    return o
F['sucrose']=[[h(svg(365,190,g1+fru(210,50)+br(134,84,210,84,124)+T(146,80,'1',s=11,f='#1f5fbf')+T(200,80,'2',s=11,f='#1f5fbf')+T(77,180,'α-D-glucose',s=12)+T(260,184,'β-D-fructose',s=12)),'Sucrose: C-1 of glucose joined to C-2 of fructose')]]
if __name__=='__main__':
    from playwright.sync_api import sync_playwright; from PIL import Image; import io
    out='/home/claude/quiz/img/kar12'; os.makedirs(out,exist_ok=True); ims=[]
    with sync_playwright() as p:
        br_=p.chromium.launch(); pg=br_.new_page(viewport={'width':420,'height':900},device_scale_factor=2.5)
        for k,v in F.items():
            pg.set_content(page(v)); im=Image.open(io.BytesIO(pg.locator('#f').screenshot())).convert('RGB'); im.save(f'{out}/{k}.webp',quality=88); ims.append((k,im))
    W=1000;sheet=[];
    for part in range(0,len(ims),6):
        c=Image.new('RGB',(3*660,2*800),'#ccc')
        for i,(k,im) in enumerate(ims[part:part+6]): t=im.copy(); t.thumbnail((650,790)); c.paste(t,((i%3)*660,(i//3)*800))
        c.save(f'/tmp/kfig{part//6}.png')
    print(len(ims),[k for k,_ in ims])
