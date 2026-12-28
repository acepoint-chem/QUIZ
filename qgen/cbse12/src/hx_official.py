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
7:'2026:56/3;2025:56/7;2024:56/1,56/2,56/3,56/4,VI;2023:56/2,56/3,56/5',
8:'2026:56/2,56/4,56/5,56/7 C,VI C;2025:56/1,56/6,VI C;2024:56/3,VI;2023:VI,VI C',
9:'2026:56/3,56/4,56/5;2025:56/2,56/7;2024:56/3,56/4,VI C;2023:56/3,56/5,56/C C',
10:'2026:56/2;2025:56/5,VI;2024:56/3;2023:56/2,56/5,VI',
11:'2026:56/2,VI C;2025:56/4,56/5;2024:56/5,VI C;2023:56/5,VI C',
12:'2025:56/4,56/6,VI C;2024:56/1,56/2,56/5;2023:56/3,56/4',
13:'2026:56/5;2025:56/S C;2024:56/1,56/2;2023:56/2,56/3',
15:'2026:56/5,56/7 C;2025:56/S C,VI C;2023:56/1,56/3,56/C C',
16:'2026:56/1,VI C;2025:56/2;2024:VI C;2023:56/3,56/C C',
17:'2025:56/2,56/4,56/5;2024:56/3,VI,VI C;2023:56/2,56/C C',
22:'2026:56/3,56/4,56/5;2024:56/2;2023:56/2',
18:'2026:56/2,56/3;2025:56/5;2023:56/2,56/3,56/5',
19:'2026:56/3;2025:56/4,56/5,VI C;2024:56/1;2023:56/2,56/3',
20:'2026:56/2,56/5,VI C;2025:56/2;2024:56/2,VI C;2023:56/4,VI',
23:'2026:VI,56/7 C;2025:56/6;2023:56/3,56/5',
24:'2026:56/4;2025:56/1,56/5;2024:56/5;2023:56/2',
26:'2026:56/2,56/7 C;2025:56/2;2024:56/4,56/S C',
30:'2026:56/7 C,VI C;2024:56/4',
31:'2026:56/4;2025:56/S C;2023:56/1,56/4',
37:'2026:56/2,56/7 C;2025:56/6;2024:56/1,56/2,56/S C',38:'2026:56/4;2025:56/1,56/6;2024:56/1,56/S C',39:'2026:VI,VI C;2025:56/6',43:'2023:56/2',47:'2023:56/5'}
# ways: text to drop (years not on the official site) and text to change or add
DROP=['the direction of rotation of plane polarised light','fractional distillation','Which is hydrolysed more easily: chlorobenzene','Which is optically active: 2-bromopentane, 2-bromo','Which of the three is most reactive towards S','Which is most reactive towards β-elimination']
SWAP=[('p-nitrophenol. (2019)','p-nitrophenol. (2024)'),('pent-2-ene. (2023, 2020)','pent-2-ene. (2023)'),('The iodide. (2019)','The iodide. (2024)')]
ADD={3:['2,4-Dinitrochlorobenzene with NaOH at 368 K, then acid: 2,4-dinitrophenol. (2026)'],
9:['tert-Butyl chloride or 3-chloropentane? tert-Butyl chloride. (2025)','2-Bromopropane or 2-bromo-2-methylpropane? The tertiary one. (2024)'],
11:['Which is optically active, 2-bromopentane or 1-bromopentane? 2-Bromopentane. (2023)'],
12:['MCQ: fastest SN1 among 3-bromocyclohexene, bromocyclohexane, (bromomethyl)cyclohexane and bromobenzene: 3-bromocyclohexene, an allylic halide. (2024)','Benzyl chloride or (chloromethyl)cyclohexane in SN1? Benzyl chloride. (2025, 2024)','What happens when benzyl chloride is treated with aqueous KOH? Benzyl alcohol, C6H5CH2OH, forms. (2025)'],
13:['MCQ: which is a benzylic halide? X must be on the carbon joined to the ring, as in C6H5–C(CH3)2–X. (2024)'],
23:['Chlorobenzene with CH3COCl and anhydrous AlCl3: 4-chloroacetophenone (major). (2026, 2025, 2023)'],
24:['MCQ: which statement is not correct for SN1? That it results in inversion of configuration. (2026)'],
26:['MCQ: name of p-CH3–C6H4–Cl: 1-chloro-4-methylbenzene. (2025)'],
30:['MCQ: preferred reagent for alkyl halide from alcohol: SOCl2. (2026)'],
37:['Cyclohexene with Br2 in UV light gives the same product. (2025, 2024)'],
38:['Styrene + HBr: C6H5–CH(Br)–CH3, 1-bromo-1-phenylethane. (2024)','1-Methylcyclohexene + HBr: 1-bromo-1-methylcyclohexane. (2025, 2024)','1-Methylcyclohexene + HI: 1-iodo-1-methylcyclohexane. (2025, 2024)','With peroxide the addition is reversed: C6H5–CH2–CH=CH2 + HBr (peroxide) gives C6H5–CH2–CH2–CH2Br, 1-bromo-3-phenylpropane. (2025)']}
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
by['c12-6-R35']['keywords']=[k+('/opposite to Br/opposite side/back attack' if 'back attack' in k else '/planar carbocation' if 'planar' in k else '') for k in by['c12-6-R35']['keywords']]
W=lambda t,*a,**k: X.W(T[t],*a,**k)
W(PR,'medium',3,'2026:56/2,56/4,56/5;2025:56/1,56/6;2024:56/2,56/S C',
 ['m-Nitroethylbenzene + Br2, heat: Br goes to the CH2 next to the ring. (2026)','o-Nitroethylbenzene (2025) or p-nitroethylbenzene (2024) + Br2, heat: the same position, giving O2N–C6H4–CH(Br)–CH3.','p-Nitrocumene, O2N–C6H4–CH(CH3)2 + Br2, heat: O2N–C6H4–C(Br)(CH3)2. (2026)'],
 'Write the major monohalogen product:\n(a) ethylbenzene + Cl2 in UV light\n(b) 1-chloro-4-ethylbenzene + Br2 on heating\nWhy does the halogen go to this position?',
 '(a) C6H5–CH(Cl)–CH3, 1-chloro-1-phenylethane\n(b) p-Cl–C6H4–CH(Br)–CH3, 1-bromo-1-(4-chlorophenyl)ethane\nHeat or UV light gives free radicals. The H on the carbon next to the ring is replaced because the benzylic free radical is the most stable, by resonance with the ring.',
 ['C6H5–CH(Cl)–CH3/1-chloro-1-phenylethane/CHCl','CH(Br)–CH3/CHBr/1-bromo-1-(4-chlorophenyl)ethane','benzylic free radical/benzylic'],'Heat or light → side chain. Lewis acid in the dark → ring.')
W(PR,'medium',2,'2026:56/4,56/7 C;2025:56/1,56/6',
 ['p-HO–C6H4–CH2CH2OH + HBr: p-HO–C6H4–CH2CH2Br. (2026)','4-(Hydroxymethyl)phenol + SOCl2: again 4-(chloromethyl)phenol. (2025)','2-(Hydroxymethyl)phenol + SOCl2: 2-(chloromethyl)phenol. (2026)'],
 'Write the major product when 4-(hydroxymethyl)phenol, p-HO–C6H4–CH2OH, is heated with HCl. Why does only one OH group react?',
 'p-HO–C6H4–CH2Cl, 4-(chloromethyl)phenol.\nThe alcoholic OH is replaced by Cl. The phenolic OH does not react, because its C–O bond has partial double bond character due to resonance and is hard to break.',
 ['4-(chloromethyl)phenol/CH2Cl','partial double bond / resonance'],'HX and SOCl2 replace an alcoholic OH, never a phenolic OH.')
W(SN,'medium',2,'2026:56/3;2023:56/5,VI C',
 ['Which is more reactive towards SN2, and why? The same pair: (chloromethyl)cyclohexane, because it is primary. (2023)'],
 '(Chloromethyl)cyclohexane, C6H11–CH2Cl, is more reactive towards SN2 than chlorocyclohexane, C6H11–Cl. Why?',
 'C6H11–CH2Cl is a primary halide and C6H11–Cl is a secondary halide. In SN2 the nucleophile attacks from the back of the carbon, and there is less crowding (steric hindrance) at a primary carbon.',
 ['primary / 1°/primary','less steric hindrance / crowding/steric hindrance'],'SN2 order: 1° > 2° > 3°.')
W(SN,'easy',1,'2025:56/S C;2024:56/4,VI',['Methyl bromide with KCN: methyl cyanide again. (2024)','Ethyl chloride with KCN: propanenitrile, CH3CH2CN. (2025)'],
 'What happens when methyl chloride is treated with KCN?',
 'Methyl cyanide (ethanenitrile) is formed: CH3Cl + KCN → CH3CN + KCl',
 ['CH3CN/methyl cyanide/ethanenitrile'],'The product has one more carbon atom, so KCN is used to lengthen a chain.')
W(EM,'hard',3,'2025:56/S C',['The same chain with NaOCH3 in (ii) and HBr + peroxide in (iii): C = 1-methoxy-2-methylpropane, E = (CH3)2CHCH2Br, F = 2,5-dimethylhexane. (2025)'],
 'Start with 1-bromo-2-methylpropane, (CH3)2CHCH2Br, and identify A to F:\n(i) + Mg, dry ether → A; A + H2O → B\n(ii) + NaOC2H5 → C\n(iii) + alcoholic KOH → D; D + HBr → E; E + Na, dry ether → F',
 'A = (CH3)2CHCH2MgBr\nB = (CH3)2CHCH3, 2-methylpropane\nC = (CH3)2CHCH2–O–C2H5, 1-ethoxy-2-methylpropane\nD = (CH3)2C=CH2, 2-methylpropene\nE = (CH3)3CBr, 2-bromo-2-methylpropane\nF = (CH3)3C–C(CH3)3, 2,2,3,3-tetramethylbutane',
 ['A = (CH3)2CHCH2MgBr/MgBr','B = 2-methylpropane/2-methylpropane','C = 1-ethoxy-2-methylpropane/1-ethoxy-2-methylpropane','D = 2-methylpropene/2-methylpropene','E = (CH3)3CBr/2-bromo-2-methylpropane','F = (CH3)3C–C(CH3)3/2,2,3,3-tetramethylbutane'],'D to E follows Markovnikov, so Br goes to the tertiary carbon.')
X.M(T[EM],'medium','2023:VI C',[],'1,2-Dichloroethane is heated with one mole of KOH in ethanol. What is the major product?',
 ['Ethyne','Ethane-1,2-diol','Chloroethene','2-Chloroethanol'],2,
 'Alcoholic KOH removes HCl (β-elimination). One mole of KOH removes only one HCl: ClCH2–CH2Cl + KOH → CH2=CHCl + KCl + H2O. Chloroethene is also called vinyl chloride.\nKey idea: Count how many HCl molecules one mole of KOH can remove.',
 ['Ethyne needs the loss of two HCl. Aqueous KOH, not alcoholic KOH, gives the diol.'])
new=X.build()
NUM={'Write the major mono':50,'(Chloromethyl)cyc':51,'What happens when methyl':52,'Write the major product when 4':53,'Start with':54,'1,2-Dichloroethane is':55}   # live ids: never renumber
for q in new: q['id']='c12-6-R%d'%next(v for k,v in NUM.items() if q['q'].startswith(k))
assert len({q['id'] for q in new})==len(new)
P.L+=new
# --- check of 28 Dec: ways that had no answer or no structure (start of the old text: new text) ---
FIX={
1:{'Why is the C–Cl bond shorter':'Why is the C–Cl bond shorter in chlorobenzene than in CH3Cl? Partial double bond character by resonance, and an sp2 carbon. (2025)','Why are haloalkanes more':'Why are haloalkanes more reactive than haloarenes? Their C–X bond is a pure single bond, with no resonance to strengthen it. (2024)'},
2:{'Chloroethane gives':'Chloroethane gives propanenitrile with KCN but ethyl isocyanide with AgCN. Why? KCN is ionic (attack through C); AgCN is covalent (attack through N). (2025)'},
3:{'p-Chloronitrobenzene':'p-Chloronitrobenzene reacts with NaOH at 443 K but chlorobenzene only at 623 K and 300 atm. Why? The p-NO2 group withdraws electrons and stabilises the intermediate carbanion. (2025)'},
4:{'Write the equation':'Write the equation for the oxidation of chloroform by air and light: 2CHCl3 + O2 → 2COCl2 + 2HCl. (2023)'},
5:{'How do you convert':'How do you convert 2-bromobutane to but-2-ene? Heat with alcoholic KOH. (2025)','CH₃CH₂CH(Br)CH₃ gives':'CH3CH2CH(Br)CH3 gives but-1-ene and but-2-ene: which is major? But-2-ene, the more substituted alkene. (2025)'},
7:{'Why is CH₃I':'Why is CH3I more reactive than CH3Br in SN2? I^- is the better leaving group and the C–I bond is weaker. (2026)','Which is faster in':'Which is faster in SN2: CH3CH2I or CH3CH2Br (2024); 1-iodobutane or 1-bromobutane (2024); CH3CH2I or CH3CH2Cl (2023)? The iodide each time.','Which is more reactive':'Which is fastest in SN1: (CH3)3C–I, (CH3)3C–Br, (CH3)3C–Cl or (CH3)3C–F? The iodide. (2024)'},
8:{'How do you convert':'How do you convert chlorobenzene to biphenyl? Heat with sodium in dry ether. (2025)','What happens when 1-chlorobutane':'What happens when 1-chlorobutane is treated with sodium in dry ether? Octane forms. (2026)'},
9:{'Which isomer':'Which isomer of C4H9Br is most reactive in SN1? 2-Bromo-2-methylpropane. (2026)','MCQ: fastest':'MCQ: fastest SN1 among 2-chlorobutane, 1-bromobutane, 2-bromo-2-methylpropane and 1-chloro-2,2-dimethylpropane: 2-bromo-2-methylpropane. (2025)','Why do tertiary':'Why do tertiary alkyl halides undergo SN1 faster? They form the most stable carbocation. (2023)'},
10:{'Define racemisation':'Define racemisation. Which of SN1 and SN2 shows it, and why? SN1, because its carbocation is planar. (2025)'},
11:{'In which molecule':'MCQ: where is C* chiral? CH3–C*H(Cl)–CH2Br, not CH3–C*H(Br)–CH3 or HOCH2–C*H(OH)–CH2OH. (2023)'},
13:{'MCQ: which compound is':'MCQ: which compound is a vinyl halide? CH2=C(Br)–CH3, not CH2=CH–CH2–Br. (2023)','What type of halide':'What type of halide is (CH3)2CH–C(Cl)=CH2? Vinylic. (2026)'},
15:{'Equation for':'Equation for 1-iodobutane from 1-chlorobutane: CH3(CH2)3Cl + NaI → CH3(CH2)3I + NaCl, in dry acetone. (2023)'},
17:{'Why are tertiary':'Why are tertiary alkyl halides least reactive in SN2? Three alkyl groups crowd the carbon and block the nucleophile. (2025)','Why does CH₃Cl':'Why does CH3Cl react faster than (CH3)3CCl with OH^- in SN2? CH3Cl has no crowding around the carbon. (2025)'},
18:{'o-Dichlorobenzene has':'MCQ: which dichlorobenzene has the highest melting point? The para isomer. (2023)'},
20:{'Define racemic':'Define racemic mixture: a mixture of equal amounts of two enantiomers. (2026, 2025)','(±)-Butan-2-ol is':'(±)-Butan-2-ol is optically inactive although it has a chiral carbon. Why? It is a racemic mixture, so the rotations cancel. (2023)'},
21:{'Why does tert-butyl':'Why does tert-butyl bromide boil lower than n-butyl bromide? It is branched, so its surface area and van der Waals forces are smaller. (2024)'},
22:{'Although':'Assertion–Reason: chlorobenzene resists electrophilic substitution; its C–Cl bond has partial double bond character. Both true, but R does not explain A: the –I effect of Cl does. (2023)'},
23:{'Equation for':'Equation for chlorobenzene with CH3Cl and anhydrous AlCl3: C6H5Cl + CH3Cl → p-ClC6H4CH3 + HCl. (2023)','Complete the':'Chlorobenzene with hot conc. H2SO4: mainly 4-chlorobenzenesulphonic acid. (2026)'},
30:{'Assertion':'Assertion–Reason: phosphorus halides are preferred to SOCl2; SOCl2 gives pure halides. A is false, R is true. The marking scheme also accepted "both true". (2026)'},
33:{'Equation for':'Equation for 1-iodobutane from but-1-ene: the two steps in (b). (2023)'},
34:{'Why does cyclohexyl':'Why does cyclohexyl chloride have a higher dipole moment than chlorobenzene? Its sp3 carbon is less electronegative, so more negative charge collects on Cl. (2024)'}}
MORE={
2:['Ethyl chloride with AgCN: ethyl isocyanide, C2H5NC. (2023)'],
6:['2-Bromopropane with KOH in ethanol, heat: propene. (2023)'],
7:['Assertion–Reason: iodoethane reacts more easily than chloroethane; R says the C–Cl bond energy is less than that of C–I. A is true, R is false. (2023)'],
8:['MCQ: alkyl halide + sodium → alkane is the Wurtz reaction. (2026)','Methyl chloride with sodium in dry ether: ethane. (2024)','Isopropyl chloride with sodium in dry ether: 2,3-dimethylbutane. (2023)'],
9:['SN1 order: 1-bromobutane < 2-bromobutane < 2-bromo-2-methylpropane. (2024)','tert-Butyl bromide or ethyl bromide? tert-Butyl bromide. (2024)','SN1 order: 1-bromo-3-methylbutane < 2-bromo-3-methylbutane < 2-bromo-2-methylbutane. (2023)','(CH3)3C–Cl or CH3Cl? (CH3)3C–Cl. (2023)'],
10:['Assertion–Reason: an optically active halide gives a mixture of enantiomers; SN2 goes with inversion. Both true, but R does not explain A: SN1 does. (2023)'],
11:['One difference: a chiral molecule cannot be superimposed on its mirror image; an achiral one can. (2026)','What is a chiral carbon? A carbon joined to four different groups. (2024)','MCQ: D and H count as different groups, so C* is chiral in CH3–C*D(OH)–C2H5 but not in (CH3)2C*HD. (2024)'],
12:['MCQ: most reactive in nucleophilic substitution among chlorobenzene, 1-chloropropane, CH2=CHCl and CH2=CHCH2Cl: the last one, allyl chloride. (2024)'],
13:['MCQ: which is an alkyl halide, with X on an ordinary sp3 carbon? CH2=CH–CH2–CH2–Cl. (2023)'],
15:['MCQ: best reaction for making alkyl iodides: Finkelstein. (2025)'],
17:['1-Chlorobutane or 2-chlorobutane in SN2? 1-Chlorobutane, as it is primary. (2024)','CH3CH2Br or (CH3)3CBr in SN2? CH3CH2Br, as it is less crowded. (2023)'],
19:['Bromocyclobutane + Mg in dry ether → A; A + H2O → B. A = cyclobutylmagnesium bromide, B = cyclobutane. (2023)'],
24:['Assertion–Reason: inversion is seen when 1-bromobutane is hydrolysed; the reaction is SN2 and has a transition state. Both true, and R explains A. (2024)'],
25:['Ethyl bromide with AgF: fluoroethane, C2H5F. (2025)'],
26:['CH2=C(CH3)–CH(Br)–CH2Br: 3,4-dibromo-2-methylbut-1-ene. (2026)']}
for n,d in FIX.items():
    w=by[f'c12-6-R{n:02d}']['ways']
    for a,b in d.items():
        i=[j for j,x in enumerate(w) if x.startswith(a)]; assert len(i)==1,(n,a,i); w[i[0]]=c(b)
for n,w in MORE.items(): by[f'c12-6-R{n:02d}'].setdefault('ways',[]).extend(c(x) for x in w)
by['c12-6-R32'].pop('ways')   # the 2023 paper starts from 1-chloropropane: that is part (i) itself
by['c12-6-R05'].pop('aimg')   # the picture was labelled (a), (b) for another pair of questions
by['c12-6-R05']['explain']+=c(' For (c) the marking scheme also accepted methylidenecyclohexane, but 1-methylcyclohexene is the major product.')
by['c12-6-R35']['explain']=c('X itself has no chiral carbon, so the question really tests the SN1 mechanism. The marking scheme also gave full marks for Y in (b), because only Y is optically active.')
# more accepted wordings: question: {number of the key point: wordings}
KW={1:{1:'sp2 hybridised/more electronegative',2:'phenyl carbocation/aryl cation',3:'electron rich ring/repelled'},
2:{0:'two sites/two donor atoms/two atoms/two centres/two different atoms',1:'KCN is ionic/ionic/free CN-',2:'AgCN is covalent/covalent'},
3:{1:'electron withdrawing/withdrawing/pulls electrons',2:'carbanion/stabilizes'},
4:{0:'oxidation/oxidized',1:'carbonyl chloride'},
5:{0:'2-butene/CH3CH=CHCH3',1:'2-pentene/CH3CH2CH=CHCH3',2:'1-methylcyclohex-1-ene',3:'Zaitsev/Saytzeff/more substituted/highly substituted'},
6:{0:'CH3CH2OH/C2H5OH/ethyl alcohol',1:'CH2=CH2/C2H4/ethylene',2:'nucleophile/substitution'},
8:{0:'C6H5CH3',1:'C6H5-C6H5',3:'n-octane/octane/C8H18/CH3(CH2)6CH3'},
9:{0:'tert-butyl bromide/t-butyl bromide',1:'stable carbocation/3° carbocation/tertiary'},
10:{0:'equal amounts/equal mixture/racemic mixture/50',1:'carbocation is planar/planar/flat',2:'both faces/front and back/either face'},
12:{0:'allylic carbocation/CH2=CH-CH2+',1:'benzylic carbocation',2:'delocalised/delocalized'},
14:{1:'van der waals/intermolecular forces/dispersion forces',2:'molecular mass/molar mass/larger/heavier/surface area'},
15:{0:'NaI in acetone/sodium iodide',1:'alkyl iodide/iodomethane/methyl iodide'},
17:{1:'steric/less crowded'},
18:{0:'symmetry/symmetric',1:'fits better/packs/packed',2:'polar/dipole moment'},
19:{0:'phenylmagnesium bromide/phenyl magnesium bromide',1:'react with water/reacts with moisture/moisture/hydrocarbon/alkane/destroyed',2:'C2H6/CH3CH3'},
20:{0:'equal amounts/equal mixture/50',1:'rotation cancelled/opposite rotation'},
22:{1:'lone pair/electron donating by resonance',2:'ortho and para/carbocation'},
23:{0:'p-chloroacetophenone/p-ClC6H4COCH3/1-(4-chlorophenyl)ethanone',1:'p-ClC6H4CH3/4-chlorotoluene',2:'p-ClC6H4SO3H/p-chlorobenzenesulphonic acid/4-chlorobenzenesulfonic acid',3:'minor/small amount'},
28:{0:'1-iodo-2-methylpropane/isobutyl iodide',1:'2-methylpropene/isobutylene/2-methylprop-1-ene',2:'2-iodo-2-methylpropane/tert-butyl iodide',3:'(CH3)2CHCH2CH2CH(CH3)2'},
29:{0:'hydrogen bonding/hydrogen bond/H-bonds',1:'weaker/less energy'},
30:{0:'gases/gaseous/escape',1:'purified/no purification'},
31:{0:'steric hindrance/3°',1:'strong base/stronger base/elimination',2:'(CH3)2C=CH2/isobutylene/2-methylprop-1-ene'},
32:{0:'CH3CH=CH2 CH3CHBrCH3/CH3CH=CH2 CH3CH(Br)CH3',1:'CH3CH2CH2Br CH3CH2CH2OH',2:'CH3CH=CHCH3 CH3CH2CHBrCH3/CH3CH=CHCH3 CH3CH2CH(Br)CH3/2-butene, 2-bromobutane'},
36:{1:'lone pair of oxygen'},
37:{0:'3-bromocyclohex-1-ene/3-bromo-1-cyclohexene',2:'radical/radicals'},
38:{0:'CH3CH2C(Br)(CH3)2/CH3CH2CBr(CH3)2'},
39:{2:'racemic/inversion'},
44:{0:'(CH3)2C(Cl)CH(CH3)2/(CH3)2CClCH(CH3)2',1:'CH2=C(CH3)CH(CH3)2/2,3-dimethyl-1-butene',2:'(CH3)2C=C(CH3)2/2,3-dimethyl-2-butene'},
45:{0:'C6H5CH=CHCH3/1-phenylprop-1-ene',1:'conjugated/more stable'},
46:{0:'oxidises/oxidizes/oxidizing agent',1:'I2/iodine'}}
for n,d in KW.items():
    k=by[f'c12-6-R{n:02d}']['keywords']
    for i,t in d.items(): k[i]+='/'+c(t).replace('S_N','SN')
by['c12-6-R03']['keywords'].insert(1,c('more NO2 groups, faster/more nitro groups/three NO2/three nitro/number of nitro/number of NO2'))
P.L.sort(key=lambda q:(-len(q['asked']),-q['asked'][0][0]))
P=P.L
if __name__=='__main__':
    for q in P: print(len(q['asked']),q['id'][-3:],q['q'][:60].replace('\n',' '))
