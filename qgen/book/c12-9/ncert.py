import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-9','ncert')
CN,PA,PP,BA,RA,DT,DS=range(7)
S=dict(g='solved'); T=dict(g='intext')
P=lambda n:'c12-9-'+n

b.W('9.1',PA,'medium',4,'Write the equations for these reactions:\n(i) C2H5Cl is heated with NH3 dissolved in ethanol.\n(ii) Benzyl chloride is treated with NH3, and each mole of the amine formed then reacts with two moles of CH3Cl.',
'''(i) NH3 is a nucleophile and replaces Cl. The amine formed is also a nucleophile, so the reaction goes on step by step (HCl is lost in each of the first three steps).
C2H5Cl + NH3 → C2H5NH2 (ethanamine, 1°)
C2H5NH2 + C2H5Cl → (C2H5)2NH (N-ethylethanamine, 2°)
(C2H5)2NH + C2H5Cl → (C2H5)3N (N,N-diethylethanamine, 3°)
(C2H5)3N + C2H5Cl → (C2H5)4N^+Cl^- (quaternary ammonium salt)
(ii) C6H5CH2Cl + NH3 → C6H5CH2NH2 (benzylamine)
Two CH3 groups then replace the two H atoms on N:
C6H5CH2NH2 + 2CH3Cl → C6H5CH2–N(CH3)2 + 2HCl
Product: N,N-dimethylphenylmethanamine''',
['nucleophile','C2H5NH2 / ethanamine','(C2H5)3N','quaternary ammonium salt','C6H5CH2NH2 / benzylamine','N,N-dimethylphenylmethanamine'],
'Ammonolysis gives a mixture of 1°, 2° and 3° amines and the quaternary salt. A large excess of NH3 makes the 1° amine the main product.',aimg=P('S01s'),**S)

b.W('9.2',PA,'medium',3,'Show with equations how each change can be carried out:\n(i) CH3CH2Cl to CH3CH2CH2NH2\n(ii) C6H5CH2Cl to C6H5CH2CH2NH2',
'''Each product has one carbon more than the starting halide. So first add a carbon with CN^-, and then reduce the nitrile.
(i) CH3CH2Cl + NaCN (ethanolic) → CH3CH2CN + NaCl
CH3CH2CN + 4[H] → CH3CH2CH2NH2 (with LiAlH4)
Product: propan-1-amine
(ii) C6H5CH2Cl + NaCN (ethanolic) → C6H5CH2CN + NaCl
C6H5CH2CN + 2H2 → C6H5CH2CH2NH2 (with Ni)
Product: 2-phenylethanamine''',
['one carbon more','NaCN','CH3CH2CN','C6H5CH2CN','LiAlH4','2H2 / H2 with Ni'],
'Heating these halides with NH3 would not work here, because it puts –NH2 on the same number of carbons.',aimg=P('S02s'),**S)

b.W('9.3',PA,'medium',3,'Draw the structure and give the IUPAC name of:\n(i) the amide that changes into propan-1-amine in the Hofmann bromamide reaction\n(ii) the amine that benzamide gives in the same reaction',
'''In this reaction the C=O carbon of the amide is lost. The amine has one carbon less than the amide.
(i) Propan-1-amine has 3 carbons, so the amide has 4 carbons.
CH3CH2CH2–CO–NH2: butanamide
CH3CH2CH2CONH2 + Br2 + 4NaOH → CH3CH2CH2NH2 + Na2CO3 + 2NaBr + 2H2O
(ii) Benzamide, C6H5CONH2, has 7 carbons, so the amine has 6 carbons.
C6H5CONH2 + Br2 + 4NaOH → C6H5NH2 + Na2CO3 + 2NaBr + 2H2O
C6H5NH2: benzenamine (aniline)''',
['one carbon less','butanamide','CH3CH2CH2–CO–NH2','benzenamine / aniline'],
'The alkyl or aryl group moves from the C=O carbon to N, and that carbon leaves as carbonate, Na2CO3.',aimg=P('S03s'),**S)

b.W('9.4',BA,'easy',2,'Place C6H5NH2, C2H5NH2, (C2H5)2NH and NH3 in order of decreasing basic strength in water. Give reasons.',
'''(C2H5)2NH > C2H5NH2 > NH3 > C6H5NH2
The C2H5 group pushes electrons towards N (+I effect). The lone pair is given to H^+ more easily, so both ethylamines are stronger bases than NH3.
(C2H5)2NH has two such groups and C2H5NH2 has only one.
In C6H5NH2 the lone pair of N is shared with the benzene ring by resonance. It is less available for H^+, so aniline is the weakest base.''',
['(C2H5)2NH > C2H5NH2 > NH3 > C6H5NH2','+I effect','lone pair','resonance'],
'The pK_b values agree: 3.00, 3.29, 4.75 and 9.38. A smaller pK_b means a stronger base.',aimg=P('S04s'),**S)

b.W('9.5',DS,'hard',4,'Show the steps for changing 4-nitrotoluene into 2-bromobenzoic acid.',
'''Step 1: bromination. CH3 directs ortho/para and NO2 directs meta, so both send Br to the carbon next to CH3.
4-nitrotoluene + Br2 (FeBr3) → 2-bromo-4-nitrotoluene
Step 2: reduction. Sn and HCl change –NO2 to –NH2.
Product: 4-amino-2-bromotoluene
Step 3: diazotisation. NaNO2 and HCl at 273–278 K change –NH2 to –N2^+Cl^-.
Step 4: removal of the diazonium group. H3PO2 and H2O put H in its place.
Product: 2-bromotoluene
Step 5: oxidation. Alkaline KMnO4, then acid, changes –CH3 to –COOH.
Product: 2-bromobenzoic acid''',
['2-bromo-4-nitrotoluene','Sn and HCl','NaNO2 and HCl at 273–278 K / diazotisation','H3PO2','2-bromotoluene','KMnO4'],
'The –NO2 group blocks the para position during bromination and is then removed through the diazonium salt. Direct bromination of toluene would give a mixture of ortho and para products.',aimg=P('S05s'),**S)

b.W('9.1',CN,'easy',2,'Look at the four amines, (i) to (iv), in the picture. Is each one primary, secondary or tertiary?',
'''Count the carbon groups joined directly to N.
(i) primary: one carbon group on N (the naphthalene ring)
(ii) tertiary: three carbon groups on N (the ring and two CH3)
(iii) primary: one carbon group on N, (C2H5)2CH–
(iv) secondary: two carbon groups on N (two C2H5)''',
['(i) primary','(ii) tertiary','(iii) primary','(iv) secondary'],
'For amines, look at N and not at the carbon. In (iii) the carbon next to N is secondary, but the amine is primary because N has two H atoms.',img=P('T01'),**T)

b.W('9.2',CN,'medium',5,'The molecular formula C4H11N stands for several amines.\n(i) Draw the structures of all these isomers.\n(ii) Give their IUPAC names.\n(iii) Which kinds of isomerism are found between pairs of these amines?',
'''(i) and (ii)
Primary amines:
1. CH3CH2CH2CH2NH2, butan-1-amine
2. CH3CH2CH(NH2)CH3, butan-2-amine
3. (CH3)2CHCH2NH2, 2-methylpropan-1-amine
4. (CH3)3CNH2, 2-methylpropan-2-amine
Secondary amines:
5. CH3CH2CH2NHCH3, N-methylpropan-1-amine
6. (CH3)2CHNHCH3, N-methylpropan-2-amine
7. CH3CH2NHCH2CH3, N-ethylethanamine
Tertiary amine:
8. CH3CH2N(CH3)2, N,N-dimethylethanamine
(iii) Chain isomerism: 1 and 3, 1 and 4, 2 and 3, 2 and 4
Position isomerism: 1 and 2, 3 and 4, 5 and 6
Metamerism: 5 and 7, 6 and 7
Functional isomerism: any 1° amine with any 2° or 3° amine, and any 2° amine with the 3° amine''',
['butan-1-amine','butan-2-amine','2-methylpropan-2-amine','N-ethylethanamine','N,N-dimethylethanamine','Metamerism'],
'There are eight structural isomers: four 1°, three 2° and one 3°. Butan-2-amine also has a chiral carbon, so it exists as two mirror-image forms.',aimg=P('T02s'),**T)

b.W('9.3',PA,'medium',5,'Suggest a route for each change:\n(i) benzene to aniline\n(ii) benzene to N,N-dimethylaniline\n(iii) Cl–(CH2)4–Cl to hexane-1,6-diamine',
'''(i) Step 1, nitration: C6H6 + conc. HNO3 (with conc. H2SO4) → C6H5NO2 + H2O
Step 2, reduction: C6H5NO2 + 6[H] (Sn + HCl) → C6H5NH2 + 2H2O
(ii) Make aniline as in (i). Then alkylate it with two moles of CH3I in the presence of a base:
C6H5NH2 + 2CH3I → C6H5N(CH3)2 + 2HI (the base removes HI)
(iii) The product has two carbons more, so use a cyanide (NaCN) first.
Cl–(CH2)4–Cl + 2NaCN (ethanolic) → NC–(CH2)4–CN + 2NaCl
NC–(CH2)4–CN + 4H2 (with Ni) → H2N–CH2–(CH2)4–CH2–NH2
This is H2N–(CH2)6–NH2, hexane-1,6-diamine.''',
['C6H5NO2 / nitration','Sn + HCl','CH3I','NaCN','NC–(CH2)4–CN','4H2 / H2 with Ni'],
'–NH2 cannot be put on benzene directly. Nitration followed by reduction is the usual way.',aimg=P('T03s'),**T)

b.W('9.4',BA,'medium',3,'For amines dissolved in water, write each set in order of increasing basic strength:\n(i) C2H5NH2, C6H5NH2, NH3, C6H5CH2NH2, (C2H5)2NH\n(ii) C2H5NH2, (C2H5)2NH, (C2H5)3N, C6H5NH2\n(iii) CH3NH2, (CH3)2NH, (CH3)3N, C6H5NH2, C6H5CH2NH2',
'''(i) C6H5NH2 < NH3 < C6H5CH2NH2 < C2H5NH2 < (C2H5)2NH
(ii) C6H5NH2 < C2H5NH2 < (C2H5)3N < (C2H5)2NH
(iii) C6H5NH2 < C6H5CH2NH2 < (CH3)3N < CH3NH2 < (CH3)2NH
Reasons:
Aniline is the weakest because its lone pair is shared with the ring by resonance.
In C6H5CH2NH2 the lone pair is not next to the ring, so there is no such resonance. But the C6H5 group pulls electrons (–I effect), so it is weaker than the alkylamines.
Among alkylamines in water, three things act together: +I effect, solvation of the ion by hydrogen bonds, and crowding around N. The 2° amine comes out as the strongest.''',
['C6H5NH2 < NH3 < C6H5CH2NH2 < C2H5NH2 < (C2H5)2NH','C6H5NH2 < C2H5NH2 < (C2H5)3N < (C2H5)2NH','C6H5NH2 < C6H5CH2NH2 < (CH3)3N < CH3NH2 < (CH3)2NH','resonance','solvation'],
'The place of the 3° amine changes with the group: for ethyl it is 2° > 3° > 1°, but for methyl it is 2° > 1° > 3°.',**T)

b.W('9.5',RA,'easy',2,'Complete these acid–base reactions and name the salts formed:\n(i) CH3CH2CH2NH2 + HCl →\n(ii) (C2H5)3N + HCl →',
'''The lone pair on N takes H^+ from HCl, and an ammonium salt forms.
(i) CH3CH2CH2NH2 + HCl → CH3CH2CH2NH3^+Cl^-
Name: propan-1-aminium chloride (n-propylammonium chloride)
(ii) (C2H5)3N + HCl → (C2H5)3NH^+Cl^-
Name: N,N-diethylethanaminium chloride (triethylammonium chloride)''',
['CH3CH2CH2NH3^+Cl^-','propan-1-aminium chloride / n-propylammonium chloride','(C2H5)3NH^+Cl^-','N,N-diethylethanaminium chloride / triethylammonium chloride'],
'These salts dissolve in water. A strong base such as NaOH gives the amine back.',aimg=P('T05s'),**T)

b.W('9.6',RA,'medium',3,'Aniline is treated with excess CH3I in sodium carbonate solution. Write the reactions that lead to the final alkylation product and name this product.',
'''CH3 groups replace the H atoms on N one by one. Na2CO3 removes the HI formed.
Step 1: C6H5NH2 + CH3I → C6H5NHCH3 + HI (N-methylaniline)
Step 2: C6H5NHCH3 + CH3I → C6H5N(CH3)2 + HI (N,N-dimethylaniline)
Step 3: the 3° amine still has a lone pair, so it takes one more CH3 group.
C6H5N(CH3)2 + CH3I → C6H5N^+(CH3)3 I^-
Final product: N,N,N-trimethylanilinium iodide, a quaternary ammonium salt''',
['C6H5NHCH3 / N-methylaniline','C6H5N(CH3)2 / N,N-dimethylaniline','C6H5N^+(CH3)3 I^- / N,N,N-trimethylanilinium iodide','quaternary ammonium salt'],
'The reaction does not stop at the 3° amine when CH3I is in excess. With Na2CO3 present the salt may also be written as the carbonate; the cation is the same.',aimg=P('T06s'),**T)

b.W('9.7',RA,'easy',2,'What happens when aniline reacts with benzoyl chloride? Write the equation and name the product.',
'''The N atom of aniline attacks the C=O carbon of benzoyl chloride, and Cl is replaced. This is called benzoylation.
C6H5NH2 + C6H5COCl → C6H5–NH–CO–C6H5 + HCl
A base such as pyridine or NaOH removes the HCl.
Product: N-phenylbenzamide (benzanilide)''',
['benzoylation / replaced','C6H5–NH–CO–C6H5','HCl','N-phenylbenzamide / benzanilide'],
'Only amines with at least one H on N give an amide in this way. A 3° amine does not.',aimg=P('T07s'),**T)

b.W('9.8',RA,'medium',3,'(a) Draw all the isomeric amines with the formula C3H9N.\n(b) Which of them give nitrogen gas with nitrous acid? Write their IUPAC names.',
'''(a) There are four isomers.
Primary: CH3CH2CH2NH2 and (CH3)2CHNH2
Secondary: CH3CH2–NH–CH3
Tertiary: (CH3)3N
(b) Only primary aliphatic amines give N2 gas with HNO2.
CH3CH2CH2NH2: propan-1-amine
(CH3)2CHNH2: propan-2-amine
General reaction: R–NH2 + HNO2 → R–OH + N2 + H2O''',
['CH3CH2–NH–CH3','(CH3)3N','primary aliphatic amines','propan-1-amine','propan-2-amine'],
'A 1° aliphatic amine forms a diazonium salt that breaks up at once and gives N2. The 2° isomer is N-methylethanamine and the 3° isomer is N,N-dimethylmethanamine.',aimg=P('T08s'),**T)

b.W('9.9',DS,'hard',5,'Write the steps for changing:\n(i) 3-methylaniline into 3-nitrotoluene\n(ii) aniline into 1,3,5-tribromobenzene',
'''(i) Change –NH2 to –NO2 through the diazonium salt.
Step 1: 3-methylaniline + NaNO2 + HCl at 273–278 K → 3-methylbenzenediazonium chloride
Step 2: add HBF4 → 3-methylbenzenediazonium fluoroborate
Step 3: heat with NaNO2 solution and Cu → 3-nitrotoluene + N2 + NaBF4
(ii) First use –NH2 to direct three Br atoms, and then remove it.
Step 1: C6H5NH2 + 3Br2 (water) → 2,4,6-tribromoaniline + 3HBr
Step 2: NaNO2 + HCl at 273–278 K → 2,4,6-tribromobenzenediazonium chloride
Step 3: H3PO2 + H2O → 1,3,5-tribromobenzene + N2''',
['diazonium','HBF4','NaNO2 solution and Cu','2,4,6-tribromoaniline','H3PO2'],
'Direct bromination of benzene cannot give 1,3,5-tribromobenzene, because Br directs ortho and para. The –NH2 group puts the three Br atoms at the right places.',aimg=P('T09s'),**T)

b.W('9.1',CN,'medium',4,'Give the IUPAC name of each amine and say whether it is primary, secondary or tertiary:\n(i) (CH3)2CHNH2\n(ii) CH3(CH2)2NH2\n(iii) CH3NHCH(CH3)2\n(iv) (CH3)3CNH2\n(v) C6H5NHCH3\n(vi) (CH3CH2)2NCH3\n(vii) m-BrC6H4NH2',
'''Take the longest carbon chain on N as the parent. Other groups on N get the prefix N-. Count the carbon groups on N for the class.
(i) propan-2-amine, primary
(ii) propan-1-amine, primary
(iii) N-methylpropan-2-amine, secondary
(iv) 2-methylpropan-2-amine, primary
(v) N-methylbenzenamine (N-methylaniline), secondary
(vi) N-ethyl-N-methylethanamine, tertiary
(vii) 3-bromobenzenamine (3-bromoaniline), primary''',
['propan-2-amine','propan-1-amine','N-methylpropan-2-amine','2-methylpropan-2-amine','N-ethyl-N-methylethanamine','3-bromobenzenamine / 3-bromoaniline'],
'(CH3)3CNH2 is a primary amine even though its carbon is tertiary, because N carries only one carbon group.',aimg=P('N01s'))

b.W('9.2',DT,'medium',5,'Suggest one chemical test to tell apart the two compounds in each pair:\n(i) methylamine and dimethylamine\n(ii) a secondary amine and a tertiary amine\n(iii) ethylamine and aniline\n(iv) aniline and benzylamine\n(v) aniline and N-methylaniline',
'''(i) Carbylamine test: heat with CHCl3 and alcoholic KOH.
Methylamine (1°) gives foul-smelling CH3NC. Dimethylamine (2°) does not.
CH3NH2 + CHCl3 + 3KOH → CH3NC + 3KCl + 3H2O
(ii) Hinsberg test: shake with benzenesulphonyl chloride, C6H5SO2Cl, and aqueous KOH.
The 2° amine gives a solid sulphonamide that does not dissolve in alkali. The 3° amine does not react.
(iii) Azo dye test: add NaNO2 + HCl at 273–278 K, then an alkaline solution of phenol.
Aniline gives an orange dye. Ethylamine gives no dye; it gives bubbles of N2.
(iv) Azo dye test, as in (iii).
Aniline gives the dye. Benzylamine gives no dye, because its –NH2 is not joined directly to the ring.
(v) Carbylamine test, as in (i).
Aniline (1°) gives foul-smelling C6H5NC. N-Methylaniline (2°) does not.''',
['Carbylamine test','foul-smelling','Hinsberg test / benzenesulphonyl chloride','does not dissolve in alkali','Azo dye test','orange dye'],
'Choose the test by what is different. 1° against 2°: carbylamine test. Aromatic 1° against aliphatic 1°: azo dye test.',aimg=P('N02s'))

b.W('9.3',BA,'hard',5,'Explain each observation:\n(i) Aniline has a higher pK_b than methylamine.\n(ii) Ethylamine dissolves in water but aniline does not.\n(iii) A solution of methylamine in water gives a precipitate of hydrated ferric oxide with ferric chloride.\n(iv) –NH2 directs to the ortho and para positions, yet nitration of aniline gives a large amount of m-nitroaniline.\n(v) Aniline does not give the Friedel–Crafts reaction.\n(vi) Aromatic diazonium salts are more stable than aliphatic ones.\n(vii) Primary amines are best made by the Gabriel phthalimide synthesis.',
'''(i) In aniline the lone pair of N is shared with the ring by resonance, so it is less available for H^+. In methylamine the CH3 group pushes electrons to N (+I effect). Aniline is the weaker base, so its pK_b is higher.
(ii) Ethylamine forms hydrogen bonds with water. In aniline the large water-hating C6H5 group stops the molecules from mixing with water.
(iii) Methylamine is a stronger base than water and forms OH^- ions:
CH3NH2 + H2O ⇌ CH3NH3^+ + OH^-
These ions precipitate ferric ions: 2Fe^3+ + 6OH^- → Fe2O3·3H2O
(iv) Nitration is done in strongly acidic medium. Much of the aniline takes up H^+ and becomes the anilinium ion, C6H5NH3^+. The –NH3^+ group is meta directing.
(v) Aniline is a Lewis base and forms a salt with the catalyst AlCl3, a Lewis acid. N gets a positive charge and strongly deactivates the ring.
(vi) In an aromatic diazonium ion the positive charge is spread over the ring by resonance. An alkyl diazonium ion has no such resonance and loses N2 at once.
(vii) This method gives only the 1° amine. No 2° or 3° amine is mixed with it.''',
['resonance','hydrogen bonds','OH^- / hydroxide','anilinium ion','AlCl3','only the 1° amine'],
'The lone pair on N explains (i), (iv) and (v): when it is shared or used up, both the basic strength and the behaviour of the ring change.',aimg=P('N03s'))

b.W('9.4',BA,'hard',5,'Arrange as directed:\n(i) decreasing pK_b: C2H5NH2, C6H5NHCH3, (C2H5)2NH, C6H5NH2\n(ii) increasing basic strength: C6H5NH2, C6H5N(CH3)2, (C2H5)2NH, CH3NH2\n(iii) increasing basic strength:\n(a) aniline, p-nitroaniline, p-toluidine\n(b) C6H5NH2, C6H5NHCH3, C6H5CH2NH2\n(iv) decreasing basic strength in the gas phase: C2H5NH2, (C2H5)2NH, (C2H5)3N, NH3\n(v) increasing boiling point: C2H5OH, (CH3)2NH, C2H5NH2\n(vi) increasing solubility in water: C6H5NH2, (C2H5)2NH, C2H5NH2',
'''(i) The weakest base has the highest pK_b.
C6H5NH2 > C6H5NHCH3 > C2H5NH2 > (C2H5)2NH
(ii) Aromatic amines are weaker than aliphatic amines, and CH3 groups on N raise the strength.
C6H5NH2 < C6H5N(CH3)2 < CH3NH2 < (C2H5)2NH
(iii) (a) –NO2 pulls electrons away from N and –CH3 pushes electrons towards it.
p-nitroaniline < aniline < p-toluidine
(b) In C6H5CH2NH2 the lone pair is not shared with the ring.
C6H5NH2 < C6H5NHCH3 < C6H5CH2NH2
(iv) In the gas phase there is no solvation, so only the +I effect counts.
(C2H5)3N > (C2H5)2NH > C2H5NH2 > NH3
(v) O–H···O hydrogen bonds are stronger than N–H···N bonds. The 1° amine has two N–H bonds and the 2° amine has one.
(CH3)2NH < C2H5NH2 < C2H5OH
(vi) Solubility falls as the hydrocarbon part gets larger.
C6H5NH2 < (C2H5)2NH < C2H5NH2''',
['C6H5NH2 > C6H5NHCH3 > C2H5NH2 > (C2H5)2NH','C6H5NH2 < C6H5N(CH3)2 < CH3NH2 < (C2H5)2NH','p-nitroaniline < aniline < p-toluidine','(C2H5)3N > (C2H5)2NH > C2H5NH2 > NH3','(CH3)2NH < C2H5NH2 < C2H5OH','C6H5NH2 < (C2H5)2NH < C2H5NH2'],
'Read the question carefully: pK_b and basic strength run in opposite directions. Also check whether the order is for water or for the gas phase.')

b.W('9.5',PA,'hard',5,'How can these changes be carried out?\n(i) ethanoic acid to methanamine\n(ii) hexanenitrile to 1-aminopentane\n(iii) methanol to ethanoic acid\n(iv) ethanamine to methanamine\n(v) ethanoic acid to propanoic acid\n(vi) methanamine to ethanamine\n(vii) nitromethane to dimethylamine\n(viii) propanoic acid to ethanoic acid',
'''To lose one carbon: make the amide and use Br2 + KOH (Hofmann). To gain one carbon: use NaCN.
(i) CH3COOH → CH3CONH2 (NH3, heat)
CH3CONH2 → CH3NH2 (Br2 + KOH)
(ii) C5H11CN → C5H11COOH (H2O + H^+)
C5H11COOH → C5H11CONH2 (NH3, heat)
C5H11CONH2 → C5H11NH2 (Br2 + KOH)
(iii) CH3OH → CH3Cl (PCl5)
CH3Cl → CH3CN (NaCN)
CH3CN → CH3COOH (H2O + H^+)
(iv) C2H5NH2 → C2H5OH (NaNO2 + HCl)
C2H5OH → CH3COOH (K2Cr2O7 + H^+)
CH3COOH → CH3CONH2 (NH3, heat)
CH3CONH2 → CH3NH2 (Br2 + KOH)
(v) CH3COOH → C2H5OH (LiAlH4, then H2O)
C2H5OH → C2H5Cl (PCl5)
C2H5Cl → C2H5CN (NaCN)
C2H5CN → C2H5COOH (H2O + H^+)
(vi) CH3NH2 → CH3OH (NaNO2 + HCl)
CH3OH → CH3Cl (PCl5)
CH3Cl → CH3CN (NaCN)
CH3CN → C2H5NH2 (H2 with Ni)
(vii) CH3NO2 → CH3NH2 (Sn + HCl)
CH3NH2 → CH3NC (CHCl3 + KOH, heat)
CH3NC → CH3–NH–CH3 (H2 with Ni)
(viii) C2H5COOH → C2H5CONH2 (NH3, heat)
C2H5CONH2 → C2H5NH2 (Br2 + KOH)
C2H5NH2 → C2H5OH (NaNO2 + HCl)
C2H5OH → CH3COOH (K2Cr2O7 + H^+)''',
['Br2 + KOH / Hofmann','NaCN','CH3CONH2','CH3CN','CH3NC','K2Cr2O7'],
'Count the carbons first. –1 carbon points to the Hofmann reaction and +1 carbon points to a nitrile. In (vii) the new carbon joins N, so an isocyanide is used and not a cyanide.',aimg=[P('N05as'),P('N05bs')])

b.W('9.6',DT,'medium',5,'How can you find out whether an unknown amine is primary, secondary or tertiary? Describe one method and write the equations.',
'''Hinsberg test: shake the amine with benzenesulphonyl chloride (C6H5SO2Cl, Hinsberg’s reagent), and then add aqueous NaOH.
1. Primary amine: a sulphonamide forms.
C6H5SO2Cl + C2H5NH2 → C6H5SO2–NH–C2H5 + HCl
Its N still has one H. The –SO2– group pulls electrons strongly and makes this H acidic, so the product dissolves in NaOH.
2. Secondary amine: a sulphonamide forms.
C6H5SO2Cl + (C2H5)2NH → C6H5SO2–N(C2H5)2 + HCl
Its N has no H, so it is not acidic and does not dissolve in NaOH.
3. Tertiary amine: it has no H on N to be replaced, so no sulphonamide forms. The amine stays insoluble in NaOH but dissolves in dilute acid.''',
['Hinsberg test / benzenesulphonyl chloride','C6H5SO2–NH–C2H5','dissolves in NaOH','C6H5SO2–N(C2H5)2','does not dissolve in NaOH','no sulphonamide forms'],
'These days p-toluenesulphonyl chloride is often used in place of benzenesulphonyl chloride. The same method can separate a mixture of the three amines.',aimg=P('N06s'))

b.W('9.7',RA,'hard',5,'Write a short note, with an equation, on each:\n(i) carbylamine reaction\n(ii) diazotisation\n(iii) Hofmann’s bromamide reaction\n(iv) coupling reaction\n(v) ammonolysis\n(vi) acetylation\n(vii) Gabriel phthalimide synthesis',
'''(i) Carbylamine reaction: a 1° amine (aliphatic or aromatic) is heated with CHCl3 and alcoholic KOH. A foul-smelling isocyanide forms. It is a test for 1° amines.
R–NH2 + CHCl3 + 3KOH → R–NC + 3KCl + 3H2O
(ii) Diazotisation: an aromatic 1° amine is changed into a diazonium salt by NaNO2 and HCl at 273–278 K.
C6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O
(iii) Hofmann’s bromamide reaction: an amide is treated with Br2 and NaOH. The 1° amine formed has one carbon less.
R–CONH2 + Br2 + 4NaOH → R–NH2 + Na2CO3 + 2NaBr + 2H2O
(iv) Coupling reaction: a diazonium salt joins the para position of phenol or aniline through –N=N–. The products are coloured azo dyes.
C6H5N2^+Cl^- + C6H5OH → C6H5–N=N–C6H4–OH + HCl (in weakly alkaline solution)
(v) Ammonolysis: NH3 breaks the C–X bond of an alkyl or benzyl halide and –NH2 takes the place of X. It is done with ethanolic NH3 in a sealed tube at 373 K.
C2H5Cl + 2NH3 → C2H5NH2 + NH4Cl
2° and 3° amines and a quaternary salt also form.
(vi) Acetylation: an H on N of a 1° or 2° amine is replaced by CH3CO–, using CH3COCl or (CH3CO)2O.
C6H5NH2 + (CH3CO)2O → C6H5–NH–COCH3 + CH3COOH
(vii) Gabriel phthalimide synthesis: phthalimide is changed to its potassium salt by KOH. The salt reacts with R–X to give N-alkylphthalimide. Hydrolysis with NaOH then gives a pure 1° amine, R–NH2.''',
['isocyanide / CHCl3','273–278 K','one carbon less','azo dyes','CH3CO–','potassium salt'],
'Three of these reactions make amines (iii, v and vii). The other four are reactions of amines or of diazonium salts.',aimg=[P('N07as'),P('N07bs')])

b.W('9.8',DS,'hard',5,'Write the steps for these changes:\n(i) nitrobenzene to benzoic acid\n(ii) benzene to m-bromophenol\n(iii) benzoic acid to aniline\n(iv) aniline to 2,4,6-tribromofluorobenzene\n(v) benzyl chloride to 2-phenylethanamine\n(vi) chlorobenzene to p-chloroaniline\n(vii) aniline to p-bromoaniline\n(viii) benzamide to toluene\n(ix) aniline to benzyl alcohol',
'''Here "diazotise" means: treat with NaNO2 + HCl at 273–278 K.
(i) C6H5NO2 → C6H5NH2 (Sn + HCl)
C6H5NH2 → C6H5N2Cl (diazotise)
C6H5N2Cl → C6H5CN (CuCN + KCN)
C6H5CN → C6H5COOH (H2O + H^+, heat)
(ii) C6H6 → C6H5NO2 (conc. HNO3 + conc. H2SO4)
C6H5NO2 → m-bromonitrobenzene (Br2 + FeBr3)
m-Bromonitrobenzene → m-bromoaniline (Sn + HCl)
m-Bromoaniline → its diazonium salt (diazotise) → m-bromophenol (warm with water)
(iii) C6H5COOH → C6H5CONH2 (NH3, heat)
C6H5CONH2 → C6H5NH2 (Br2 + KOH)
(iv) C6H5NH2 → 2,4,6-tribromoaniline (bromine water)
2,4,6-Tribromoaniline → its diazonium chloride (diazotise) → its fluoroborate (HBF4)
Heat the fluoroborate → 2,4,6-tribromofluorobenzene + N2 + BF3
(v) C6H5CH2Cl → C6H5CH2CN (ethanolic NaCN)
C6H5CH2CN → C6H5CH2CH2NH2 (H2 with Ni)
(vi) C6H5Cl → p-chloronitrobenzene (conc. HNO3 + conc. H2SO4; separate from the ortho product)
p-Chloronitrobenzene → p-chloroaniline (Sn + HCl)
(vii) C6H5NH2 → C6H5NHCOCH3 (acetic anhydride + pyridine)
C6H5NHCOCH3 → p-bromoacetanilide (Br2 in CH3COOH)
p-Bromoacetanilide → p-bromoaniline (hydrolysis with H^+ or OH^-)
(viii) C6H5CONH2 → C6H5NH2 (Br2 + KOH)
C6H5NH2 → C6H5N2Cl (diazotise)
C6H5N2Cl → C6H6 (H3PO2 + H2O)
C6H6 → C6H5CH3 (CH3Cl + anhydrous AlCl3)
(ix) C6H5NH2 → C6H5N2Cl (diazotise)
C6H5N2Cl → C6H5CN (CuCN + KCN)
C6H5CN → C6H5COOH (H2O + H^+, heat)
C6H5COOH → C6H5CH2OH (LiAlH4, then H2O)''',
['CuCN','m-bromonitrobenzene','HBF4','C6H5CH2CN','p-chloronitrobenzene','p-bromoacetanilide / C6H5NHCOCH3'],
'In (ii), brominate while –NO2 is on the ring, because it directs meta. In (vii), protect –NH2 as –NHCOCH3 first; otherwise bromine water puts three Br atoms on the ring.',aimg=[P('N08as'),P('N08bs')])

b.W('9.9',RA,'hard',5,'The picture shows six reaction schemes, (i) to (vi). Find A, B and C in each scheme and write their structures.',
'''(i) A: CH3CH2CN (CN^- replaces I)
B: CH3CH2CONH2 (partial hydrolysis stops at the amide)
C: CH3CH2NH2 (Hofmann reaction, one carbon less)
(ii) A: C6H5CN (Sandmeyer reaction)
B: C6H5COOH (complete hydrolysis)
C: C6H5CONH2 (amide)
(iii) A: CH3CH2CN
B: CH3CH2CH2NH2 (reduction)
C: CH3CH2CH2OH (HNO2 changes –NH2 to –OH, and N2 is given off)
(iv) A: C6H5NH2 (reduction)
B: C6H5N2^+Cl^- (diazotisation)
C: C6H5OH (hydrolysis)
(v) A: CH3CONH2
B: CH3NH2 (Hofmann reaction)
C: CH3OH
(vi) A: C6H5NH2
B: C6H5N2^+Cl^-
C: p-HO–C6H4–N=N–C6H5, p-hydroxyazobenzene, an orange dye (coupling)''',
['CH3CH2CONH2','C6H5COOH','CH3CH2CH2OH','C6H5N2^+Cl^-','CH3OH','p-hydroxyazobenzene / p-HO–C6H4–N=N–C6H5'],
'Partial hydrolysis of a nitrile stops at the amide; complete hydrolysis gives the acid. In (iii), a real experiment also gives much propan-2-ol, because the carbocation rearranges.',img=P('N09'),aimg=P('N09s'))

b.W('9.10',PA,'medium',3,'Compound A is aromatic. When it is heated with aqueous ammonia it gives B. When B is heated with Br2 and KOH it gives C, whose molecular formula is C6H7N. Find A, B and C, and write their structures and IUPAC names.',
'''Work backwards from C.
C6H7N is C6H5NH2, so C is aniline (benzenamine).
Br2 + KOH is the Hofmann bromamide reaction. It changes an amide into an amine with one carbon less. So B is the amide C6H5CONH2, benzamide.
An acid heated with ammonia gives an amide. So A is C6H5COOH, benzoic acid.
Reactions:
C6H5COOH + NH3 → C6H5CONH2 + H2O (heat)
C6H5CONH2 + Br2 + 4KOH → C6H5NH2 + K2CO3 + 2KBr + 2H2O''',
['A is C6H5COOH / benzoic acid','B is the amide C6H5CONH2 / benzamide','C is aniline / benzenamine','Hofmann bromamide reaction / Hofmann'],
'Br2 with KOH always points to an amide. The systematic names benzenecarboxylic acid (A) and benzenecarboxamide (B) are also correct.',aimg=P('N10s'))

b.W('9.11',DS,'medium',5,'Predict the products and complete these reactions:\n(i) C6H5NH2 + CHCl3 + alcoholic KOH →\n(ii) C6H5N2Cl + H3PO2 + H2O →\n(iii) C6H5NH2 + conc. H2SO4 →\n(iv) C6H5N2Cl + C2H5OH →\n(v) C6H5NH2 + Br2 (aq) →\n(vi) C6H5NH2 + (CH3CO)2O →\n(vii) C6H5N2Cl is treated with HBF4, and the product is heated with NaNO2 and Cu →',
'''(i) C6H5NH2 + CHCl3 + 3KOH → C6H5NC + 3KCl + 3H2O
Product: phenyl isocyanide
(ii) C6H5N2Cl + H3PO2 + H2O → C6H6 + N2 + H3PO3 + HCl
Product: benzene
(iii) C6H5NH2 + H2SO4 → C6H5NH3^+HSO4^- (anilinium hydrogensulphate)
On heating at 453–473 K it gives p-H2N–C6H4–SO3H, sulphanilic acid.
(iv) C6H5N2Cl + C2H5OH → C6H6 + N2 + CH3CHO + HCl
Products: benzene and ethanal
(v) C6H5NH2 + 3Br2 → C6H2Br3NH2 + 3HBr
Product: 2,4,6-tribromoaniline, a white precipitate
(vi) C6H5NH2 + (CH3CO)2O → C6H5NHCOCH3 + CH3COOH
Product: acetanilide (N-phenylethanamide)
(vii) C6H5N2Cl + HBF4 → C6H5N2^+BF4^- + HCl
C6H5N2^+BF4^- + NaNO2 → C6H5NO2 + N2 + NaBF4 (Cu, heat)
Product: nitrobenzene''',
['C6H5NC / phenyl isocyanide','benzene / C6H6','sulphanilic acid','CH3CHO / ethanal','2,4,6-tribromoaniline','C6H5NO2 / nitrobenzene'],
'In (ii) and (iv) the diazonium group is replaced by H. H3PO2 is oxidised to H3PO3, and ethanol is oxidised to ethanal.',aimg=P('N11s'))

b.W('9.12',PA,'easy',2,'The Gabriel phthalimide synthesis cannot be used for making aromatic primary amines. Why?',
'''In this method the phthalimide anion acts as a nucleophile and replaces X in a halide by an SN2 reaction.
For an aromatic amine, the halide would have to be an aryl halide.
Aryl halides do not give this substitution easily. The C–X bond has partial double bond character because of resonance, and the ring blocks attack from the back.
So N-arylphthalimide does not form, and no aromatic amine is obtained.''',
['phthalimide anion','nucleophile','aryl halide','partial double bond'],
'Benzylamine, C6H5CH2NH2, can be made by this method, because in benzyl chloride the Cl is on a CH2 carbon and not on the ring.',aimg=P('N12s'))

b.W('9.13',DS,'easy',3,'How do primary amines react with nitrous acid when they are (i) aromatic and (ii) aliphatic? Write the reactions.',
'''Nitrous acid is made in the reaction mixture from NaNO2 and HCl.
(i) Aromatic 1° amine: at 273–278 K it forms a diazonium salt that stays in solution.
C6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O
Product: benzenediazonium chloride
(ii) Aliphatic 1° amine: the diazonium salt is unstable and breaks up at once. An alcohol and nitrogen gas form.
C2H5NH2 + NaNO2 + 2HCl → [C2H5N2^+Cl^-] + NaCl + 2H2O
[C2H5N2^+Cl^-] + H2O → C2H5OH + N2 + HCl''',
['273–278 K','C6H5N2^+Cl^- / benzenediazonium chloride','unstable','C2H5OH / alcohol','nitrogen gas / N2'],
'Above about 283 K the aromatic salt also reacts with water and gives phenol and N2, so the solution must be kept cold.',aimg=P('N13s'))

b.W('9.14',BA,'medium',5,'Suggest a reason for each fact:\n(i) An amine is a weaker acid than an alcohol of similar molecular mass.\n(ii) A primary amine boils at a higher temperature than its tertiary isomer.\n(iii) Aliphatic amines are stronger bases than aromatic amines.',
'''(i) Loss of H^+ from an amine gives R–NH^-, and from an alcohol gives R–O^-.
R–NH2 → R–NH^- + H^+
R–OH → R–O^- + H^+
O is more electronegative than N, so it holds the negative charge better. R–O^- is more stable, so the alcohol loses H^+ more easily.
(ii) A primary amine has two H atoms on N, so its molecules join through intermolecular hydrogen bonds. A tertiary amine has no H on N, so its molecules cannot form hydrogen bonds with each other. More energy is needed to separate the molecules of the primary amine.
(iii) In an aliphatic amine the alkyl group pushes electrons to N (+I effect), so the lone pair is easily given to H^+. In an aromatic amine the lone pair is shared with the ring by resonance, so it is less available.''',
['more electronegative','R–O^- is more stable','intermolecular hydrogen bonds','no H on N','+I effect','resonance'],
'Data support (ii): butan-1-amine boils at 350.8 K, but its isomer N,N-dimethylethanamine boils at only 310.5 K.',aimg=P('N14s'))
