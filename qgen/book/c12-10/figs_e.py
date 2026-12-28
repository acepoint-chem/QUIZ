from fig import *
FF='font-family="DejaVu Sans,Arial"'; RD='#c0392b'; BL='#00427a'
REG=[]   # data of every sugar drawn (used to check the chiral centres)
def H(s,label=''): return ('h',s,label)
def fmt(s):
    s=re.sub(r'_(\d+)',lambda m:f'<tspan dy="4" font-size="70%">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>',s)
    return re.sub(r'\^([+–])',lambda m:f'<tspan dy="-6" font-size="80%">{m[1]}</tspan><tspan dy="6">\u200b</tspan>',s)
CW={'I':5,'C':10,'N':10.8,'O':11.2,'H':10.8,'P':9,'A':9.8,'c':8,'a':8.8,'s':7.5,'e':8.8,'B':9.8,'′':4,'=':12,'–':7}
def tw(s):
    n=0
    for m in re.finditer(r'[_^](.)|(.)',s): n+=6.8 if m[1] else CW.get(m[2],9)
    return n
class Cv:
    def __init__(s): s.o='';s.X=[];s.Y=[]
    def ln(s,a,b,c,d,col='#111',w=1.7,dash=''): s.o+=f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}"{dash and f" stroke-dasharray={chr(34)}{dash}{chr(34)}"}/>'; s.X+=[a,c]; s.Y+=[b,d]
    # x = centre of the first (or last) atom of the label
    def tx(s,x,y,t,al='first',sz=14,col='#111',w=400):
        k=sz/14; W=tw(t)*k
        if al=='first': x0=x-tw(t[0])*k/2
        elif al=='last': x0=x+tw(t[-1])*k/2-W
        elif al=='mid': x0=x-W/2
        elif al=='start': x0=x
        else: x0=x-W
        a={'last':'end','end':'end','mid':'middle'}.get(al,'start'); xa={'start':x0,'end':x0+W,'middle':x}[a]
        s.o+=f'<text x="{xa:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}" font-weight="{w}" fill="{col}" {FF}>{fmt(t)}</text>'; s.X+=[x0,x0+W]; s.Y+=[y-sz*.8,y+4]
    def poly(s,p,col='#111'): s.o+='<path d="M'+'L'.join(f'{a:.1f},{b:.1f}' for a,b in p)+f'Z" fill="{col}"/>'
    def box(s,x0,y0,x1,y1,col=RD): s.o+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="6" fill="none" stroke="{col}" stroke-width="1.6" stroke-dasharray="5 3"/>'; s.X+=[x0,x1]; s.Y+=[y0,y1]
    def h(s,label='',pad=3):
        x0,x1,y0,y1=min(s.X)-pad,max(s.X)+pad,min(s.Y)-pad,max(s.Y)+pad
        return H(f'<svg width="{x1-x0:.0f}" height="{y1-y0:.0f}" viewBox="{x0:.1f} {y0:.1f} {x1-x0:.1f} {y1-y0:.1f}">{s.o}</svg>',label)
# Fischer projection. rows=[(left,right),...] or 'C=O'; ring=True: last row's right side is the ring O joined to C-1
def fis(top,rows,bot,label='',ring=False,low=False,name=''):
    c=Cv(); D=25; n=len(rows); y=lambda i:i*D; REG.append(('F',name,top,rows,bot,ring))
    ya=-22 if ring else -17; k0=0
    if ring:
        c.ln(0,-24,0,(n-1)*D+17); c.ln(0,-24,62,-24); m=(n-1)*D/2-6; c.ln(62,-24,62,m-9); c.tx(62,m+5,'O','mid'); c.ln(62,m+9,62,y(n-1))
    else:
        for i in range(-1,n):
            a=-14 if i<0 else y(i)+(9 if rows[i]=='C=O' else 0); b=y(i+1)-(9 if i+1<n and rows[i+1]=='C=O' else 0) if i+1<n else y(n-1)+17
            c.ln(0,a,0,b)
        c.tx(0,-18,top)
    for i,r in enumerate(rows):
        if r=='C=O':
            c.tx(0,y(i)+5,'C'); c.ln(8,y(i)-2.4,22,y(i)-2.4); c.ln(8,y(i)+2.4,22,y(i)+2.4); c.tx(30,y(i)+5,'O','mid'); continue
        l,q=r; c.ln(-22,y(i),62 if ring and i==n-1 else 22,y(i)); c.tx(-25,y(i)+5,l,'end')
        if q: c.tx(25,y(i)+5,q,'start')
    c.tx(0,y(n-1)+30,bot)
    return c.h(label)
P6={1:(48,0),2:(24,34),3:(-24,34),4:(-48,0),5:(-24,-34),'O':(24,-34)}
PF={1:(40,0),2:(22,34),3:(-22,34),4:(-40,0),'O':(0,-26)}       # ribofuranose: C-1 right
PK={2:(-40,0),3:(-22,34),4:(22,34),5:(40,0),'O':(0,-26)}       # fructofuranose in sucrose: C-2 left
# Haworth ring at (dx,dy). sub={position:(up,down)}; '' = only the bond is left out (a link is drawn later); 'L' = link
def hw(c,P,sub,dx=0,dy=0,name='',long=()):
    REG.append(('H',name,P,sub)); K=[k for k in P if k!='O']; order=K+['O']; q={k:(x+dx,y+dy) for k,(x,y) in P.items()}
    front=[k for k in K if P[k][1]>20]
    for i,k in enumerate(order):
        j=order[(i+1)%len(order)]; a,b=q[k],q[j]
        if k in front and j in front: c.ln(*a,*b,w=4.5); continue
        if k in front or j in front:
            f,g=(a,b) if k in front else (b,a); L=math.hypot(g[0]-f[0],g[1]-f[1]); nx,ny=-(g[1]-f[1])/L,(g[0]-f[0])/L
            c.poly([(f[0]+nx*2.3,f[1]+ny*2.3),(f[0]-nx*2.3,f[1]-ny*2.3),(g[0]-nx*.8,g[1]-ny*.8),(g[0]+nx*.8,g[1]+ny*.8)]); continue
        L=math.hypot(b[0]-a[0],b[1]-a[1]); s0=9/L if k=='O' else 0; s1=9/L if j=='O' else 0
        f=lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); c.ln(*f(s0),*f(1-s1))
    c.tx(q['O'][0],q['O'][1]+5,'O','mid')
    for k,(u,d) in sub.items():
        x,y=q[k]
        for t,sg in((u,-1),(d,1)):
            if t=='L': continue
            l=26 if (k,sg) in long else 14; c.ln(x,y,x,y+sg*l); c.tx(x,y+(-l-3 if sg<0 else l+12),t,'last' if t.startswith('HO') else 'first')
    return q
def la(c,a,b):  # both bonds down (alpha 1,4 type)
    ym=a[1]+22; m=(a[0]+b[0])/2; c.ln(*a,a[0],ym); c.ln(a[0]-.8,ym,m-9,ym); c.tx(m,ym+5,'O','mid'); c.ln(m+9,ym,b[0]+.8,ym); c.ln(b[0],ym,*b)
def lb(c,a,b):  # first bond up, second bond down (beta 1,4 type)
    m=(a[0]+b[0])/2; y=a[1]; c.ln(*a,a[0],y-17); c.ln(a[0]-.5,y-17,m-8,y-5); c.tx(m,y+5,'O','mid'); c.ln(m+8,y+5,b[0]+.5,y+17); c.ln(b[0],y+17,*b)
def G(**k):  # beta-D-glucopyranose groups, change with c1=..., c4=..., c5=...
    d={1:('OH','H'),2:('H','OH'),3:('OH','H'),4:('H','HO'),5:('CH_2OH','H')}
    for a,b in k.items(): d[int(a[1])]=b
    return d
FR={2:('HOH_2C','L'),3:('H','OH'),4:('HO','H'),5:('H','CH_2OH')}
GAP=52
def di(link,A,B,label='',nm=('','')):
    c=Cv(); a=hw(c,P6,A,name=nm[0]); b=hw(c,P6,B,48+GAP+48,0,name=nm[1]); link(c,a[1],b[4]); return c.h(label)
def suc(label='',let=False):
    c=Cv(); a=hw(c,P6,G(c1=('H','L')),name='a-glc'); dx=48+62+40; b=hw(c,PK,FR,dx,0,name='b-fru',long=((2,-1),)); la(c,a[1],b[2])
    if let:
        for t,x,y in(('a',61,2),('b',37,42),('c',-37,42),('d',-61,5),('e',-36,-34),('f',-24,-66),('a',dx-40,-48),('b',dx-52,3),('c',dx-35,42),('d',dx+35,42),('e',dx+53,2),('f',dx+96,27)): c.tx(x,y,t,'mid',15,RD,700)
    return c.h(label)
T=lambda t,l='': H(f'<div style="font-size:16px">{t}</div>',l)
def ar(t,t2='',w=70): return H(f'<div style="font-size:14px;text-align:center;line-height:18px"><span>{t}</span><div style="line-height:0;margin:3px 0"><svg width="{w}" height="12" viewBox="0 0 {w} 12"><line x1="2" y1="6" x2="{w-7}" y2="6" stroke="#111" stroke-width="1.7"/><path d="M{w-2},6L{w-10},2.6L{w-10},9.4Z" fill="#111"/></svg></div><span>{t2}</span></div>')
# straight chain with groups under it: parts=['H_2N–','CH','–COOH'], below={index:label}
def chn(parts,below={},label='',box=None,above={}):
    c=Cv(); x=0
    for i,p in enumerate(parts):
        c.tx(x,0,p,'start',15); W=tw(p)*15/14; f=tw(p.split('_')[0][0])*15/28
        if i in below: c.ln(x+f,5,x+f,17); c.tx(x+f,30,below[i],'first',15)
        if i in above:
            for d in(-2.3,2.3): c.ln(x+f+d,-14,x+f+d,-25)
            c.tx(x+f,-29,above[i],'first',15)
        if box and i==box[0]: bx=x-5
        x+=W+1
        if box and i==box[1]: c.box(bx,-46,x+1,8)
    return c.h(label)
FIG={}
F=lambda n,r: FIG.__setitem__('c12-10-'+n,r)
R,L_=('H','OH'),('HO','H'); GL=[R,L_,R,R]
glc=lambda l='',**k: fis('CHO',GL,'CH_2OH',l,name='D-glc',**k)
RO=('H','')
ag=lambda l='': fis('',[R,R,L_,R,RO],'CH_2OH',l,ring=True,name='a-glc')
bg=lambda l='': fis('',[L_,R,L_,R,RO],'CH_2OH',l,ring=True,name='b-glc')
ido=lambda l='': fis('',[L_,L_,R,L_,RO],'CH_2OH',l,ring=True,name='b-ido')

F('E04',['Pair P',[glc(),fis('CHO',[L_,L_,R,R],'CH_2OH',name='D-man')],'Pair Q',[glc(),fis('CHO',[L_,R,L_,L_],'CH_2OH',name='L-glc')],'Pair R',[ag(),bg()],'Pair S',[ag(),ido()]])
F('E06',[[di(la,G(c1=('H','L')),G(c1=('H','OH'),c4=('H','L')),'P',('a-glc','a-glc'))],[suc('Q')],[di(lb,G(c1=('L','H'),c4=('HO','H')),G(c4=('H','L')),'R',('b-gal','b-glc'))],[di(lb,G(c1=('L','H')),G(c4=('H','L')),'S',('b-glc','b-glc'))]])
F('E15',[[ag('I'),bg('II')],[ido('III')]])
fru=lambda l='':fis('CH_2OH',['C=O',L_,R,R],'CH_2OH',l,name='D-fru')
F('E17',[[fis('CHO',[R],'CH_2OH','I<br>(+) rotation',name='D-gla'),glc('II<br>(+) rotation'),fru('III<br>(–) rotation')]])
F('E18',[[suc('glucose unit (left) and fructose unit (right)',True)]])
def s2():
    c=Cv(); a=hw(c,P6,G(c1=('H','L'),c2=('H','HO')),name='a-glc'); dx,dy=72,136; b=hw(c,P6,G(c1=('H','OH'),c5=('L','H')),dx,dy,name='a-glc'); x=a[1][0]; y5=b[5][1]
    c.ln(x,0,x,26); c.tx(x,42,'O','mid'); c.ln(x,46,x,62); c.tx(x,77,'CH_2'); c.ln(x,81,x,y5); c.tx(x+20,42,'B','mid',16,RD,700); return c.h('II')
def s3():
    c=Cv(); a=hw(c,P6,G(c1=('L','H')),name='b-glc'); b=hw(c,P6,G(c4=('H','L')),96,-112,name='b-glc'); x=48
    c.ln(x,0,x,-49); c.tx(x,-52,'O','mid'); c.ln(x,-65,x,-112); c.tx(x-18,-60,'C','mid',16,RD,700); return c.h('III')
def s1():
    c=Cv(); a=hw(c,P6,G(c1=('L','H')),name='b-glc'); b=hw(c,P6,G(c4=('H','L')),148,0,name='b-glc'); lb(c,a[1],b[4]); c.tx(74,-14,'A','mid',16,RD,700); return c.h('I')
F('E19',[[s1()],[s2()],[s3()]])
def nuc():
    c=Cv(); q=hw(c,PF,{1:('Base','H'),2:('H','OH'),3:('H','OH'),4:('L','H')},name='b-rib'); x=-40; y=-32
    c.ln(x,0,x,-24); c.tx(x,-28,'CH_2'); c.ln(x-7,y,x-20,y); c.tx(x-28,y+5,'O','mid'); c.ln(x-36,y,x-49,y); p=x-56; c.tx(p,y+5,'P','mid')
    c.ln(p-7,y,p-20,y); c.tx(p-22,y+5,'O','end'); c.tx(p-37,y-1,'–','mid',12)
    for d in(-2.3,2.3): c.ln(p+d,y-8,p+d,y-20)
    c.tx(p,y-24,'O','mid'); c.ln(p,y+8,p,y+20); c.tx(p,y+33,'O^–')
    for t,a,b in(('5′',x-2,y-14),('4′',x-12,5),('3′',-36,42),('2′',36,42),('1′',55,5)): c.tx(a,b,t,'mid',13,RD,700)
    return c.h('Nucleotide of RNA (sugar: ribose)')
F('E31s',[[nuc()]])
glu=lambda:fis('COOH',GL,'CH_2OH','gluconic acid',name='D-glc')
sac=lambda:fis('COOH',GL,'COOH','saccharic acid',name='sac')
F('E33s',[[glc('D-glucose'),ar('Br<sub>2</sub> water'),glu()],[glc('D-glucose'),ar('conc. HNO<sub>3</sub>'),sac()]])
F('E34s',[[fru('D-(–)-fructose')]])
F('E35',[[fis('CHO',[L_,R,L_,L_],'CH_2OH',name='L-glc')]])
F('E36s',[[fis('CHO',[R,R,R],'CH_2OH','D-ribose',name='D-rib'),fis('CHO',[('H','H'),R,R],'CH_2OH','2-deoxy-D-ribose',name='D-drib')]])
F('E43',[[fis('',[('AcO','H'),('H','OAc'),('AcO','H'),('H','OAc'),RO],'CH_2OAc','A',ring=True,name='b-glc')]])
F('E46s',[[chn(['R–','CH','–COOH'],{1:'NH_2'}),'⇌',chn(['R–','CH','–COO^–'],{1:'NH_3^+'},'zwitter ion')]])
F('E47',[[chn(['H_2N–','CH_2','–COOH'],{},'glycine'),chn(['H_2N–','CH','–COOH'],{1:'CH_3'},'alanine')]])
F('E47s',[[chn(['H_2N–','CH_2','–','C','–NH','–','CH','–COOH'],{6:'CH_3'},'glycylalanine<br>(the peptide linkage is in the box)',box=(3,4),above={3:'O'})]])
def dinuc():
    c=Cv(); hw(c,PF,{1:('Base','H'),2:('H','H'),3:('H','L'),4:('HOH_2C','H')},name='b-drib',long=((4,-1),)); x=-22; dx,dy=18,206
    c.ln(x,34,x,58); c.tx(x,74,'O','mid'); c.ln(x,78,x,91); c.tx(x,107,'P','mid'); c.ln(x,111,x,124); c.tx(x,140,'O','mid'); c.ln(x,144,x,158); c.tx(x,173,'CH_2'); c.ln(x,177,x,dy)
    c.ln(x-8,102,x-22,102); c.tx(x-24,107,'O','end'); c.tx(x-39,101,'–','mid',12)
    for d in(-2.3,2.3): c.ln(x+8,102+d,x+19,102+d)
    c.tx(x+26,107,'O','mid'); hw(c,PF,{1:('Base','H'),2:('H','H'),3:('H','OH'),4:('L','H')},dx,dy,name='b-drib')
    c.box(-70,60,12,145)
    for t,a,b in(('3′',-37,42),('5′',-40,173),('5′',-28,-34),('3′',dx-37,dy+42)): c.tx(a,b,t,'mid',13,RD,700)
    c.tx(30,96,'phosphodiester','start',13,RD,700); c.tx(30,112,'linkage','start',13,RD,700)
    return c.h('Dinucleotide of DNA (sugar: 2-deoxyribose)')
F('E51s',[[dinuc()]])
F('E55s',[[fis('COOH',[('H','NH_2')],'CH_3','D-alanine',name='D-ala'),fis('COOH',[('H_2N','H')],'CH_3','L-alanine',name='L-ala')]])
F('E62',[[di(la,G(c1=('H','L')),G(c1=('H','OH'),c4=('H','L')),'maltose',('a-glc','a-glc'))]])
F('E67s',['Open chain form (very small amount)',[glc('free CHO group')],'⇅ the OH on C-5 adds to CHO ⇅',[ag('α-D-(+)-glucose'),bg('β-D-(+)-glucose')]])
def helix():   # right-handed: the front strands rise from left to right
    c=Cv(); T_=52; A=36; X=lambda y:A*math.cos(2*math.pi*y/T_); n=4
    for front in(0,1):
        for k in range(n*2):
            y0=k*T_/2
            if (k%2==0)!=bool(front): continue
            p=[(X(y0+t*T_/40),y0+t*T_/40) for t in range(21)]
            c.o+='<path d="M'+'L'.join(f'{a:.1f},{b:.1f}' for a,b in p)+f'" fill="none" stroke="{BL if front else "#9db7cf"}" stroke-width="{7 if front else 5}" stroke-linecap="round"/>'
        if not front:
            for k in range(n): c.ln(A+2,k*T_+7,A+2,(k+1)*T_-7,RD,2,'4 4')
            for k in range(n-1): c.ln(-A-2,(k+.5)*T_+7,-A-2,(k+1.5)*T_-7,RD,2,'4 4')
    c.X+=[-42,42]; c.Y+=[-4,n*T_+4]
    return c.h('α-helix:<br>one coiled chain')
def sheet():
    c=Cv()
    for k in range(3):
        x=k*46; p=[(x+(9 if i%2 else -9),i*24) for i in range(9)]
        c.o+='<path d="M'+'L'.join(f'{a},{b}' for a,b in p)+f'" fill="none" stroke="{BL}" stroke-width="5" stroke-linejoin="round"/>'; c.X+=[x-12,x+12]; c.Y+=[0,194]
        if k<2:
            for i in range(1,8): 
                s=9 if i%2 else -9; c.ln(x+s+5,i*24,x+46+s-5,i*24,RD,2,'4 4')
    return c.h('β-pleated sheet:<br>stretched chains side by side')
F('E70s',[[helix(),sheet()],[T(f'<span style="color:{RD}">- - -</span> hydrogen bond (N–H···O=C)')]])
def dribo():
    c=Cv(); hw(c,PF,{1:('OH','H'),2:('H','H'),3:('H','OH'),4:('HOH_2C','H')},name='b-drib'); return c.h('β-D-2-deoxyribose')
F('E71s',['Sugar and acid',[dribo(),S('OP(=O)(O)O','phosphoric acid')],'Purine bases',[S('NC1=NC=NC2=C1N=CN2','adenine (A)'),S('O=C1NC(N)=NC2=C1N=CN2','guanine (G)')],'Pyrimidine bases',[S('CC1=CNC(=O)NC1=O','thymine (T)'),S('NC1=NC(=O)NC=C1','cytosine (C)')]])
def lad():
    c=Cv(); D=54; W=250; col={'A':'#2e7d32','T':'#b8860b','G':'#6a1b9a','C':'#c0392b'}
    def ball(x,y,t,f,r=13): c.o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#111" stroke-width="1.2"/>'; c.tx(x,y+5,t,'mid',14,'#111',700); c.X+=[x-r,x+r]; c.Y+=[y-r,y+r]
    S4=['AT','GC','TA','CG']
    for i,(a,b) in enumerate(S4):
        y=i*D
        for x in(0,W):
            if i<3: c.ln(x,y+13,x,y+D-13)
        c.ln(13,y,60,y); c.ln(W-13,y,W-60,y)
        n=2 if a in 'AT' else 3
        for k in range(n): yy=y+(k-(n-1)/2)*7; c.ln(94,yy,W-94,yy,RD,2,'4 3')
        for x,t in((77,a),(W-77,b)):
            c.o+=f'<rect x="{x-17}" y="{y-14}" width="34" height="28" rx="6" fill="#fff" stroke="{col[t]}" stroke-width="2.4"/>'; c.tx(x,y+5,t,'mid',15,col[t],700)
    for i in range(4):
        for x in(0,W):
            ball(x,i*D,'S','#fde9c8')
            if i<3: ball(x,i*D+D/2,'P','#cfe3f7',10)
    c.tx(0,-22,'5′','mid',14,BL,700); c.tx(0,3*D+32,'3′','mid',14,BL,700); c.tx(W,-22,'3′','mid',14,BL,700); c.tx(W,3*D+32,'5′','mid',14,BL,700)
    return c.h()
F('E71bs',['Pairing of bases in the DNA double helix',[lad()],[T('A and T: 2 hydrogen bonds<br>G and C: 3 hydrogen bonds<br>S = sugar, P = phosphate')]])
