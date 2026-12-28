from fig import *
import sys
def tx(x,y,s,a='middle',sz=15):
    s=re.sub(r'_(\d)',r'<tspan baseline-shift="sub" font-size="70%">\1</tspan>',s)
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" font-family="DejaVu Sans,Arial">{s}</text>'
def H(s,label=''): return ('h',s,label)
def wed(top,left,hsh,wdg):  # plain up, plain left, hashed upper right, wedge lower right
    b=tx(75,14,top)+'<line x1="75" y1="19" x2="75" y2="46" stroke="#000" stroke-width="1.7"/>'+tx(75,64,'C')
    b+='<line x1="66" y1="64" x2="44" y2="76" stroke="#000" stroke-width="1.7"/>'+tx(41,86,left,'end')
    import math
    for i in range(6):
        t=i/5; x=85+t*20; y=55-t*10; w=1.2+t*4; nx,ny=.45,.89
        b+=f'<line x1="{x-nx*w}" y1="{y-ny*w}" x2="{x+nx*w}" y2="{y+ny*w}" stroke="#000" stroke-width="1.4"/>'
    b+=tx(110,46,hsh,'start')+'<polygon points="83,66 101,86 107,79" fill="#000"/>'+tx(107,97,wdg,'start')
    return f'<svg width="152" height="104" viewBox="0 0 152 104">{b}</svg>'
def wed2(top,l,front,right):  # hashed left, wedge down, plain right (Exemplar 35)
    b=tx(75,14,top)+'<line x1="75" y1="19" x2="75" y2="46" stroke="#000" stroke-width="1.7"/>'+tx(75,64,'C')+'<line x1="84" y1="58" x2="108" y2="58" stroke="#000" stroke-width="1.7"/>'+tx(112,64,right,'start')
    for i in range(6):
        t=i/5; x=66-t*20; y=63+t*8; w=1.2+t*4; b+=f'<line x1="{x-.37*w}" y1="{y-.93*w}" x2="{x+.37*w}" y2="{y+.93*w}" stroke="#000" stroke-width="1.4"/>'
    b+=tx(41,80,l,'end')+'<polygon points="78,68 82,92 90,89" fill="#000"/>'+tx(90,106,front)
    return f'<svg width="150" height="112" viewBox="0 0 150 112">{b}</svg>'
NO2=('NO<sub>2</sub>','O<sub>2</sub>N')
Z='C1=CC=CC=C1'
M_=lambda s,l='',**k: S(s,l,methyl=True,**k)
def ar(t): return H(f'<div style="font-size:13px;text-align:center"><span>{t}</span><br><span style="font-size:22px;line-height:18px">→</span></div>')
FIG={
'c12-6-T01s':[[M_('CC(Cl)C(C)CC','(i)'),M_('CCC1CCC(Cl)CC1','(ii)')],[M_('CCCC(C(I)CC)C(C)(C)C','(iii)'),M_('BrCC=CCBr','(iv)')],[M_('CCC(C)C1=CC=C(Br)C(C)=C1','(v)')]],
'c12-6-T05s':[[M_('ClC1CCCCC1','(i)'),M_('CC(Br)C1=CC=C(C=C1)[N+](=O)[O-]','(ii)')],[M_('OC1=CC=C(CCl)C=C1','(iii)'),M_('CC1(I)CCCCC1','(iv)')],[M_('BrC1CCCC=C1','(vi)')]],
'c12-6-N03s':[[M_('BrC1=CC=C(Cl)C=C1','(ii)'),M_('CCC1CCC(Cl)CC1','(iii)')],[M_('CCCCCCC(CI)C1=CC=CC=C1Cl','(iv)',bl=26)],[M_('CCC(C)C1=CC=C(Br)C(C)=C1','(vii)')]],
'c12-6-N10s':['(i)',[M_('CC1=CCCCC1','major'),M_('C=C1CCCCC1','minor')],'(ii)',[M_('CC=C(C)C','major'),M_('C=C(C)CC','minor')],'(iii)',[M_('CC=C(C)C(C)(C)C','major'),M_('C=C(CC)C(C)(C)C','minor')]],
'c12-6-E10':['Molecule A',[H(wed('H','H_5C_2','CH_3','Br'))],'Options',[H(wed('H','H_3C','C_2H_5','Br'),'(i)'),H(wed('CH_3','Br','H','C_2H_5'),'(ii)')],[H(wed('H','H_3C','Br','C_2H_5'),'(iii)'),H(wed('Br','H_5C_2','H','CH_3'),'(iv)')]],
'c12-6-E35':[['HO⁻ (a) +'],[H(wed2('CH_3','H_5C_2','H','Cl'),'(b)'),'→',H(wed2('CH_3','H_5C_2','H','OH'),'(c)')],['+ Cl⁻ (d)']],
'c12-6-RES':['Resonance in a halobenzene',[S('*C1=CC=CC=C1','',lab={0:('X','X')}),'↔',S('*=C1C=CC=C[CH-]1','',lab={0:('X<sup>+</sup>','<sup>+</sup>X')},like='*C1C=CC=CC1')],['↔',S('*=C1C=C[CH-]C=C1','',lab={0:('X<sup>+</sup>','<sup>+</sup>X')},like='*C1C=CC=CC1'),'↔',S('*=C1[CH-]C=CC=C1','',lab={0:('X<sup>+</sup>','<sup>+</sup>X')},like='*C1C=CC=CC1')],'Negative charge at the ortho and para carbons'],
'c12-6-MEI':['p-Nitro group: the negative charge reaches NO₂',[M_('OC1(Cl)C=C[C-](C=C1)[N+](=O)[O-]','OH⁻ has added'),'↔',M_('OC1(Cl)C=CC(C=C1)=[N+]([O-])[O-]','charge on oxygen')],'Then Cl⁻ leaves and p-nitrophenol forms'],
'c12-6-E58':[[M_('CC1=C(Cl)C(Cl)=C(C)C=C1','(I)'),M_('CC1=CC(Cl)=C(C)C=C1Cl','(II)')],[M_('CC1=CC(Cl)=C(C)C(Cl)=C1','(III)')]],
'c12-6-E61s':[[M_('CC1=CCCCC1','1-methylcyclohexene'),ar('HCl'),M_('CC1(Cl)CCCCC1','')],'or',[M_('C=C1CCCCC1','methylidenecyclohexane'),ar('HCl'),M_('CC1(Cl)CCCCC1','')]],
'c12-6-P1s':[[M_('CC=C(C)C(C)Br','4-bromo-3-methylpent-2-ene')]],
'c12-6-P2s':[[M_('C1CCC=CC1',''),ar('Br₂, heat'),M_('BrC1CCCC=C1','3-bromocyclohexene')]],
'c12-6-P3s':['(a)',[M_('CC1(Br)CCCCC1',''),ar('alc. KOH'),M_('CC1=CCCCC1','1-methylcyclohexene')],'(b)',[M_('CCC(C)(C)Br','2-bromo-2-methylbutane')]],
'c12-6-P4':[[M_('ClC1=CC(Br)CCC1','')]],
'c12-6-P5s':[[M_('CCC1CCC(Cl)CC1','1-chloro-4-ethylcyclohexane')]],
'c12-6-NE65':[[M_('CCC1=CC=C(F)C(=C1)[N+](=O)[O-]','')]],
}
if __name__=='__main__': render(FIG,'/home/claude/quiz/img/cbse',sys.argv[1:] or None)
