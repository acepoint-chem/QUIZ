import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, os
from PIL import Image
O='/home/claude/quiz/img/kar/'; os.makedirs(O,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12}); NB='#00427a'
def ax(w,h,xl,yl):
    f,a=plt.subplots(figsize=(w,h)); a.set_xlim(*xl); a.set_ylim(*yl); a.axis('off'); return f,a
def save(f,n):
    for i in range(3):
        for j in range(3): f.text(.18+.32*i,.15+.35*j,'ACE POINT',color=NB,alpha=.05,rotation=25,fontsize=12,ha='center')
    f.savefig('/tmp/k.png',dpi=130,facecolor='white'); plt.close(f); Image.open('/tmp/k.png').convert('RGB').save(O+n+'.webp',quality=88)
def octa(a,cx,cy,L,arcs=(),t='',m='Co'):
    P={'t':(0,1.35),'b':(0,-1.35),'lb':(-.75,.42),'rb':(1.15,.42),'lf':(-1.15,-.42),'rf':(.75,-.42)}
    for k,(x,y) in P.items(): a.plot([cx,cx+x*.78],[cy,cy+y*.78],color='#333',lw=1.8,zorder=1)
    sq=['lb','rb','rf','lf','lb']; a.plot([cx+P[k][0] for k in sq],[cy+P[k][1] for k in sq],color='#aaa',lw=.9,ls='--',zorder=0)
    import numpy as np
    for p,q in arcs:
        (x1,y1),(x2,y2)=P[p],P[q]; mx,my=(x1+x2)/2,(y1+y2)/2; n=(mx**2+my**2)**.5; k=1.0/n; c=(mx+mx*k*.9,my+my*k*.9)
        s=np.linspace(.12,.88,40); a.plot(cx+(1-s)**2*x1+2*s*(1-s)*c[0]+s*s*x2,cy+(1-s)**2*y1+2*s*(1-s)*c[1]+s*s*y2,color=NB,lw=2.4,zorder=1)
    for k,l in L.items(): a.text(cx+P[k][0],cy+P[k][1],l,ha='center',va='center',color='#b3261e' if l in('X','NH₃') else NB,fontsize=12.5,fontweight='bold',bbox=dict(fc='white',ec='none',pad=1.2),zorder=3)
    a.text(cx,cy,m,ha='center',va='center',fontsize=12.5,fontweight='bold',bbox=dict(fc='#e8f0f8',ec=NB,boxstyle='circle,pad=.25'),zorder=4)
    a.text(cx,cy-2.25,t,ha='center',va='center',fontsize=12.5,color='#222')
f,a=ax(6.4,4.2,(-2.4,6.4),(-2.9,2.9))
octa(a,0,0,{'t':'X','rf':'X','lb':'L','lf':'L','b':'L','rb':'L'},[('lb','lf'),('b','rb')],'cis (X, X at 90°)\noptically active','M')
octa(a,4,0,{'t':'X','b':'X','lb':'L','lf':'L','rf':'L','rb':'L'},[('lb','lf'),('rf','rb')],'trans (X, X at 180°)\noptically inactive','M'); save(f,'cistrans')
f,a=ax(6.4,4.2,(-2.4,6.4),(-2.9,2.9))
octa(a,0,0,{'t':'NH₃','lf':'NH₃','rf':'NH₃','b':'NO₂','lb':'NO₂','rb':'NO₂'},[],'fac: 3 NH₃\non one face')
octa(a,4,0,{'t':'NH₃','b':'NH₃','rf':'NH₃','lf':'NO₂','lb':'NO₂','rb':'NO₂'},[],'mer: 3 NH₃\nround the middle'); save(f,'facmer')
f,a=ax(6.4,4.2,(0,10),(-1,7.6))
for i in range(5): a.plot([.3+i*.55,.7+i*.55],[3,3],color='#333',lw=3)
a.text(1.6,2.3,'five d-orbitals\n(average energy)',ha='center',va='top')
for i in range(3): a.plot([5+i*.8,5.6+i*.8],[1.4]*2,color=NB,lw=3.5)
for i in range(2): a.plot([5.4+i*.8,6+i*.8],[5.4]*2,color='#b3261e',lw=3.5)
a.plot([3.1,5],[3,1.4],'--',color='#999'); a.plot([3.1,5.4],[3,5.4],'--',color='#999'); a.plot([3.1,8.2],[3,3],':',color='#bbb')
a.text(6.1,.6,'$t_{2g}$: $d_{xy}$, $d_{yz}$, $d_{xz}$',ha='center',va='top',color=NB); a.text(6.1,5.8,'$e_g$: $d_{x^2-y^2}$, $d_{z^2}$',ha='center',va='bottom',color='#b3261e')
for y,l in((5.4,'+0.6 Δₒ'),(1.4,'−0.4 Δₒ')): a.annotate('',(7.7,y),(7.7,3),arrowprops=dict(arrowstyle='->',color='#555')); a.text(7.85,(y+3)/2,l,va='center')
a.annotate('',(0,7),(0,0),arrowprops=dict(arrowstyle='->',color='#333')); a.text(.15,6.9,'Energy',va='center'); save(f,'split')
f,a=ax(6.4,5,(0,10),(-.4,8))
a.fill([2,2,7,7],[4.2,.3,.3,4.2],color='#dbeafc'); a.plot([2,2,7,7],[5.6,.3,.3,5.6],color='#333',lw=2)
a.plot([3.6,3.6],[6.8,1.2],color='#777',lw=1.8); a.plot([5.4,5.4],[1.2,6.8],color='#777',lw=1.8); a.plot([3.6,5.4],[6.8,6.8],color='#777',lw=1.8)
a.plot([4.5,4.5],[7.6,2.7],color='#333',lw=2); a.add_patch(plt.Rectangle((4.0,1.7),1,1.0,color='#444'))
a.annotate('',(5.35,5.3),(7.6,5.9),arrowprops=dict(arrowstyle='->',color='#b3261e',lw=1.8)); a.text(7.7,5.95,'H₂ gas, 1 bar',va='center',color='#b3261e')
for x,y in((3.85,3.2),(5.15,3.4),(3.9,4.4),(5.1,2.3),(3.8,2.3),(3.8,.8),(5.2,.85)): a.add_patch(plt.Circle((x,y),.09,fc='white',ec='#4a7fb5'))
for t,xy,p in(('Platinum wire',(4.5,7.3),(6,7.5)),('Platinum foil coated\nwith platinum black',(5,2.2),(7.4,2.4)),('H⁺ solution, 1 M\n(298 K)',(6.6,1.0),(7.4,.8))): a.annotate(t,xy,p,va='center',arrowprops=dict(arrowstyle='-',color='#555'))
save(f,'she')
