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
# groups such as CH_3: bonds meet the anchor letter (first letter, or the one after ~: 'H_3~C')
def wid(t): 
    t=re.sub(r'_(.)',lambda m:'\x01',t); return sum(7.5 if c=='\x01' else 5 if c in'()' else 11.6 for c in t)
def ch(w,h,atoms,bonds,ext=''):
    """atoms: (x,y,label,lone pairs,charge,(dx,dy),colour); bonds: (i,j,kind)"""
    o=''; A=[]
    for a in atoms:
        t=a[2]; l,_,r=t.partition('~') if '~' in t else ('','',t); A.append((a[0],a[1],l,r))
    def ext_(k,c,s):
        x,y,l,r=A[k]
        if not l+r: return 0
        if abs(c)<.35: return 11
        if c>0: L=8+wid(re.sub(r'^.','',r)) if abs(s)<.5 else 9+(4 if len(r)>1 else 0)
        else: L=8+wid(l) if abs(s)<.5 else 9
        return L
    for i,j,*k in bonds:
        k=k[0] if k else '-'; x1,y1=A[i][:2]; x2,y2=A[j][:2]; a=atan2(y2-y1,x2-x1); c,s=cos(a),sin(a); p,q=ext_(i,c,s),ext_(j,-c,-s)
        X1,Y1,X2,Y2=x1+p*c,y1+p*s,x2-q*c,y2-q*s
        for t in {'-':[0],'=':[-2.7,2.7],'#':[-4.5,0,4.5]}[k]: o+=ln(X1-t*s,Y1+t*c,X2-t*s,Y2+t*c)
    for (x,y,l,r),a in zip(A,atoms):
        col=a[6] if len(a)>6 else '#111'
        if l: o+=tx(x-6,y+5.8,l,16,'end',col)
        if l+r: o+=tx(x,y+5.8,r[0],16,'middle',col)+(tx(x+6,y+5.8,r[1:],16,'start',col) if len(r)>1 else '')
        for t in (a[3] if len(a)>3 else '').split(): o+=pair(x,y,DIR[t] if t in DIR else float(t),'C')
        if len(a)>4 and a[4]:
            dx,dy=a[5] if len(a)>5 and a[5] else (13,-11); o+=tx(x+dx,y+dy+4,a[4],15,col=RD,w=700)
    return svg(w,h,o+ext)
def full(n,tops,bots,kinds=None,d=36,y=48,x0=36,g=30,ext='',w=None,h=None):
    """complete structure of a straight chain; tops/bots: label per carbon ('' = none)"""
    X=[x0+i*d for i in range(n)]; at=[(x,y,'C') for x in X]; bo=[(i,i+1,(kinds or '-'*n)[i]) for i in range(n-1)]
    for i in range(n):
        for lab,dy in((tops[i],-g),(bots[i],g)):
            if lab: k='=' if lab=='O' and dy<0 else '-'; at.append((X[i],y+dy,lab)); bo.append((i,len(at)-1,k))
    for x,i in((X[0]-28,0),(X[-1]+28,n-1)): at.append((x,y,'H')); bo.append((i,len(at)-1))
    return ch(w or X[-1]+40,h or y+g+14,at,bo,ext)
FIG={}
F=lambda n,r: FIG.__setitem__('c11-8-'+n,r)
F('S01s',[[H(full(5,['','','H','H','H'],['','','','','H'],'#-=-',46),'(a) 10 σ and 3 π bonds')],[H(ch(240,96,[(56,48,'C'),(102,48,'C'),(148,48,'C'),(194,48,'C'),(36,20,'H'),(36,76,'H'),(148,18,'H'),(194,18,'H'),(194,78,'H'),(224,48,'H')],[(0,1,'='),(1,2,'='),(2,3),(0,4),(0,5),(2,6),(3,7),(3,8),(3,9)]),'(b) 9 σ and 2 π bonds')]])
F('S03s',[[H(lw(130,104,[(50,52,'C'),(100,52,'O'),(20,14,'H'),(20,90,'H')],[(0,1,'='),(0,2),(0,3)]),'(a) trigonal planar'),H(lw(120,118,[(60,55,'C'),(60,12,'F'),(20,72,'H'),(74,100,'H'),(102,66,'H')],[(0,1),(0,2),(0,3,'w'),(0,4,'h')]),'(b) tetrahedral')],[H(lw(150,36,[(25,18,'H'),(72,18,'C'),(122,18,'N')],[(0,1),(1,2,'#')]),'(c) linear')]])
F('S04s',[[H(full(5,['H','H','O','H','H'],['H','H','','H','H'],None,42),'(a) CH₃CH₂COCH₂CH₃')],[H(full(7,['H','H','H','H','H','H','H'],['H','','','H','H','H','H'],'-=----',42),'(b) CH₃CH=CH(CH₂)₃CH₃')]])
F('S05',[[H(ch(210,80,[(20,60,'N'),(62,60,'C'),(106,60,'CH'),(162,60,'C'),(204,60,'N'),(106,18,'OH')],[(0,1,'#'),(1,2),(2,3),(3,4,'#'),(2,5)]),'(b)')]])
CN=('CN','NC')
F('S05s',[[S('OCCCC(C)C(C)C','(a) HO(CH₂)₃CH(CH₃)CH(CH₃)₂',methyl=False)],[S('*C(*)O','(b) HOCH(CN)₂',methyl=False,lab={0:CN,2:CN})]])
F('S06',[[S('C1CCCCC1C(C)C','(a)',methyl=False),S('CCCCCCCC','(b)',methyl=False)],[S('C#CCC(C)O','(c)',methyl=False),S('CC(C)C(C)C','(d)',methyl=False)]])
def ring():
    cx,cy,R=92,100,48; at=[];bo=[]
    for i in range(6):
        a=radians(60*i); at.append((cx+R*cos(a),cy+R*sin(a),'C'))
    bo=[(i,(i+1)%6) for i in range(6)]
    for i in range(6):
        for d in ([-62] if i==0 else [-32,32]):
            a=radians(60*i+d); at.append((at[i][0]+28*cos(a),at[i][1]+28*sin(a),'H')); bo.append((i,len(at)-1))
    X=214; c0=len(at); at+=[(X,cy,'C'),(X+32,cy,'H'),(X,cy-46,'C'),(X,cy+46,'C')]; bo+=[(0,c0),(c0,c0+1),(c0,c0+2),(c0,c0+3)]
    for k,s in((c0+2,-1),(c0+3,1)):
        for dx,dy in((-29,0),(29,0),(0,s*29)): at.append((X+dx,at[k][1]+dy,'H')); bo.append((k,len(at)-1))
    return ch(262,200,at,bo)
dmb=ch(238,176,[(40,88,'C'),(92,88,'C'),(150,88,'C'),(202,88,'C'),(92,44,'C'),(150,132,'C'),(92,118,'H'),(150,58,'H'),(12,88,'H'),(40,58,'H'),(40,118,'H'),(230,88,'H'),(202,58,'H'),(202,118,'H'),(64,44,'H'),(120,44,'H'),(92,15,'H'),(122,132,'H'),(178,132,'H'),(150,161,'H')],[(0,1),(1,2),(2,3),(1,4),(2,5),(1,6),(2,7),(0,8),(0,9),(0,10),(3,11),(3,12),(3,13),(4,14),(4,15),(4,16),(5,17),(5,18),(5,19)])
F('S06s',[[H(ring(),'(a)')],[H(full(8,['H']*8,['H']*8,None,38),'(b)')],[H(full(5,['','','H','H','H'],['','','H','OH','H'],'#---',44),'(c)')],[H(dmb,'(d)')]])
# ---- condensed chains with position numbers
def cond(gs,subs,kinds=None,d=43,x0=14,y=46,nums=(),w=None,h=None):
    X=[x0]
    for g in gs[:-1]: X.append(X[-1]+33+wid(re.sub(r'^.','',g.partition('~')[2] or g)))
    at=[(x,y,g) for x,g in zip(X,gs)]; bo=[(i,i+1,(kinds or '-'*9)[i]) for i in range(len(gs)-1)]
    for i,t,dy in subs: at.append((X[i],y+dy,t)); bo.append((i,len(at)-1,'=' if t=='O' else '-'))
    e=''
    for ns,yy,col in nums: e+=''.join(tx(x,yy,n,13,col=col,w=700) for x,n in zip(X,ns))
    return ch(w or X[-1]+38,h or y+(56 if any(z[2]>0 for z in subs) else 14),at,bo,e)
G7a=(['CH_3','CH','CH_2','CH_2','CH','CH','CH_2','CH_3'],[(1,'CH_3',40),(4,'CH_3',40),(5,'CH_3',40)]); G7b=(['CH_3','CH_2','CH','CH_2','CH','CH_2','CH_3'],[(2,'CH_2CH_3',40),(4,'CH_3',40)])
F('S07',[[H(cond(*G7a,y=20),'(a)')],[H(cond(*G7b,y=20),'(b)')]])
rv=lambda n: [str(i) for i in range(n,0,-1)]; fw=lambda n: [str(i) for i in range(1,n+1)]
F('S07s',[[H(cond(*G7a,nums=[(fw(8),14,BL),(rv(8),30,RD)]),'(a) blue: 2,5,6 (correct)<br>red: 3,4,7 (wrong)')],[H(cond(*G7b,nums=[(fw(7),14,BL),(rv(7),30,RD)]),'(b) blue: 3-ethyl-5-methyl (correct)<br>red: 5-ethyl-3-methyl (wrong)')]])
G8=[(['CH_3','CH_2','CH','CH_2','CH_2','CH','CH_2','CH_3'],[(2,'OH',40),(5,'CH_3',40)],None,43),(['CH_3','CH_2','C','CH_2','C','CH_3'],[(2,'O',-38),(4,'O',-38)],None,46),(['CH_3','C','CH_2','CH_2','CH_2','COOH'],[(1,'O',-38)],None,46),(['HC','C','CH','CH','CH','CH_2'],[],'#-=-=',48)]
G8[3][0][0]='H~C'
r8=['(i)','(ii)','(iii)','(iv)']
def g8(i,num=None):
    a,s,k,d=G8[i]; dn=any(z[2]>0 for z in s); up=any(z[2]<0 for z in s)
    if num is None: return cond(a,s,k,d,20,54 if up else 20)
    return cond(a,s,k,d,20,54 if up else 36,nums=[(num,80 if up else 16,BL)],h=88 if up else None)
F('S08',[[H(g8(i),r8[i])] for i in range(4)])
F('S08s',[[H(g8(i,n),f'{r8[i]} {t}')] for i,(n,t) in enumerate([(fw(8),'6-methyloctan-3-ol'),(rv(6),'hexane-2,4-dione'),(rv(6),'5-oxohexanoic acid'),(rv(6),'hexa-1,3-dien-5-yne')])])
NO2=('NO<sub>2</sub>','O<sub>2</sub>N'); OMe=('OCH<sub>3</sub>','H<sub>3</sub>CO'); Et=('C<sub>2</sub>H<sub>5</sub>','H<sub>5</sub>C<sub>2</sub>')
F('S09s',[[S('CC(Cl)CCCC','(i) 2-chlorohexane',methyl=False),S('CC(O)CC=C','(ii) pent-4-en-2-ol',methyl=False)],[S('*C1C=CCCC1','(iii) 3-nitrocyclohexene',methyl=False,lab={0:NO2}),S('OC1C=CCCC1','(iv) cyclohex-2-en-1-ol',methyl=False)],[S('CC(O)CCCCC=O','(v) 6-hydroxyheptanal',methyl=False)]])
F('S10s',[[S('*C1=C(*)C=CC=C1','(a) o-ethylanisole',lab={0:OMe,3:Et}),S('NC1=CC=C(*)C=C1','(b) p-nitroaniline',lab={5:NO2})],[S('CCC(Br)C(Br)CC1=CC=CC=C1','(c) 2,3-dibromo-1-phenylpentane',methyl=False)],[S('FC1=C(*)C=C(*)C=C1','(d) 4-ethyl-1-fluoro-2-nitrobenzene',lab={3:NO2,6:Et})]])
# ---- arrows
def het(r,p1,p2,left=False):
    s=ch(330,50,[(30,34,'H_3~C'),(98,34,r)],[(0,1)],arr(146,34,182,34,'#111')+tx(192,40,p1,16,'start')+tx(248,40,'+',16)+tx(264,40,p2,16,'start')+(curve(66,30,50,2,31,22) if left else curve(62,30,80,2,97,22)))
    return s
F('S11s',[[H(het('SCH_3','CH_3^+','CH_3S^−'),'(a) S takes the pair')],[H(het('CN','CH_3^+','CN^−'),'(b) CN takes the pair')],[H(het('Cu','CH_3^−','Cu^+',True),'(c) C takes the pair')]])
def ring_(x,y): return f'<circle cx="{x}" cy="{y}" r="12" fill="#ffe08a" stroke="{RD}" stroke-width="1.2"/>'
def ec(l,k,rr,r):
    b=ch(170,56,[(36,38,'H_3~C'),(84,38,l),(136,38,r)] if k else [(66,38,'H_3~C'),(118,38,r)],[(0,1),(1,2,k)] if k else [(0,1)],tx(84 if k else 66,16,'δ+',14,col=RD,w=700)+tx(136 if k else 118,16,'δ−',14,col=RD,w=700))
    i=b.index('>')+1; return b[:i]+ring_(84 if k else 66,38)+b[i:]
def rg(b,x,y): i=b.index('>')+1; return b[:i]+ring_(x,y)+b[i:]
dl=lambda x,X: tx(x,16,'δ+',14,col=RD,w=700)+tx(X,16,'δ−',14,col=RD,w=700)
F('S13s',[[H(rg(ch(150,76,[(36,38,'H_3~C'),(84,38,'C'),(132,38,'O'),(84,68,'H')],[(0,1),(1,2,'='),(1,3)],dl(84,132)),84,38),'(a)'),H(ec('C','#','','N'),'(b)')],[H(rg(ch(130,76,[(56,38,'C'),(106,38,'I'),(24,38,'H'),(38,66,'H'),(74,66,'H')],[(0,1),(0,2),(0,3),(0,4)],dl(56,106)),56,38),'(c)')],'Circled carbon = electrophilic centre'])
def ind():
    e=ch(320,84,[(22,40,'CH_3'),(110,40,'CH_2'),(198,40,'CH_2'),(286,40,'Br')],[])
    X=[(54,100),(142,188),(230,276)]; o=''.join(ln(a,40,z,40,w=w) for (a,z),w in zip(X,(1.5,1.5,1.5)))
    for (a,z),hh in zip(X,(7,10,14)): m=(a+z)/2; o+=f'<polygon points="{m+hh/2},40 {m-hh/2},{40-hh/2} {m-hh/2},{40+hh/2}" fill="{RD}"/>'
    o+=''.join(tx(x,16,t,14,col=RD,w=700) for x,t in((22,'δδδ+'),(110,'δδ+'),(198,'δ+'),(286,'δ−')))+''.join(tx(x,76,t,13,col=BL,w=700) for x,t in((22,'C-3'),(110,'C-2'),(198,'C-1')))
    return e.replace('</svg>',o+'</svg>')
F('S15s',[[H(ind(),'weakest effect: C-2–C-3 bond')],'Red arrowheads: pull of electrons towards Br. Smaller = weaker'])
# acetate: a=1 → C=O on top
def ac(a):
    U=(112,20); D=(112,92); up=(U[0],U[1],'O','u r','') if a else (U[0],U[1],'O','-132 -42 48','−',(25,0))
    dn=(D[0],D[1],'O','132 42 -48','−',(25,0)) if a else (D[0],D[1],'O','r d','')
    at=[(20,56,'CH_3'),(72,56,'C'),up,dn]
    return at
def acf(a):
    if a: e=curve(97,101,72,102,86,80)+curve(88,32,80,8,98,12); 
    else: e=curve(97,11,72,10,86,32)+curve(88,80,80,104,98,100)
    return ch(140,116,ac(a),[(0,1),(1,2,'=' if a else '-'),(1,3,'-' if a else '=')],e)
F('S16s',[[H(acf(1),'I'),'↔',H(acf(0),'II')],'I and II are equivalent'])
def pr(k):
    y=66; O=[(118,22,'O','ul ur',''),(118,22,'O','l u r','−',(24,-12)),(118,22,'O','l r','+',(14,-14))][k]
    at=[(24,y,'CH_2')+(('','+',(0,-20)) if k==1 else ('d','−',(0,-20)) if k==2 else ()),(74,y,'CH'),(118,y,'C'),O,(152,y,'H')]
    bo=[(0,1,'=' if k==0 else '-'),(1,2,'-' if k==0 else '='),(2,3,'=' if k==0 else '-'),(2,4)]
    e=curve(57,60,78,30,100,59)+curve(124,46,146,42,132,28) if k==0 else ''
    return ch(170,92,at,bo,e)
F('S17s',[[H(pr(0),'I: most stable')],['↔',H(pr(1),'II')],['↔',H(pr(2),'III: least stable')],'Arrows on I show how II forms'])
def es(k):
    at=[(18,66,'CH_3'),(72,66,'C')+(('','+',(0,20)) if k==0 else ()),(72,22,'O','l u r','−',(24,-12)),(118,66,'O','u d' if k==0 else 'd')+(('','') if k==0 else ('+',(0,-20))),(158,66,'CH_3')]
    return ch(196,96,at,[(0,1),(1,2),(1,3,'-' if k==0 else '='),(3,4)])
F('S18',[[H(es(0),'I')],['↔',H(es(1),'II')]])
R=lambda x,y:(x,y,'H','','',None,RD)
tb=ch(220,150,[(110,90,'C','','+',(0,20)),(110,44,'C'),(56,90,'C'),(164,90,'C'),R(80,44),R(140,44),R(110,14),R(26,90),R(56,60),R(56,120),R(194,90),R(164,60),R(164,120)],[(0,1),(0,2),(0,3),(1,4),(1,5),(1,6),(2,7),(2,8),(2,9),(3,10),(3,11),(3,12)])
et=ch(140,100,[(46,48,'C'),(90,48,'C','','+',(0,20)),R(16,48),R(46,18),R(46,78),(90,18,'H'),(120,48,'H')],[(0,1),(0,2),(0,3),(0,4),(1,5),(1,6)])
me=ch(100,90,[(50,48,'C','','+',(0,20)),(50,18,'H'),(20,48,'H'),(80,48,'H')],[(0,1),(0,2),(0,3)])
F('S19s',[[H(tb,'(CH₃)₃C⁺: 9 α-H')],[H(et,'CH₃CH₂⁺: 3 α-H'),H(me,'CH₃⁺: no α-H')],'Red H atoms: α C–H bonds that can overlap with the empty p orbital'])
