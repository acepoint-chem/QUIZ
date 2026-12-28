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
F=lambda n,r: FIG.__setitem__('c12-5-'+n,r)
# ---- octahedra: position 0 top, 1 bottom, 2 upper left (back), 3 upper right (back), 4 lower left (front), 5 lower right (front)
SB=lambda s: re.sub(r'(\d)',r'_\1',s)
PO=[(0,-46),(0,46),(-39,-21),(39,-21),(-39,21),(39,21)]
LFT={'NH3':'H3N','CN':'NC','H2O':'H2O','NO2':'O2N'}; RGT={'H2O':'OH2'}
def octa(M,L,ch=(),q='',cx=72,cy=74,w=165,h=150,rad=0,boxed=1):
    """L: six labels (donor letter for chelates), ch: (i,j,name)"""
    o=''
    for (x,y),l,i in zip(PO,L,range(6)):
        X,Y=cx+x,cy+y; a=atan2(y,x); c_,s_=cos(a),sin(a); r1=13; r2=12 if i<2 else 10
        x1,y1,x2,y2=cx+r1*c_,cy+r1*s_,X-r2*c_,Y-r2*s_
        if i<2: o+=ln(x1,y1,x2,y2)
        elif i>3: o+=f'<polygon points="{x1:.1f},{y1:.1f} {x2-4*s_:.1f},{y2+4*c_:.1f} {x2+4*s_:.1f},{y2-4*c_:.1f}" fill="#111"/>'
        else:
            for n in range(6):
                t=n/5; u,v=x1+t*(x2-x1),y1+t*(y2-y1); r=.9+3.1*t; o+=ln(u-r*s_,v+r*c_,u+r*s_,v-r*c_,w=1.4)
        col='#111'
        if i<2: l=RGT.get(l,l); o+=tx(X,Y+5.5,l,15) if len(l)<2 or l in('Cl','Br','py') else tx(X-5.5,Y+5.5,SB(l),15,'start')
        elif i in(2,4): l=LFT.get(l,l); o+=tx(X+5,Y+5.5,SB(l),15,'end')
        else: l=RGT.get(l,l); o+=tx(X-5,Y+5.5,SB(l),15,'start')
    o+=tx(cx,cy+5.5,M,15,w=700)
    for i,j,nm in ch:
        (x1,y1),(x2,y2)=PO[i],PO[j]; L_=hypot(x2-x1,y2-y1); nx,ny=(y2-y1)/L_,-(x2-x1)/L_
        if nx*(x1+x2)+ny*(y1+y2)<0: nx,ny=-nx,-ny
        p=lambda x,y,k:(f'{cx+x+k*nx:.1f},{cy+y+k*ny:.1f}'); mx,my=(x1+x2)/2,(y1+y2)/2
        ex,ey=(x2-x1)/L_*7,(y2-y1)/L_*7
        o+=f'<path d="M{p(x1,y1,10)}C{p(x1-ex,y1-ey,34)} {p(x2+ex,y2+ey,34)} {p(x2,y2,10)}" fill="none" stroke="{BL}" stroke-width="1.8"/>'+tx(cx+mx+11*nx,cy+my+11*ny+5,nm,13,col=BL,w=700)
    if q: o+=br(3,8,147,h-6,q)
    return svg(w,h,o)
MIR=[0,1,3,2,5,4]
def mir(L): return [L[i] for i in MIR]
def mch(ch): return [(MIR[i],MIR[j],n) for i,j,n in ch]
mline='<svg width="8" height="150" viewBox="0 0 8 150">'+ln(4,6,4,144,RD,1.6,'5 4')+'</svg>'
def duo(M,L,ch,q,a='',b=''): return [H(octa(M,L,ch,q),a),H(mline),H(octa(M,mir(L),mch(ch),q),b)]
TRI=[(0,3),(2,4),(1,5)]
tris=lambda n: [(i,j,n) for i,j in TRI]
CIS=[(2,4),(1,5)]; TRN=[(2,4),(3,5)]
def cis2(M,d,n,A,B,q,a='',b=''): return duo(M,[A,d,d,B,d,d],[(i,j,n) for i,j in CIS],q,a,b)
def trn2(M,d,n,A,B,q,a=''): return H(octa(M,[A,B,d,d,d,d],[(i,j,n) for i,j in TRN],q),a)
def sqp(M,L,lab='',q=''): # square planar, L: UL, UR, LL, LR ; UL-LR and UR-LL are trans
    o=tx(72,49.5,M,15,w=700)
    for (x,y),l,i in zip([(-34,-26),(34,-26),(-34,26),(34,26)],L,range(4)):
        a=atan2(y,x); o+=ln(72+14*cos(a),44+14*sin(a),72+x-11*cos(a),44+y-11*sin(a))
        l=(LFT if i%2==0 else RGT).get(l,l); o+=tx(72+x+(5 if i%2==0 else -5),44+y+5.5,SB(l),15,'end' if i%2==0 else 'start')
    return H(svg(145,90,o),lab)
def tetr(M,L,q='',w=150,cap=''): # tetrahedral: top, left, front, right
    o=lw(w,122,[(68,56,M),(68,14,''),(28,71,''),(79,93,''),(102,66,'')],[(0,1),(0,2),(0,3,'w'),(0,4,'h')])
    t=''.join(tx(x,y+5.5,SB(l),15,an) for (x,y,an),l in zip([(62,8,'start'),(27,74,'end'),(77,107,'start'),(108,70,'start')],L))
    return svg(w,126,o.replace('<svg ','<svg x="0" y="2" ')+t+(br(2,1,w-22,124,q) if q else ''))
# ---- solved examples
F('S04s',[[H(tetr('M',['A','A','B','B']),'every pair of bonds is at 109.5°')],'Any two positions are neighbours, so no separate cis and trans forms'])
A4=['NH3','CN','CN','NH3','CN','CN']; T4=['NH3','NH3','CN','CN','CN','CN']
F('S05s',[[H(octa('Fe',A4,(),'−'),'cis: NH₃ at 90°'),H(octa('Fe',T4,(),'−'),'trans: NH₃ at 180°')]])
F('S06s',['cis form and its mirror image: not superimposable',cis2('Cr','O','ox','Cl','Cl','3−'),'trans form: has planes of symmetry',[trn2('Cr','O','ox','Cl','Cl','3−')]])
# ---- intext 5.3
F('T03as',['(i) [Cr(H₂O)₂(C₂O₄)₂]⁻: cis form, two optical isomers',cis2('Cr','O','ox','H2O','H2O','−'),'(i) trans form: optically inactive',[trn2('Cr','O','ox','H2O','H2O','−')],'(ii) [Co(en)₃]³⁺: two optical isomers',duo('Co',['N']*6,tris('en'),'3+')])
am=lambda X:['NH3','NH3','NH3',X,'NH3','NH3']
def octa2(X,q,lab,w=185): return H(octa('Co',am(X),(),'',w=w).replace('</svg>',br(3,8,w-20,144,q)+'</svg>'),lab)
F('T03bs',['(iii) linkage isomers',[octa2('NO2','2+','nitrito-N',165),octa2('ONO','2+','nitrito-O',175)],'(iii) ionisation isomer',[octa2('ONO2','2+','nitrate inside, NO₂⁻ outside')],'(iv) [Pt(NH₃)(H₂O)Cl₂]',[sqp('Pt',['NH3','Cl','H2O','Cl'],'cis: Cl next to Cl'),sqp('Pt',['NH3','Cl','Cl','H2O'],'trans: Cl opposite Cl')]])
# ---- valence bond box diagrams.  boxes: '2' pair, '1' one electron, '0' empty, 'L' pair from a ligand
def ud(x,y,k,col): # spin arrows
    f=lambda X,u: arr(X,y+(8 if u else -8),X,y+(-8 if u else 8),col,1.4,5)
    return {'2':f(x-3.6,1)+f(x+3.6,0),'1':f(x,1),'0':'','L':f(x-3.6,1)+f(x+3.6,0)}[k]
def boxes(gr,hyb='',names=None,y0=22,w=360):
    """gr: list of (label,'2210L')"""
    n=sum(len(b) for _,b in gr); B=19; G=9; tot=n*B+G*(len(gr)-1); x=(w-tot)/2; o=''; hx=[]
    for lab,b in gr:
        o+=tx(x+len(b)*B/2,14,lab,13,col='#444')
        for k in b:
            h=k=='L' or k=='h'
            o+=f'<rect x="{x:.1f}" y="{y0}" width="{B}" height="24" fill="{"#fde9d9" if h else "#fff"}" stroke="#333" stroke-width="1.2"/>'+ud(x+B/2,y0+12,k,RD if h else '#111')
            if h: hx+=[x,x+B]
            x+=B
        x+=G
    if hx:
        a,b_=min(hx),max(hx); o+=f'<path d="M{a:.1f},{y0+29}v6H{b_:.1f}v-6" fill="none" stroke="{RD}" stroke-width="1.4"/>'+tx((a+b_)/2,y0+50,hyb,13,col=RD,w=700)
    return H(svg(w,y0+(56 if hx else 28),o))
KEY='Red arrows: electron pairs given by the ligands'
F('T05s',['Ni²⁺ ion: 3d⁸',[boxes([('3d','22211'),('4s','0'),('4p','000')])],'[Ni(CN)₄]²⁻: no unpaired electron',[boxes([('3d','2222L'),('4s','L'),('4p','LL0')],'dsp²: square planar')],'[NiCl₄]²⁻: 2 unpaired electrons',[boxes([('3d','22211'),('4s','L'),('4p','LLL')],'sp³: tetrahedral')],KEY])
F('T06s',['[NiCl₄]²⁻: Ni²⁺ is 3d⁸, 2 unpaired electrons',[boxes([('3d','22211'),('4s','L'),('4p','LLL')],'sp³')],'Ni atom: 3d⁸ 4s²',[boxes([('3d','22211'),('4s','2'),('4p','000')])],'[Ni(CO)₄]: 3d¹⁰, no unpaired electron',[boxes([('3d','22222'),('4s','L'),('4p','LLL')],'sp³')],KEY])
F('T07s',['Fe³⁺ ion: 3d⁵',[boxes([('3d','11111'),('4s','0'),('4p','000')])],'[Fe(CN)₆]³⁻: 1 unpaired electron',[boxes([('3d','221LL'),('4s','L'),('4p','LLL')],'d²sp³')],'[Fe(H₂O)₆]³⁺: 5 unpaired electrons',[boxes([('3d','11111'),('4s','L'),('4p','LLL'),('4d','LL000')],'sp³d²')],KEY])
F('T08s',['[Co(NH₃)₆]³⁺: Co³⁺ is 3d⁶, electrons paired',[boxes([('3d','222LL'),('4s','L'),('4p','LLL')],'d²sp³ (inner 3d used)')],'[Ni(NH₃)₆]²⁺: Ni²⁺ is 3d⁸',[boxes([('3d','22211'),('4s','L'),('4p','LLL'),('4d','LL000')],'sp³d² (outer 4d used)')],KEY])
F('T09s',['Pt²⁺ ion: 5d⁸',[boxes([('5d','22211'),('6s','0'),('6p','000')])],'[Pt(CN)₄]²⁻: no unpaired electron',[boxes([('5d','2222L'),('6s','L'),('6p','LL0')],'dsp²: square planar')],KEY])
B6=lambda d,**k: boxes([('3d',d+'LL'),('4s','L'),('4p','LLL')],'d²sp³')
O6=lambda d: boxes([('3d',d),('4s','L'),('4p','LLL'),('4d','LL000')],'sp³d²')
F('N15s',['(i) [Fe(CN)₆]⁴⁻: Fe²⁺, 3d⁶',[B6('222')],'(ii) [FeF₆]³⁻: Fe³⁺, 3d⁵',[O6('11111')],'(iii) [Co(C₂O₄)₃]³⁻: Co³⁺, 3d⁶',[B6('222')],'(iv) [CoF₆]³⁻: Co³⁺, 3d⁶',[O6('21111')],KEY])
F('N19s',['[Cr(NH₃)₆]³⁺: Cr³⁺ is 3d³, 3 unpaired electrons',[B6('111')],'[Ni(CN)₄]²⁻: Ni²⁺ is 3d⁸, no unpaired electron',[boxes([('3d','2222L'),('4s','L'),('4p','LL0')],'dsp²')],KEY])
# ---- crystal field levels
def lev(t,e,gap,lab='',dl='Δ_o',w=172,hh=150,col=RD):
    yt=hh-30; ye=yt-gap; o=''
    for y,s,xs in((yt,t,[30,58,86]),(ye,e,[44,72])):
        for x,k in zip(xs,s): o+=ln(x-11,y,x+11,y,'#111',2)+(ud(x,y-11,k,BL) if k!='0' else '')
    o+=tx(106,yt+5,'t_{2g}',14,'start')+tx(106,ye+5,'e_g',14,'start')
    o+=arr(142,(yt+ye)/2,142,ye,col,1.5,7)+arr(142,(yt+ye)/2,142,yt,col,1.5,7)+tx(147,(yt+ye)/2+5,dl,14,'start',col,700)
    return H(svg(w,hh,o),lab)
F('T10s',['Mn²⁺ is 3d⁵ in both ions',[lev('111','11',48,'[Mn(H₂O)₆]²⁺<br>weak field, small gap'),lev('221','00',84,'[Mn(CN)₆]⁴⁻<br>strong field, large gap')]])
def big():
    o=arr(14,250,14,20,'#111',1.6,9)+tx(22,30,'Energy',13,'start')
    def five(x,y,n,sp=0,wd=16,col='#111'): return ''.join(ln(x+i*(wd+4),y,x+i*(wd+4)+wd,y,col,2.4) for i in range(n))
    o+=five(28,222,5,wd=11)+tx(62,244,'free ion',13)
    o+=five(118,150,5,wd=11)+tx(152,172,'spherical',13)+tx(152,187,'field',13)
    o+=five(232,88,2,wd=22,col=RD)+five(220,190,3,wd=22,col=BL)
    o+=ln(100,222,116,150,'#888',1.2,'4 3')+ln(190,150,230,88,'#888',1.2,'4 3')+ln(190,150,218,190,'#888',1.2,'4 3')+ln(194,150,340,150,'#888',1.2,'4 3')
    o+=tx(257,56,'d_{x²–y²}, d_{z²}',14)+tx(257,212,'d_{xy}, d_{yz}, d_{xz}',14)+tx(290,93,'e_g',15,'start',RD,700)+tx(304,196,'t_{2g}',15,'start',BL,700)
    o+=arr(262,148,262,92,'#111',1.3,6)+arr(262,152,262,186,'#111',1.3,6)+tx(268,125,'+0.6 Δ_o',13,'start')+tx(268,174,'–0.4 Δ_o',13,'start')
    o+=arr(345,140,345,88,'#2e8b57',1.6,7)+arr(345,140,345,190,'#2e8b57',1.6,7)+tx(341,75,'Δ_o',15,'middle','#2e8b57',700)
    o+=tx(257,234,'octahedral field',13)
    return svg(362,256,o)
F('N16s',[[H(big())]])
F('N17s',[[lev('211','11',44,'weak field ligand<br>small Δ<sub>o</sub>, high spin'),lev('222','00',84,'strong field ligand<br>large Δ<sub>o</sub>, low spin')],'Example: a d⁶ ion'])
F('N18s',['Placing the electrons of a d⁴ ion',[lev('111','10',44,'Δ<sub>o</sub> &lt; P<br>t<sub>2g</sub>³ e<sub>g</sub>¹, high spin'),lev('211','00',84,'Δ<sub>o</sub> &gt; P<br>t<sub>2g</sub>⁴ e<sub>g</sub>⁰, low spin')]])
F('N25s',['Ti³⁺ has one d electron',[lev('100','00',70,'ground state'),H(svg(60,60,arr(4,34,54,34,RD,2,9)+tx(28,20,'light',13)+tx(28,54,'498 nm',13))),lev('000','10',70,'excited state',w=140)]])
# ---- exercises: shapes and isomers
def tbpy(M,l): 
    o=lw(150,130,[(66,64,M),(66,18,''),(66,110,''),(28,64,''),(95,43,''),(95,85,'')],[(0,1),(0,2),(0,3),(0,4,'h'),(0,5,'w')])
    return svg(150,130,o+''.join(tx(x,y,l if a!='end' else 'OC',15,a) for x,y,a in[(61,14,'start'),(61,126,'start'),(26,69.5,'end'),(98,43,'start'),(98,96,'start')]))
F('N03s',['Coordination polyhedra',[H(octa('Co',['NH3']*6,(),'3+'),'[Co(NH₃)₆]³⁺<br>octahedral'),H(tetr('Ni',['CO','OC','CO','CO']),'[Ni(CO)₄]<br>tetrahedral')],[sqp('Pt',['Cl']*4,'[PtCl₄]²⁻<br>square planar'),H(tbpy('Fe','CO'),'[Fe(CO)₅]<br>trigonal bipyramidal')]])
F('N08s',['Geometrical isomers of [Pt(NH₃)₂Cl₂]',[sqp('Pt',['Cl','NH3','Cl','NH3'],'cis'),sqp('Pt',['Cl','NH3','NH3','Cl'],'trans')],'Optical isomers of [Co(en)₃]³⁺',duo('Co',['N']*6,tris('en'),'3+')])
F('N09s',['(i) [Cr(C₂O₄)₃]³⁻: only one geometrical arrangement',[H(octa('Cr',['O']*6,tris('ox'),'3−'))],'(ii) [Co(NH₃)₃Cl₃]: two geometrical isomers',[H(octa('Co',['Cl','NH3','Cl','Cl','NH3','NH3']),'fac: 3 Cl on one face'),H(octa('Co',['Cl','Cl','Cl','NH3','NH3','NH3']),'mer: 3 Cl in one plane')]])
allc=lambda M: duo(M,['Cl','NH3','N','Cl','N','NH3'],[(2,4,'en')],'+')
F('N10s',['(i) [Cr(C₂O₄)₃]³⁻',duo('Cr',['O']*6,tris('ox'),'3−'),'(ii) cis-[PtCl₂(en)₂]²⁺',cis2('Pt','N','en','Cl','Cl','2+'),'(iii) [Cr(NH₃)₂Cl₂(en)]⁺, Cl cis and NH₃ cis',allc('Cr'),'Red dashed line = mirror'])
F('N11as',['(i) cis-[CoCl₂(en)₂]⁺: two optical isomers',cis2('Co','N','en','Cl','Cl','+'),'(i) trans-[CoCl₂(en)₂]⁺: inactive',[trn2('Co','N','en','Cl','Cl','+')],'(ii) cis-[Co(NH₃)Cl(en)₂]²⁺: two optical isomers',cis2('Co','N','en','NH3','Cl','2+'),'(ii) trans-[Co(NH₃)Cl(en)₂]²⁺: inactive',[trn2('Co','N','en','NH3','Cl','2+')]])
F('N11bs',['(iii) [Co(NH₃)₂Cl₂(en)]⁺: Cl cis, NH₃ cis<br>two optical isomers',allc('Co'),'(iii) inactive forms',[H(octa('Co',['Cl','Cl','N','NH3','N','NH3'],[(2,4,'en')],'+'),'Cl trans'),H(octa('Co',['NH3','NH3','N','Cl','N','Cl'],[(2,4,'en')],'+'),'NH₃ trans')]])
F('N12s',[[sqp('Pt',['NH3','Br','Cl','py'],'NH₃ opposite py'),sqp('Pt',['NH3','Br','py','Cl'],'NH₃ opposite Cl')],[sqp('Pt',['NH3','Cl','py','Br'],'NH₃ opposite Br')]])
# ---- metal carbonyl bonding
P_,N_=LB,OR
s1=svg(300,70,lobe(100,35,0,42,13,'#fff')+lobe(205,35,180,60,14,'#fde9d9')+dot(158,31.4)+dot(158,38.6)+tx(88,41,'M',17,w=700)+tx(213,41,'C',16)+ln(222,31,248,31)+ln(222,35.5,248,35.5)+ln(222,40,248,40)+tx(258,41,'O',16)+curve(178,16,150,-2,122,18)+tx(84,66,'empty orbital',13,col='#555')+tx(200,66,'lone pair of C',13,col='#555'))
def dorb(x,y): return ''.join(lobe(x,y,a,44,13,f) for a,f in((-45,P_),(45,N_),(135,P_),(-135,N_)))
s2=svg(300,130,dorb(90,65)+lobe(180,65,-90,42,14,P_)+lobe(180,65,90,42,14,N_)+lobe(230,65,-90,42,14,N_)+lobe(230,65,90,42,14,P_)+ln(98,65,172,65,'#888',1.3)+ln(188,65,222,65,'#888',1.3)+tx(90,70.5,'M',16,w=700)+tx(180,70.5,'C',15,w=700)+tx(230,70.5,'O',15,w=700)+curve(126,30,146,12,166,32)+curve(126,100,146,118,166,98)+tx(90,126,'filled d orbital',13,col='#555')+tx(212,126,'empty π* of CO',13,col='#555'))
F('N22s',['σ bond: C gives its lone pair to the metal',[H(s1)],'π back bond: metal gives d electrons to CO',[H(s2)],'Red arrows show the direction of electron donation'])
