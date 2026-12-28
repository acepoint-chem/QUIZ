from fig import *
from math import sin,cos,radians,atan2,hypot
FF='font-family="DejaVu Sans,Arial"'
DIR=dict(u=-90,d=90,l=180,r=0,ul=-135,ur=-45,dl=135,dr=45)
BL,RD,OR,LB='#00427a','#c0392b','#f6c89f','#a9cdec'
def H(s,label=''): return ('h',s,label)
def tx(x,y,s,sz=14,a='middle',col='#111',w=400):
    s=re.sub(r'_(\{[^}]*\}|\w)',lambda m:f'<tspan dy="4" font-size="70%">{m[1].strip("{}")}</tspan><tspan dy="-4">\u200b</tspan>',s)
    s=re.sub(r'\^(\{[^}]*\}|\S)',lambda m:f'<tspan dy="-5" font-size="70%">{m[1].strip("{}")}</tspan><tspan dy="5">\u200b</tspan>',s)
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF}>{s}</text>'
def ln(x1,y1,x2,y2,col='#111',w=1.7,dash=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def arr(x1,y1,x2,y2,col=RD,w=1.8,h=8):
    a=atan2(y2-y1,x2-x1); p=' '.join(f'{x2-h*cos(a+t):.1f},{y2-h*sin(a+t):.1f}' for t in(.42,-.42))
    return ln(x1,y1,x2-h*.7*cos(a),y2-h*.7*sin(a),col,w)+f'<polygon points="{x2:.1f},{y2:.1f} {p}" fill="{col}"/>'
def curve(x1,y1,cx,cy,x2,y2,col=RD,h=8):
    a=atan2(y2-cy,x2-cx); p=' '.join(f'{x2-h*cos(a+t):.1f},{y2-h*sin(a+t):.1f}' for t in(.42,-.42))
    return f'<path d="M{x1},{y1}Q{cx},{cy} {x2},{y2}" fill="none" stroke="{col}" stroke-width="1.7"/><polygon points="{x2:.1f},{y2:.1f} {p}" fill="{col}"/>'
def dot(x,y,col='#111'): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.9" fill="{col}"/>'
def pair(x,y,ang,sym='',col='#111',n=2,far=0):
    a=radians(ang); d=1/hypot(cos(a)/(7+5*len(sym)),sin(a)/13)+far; px,py=x+d*cos(a),y+d*sin(a); q=[0] if n==1 else [-3.6,3.6]
    return ''.join(dot(px-t*sin(a),py+t*cos(a),('#1f6fd0' if t<0 else '#111') if col=='mix' else col) for t in q)
def svg(w,h,s): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def lw(w,h,atoms,bonds=(),ext=''):
    """atoms: (x,y,symbol,'lone pair directions; 1u = one dot; :90:blue',charge,(dx,dy))  bonds: (i,j,kind) kind - = # w h : ' (dots)"""
    o=''
    for i,j,*k in bonds:
        k=k[0] if k else '-'; (x1,y1,s1),(x2,y2,s2)=atoms[i][:3],atoms[j][:3]; a=atan2(y2-y1,x2-x1); c,s=cos(a),sin(a)
        g=lambda t: 1/hypot(c/(5+4.6*max(len(t),1)),s/10.5) if t else 0
        p,q=g(s1),g(s2); X1,Y1,X2,Y2=x1+p*c,y1+p*s,x2-q*c,y2-q*s
        if k in '-=#':
            for t in {'-':[0],'=':[-2.7,2.7],'#':[-4.5,0,4.5]}[k]: o+=ln(X1-t*s,Y1+t*c,X2-t*s,Y2+t*c)
        elif k=='w': o+=f'<polygon points="{X1:.1f},{Y1:.1f} {X2-4*s:.1f},{Y2+4*c:.1f} {X2+4*s:.1f},{Y2-4*c:.1f}" fill="#111"/>'
        elif k=='h':
            for n in range(7):
                t=n/6; x,y=X1+t*(X2-X1),Y1+t*(Y2-Y1); r=.9+3.4*t; o+=ln(x-r*s,y+r*c,x+r*s,y-r*c,w=1.4)
        elif k==':': o+=ln(X1,Y1,X2,Y2,RD,1.8,'4 3')
        elif k in "'\"": # shared electron pairs as dots
            mx,my=(x1+x2)/2,(y1+y2)/2
            for t in ([0] if k=="'" else [-9,0,9]): o+=''.join(dot(mx+t*c-u*s,my+t*s+u*c) for u in(-3.6,3.6))
    for x,y,sy,*r in atoms:
        o+=tx(x,y+5.8,sy,16)
        for t in (r[0] if r else '').split():
            n=2
            if t[0]=='1': n,t=1,t[1:]
            t,_,cl=t.partition(':'); o+=pair(x,y,DIR[t] if t in DIR else float(t),sy,{'b':'#1f6fd0','r':RD,'m':'mix'}.get(cl,'#111'),n)
        if len(r)>1 and r[1]:
            dx,dy=r[2] if len(r)>2 else (15,-10); o+=tx(x+dx,y+dy+4,r[1],14,col=RD,w=700)
    return svg(w,h,o+ext)
def br(x1,y1,x2,y2,ch): # square brackets with charge
    return f'<path d="M{x1+6},{y1}H{x1}V{y2}H{x1+6}M{x2-6},{y1}H{x2}V{y2}H{x2-6}" fill="none" stroke="#111" stroke-width="1.6"/>'+tx(x2+3,y1+6,ch,14,'start',RD,700)
def lobe(x,y,ang,L,w,fill=LB,op=.85):
    return f'<path transform="translate({x},{y}) rotate({ang})" d="M0,0C{L*.35},{-w} {L},{-w} {L},0C{L},{w} {L*.35},{w} 0,0Z" fill="{fill}" fill-opacity="{op}" stroke="#345" stroke-width="1"/>'
def ball(x,y,r,fill=LB,op=.85): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" fill-opacity="{op}" stroke="#345" stroke-width="1"/>'
def nuc(x,y): return f'<circle cx="{x}" cy="{y}" r="2.6" fill="#111"/>'
def arc(x,y,r,a1,a2,t='',tr=None,off=0,sz=13):
    p=[(x+r*cos(radians(a)),y+r*sin(radians(a))) for a in(a1,a2)]; m=radians((a1+a2)/2+off); R=tr or r+14
    return f'<path d="M{p[0][0]:.1f},{p[0][1]:.1f}A{r},{r} 0 0 {1 if a2>a1 else 0} {p[1][0]:.1f},{p[1][1]:.1f}" fill="none" stroke="{BL}" stroke-width="1.5"/>'+(tx(x+R*cos(m),y+R*sin(m)+5,t,sz,col=BL) if t else '')

FIG={}
F=lambda n,r: FIG.__setitem__('c11-4-'+n,r)
# ---- solved examples
F('S01s',['One shared pair: carbon has only 4 electrons',[H(lw(110,50,[(25,26,'C','l'),(75,26,'O','u r d')],[(0,1)]))],'Three shared pairs: both octets are complete',[H(lw(110,50,[(25,26,'C','l'),(75,26,'O','r')],[(0,1,"\"")]),'electron dots'),'or',H(lw(110,50,[(25,26,'C','l'),(75,26,'O','r')],[(0,1,'#')]),'bond lines')]])
def no2m(a): 
    A,B=('u d','u l d') if a else ('u l d','u d'); A=('l u d') if not a else 'ul dl'
    return lw(170,60,[(30,32,'O','ul dl' if a else 'u l d'),(77,32,'N','u'),(124,32,'O','u r d' if a else 'ur dr')],[(0,1,'=' if a else '-'),(1,2,'-' if a else '=')],br(6,6,148,58,'−'))
F('S02s',['Single bonds only: nitrogen has just 6 electrons',[H(lw(170,60,[(30,32,'O','u l d'),(77,32,'N','u'),(124,32,'O','u r d')],[(0,1),(1,2)],br(6,6,148,58,'−')))],'One N=O bond: every octet is complete',[H(no2m(1)),'↔',H(no2m(0))]])
def xo3(c,k,oc,cc='',lp=''): # trigonal XO3, k = index of double bond(s)
    P=[(55,18),(18,84),(92,84)]; dbl=['ul ur','l d','r d']
    single=['l u r','75 -195 -105','-255 -345 -75']; ch=[(23,-9),(-19,-13),(19,-13)]
    A=[(55,60,c,lp,cc,(17,-9))]+[(x,y,'O',dbl[i] if i in k else single[i],'' if i in k else oc,ch[i]) for i,(x,y) in enumerate(P)]
    return lw(112,110,A,[(0,i+1,'=' if i in k else '-') for i in range(3)])
F('S03s',['Three equivalent canonical forms',[H(xo3('C',[0],'−'),'I'),'↔',H(xo3('C',[1],'−'),'II')],['↔',H(xo3('C',[2],'−'),'III')]])
F('S04s',[[H(lw(170,50,[(35,28,'O','ul dl'),(85,28,'C'),(135,28,'O','ur dr')],[(0,1,'='),(1,2,'=')]),'I')],['↔',H(lw(170,50,[(35,28,'O','u l d','−',(17,-12)),(85,28,'C'),(135,28,'O','r','+',(14,-13))],[(0,1),(1,2,'#')]),'II')],['↔',H(lw(170,50,[(35,28,'O','l','+',(14,-13)),(85,28,'C'),(135,28,'O','u r d','−',(17,-12))],[(0,1,'#'),(1,2)]),'III')]])
# ---- Lewis symbols
def sy(s,l,lab,ext='',w=80): return H(lw(w,56,[(w/2,29,s,l)],(),ext),lab)
F('N02s',[[sy('Mg','1l 1r','2 valence electrons'),sy('Na','1r','1 valence electron')],[sy('B','1u 1l 1r','3 valence electrons'),sy('O','u d 1l 1r','6 valence electrons')],[sy('N','u 1l 1r 1d','5 valence electrons'),sy('Br','u l d 1r','7 valence electrons')]])
F('N03s',[[sy('S','u d 1l 1r','S atom: 6'),sy('S','u d l r','S²⁻ ion: 8',br(14,4,66,54,'2−'))],[sy('Al','l 1r','Al atom: 3'),sy('Al','','Al³⁺ ion: 0',br(20,8,60,48,'3+'))],[sy('H','1r','H atom: 1'),sy('H','r','H⁻ ion: 2',br(20,8,60,48,'−'))]])
SI=[(65,62,'Si')]+[(65,18,'Cl','l u r'),(65,106,'Cl','l d r'),(17,62,'Cl','u l d'),(113,62,'Cl','u r d')]
F('N04s',[[H(lw(130,60,[(65,30,'S','u d'),(20,30,'H'),(110,30,'H')],[(0,1),(0,2)]),'H₂S'),H(lw(140,60,[(70,30,'Be'),(22,30,'F','u l d'),(118,30,'F','u r d')],[(0,1),(0,2)]),'BeF₂')],[H(lw(132,124,SI,[(0,i) for i in range(1,5)]),'SiCl₄'),H(lw(150,120,[(68,65,'C'),(68,22,'O','ul ur'),(30,89,'O','75 -195 -105'),(106,89,'O','-255 -345 -75')],[(0,1,'='),(0,2),(0,3)],br(5,5,130,115,'2−')),'CO₃²⁻')],[H(lw(180,96,[(75,65,'C'),(75,20,'O','ul ur'),(30,65,'H'),(120,65,'O','u d'),(162,65,'H')],[(0,1,'='),(0,2),(0,3),(3,4)]),'HCOOH')]])
# ---- VSEPR shapes
tet=lambda c,x,lp=0: lw(120,118,[(60,55,c),(60,12,x),(20,72,x),(74,100,x),(102,66,x)],[(0,1),(0,2),(0,3,'w'),(0,4,'h')])
def lpl(x,y,a,L=30,w=12): # lone pair lobe with two dots
    r=radians(a); X,Y=x+(L-10)*cos(r),y+(L-10)*sin(r); return lobe(x+9*cos(r),y+9*sin(r),a,L,w,'#ffe9a8')+dot(X+2*cos(r)-3.6*sin(r),Y+2*sin(r)+3.6*cos(r))+dot(X+2*cos(r)+3.6*sin(r),Y+2*sin(r)-3.6*cos(r))
def pyr(c,x,ang='',extra=''): return lw(130,110,[(65,50,c),(20,72,x),(56,96,x),(110,72,x)],[(0,1),(0,2,'w'),(0,3,'h')],lpl(65,50,-90)+extra)
def bent(c,x,ang='',lab=1): return lw(130,100,[(65,46,c),(27,80,x),(103,80,x)],[(0,1),(0,2)],lpl(65,46,-122)+lpl(65,46,-58)+(arc(65,46,24,138,42,ang) if ang else ''))
def tbp(c,ax,eq,ext=''): return lw(150,150,[(70,75,c),(70,16,ax),(70,134,ax),(18,75,eq),(108,48,eq),(108,102,eq)],[(0,1),(0,2),(0,3),(0,4,'h'),(0,5,'w')],ext)
tri=lambda c,x: lw(120,100,[(60,54,c),(60,12,x),(22,80,x),(98,80,x)],[(0,1),(0,2),(0,3)],arc(60,54,20,30,-90,'120°',40))
F('N07s',[[H(lw(150,40,[(75,18,'Be'),(22,18,'Cl'),(128,18,'Cl')],[(0,1),(0,2)],tx(75,40,'180°',13,col=BL)),'BeCl₂: linear')],[H(tri('B','Cl'),'BCl₃: trigonal planar'),H(tet('Si','Cl'),'SiCl₄: tetrahedral')],[H(tbp('As','F','F'),'AsF₅: trigonal bipyramidal')],[H(bent('S','H'),'H₂S: bent'),H(pyr('P','H'),'PH₃: trigonal pyramidal')],'Yellow lobe = lone pair'])
F('N08s',[[H(pyr('N','H'),'NH₃: 1 lone pair<br>H–N–H = 107°'),H(bent('O','H'),'H₂O: 2 lone pairs<br>H–O–H = 104.5°')],'Yellow lobe = lone pair'])
hyb=lw(130,116,[(65,65,'C'),(65,18,'O'),(22,92,'O'),(108,92,'O')],[(0,1),(0,2),(0,3)],ln(70,54,70,30,RD,1.6,'3 3')+ln(53,66,30,80.5,RD,1.6,'3 3')+ln(77,66,100,80.5,RD,1.6,'3 3')+br(4,4,122,112,'2−'))
F('N11s',['Canonical forms',[H(xo3('C',[0],'−')),'↔',H(xo3('C',[1],'−'))],['↔',H(xo3('C',[2],'−'))],'Resonance hybrid: three equal C–O bonds',[H(hyb,'red dashes = part double bond')]])
p1=lw(160,160,[(80,60,'P'),(80,18,'H'),(40,60,'O','u d'),(120,60,'O','u d'),(80,100,'O','l d r')],[(0,1,"'"),(0,2,"'"),(0,3,"'"),(0,4,"'")],tx(6,65.8,'H',16)+tx(154,65.8,'H',16)+pair(20,60,0,'',n=2,far=-4)+pair(134,60,0,'',n=2,far=-4))
p2=lw(160,160,[(80,60,'P','u'),(40,60,'O','u d'),(120,60,'O','u d'),(80,100,'O','l r'),(80,140,'H')],[(0,1,"'"),(0,2,"'"),(0,3,"'"),(3,4,"'")],tx(6,65.8,'H',16)+tx(154,65.8,'H',16)+pair(20,60,0,'',n=2,far=-4)+pair(134,60,0,'',n=2,far=-4))
F('N12',[[H(p1,'(1)'),H(p2,'(2)')]])
def ono(a): return lw(150,72,[(75,24,'N','1u','+',(17,-9)),(30,52,'O','l d' if a else '75 -195 -105','' if a else '−',(-19,-13)),(120,52,'O','-255 -345 -75' if a else 'r d','−' if a else '',(19,-13))],[(0,1,'=' if a else '-'),(0,2,'-' if a else '=')])
F('N13s',['SO₃',[H(xo3('S',[0],'−','2+')),'↔',H(xo3('S',[1],'−','2+'))],['↔',H(xo3('S',[2],'−','2+'))],'NO₂ (one unpaired electron on N)',[H(ono(1)),'↔',H(ono(0))],'NO₃⁻',[H(xo3('N',[0],'−','+')),'↔',H(xo3('N',[1],'−','+'))],['↔',H(xo3('N',[2],'−','+'))]])
# ---- electron transfer
b1=lambda s: '#1f6fd0'
ka=lw(350,64,[(20,32,'K','1r:b'),(62,32,'S','u d 1l 1r'),(104,32,'K','1l:b'),(206,32,'K','','+'),(262,32,'S','u d l:m r:m'),(322,32,'K','','+')],(),curve(36,20,42,8,49,20)+curve(88,20,82,8,75,20)+arr(128,32,168,32,'#111')+br(238,8,286,56,'2−'))
ca=lw(350,64,[(28,32,'Ca','r:b'),(86,32,'O','u d 1l 1r'),(204,32,'Ca','','2+',(20,-10)),(272,32,'O','u d l:b r')],(),curve(48,20,60,4,73,22)+curve(48,44,60,60,73,42)+arr(118,32,164,32,'#111')+br(248,8,296,56,'2−'))
al=lw(350,64,[(28,32,'Al','r:b 1u:b'),(86,32,'N','u 1l 1r 1d'),(204,32,'Al','','3+',(20,-10)),(272,32,'N','u d:m l:m r:m')],(),curve(28,12,84,-22,101,23)+curve(48,22,60,4,73,22)+curve(48,44,60,60,73,42)+arr(118,32,164,32,'#111')+br(248,8,296,56,'3−'))
F('N14s',['(a) Two K atoms give one electron each to S',[H(ka)],'(b) Ca gives two electrons to O',[H(ca)],'(c) Al gives three electrons to N',[H(al)],'Blue dots: electrons of the metal atom'])
dp=lambda x1,y1,x2,y2: arr(x1,y1,x2,y2)+ln(x1+6*cos(atan2(y2-y1,x2-x1))-4*sin(atan2(y2-y1,x2-x1)),y1+6*sin(atan2(y2-y1,x2-x1))+4*cos(atan2(y2-y1,x2-x1)),x1+6*cos(atan2(y2-y1,x2-x1))+4*sin(atan2(y2-y1,x2-x1)),y1+6*sin(atan2(y2-y1,x2-x1))-4*cos(atan2(y2-y1,x2-x1)),RD)
h2od=lw(190,110,[(80,56,'O'),(34,98,'H'),(126,98,'H')],[(0,1),(0,2)],dp(32,80,60,54)+dp(128,80,100,54)+arr(80,40,80,8,BL,2.6,10)+tx(90,20,'net μ',13,'start',BL))
F('N15s',['CO₂: linear, bond dipoles cancel',[H(lw(200,56,[(100,20,'C'),(35,20,'O'),(165,20,'O')],[(0,1,'='),(0,2,'=')],dp(88,42,42,42)+dp(112,42,158,42)),'net μ = 0')],'H₂O: bent, bond dipoles add up',[H(h2od,'net μ = 1.85 D')]])
F('N18s',[[H(lw(190,80,[(40,40,'H','','δ+',(0,-24)),(130,40,'Cl','u d r','δ−',(25,-24))],(),''.join(dot(103,40+t) for t in(-3.6,3.6))+dp(50,68,122,68)),'shared pair lies closer to Cl')]])
wr=lw(230,110,[(75,60,'C'),(125,60,'C','d'),(75,18,'H'),(30,60,'H'),(75,100,'H'),(125,18,'O','l r'),(170,60,'O','d'),(212,60,'H')],[(0,1),(0,2),(3,0,'='),(0,4),(1,5),(1,6),(6,7)])
rt=lw(230,110,[(75,60,'C'),(125,60,'C'),(75,18,'H'),(30,60,'H'),(75,100,'H'),(125,18,'O','ul ur'),(170,60,'O','u d'),(212,60,'H')],[(0,1),(0,2),(3,0),(0,4),(1,5,'='),(1,6),(6,7)])
F('N20',[[H(wr)]]); F('N20s',[[H(rt,'correct Lewis structure')]])
sq=lw(130,110,[(65,55,'C'),(22,16,'H'),(108,16,'H'),(22,94,'H'),(108,94,'H')],[(0,1),(0,2),(0,3),(0,4)],arc(65,55,20,-42,42,'90°',36))
F('N21s',[[H(sq,'square planar: 90°'),H(tet('C','H'),'tetrahedral: 109.5°')]])
F('N22s',[[H(lw(200,56,[(100,20,'Be'),(35,20,'H'),(165,20,'H')],[(0,1),(0,2)],dp(86,42,42,42)+dp(114,42,158,42)),'net μ = 0')]])
def nx3(x,up,mu):
    s=lpl(80,56,-90); at=[(80,56,'N'),(30,82,x),(70,108,x),(130,82,x)]
    e=dp(80,16,80,-0) if 0 else ''
    B=[((44,64),(64,54)),((90,96),(94,76)),((118,62),(98,52))]
    for (a,c_) in B: e+=dp(*a,*c_) if up else dp(*c_,*a)
    return lw(170,122,at,[(0,1),(0,2,'w'),(0,3,'h')],s+e+arr(152,50,152,16,BL,2.4,9)+tx(152,66,'lone',12,col=BL)+tx(152,80,'pair',12,col=BL))
F('N23s',[[H(nx3('H',1,0),'NH₃: dipoles add<br>μ = 4.90 × 10⁻³⁰ C m'),H(nx3('F',0,0),'NF₃: dipoles oppose<br>μ = 0.80 × 10⁻³⁰ C m')],'Red arrows: bond dipoles (towards the more electronegative atom)'])
# ---- hybrid orbitals
def hy(cx,cy,angs,L=46,w=15): return ''.join(lobe(cx,cy,a+180,13,5,OR)+lobe(cx,cy,a,L,w) for a in angs)+nuc(cx,cy)
sp3=lambda: lobe(65,62,-90,46,15)+lobe(65,62,160,46,15)+lobe(65,62,22,42,14,'#cfe3f5')+lobe(65,62,72,48,17)+''.join(lobe(65,62,t,13,5,OR) for t in(90,-20,202,252))+nuc(65,62)
F('N24s',[[H(svg(120,60,hy(60,26,[0,180])+tx(60,58,'180°',13,col=BL)),'sp: linear')],[H(svg(120,100,hy(60,52,[-90,30,150])+tx(98,44,'120°',13,col=BL)),'sp²: trigonal planar'),H(svg(130,116,sp3()+tx(103,44,'109.5°',13,col=BL)),'sp³: tetrahedral')],'Large lobe = front lobe used for bonding'])
F('N25s',[[H(lw(130,100,[(60,54,'Al'),(60,12,'Cl'),(18,80,'Cl'),(102,80,'Cl')],[(0,1),(0,2),(0,3)]),'AlCl₃: sp²<br>trigonal planar'),'+ Cl⁻ →',H(lw(150,122,[(64,58,'Al'),(64,16,'Cl'),(20,76,'Cl'),(78,104,'Cl'),(108,70,'Cl')],[(0,1),(0,2),(0,3,'w'),(0,4,'h')],br(4,3,126,117,'−')),'AlCl₄⁻: sp³<br>tetrahedral')]])
F('N26s',['Before',[H(lw(120,100,[(60,54,'B'),(60,12,'F'),(22,80,'F'),(98,80,'F')],[(0,1),(0,2),(0,3)]),'BF₃: B is sp²'),'+',H(pyr('N','H'),'NH₃: N is sp³')],'After',[H(lw(210,110,[(75,55,'B'),(135,55,'N'),(50,16,'F'),(28,72,'F'),(68,98,'F'),(160,16,'H'),(182,72,'H'),(142,98,'H')],[(0,2),(0,3,'h'),(0,4,'w'),(1,5),(1,6,'h'),(1,7,'w')],arr(121,55,87,55,'#111')),'F₃B←NH₃: both B and N are sp³')]])
# ---- pi bonds
def pp(x,y,a=90,L=44,w=17,f=LB): return lobe(x,y,-a,L,w,f)+lobe(x,y,180-a,L,w,OR)
eth=svg(330,170,ln(120,85,210,85,w=2.2)+ln(108,79,66,56)+ln(222,79,264,56)+ln(108,92,66,116)+ln(222,92,264,116)+pp(120,85,90,56,20)+pp(210,85,90,56,20)
  +f'<path d="M126,34Q165,16 204,34M126,136Q165,154 204,136" fill="none" stroke="{RD}" stroke-width="1.8" stroke-dasharray="5 3"/>'+tx(56,56,'H',16)+tx(274,56,'H',16)+tx(56,126,'H',16)+tx(274,126,'H',16)+nuc(120,85)+nuc(210,85)+tx(106,90,'C',15)+tx(224,90,'C',15)+tx(165,80,'σ',16,col=BL,w=700)+tx(165,18,'π',16,col=RD,w=700)+tx(165,163,'π',16,col=RD,w=700))
ety=svg(330,170,ln(120,85,210,85,w=2.2)+ln(98,85,62,85)+ln(232,85,268,85)+pp(120,85,35,46,13,'#cfe8c8')+pp(210,85,35,46,13,'#cfe8c8')+pp(120,85,90,56,17)+pp(210,85,90,56,17)
  +f'<path d="M126,34Q165,16 204,34M126,136Q165,154 204,136" fill="none" stroke="{RD}" stroke-width="1.8" stroke-dasharray="5 3"/><path d="M154,54Q200,40 242,54M88,116Q130,130 174,118" fill="none" stroke="#2e8b57" stroke-width="1.8" stroke-dasharray="5 3"/>'+tx(52,91,'H',16)+tx(278,91,'H',16)+tx(107,90,'C',15)+tx(224,90,'C',15)+nuc(120,85)+nuc(210,85)+tx(165,80,'σ',16,col=BL,w=700)+tx(165,18,'π',16,col=RD,w=700)+tx(264,54,'π′',16,col='#2e8b57',w=700))
F('N27s',['C₂H₄: one σ bond + one π bond',[H(eth)],'C₂H₂: one σ bond + two π bonds',[H(ety)],'Dashed lines: sideways overlap of the unhybridised 2p orbitals'])
sig=lambda x,y,s='σ',c=BL: tx(x,y,s,14,col=c,w=700)
F('N28s',[[H(lw(200,50,[(20,32,'H'),(70,32,'C'),(130,32,'C'),(180,32,'H')],[(0,1),(1,2,'#'),(2,3)],sig(45,24)+sig(100,20,'σ + 2π')+sig(155,24)),'(a) C₂H₂: 3 σ, 2 π')],[H(lw(200,110,[(70,55,'C'),(130,55,'C'),(30,20,'H'),(30,90,'H'),(170,20,'H'),(170,90,'H')],[(0,1,'='),(0,2),(0,3),(1,4),(1,5)],sig(100,43,'σ + π')+sig(56,32)+sig(56,88)+sig(144,32)+sig(144,88)),'(b) C₂H₄: 5 σ, 1 π')]])
ax=lambda w,y: ln(4,y,w-14,y,'#888',1,'3 3')+tx(w-6,y+5,'x',13,col='#666')
F('N29s',[[H(svg(150,70,ax(150,34)+ball(52,34,21)+ball(84,34,21)+nuc(52,34)+nuc(84,34)),'(a) 1s + 1s: σ'),H(svg(170,70,ax(170,34)+lobe(100,34,0,44,17,OR)+lobe(100,34,180,44,17)+ball(48,34,19)+nuc(48,34)+nuc(100,34)),'(b) 1s + 2pₓ: σ')],[H(svg(150,110,ax(150,54)+pp(50,54,90,46,17)+pp(82,54,90,46,17)+nuc(50,54)+nuc(82,54)),'(c) 2p<sub>y</sub> + 2p<sub>y</sub>: π'),H(svg(150,110,ax(150,54)+ball(46,54,19)+ball(84,54,29)+nuc(46,54)+nuc(84,54)),'(d) 1s + 2s: σ')]])
# ---- structures with hybridisation
def lbl(x,y,s): return tx(x,y,s,13,col=RD,w=700)
c3=lambda x,l=1: [(x,60,'C'),(x,20,'H'),(x,100,'H')]+([(x-42,60,'H')] if l else [])
F('N30s',[[H(lw(170,124,c3(55)+[(110,60,'C'),(110,20,'H'),(110,100,'H'),(152,60,'H')],[(0,1),(0,2),(0,3),(0,4),(4,5),(4,6),(4,7)],lbl(74,80,'sp³')+lbl(130,80,'sp³')),'(a) ethane')],
 [H(lw(210,124,c3(55)+[(110,60,'C'),(110,20,'H'),(162,60,'C'),(192,26,'H'),(192,94,'H')],[(0,1),(0,2),(0,3),(0,4),(4,5),(4,6,'='),(6,7),(6,8)],lbl(74,80,'sp³')+lbl(110,82,'sp²')+lbl(160,82,'sp²')),'(b) propene')],
 [H(lw(230,124,c3(55)+[(110,60,'C'),(110,20,'H'),(110,100,'H'),(160,60,'O','u d'),(202,60,'H')],[(0,1),(0,2),(0,3),(0,4),(4,5),(4,6),(4,7),(7,8)],lbl(74,80,'sp³')+lbl(130,80,'sp³')),'(c) ethanol')],
 [H(lw(170,124,c3(55)+[(110,60,'C'),(110,18,'O','ul ur'),(150,84,'H')],[(0,1),(0,2),(0,3),(0,4),(4,5,'='),(4,6)],lbl(74,80,'sp³')+lbl(112,82,'sp²')),'(d) ethanal'),],
 [H(lw(230,124,c3(55)+[(110,60,'C'),(110,18,'O','ul ur'),(160,60,'O','u d'),(202,60,'H')],[(0,1),(0,2),(0,3),(0,4),(4,5,'='),(4,6),(6,7)],lbl(74,80,'sp³')+lbl(112,82,'sp²')),'(e) ethanoic acid')]])
F('N31s',[[H(lw(230,112,[(115,46,'O','u:b r:b' if 0 else '-125:b -55:b'),(70,84,'H'),(160,84,'H')],[(0,1),(0,2)],tx(115,14,'2 lone pairs',13,col='#1f6fd0')+tx(20,60,'bond pair',13,'start',col=BL)+tx(148,60,'bond pair',13,'start',col=BL)),'H₂O')],[H(lw(200,122,[(100,60,'C'),(100,18,'H'),(100,102,'H'),(55,60,'H'),(145,60,'H')],[(0,1),(0,2),(0,3),(0,4)]),'CH₄: 4 bond pairs, no lone pair')]])
F('N32s',['σ bond: overlap along the axis',[H(svg(230,60,ln(6,30,224,30,'#888',1,'3 3')+lobe(74,30,180,46,17,OR)+lobe(74,30,0,48,17)+lobe(154,30,0,46,17,OR)+lobe(154,30,180,48,17)+nuc(74,30)+nuc(154,30)))],'π bond: sideways overlap',[H(svg(200,120,ln(6,60,194,60,'#888',1,'3 3')+pp(82,60,90,52,22)+pp(116,60,90,52,22)+nuc(82,60)+nuc(116,60)))],'Blue and orange: + and − signs of the lobes'])
# ---- H2 energy curve
def morse():
    import math; X=lambda r: 50+(r-30)*1.12; Y=lambda e: 74+e*.27
    pts=[]
    for i in range(0,241):
        r=38+i; e=435.8*((1-math.exp(-.0194*(r-74)))**2-1); y=Y(-0+(-e if 0 else 0)) ; y=74-e*.27
        if y>16 and X(r)<335: pts.append(f'{X(r):.1f},{y:.1f}')
    m=74+435.8*.27; x=X(74)
    s=arr(50,232,50,10,'#111',1.6)+arr(50,232,346,232,'#111',1.6)+ln(50,74,335,74,'#888',1.2,'5 4')+f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BL}" stroke-width="2.6"/>'
    s+=ln(50,m,x,m,'#888',1.2,'4 3')+ln(x,m,x,232,'#888',1.2,'4 3')+tx(x,250,'74 pm',13)+tx(44,m+5,'−436',13,'end')+tx(44,79,'0',13,'end')+tx(262,66,'separate H atoms',13)+tx(112,m+22,'stable H_2: energy minimum',13,'start',BL)+tx(250,250,'distance between nuclei',13)
    s+=tx(58,20,'energy / kJ mol⁻¹',13,'start')
    return svg(356,258,s)
F('N33s',[[H(morse())]])
def box(x,y,n,ar): 
    s=ln(x-22,y,x+22,y,w=2.2)
    for i in range(ar): 
        X=x-6+12*i; s+=arr(X,y+10,X,y-12,RD,1.6,6) if i==0 else arr(X,y-12,X,y+10,RD,1.6,6)
    return s
be=svg(350,190,arr(18,176,18,12,'#111',1.6)+tx(26,20,'Energy',13,'start')+box(80,100,'',2)+box(270,100,'',2)+box(175,44,'',2)+box(175,152,'',2)+''.join(ln(*a,'#888',1.2,'4 3') for a in((102,100,153,44),(102,100,153,152),(248,100,197,44),(248,100,197,152)))+tx(80,130,'2s (Be)',13)+tx(270,130,'2s (Be)',13)+tx(204,38,'σ*2s',14,'start',BL)+tx(204,166,'σ2s',14,'start',BL))
F('N35s',['Valence orbitals of Be₂',[H(be)],'Bond order = ½(2 − 2) = 0'])
sg=lambda x,y,s: tx(x,y,s,15,w=700)
F('N37s',['A 2p orbital: the wave function changes sign at the node',[H(svg(130,60,lobe(65,30,180,48,18,OR)+lobe(65,30,0,48,18)+nuc(65,30)+sg(32,35,'−')+sg(98,35,'+')))],'Same signs overlap: bonding',[H(svg(230,60,lobe(74,30,180,46,17,OR)+lobe(74,30,0,48,17)+lobe(154,30,0,46,17,OR)+lobe(154,30,180,48,17)+nuc(74,30)+nuc(154,30)+sg(42,35,'−')+sg(98,35,'+')+sg(130,35,'+')+sg(188,35,'−')))],'Opposite signs meet: antibonding',[H(svg(230,60,lobe(70,30,180,46,17,OR)+lobe(70,30,0,42,17)+lobe(160,30,0,46,17)+lobe(160,30,180,42,17,OR)+nuc(70,30)+nuc(160,30)+sg(38,35,'−')+sg(96,35,'+')+sg(134,35,'−')+sg(194,35,'+')+ln(115,4,115,56,RD,1.4,'4 3')))]])
F('N38s',[[H(tbp('P','Cl','Cl',arc(70,75,24,-90,-37,'90°',40)+arc(70,75,22,-32,36,'120°',45)),'')],'2 axial bonds (up and down): longer','3 equatorial bonds (in one plane): shorter'])
zz=lw(350,90,[(30,30,'H'),(80,58,'F'),(130,30,'H') ,(180,58,'F') ,(230,30,'H'),(280,58,'F'),(330,30,'H')],[])
hf=lw(340,60,[(22,24,'H','','δ+',(0,20)),(66,24,'F','u d','δ−',(16,20)),(126,24,'H','','δ+',(0,20)),(170,24,'F','u d','δ−',(16,20)),(230,24,'H','','δ+',(0,20)),(274,24,'F','u d r','δ−',(16,20))],[(0,1),(1,2,':'),(2,3),(3,4,':'),(4,5)])
onp=svg(210,150,''.join(ln(*a) for a in((60,50,95,30),(95,30,130,50),(130,50,130,90),(130,90,95,110),(95,110,60,90),(60,90,60,50),(66,54,66,86),(96,37,123,53),(123,87,96,103)))+ln(130,50,152,38)+tx(162,37,'O',16)+ln(168,42,176,54)+tx(182,69,'H',16)+ln(181,74,175,88,RD,1.8,'4 3')+tx(170,104,'O',16)+ln(130,90,142,100)+tx(148,112,'N',16,)+ln(152,103,161,99)+ln(154,107,163,103)+ln(147,116,143,130)+tx(142,145,'O',16)+tx(158,99,'',10)+tx(160,122,'+',13,col=RD,w=700)+tx(156,140,'−',13,col=RD,w=700))
F('N39s',['Between molecules: hydrogen fluoride',[H(hf)],'Inside one molecule: o-nitrophenol',[H(onp)],'Red dashes: hydrogen bond'])
