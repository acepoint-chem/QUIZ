"""28 Dec 2026: Haloalkanes PYQs rechecked against the official CBSE papers 2022-2026 (cbse.gov.in). 2022 (Term 2) had no Haloalkanes.
Years and series below replace those in hx_pyq_club.py; ids stay the same. R48, R49 (2020) have no official paper on the site: left as they were."""
from hx_pyq_club import P   # before pqlib: it needs the old key-point rule
from pqlib import Chap
from common import T,c,NM,PR,PH,SN,EM,HA,PO
X=Chap('c12-6',T)
A={
1:'2026:56/1,56/7 C;2025:56/2,56/5,56/7,VI;2024:56/4,56/5;2023:56/2,56/5,56/C C',
2:'2026:56/3,56/5,56/7 C;2025:56/2,56/4,VI C;2024:56/5;2023:56/1,56/C C,VI C',
3:'2026:56/3,56/4,VI;2025:56/2,56/7,56/S C,VI C;2024:56/1,56/2,56/3,56/4,VI;2023:56/1,VI,VI C',
4:'2026:56/3,56/4,56/5,VI;2024:56/3,56/5;2023:56/2,56/4,56/5,VI,56/C C',
5:'2026:56/2,56/4,56/5;2025:56/1,56/5;2023:VI,56/C C',
6:'2026:56/2,VI,56/7 C;2025:VI;2024:56/1,56/4,VI;2023:56/1,56/2,56/3,VI',
7:'2026:56/3;2025:56/7;2024:56/1,56/2,56/3,56/4,VI;2023:56/2,56/5',
8:'2026:56/2,56/4,56/7 C,VI C;2025:56/1,56/6,VI C;2024:56/3,VI;2023:VI,VI C',
9:'2026:56/3,56/4,56/5;2025:56/2,56/7;2024:56/3,56/4,VI C;2023:56/3,56/5,56/C C',
10:'2026:56/2;2025:56/5,VI;2024:56/3;2023:56/2,56/5,VI',
11:'2026:56/2,VI C;2025:56/4,56/5;2024:56/5,VI C;2023:56/5,VI C',
12:'2025:56/4,56/6;2024:56/1,56/2,56/5;2023:56/3,56/4',
13:'2026:56/5;2025:56/S C;2024:56/1,56/2;2023:56/2,56/3',
15:'2026:56/5,56/7 C;2025:56/S C,VI C;2023:56/1,56/3,56/C C',
16:'2026:56/1,VI C;2025:56/2;2024:VI C;2023:56/3,56/C C',
17:'2025:56/2,56/4,56/5;2024:VI,VI C;2023:56/2',
18:'2026:56/2,56/3;2025:56/5;2023:56/2,56/3,56/5',
19:'2026:56/3;2025:56/4,56/5,VI C;2024:56/1;2023:56/2,56/3',
20:'2026:56/2,56/5,VI C;2025:56/2;2024:56/2,VI C;2023:56/4,VI',
23:'2026:VI,56/7 C;2025:56/6;2023:56/3,56/5',
24:'2026:56/4;2025:56/1,56/5;2024:56/5;2023:56/2',
26:'2026:56/2,56/7 C;2025:56/2;2024:56/4,56/S C',
30:'2026:56/7 C,VI C;2024:56/4',
31:'2026:56/4;2025:56/S C;2023:56/1,56/4',
37:'2026:56/2;2024:56/1',38:'2026:56/4;2025:56/1;2024:56/1',39:'2026:VI,VI C;2025:56/6',43:'2023:56/2',47:'2023:56/5'}
# ways: text to drop (years not on the official site) and text to change or add
DROP=['the direction of rotation of plane polarised light','fractional distillation','Which is hydrolysed more easily: chlorobenzene','Which is optically active: 2-bromopentane, 2-bromo','Which of the three is most reactive towards S','Which is most reactive towards β-elimination']
SWAP=[('p-nitrophenol. (2019)','p-nitrophenol. (2024)'),('pent-2-ene. (2023, 2020)','pent-2-ene. (2023)'),('The iodide. (2019)','The iodide. (2024)')]
ADD={3:['2,4-Dinitrochlorobenzene with NaOH at 368 K, then acid: 2,4-dinitrophenol. (2026)'],
9:['tert-Butyl chloride or 3-chloropentane? tert-Butyl chloride. (2025)','2-Bromopropane or 2-bromo-2-methylpropane? The tertiary one. (2024)'],
11:['Which is optically active, 2-bromopentane or 1-bromopentane? 2-Bromopentane. (2023)'],
12:['MCQ: fastest SN1 among 3-bromocyclohexene, bromocyclohexane, (bromomethyl)cyclohexane and bromobenzene: 3-bromocyclohexene, an allylic halide. (2024)','Benzyl chloride or (chloromethyl)cyclohexane in SN1? Benzyl chloride. (2025)'],
13:['MCQ: which is a benzylic halide? X must be on the carbon joined to the ring, as in C6H5–C(CH3)2–X. (2024)'],
23:['Chlorobenzene with CH3COCl and anhydrous AlCl3: 4-chloroacetophenone (major). (2026, 2025, 2023)'],
24:['MCQ: which statement is not correct for SN1? That it results in inversion of configuration. (2026)'],
26:['MCQ: name of p-CH3–C6H4–Cl: 1-chloro-4-methylbenzene. (2025)'],
30:['MCQ: preferred reagent for alkyl halide from alcohol: SOCl2. (2026)'],
37:['Cyclohexene with Br2 in UV light gives the same product. (2024)'],
38:['Styrene + HBr: C6H5–CH(Br)–CH3, 1-bromo-1-phenylethane. (2024)','1-Methylcyclohexene + HBr: 1-bromo-1-methylcyclohexane. (2025)'],
39:['Which statement is not correct for SN1? It gives inversion. (2026)']}
by={q['id']:q for q in P.L}
for n,a in A.items():
    q=by[f'c12-6-R{n:02d}']; q['asked']=X.ask(a); q['year'],q['paper']=q['asked'][0]
for q in P.L:
    n=int(q['id'][-2:]); w=[x for x in q.get('ways',[]) if not any(d in x for d in DROP)]
    w=[__import__('functools').reduce(lambda t,s:t.replace(*s),SWAP,x) for x in w]
    w=['Assertion–Reason: NO₂ at the ortho or para position increases the reactivity because it decreases the electron density of the ring. Both true, and R explains A. (2025)' if 'meta NO' in x else x for x in w]
    w+=[c(x) for x in ADD.get(n,[])]
    if w: q['ways']=w
    else: q.pop('ways',None)
by['c12-6-R35']['keywords']=[k+('/opposite to Br/opposite side/back attack' if 'back attack' in k else '') for k in by['c12-6-R35']['keywords']]
W=lambda t,*a,**k: X.W(T[t],*a,**k)
W(PR,'medium',3,'2026:56/2,56/4;2025:56/1,56/6;2024:56/2',
 ['m-Nitroethylbenzene + Br2, heat: Br goes to the CH2 next to the ring. (2026)','o-Nitroethylbenzene + Br2, heat: the same position. (2025)','p-Nitrocumene, O2N–C6H4–CH(CH3)2 + Br2, heat: O2N–C6H4–C(Br)(CH3)2. (2026)'],
 'Write the major monohalogen product:\n(a) ethylbenzene + Cl2 in UV light\n(b) 1-chloro-4-ethylbenzene + Br2 on heating\nWhy does the halogen go to this position?',
 '(a) C6H5–CH(Cl)–CH3, 1-chloro-1-phenylethane\n(b) p-Cl–C6H4–CH(Br)–CH3, 1-bromo-1-(4-chlorophenyl)ethane\nHeat or UV light gives free radicals. The H on the carbon next to the ring is replaced because the benzylic free radical is the most stable, by resonance with the ring.',
 ['C6H5–CH(Cl)–CH3/1-chloro-1-phenylethane/CHCl','CH(Br)–CH3/CHBr/1-bromo-1-(4-chlorophenyl)ethane','benzylic free radical/benzylic'],'Heat or light → side chain. Lewis acid in the dark → ring.')
W(PR,'medium',2,'2026:56/4;2025:56/1',
 ['p-HO–C6H4–CH2CH2OH + HBr: p-HO–C6H4–CH2CH2Br. (2026)'],
 'Write the major product when 4-(hydroxymethyl)phenol, p-HO–C6H4–CH2OH, is heated with HCl. Why does only one OH group react?',
 'p-HO–C6H4–CH2Cl, 4-(chloromethyl)phenol.\nThe alcoholic OH is replaced by Cl. The phenolic OH does not react, because its C–O bond has partial double bond character due to resonance and is hard to break.',
 ['4-(chloromethyl)phenol/CH2Cl','partial double bond / resonance'],'HX replaces an alcoholic OH, never a phenolic OH.')
W(SN,'medium',2,'2026:56/3;2023:56/5,VI C',
 ['Which is more reactive towards SN2, and why? The same pair of compounds. (2023)'],
 '(Chloromethyl)cyclohexane, C6H11–CH2Cl, is more reactive towards SN2 than chlorocyclohexane, C6H11–Cl. Why?',
 'C6H11–CH2Cl is a primary halide and C6H11–Cl is a secondary halide. In SN2 the nucleophile attacks from the back of the carbon, and there is less crowding (steric hindrance) at a primary carbon.',
 ['primary / 1°/primary','less steric hindrance / crowding/steric hindrance'],'SN2 order: 1° > 2° > 3°.')
W(SN,'easy',1,'2025:56/S C;2024:56/4,VI',[],
 'What happens when methyl chloride is treated with KCN?',
 'Methyl cyanide (ethanenitrile) is formed: CH3Cl + KCN → CH3CN + KCl',
 ['CH3CN/methyl cyanide/ethanenitrile'],'The product has one more carbon atom, so KCN is used to lengthen a chain.')
W(EM,'hard',3,'2025:56/S C',[],
 'Start with 1-bromo-2-methylpropane, (CH3)2CHCH2Br, and identify A to F:\n(i) + Mg, dry ether → A; A + H2O → B\n(ii) + NaOC2H5 → C\n(iii) + alcoholic KOH → D; D + HBr → E; E + Na, dry ether → F',
 'A = (CH3)2CHCH2MgBr\nB = (CH3)2CHCH3, 2-methylpropane\nC = (CH3)2CHCH2–O–C2H5, 1-ethoxy-2-methylpropane\nD = (CH3)2C=CH2, 2-methylpropene\nE = (CH3)3CBr, 2-bromo-2-methylpropane\nF = (CH3)3C–C(CH3)3, 2,2,3,3-tetramethylbutane',
 ['A = (CH3)2CHCH2MgBr/MgBr','B = 2-methylpropane/2-methylpropane','C = 1-ethoxy-2-methylpropane/1-ethoxy-2-methylpropane','D = 2-methylpropene/2-methylpropene','E = (CH3)3CBr/2-bromo-2-methylpropane','F = (CH3)3C–C(CH3)3/2,2,3,3-tetramethylbutane'],'D to E follows Markovnikov, so Br goes to the tertiary carbon.')
new=X.build()
for i,q in enumerate(new,50): q['id']=f'c12-6-R{i}'
P.L+=new
P.L.sort(key=lambda q:(-len(q['asked']),-q['asked'][0][0]))
P=P.L
if __name__=='__main__':
    for q in P: print(len(q['asked']),q['id'][-3:],q['q'][:60].replace('\n',' '))
