import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-5','ncert')
WE,NO,IS,VB,CF,CA,AP=range(7)
S=dict(g='solved'); I=dict(g='intext'); P=lambda x:dict(aimg=['c12-5-'+i for i in x.split()])

# ---------- Solved examples ----------
b.W('5.1',WE,'medium',5,'''One mole of each compound below was dissolved in water and treated with excess AgNO3 solution. The moles of AgCl formed are given.
(i) PdCl2.4NH3: 2 mol
(ii) NiCl2.6H2O: 2 mol
(iii) PtCl4.2HCl: 0 mol
(iv) CoCl3.4NH3: 1 mol
(v) PtCl2.2NH3: 0 mol
Find the secondary valence of the metal in each compound.''',
'''Only the Cl^- ions outside the coordination sphere give AgCl. Every Cl^- that does not precipitate is bonded directly to the metal.
Secondary valence = number of groups bonded directly to the metal
(i) 2 Cl^- are outside, so the complex is [Pd(NH3)4]Cl2. Secondary valence = 4
(ii) 2 Cl^- are outside, so the complex is [Ni(H2O)6]Cl2. Secondary valence = 6
(iii) No Cl^- is outside: 4 Cl from PtCl4 and 2 Cl from 2HCl are all bonded to Pt. The complex is H2[PtCl6]. Secondary valence = 6
(iv) 1 Cl^- is outside, so 2 Cl and 4 NH3 are inside: [Co(NH3)4Cl2]Cl. Secondary valence = 6
(v) No Cl^- is outside: [Pt(NH3)2Cl2]. Secondary valence = 4''',
['[Pd(NH3)4]Cl2','[Ni(H2O)6]Cl2','H2[PtCl6] / PtCl6','[Co(NH3)4Cl2]Cl','[Pt(NH3)2Cl2]'],
'Moles of AgCl = number of Cl^- ions outside the square bracket. Put all the other groups inside the bracket and count them.',**S)

b.W('5.2',NO,'easy',5,'''Convert each name into a formula.
(a) tetraammineaquachloridocobalt(III) chloride
(b) potassium tetrahydroxidozincate(II)
(c) potassium trioxalatoaluminate(III)
(d) dichloridobis(ethane-1,2-diamine)cobalt(III) ion
(e) tetracarbonylnickel(0)''',
'''Charge on the complex = oxidation number of the metal + sum of the ligand charges
(a) Co is +3, one Cl is –1, NH3 and H2O are neutral. Charge = +3 – 1 = +2, so 2 Cl^- are needed outside: [Co(NH3)4(H2O)Cl]Cl2
(b) Zn is +2, four OH^- give –4. Charge = –2, so 2 K^+ are needed: K2[Zn(OH)4]
(c) Al is +3, three C2O4^2- give –6. Charge = –3, so 3 K^+ are needed: K3[Al(C2O4)3]
(d) Co is +3, two Cl^- give –2, en (ethane-1,2-diamine) is neutral. Charge = +1: [CoCl2(en)2]^+
(e) Ni is 0 and CO is neutral, so there is no charge: [Ni(CO)4]''',
['[Co(NH3)4(H2O)Cl]Cl2','K2[Zn(OH)4]','K3[Al(C2O4)3]','[CoCl2(en)2]^+','[Ni(CO)4]'],
'First find the charge on the complex ion. Then add just enough counter ions to make the compound neutral.',**S)

b.W('5.3',NO,'medium',5,'''Give the IUPAC name of each compound. Take each ligand as bonded through the atom that is written first in its formula.
(a) [Pt(NH3)2Cl(NO2)]
(b) K3[Cr(C2O4)3]
(c) [CoCl2(en)2]Cl
(d) [Co(NH3)5(CO3)]Cl
(e) Hg[Co(SCN)4]''',
'''Name the cation first. Inside the complex, name the ligands in alphabetical order, then the metal with its oxidation number. If the complex is an anion, the metal name ends in "ate".
(a) Pt: x – 1 – 1 = 0, x = +2. The name is diamminechloridonitrito-N-platinum(II)
(b) Cr: x – 6 = –3, x = +3. The name is potassium trioxalatochromate(III)
(c) Co: x – 2 = +1, x = +3. The name is dichloridobis(ethane-1,2-diamine)cobalt(III) chloride
(d) CO3^2- is a ligand. Co: x – 2 = +1, x = +3. The name is pentaamminecarbonatocobalt(III) chloride
(e) The cation is Hg^2+, so the anion is [Co(SCN)4]^2-. Co: x – 4 = –2, x = +2. The name is mercury(II) tetrathiocyanato-S-cobaltate(II)''',
['diamminechloridonitrito-N-platinum(II)','potassium trioxalatochromate(III)','dichloridobis(ethane-1,2-diamine)cobalt(III) chloride','pentaamminecarbonatocobalt(III) chloride','mercury(II) tetrathiocyanato-S-cobaltate(II)'],
'Some copies of the book print mercury(I) and cobaltate(III) in (e). That cannot be right, because mercury(I) exists as Hg2^2+; the compound has Hg^2+ and Co^2+. In the real crystal the N end of SCN^- is on cobalt, so you may also see the name with -N-.',**S)

b.W('5.4',IS,'easy',2,'A tetrahedral complex has two kinds of unidentate ligands on the metal ion, for example MA2B2. It never shows cis and trans forms. Why?',
'''cis and trans forms need two different relative positions: neighbouring (90°) and opposite (180°).
In a tetrahedron, all four positions are equivalent. Every ligand is next to the other three, and every bond angle is 109.5°.
So the two A ligands have the same relative position in every arrangement.
Only one arrangement is possible, and there is no geometrical isomerism.''',
['all four positions are equivalent / every ligand is next to the other three / same relative position','109.5° / 109.5','only one arrangement / one arrangement is possible'],
'A square planar MA2B2 complex has both 90° and 180° positions, so it does show cis and trans forms.',**P('S04s'),**S)

b.W('5.5',IS,'easy',2,'The ion [Fe(NH3)2(CN)4]^- exists in two geometrical forms. Draw and name both.',
'''The ion is octahedral and is of the type MA2B4. The two NH3 ligands can be placed in two ways.
cis isomer: the two NH3 ligands are at neighbouring corners, 90° apart.
trans isomer: the two NH3 ligands are at opposite corners, 180° apart.
The four CN^- ligands take the other positions.''',
['cis isomer / cis','trans isomer / trans','90°','180°'],
'Fix the ligand that is present in the smaller number (here NH3). Its two possible positions give the two isomers.',**P('S05s'),**S)

b.W('5.6',IS,'medium',2,'One form of [CrCl2(ox)2]^3- is optically active and the other is not (ox = oxalate ion). Is the chiral one the cis form or the trans form? Give the reason.',
'''Draw each form and look for a plane of symmetry.
trans form: the two Cl are opposite each other and the two ox rings lie in one plane. The ion has planes of symmetry, so its mirror image is the same as itself. It is not chiral.
cis form: the two Cl are next to each other. The ion has no plane of symmetry, so it cannot be superimposed on its mirror image. It is chiral.
Answer: cis-[CrCl2(ox)2]^3- is the optically active one.''',
['plane of symmetry / planes of symmetry','cannot be superimposed on its mirror image / not superimposable / non-superimposable','cis-[CrCl2(ox)2]^3- / cis'],
'For M(AA)2X2 octahedral complexes, only the cis form is chiral. The trans form is always inactive.',**P('S06s'),**S)

b.W('5.7',VB,'easy',2,'[MnBr4]^2- has a spin-only magnetic moment of 5.9 BM. Use this value to decide the shape of the ion.',
'''Mn^2+ is 3d^5 and its coordination number is 4. The ion can be tetrahedral (sp3) or square planar (dsp2).
μ = √(n(n + 2)) BM, where n is the number of unpaired electrons.
For n = 5, μ = √35 = 5.92 BM. This matches the given value, so there are five unpaired electrons.
All five 3d orbitals are then half filled, and no 3d orbital is empty for dsp2 hybridisation.
So Mn^2+ uses sp3 hybrid orbitals and [MnBr4]^2- is tetrahedral.''',
['five unpaired electrons / n = 5 / 5 unpaired','sp3','tetrahedral'],
'A square planar shape needs one empty inner d orbital. With five unpaired d electrons there is none.',**S)

# ---------- Intext questions ----------
b.W('5.1',NO,'easy',3,'''Write the formula of each of these.
(i) tetraamminediaquacobalt(III) chloride
(ii) potassium tetracyanidonickelate(II)
(iii) tris(ethane-1,2-diamine)chromium(III) chloride
(iv) amminebromidochloridonitrito-N-platinate(II) ion
(v) dichloridobis(ethane-1,2-diamine)platinum(IV) nitrate
(vi) iron(III) hexacyanidoferrate(II)''',
'''(en = ethane-1,2-diamine, a neutral ligand)
(i) Charge on the complex = +3 + 0 = +3. Formula: [Co(NH3)4(H2O)2]Cl3
(ii) Charge = +2 – 4 = –2. Formula: K2[Ni(CN)4]
(iii) Charge = +3 + 0 = +3. Formula: [Cr(en)3]Cl3
(iv) Charge = +2 – 1 – 1 – 1 = –1. Formula: [Pt(NH3)BrCl(NO2)]^-
(v) Charge = +4 – 2 = +2. Formula: [PtCl2(en)2](NO3)2
(vi) The cation is Fe^3+. Charge on the anion = +2 – 6 = –4. To balance, take 4 Fe^3+ and 3 anions. Formula: Fe4[Fe(CN)6]3''',
['[Co(NH3)4(H2O)2]Cl3','K2[Ni(CN)4]','[Cr(en)3]Cl3','[Pt(NH3)BrCl(NO2)]^-','[PtCl2(en)2](NO3)2','Fe4[Fe(CN)6]3'],
'The number of counter ions is never told in the name. You must work it out from the charge on the complex.',**I)

b.W('5.2',NO,'easy',3,'''Name these coordination compounds by the IUPAC system.
(i) [Co(NH3)6]Cl3
(ii) [Co(NH3)5Cl]Cl2
(iii) K3[Fe(CN)6]
(iv) K3[Fe(C2O4)3]
(v) K2[PdCl4]
(vi) [Pt(NH3)2Cl(NH2CH3)]Cl''',
'''First find the oxidation number x of each metal.
(i) x = +3. Name: hexaamminecobalt(III) chloride
(ii) x – 1 = +2, x = +3. Name: pentaamminechloridocobalt(III) chloride
(iii) x – 6 = –3, x = +3. Name: potassium hexacyanidoferrate(III)
(iv) x – 6 = –3, x = +3. Name: potassium trioxalatoferrate(III)
(v) x – 4 = –2, x = +2. Name: potassium tetrachloridopalladate(II)
(vi) x – 1 = +1, x = +2. Name: diamminechlorido(methanamine)platinum(II) chloride''',
['hexaamminecobalt(III) chloride','pentaamminechloridocobalt(III) chloride','potassium hexacyanidoferrate(III)','potassium trioxalatoferrate(III)','potassium tetrachloridopalladate(II)','diamminechlorido(methanamine)platinum(II) chloride'],
'NH3 as a ligand is "ammine" with double m. An organic amine such as CH3NH2 keeps its own name, methanamine, in brackets.',**I)

b.W('5.3',IS,'hard',5,'''Which types of isomerism does each complex show? Draw the isomers.
(i) K[Cr(H2O)2(C2O4)2]
(ii) [Co(en)3]Cl3
(iii) [Co(NH3)5(NO2)](NO3)2
(iv) [Pt(NH3)(H2O)Cl2]''',
'''(i) Geometrical isomerism: the two H2O ligands can be cis or trans.
Optical isomerism: the cis form is chiral and exists as d and l forms. The trans form is inactive.
Total: 3 stereoisomers
(ii) Optical isomerism only. [Co(en)3]^3+ has no plane of symmetry, so it exists as d and l forms.
(iii) Linkage isomerism: NO2^- can bond through N (nitrito-N) or through O (nitrito-O).
Ionisation isomerism: a nitrate ion can change places with the NO2^- ligand. The isomer is [Co(NH3)5(NO3)](NO2)(NO3).
There is no geometrical isomerism here, because the complex is of the type MA5B.
(iv) Geometrical isomerism: the complex is square planar and the two Cl can be cis or trans.''',
['cis or trans / cis and trans','Optical isomerism / d and l forms','Linkage isomerism / linkage','Ionisation isomerism / ionisation','square planar'],
'Some copies of the book speak of 10 isomers and of geometrical isomers for (iii). With five NH3 and one other ligand all six corners are equivalent, so there is only one way to place the sixth ligand.',**P('T03as T03bs'),**I)

b.W('5.4',IS,'medium',3,'[Co(NH3)5Cl]SO4 and [Co(NH3)5(SO4)]Cl have the same composition. What chemical tests prove that they are ionisation isomers?',
'''Ionisation isomers give different ions in water, so test the solutions for SO4^2- and Cl^-.
In water:
[Co(NH3)5Cl]SO4 → [Co(NH3)5Cl]^2+ + SO4^2-
[Co(NH3)5(SO4)]Cl → [Co(NH3)5(SO4)]^+ + Cl^-
Test with BaCl2 solution:
[Co(NH3)5Cl]SO4 gives a white precipitate of BaSO4: Ba^2+ + SO4^2- → BaSO4
[Co(NH3)5(SO4)]Cl gives no precipitate, because its sulphate is bonded to cobalt.
Test with AgNO3 solution:
[Co(NH3)5(SO4)]Cl gives a white precipitate of AgCl: Ag^+ + Cl^- → AgCl
[Co(NH3)5Cl]SO4 gives no AgCl, because its chloride is bonded to cobalt.
The free ions are different, so the two are ionisation isomers.''',
['different ions','BaCl2 / Ba^2+','BaSO4','AgNO3 / Ag^+','AgCl'],
'Only an ion outside the square bracket gives its usual test. A bonded ligand does not.',**I)

b.W('5.5',VB,'medium',3,'[Ni(CN)4]^2- is square planar and diamagnetic. [NiCl4]^2- is tetrahedral and paramagnetic. Use valence bond theory to explain the difference.',
'''In both ions nickel is Ni^2+ with the configuration 3d^8. A free Ni^2+ ion has two unpaired electrons.
[Ni(CN)4]^2-: CN^- is a strong field ligand. It makes the two unpaired 3d electrons pair up, so one 3d orbital becomes empty.
This 3d orbital mixes with 4s and two 4p orbitals: dsp2 hybridisation, square planar shape. No unpaired electron is left, so the ion is diamagnetic.
[NiCl4]^2-: Cl^- is a weak field ligand and cannot pair the 3d electrons.
The 4s and three 4p orbitals mix: sp3 hybridisation, tetrahedral shape. Two unpaired electrons remain, so the ion is paramagnetic.''',
['3d^8','dsp2','sp3','No unpaired electron','Two unpaired electrons'],
'The metal ion is the same. The strength of the ligand decides if the 3d electrons pair up, and this decides both the shape and the magnetism.',**P('T05s'),**I)

b.W('5.6',VB,'medium',3,'[NiCl4]^2- and [Ni(CO)4] are both tetrahedral, but only [NiCl4]^2- is paramagnetic. Explain.',
'''[NiCl4]^2-: nickel is in the +2 state, 3d^8. Cl^- is a weak field ligand and does not pair the 3d electrons.
Two unpaired electrons remain, so the ion is paramagnetic.
[Ni(CO)4]: nickel is in the zero oxidation state, 3d^8 4s^2. CO is a strong field ligand. It pushes the two 4s electrons into the 3d orbitals and all of them pair up, giving 3d^10.
No unpaired electron is left, so [Ni(CO)4] is diamagnetic.
In both, the empty 4s and 4p orbitals form four sp3 hybrid orbitals, so both are tetrahedral.''',
['3d^8','Two unpaired electrons','zero oxidation state / zero','3d^10','sp3'],
'Always find the oxidation state first. Nickel is +2 in one and 0 in the other, so the d electron counts are different.',**P('T06s'),**I)

b.W('5.7',VB,'medium',3,'[Fe(H2O)6]^3+ is strongly paramagnetic but [Fe(CN)6]^3- is only weakly paramagnetic. Give the reason.',
'''Both ions contain Fe^3+, which is 3d^5.
[Fe(H2O)6]^3+: H2O is a weak field ligand, so the 3d electrons do not pair. The hybridisation is sp3d2 (outer orbital complex).
There are five unpaired electrons: μ = √35 = 5.92 BM, strongly paramagnetic.
[Fe(CN)6]^3-: CN^- is a strong field ligand, so the 3d electrons pair up as far as possible. The hybridisation is d2sp3 (inner orbital complex).
There is one unpaired electron: μ = √3 = 1.73 BM, weakly paramagnetic.''',
['3d^5','sp3d2','five unpaired electrons','d2sp3','one unpaired electron'],
'Five electrons can never all be paired. That is why [Fe(CN)6]^3- still keeps one unpaired electron.',**P('T07s'),**I)

b.W('5.8',VB,'medium',3,'Both [Co(NH3)6]^3+ and [Ni(NH3)6]^2+ have six NH3 ligands. The first is an inner orbital complex and the second is an outer orbital complex. Why?',
'''An octahedral complex needs two empty d orbitals for hybridisation.
[Co(NH3)6]^3+: Co^3+ is 3d^6. NH3 makes the six electrons pair up in three 3d orbitals. Two 3d orbitals become empty.
The hybridisation is d2sp3 with inner 3d orbitals, so it is an inner orbital complex.
[Ni(NH3)6]^2+: Ni^2+ is 3d^8. Eight electrons need at least four 3d orbitals, even after pairing. Only one 3d orbital can become empty, not two.
So Ni^2+ uses the outer 4d orbitals. The hybridisation is sp3d2, so it is an outer orbital complex.''',
['3d^6','two 3d orbitals become empty / Two 3d orbitals','d2sp3','3d^8','sp3d2'],
'Count the orbitals: 3d^8 can never leave two empty 3d orbitals. So six-coordinate Ni^2+ complexes are always outer orbital complexes.',**P('T08s'),**I)

b.W('5.9',VB,'easy',2,'The ion [Pt(CN)4]^2- is square planar. How many unpaired electrons does it have? (Atomic number of Pt = 78)',
'''Pt is in the +2 oxidation state: x – 4 = –2, x = +2. Pt^2+ is 5d^8.
A square planar shape needs dsp2 hybridisation, so one 5d orbital must be empty.
The eight 5d electrons therefore pair up in the other four 5d orbitals.
Number of unpaired electrons = 0. The ion is diamagnetic.''',
['5d^8','dsp2','unpaired electrons = 0 / no unpaired / zero unpaired'],
'For a d^8 ion, square planar means diamagnetic and tetrahedral means two unpaired electrons.',**P('T09s'),**I)

b.W('5.10',CF,'medium',3,'[Mn(H2O)6]^2+ has five unpaired electrons, but [Mn(CN)6]^4- has only one. Explain this with crystal field theory.',
'''In both ions manganese is Mn^2+, 3d^5. In an octahedral field the d orbitals split into t_2g (lower) and e_g (higher). The gap is Δ_o.
[Mn(H2O)6]^2+: H2O is a weak field ligand, so Δ_o is smaller than the pairing energy P. The electrons spread out over all five orbitals: t_2g^3 e_g^2.
Number of unpaired electrons = 5 (high spin)
[Mn(CN)6]^4-: CN^- is a strong field ligand, so Δ_o is larger than P. All five electrons stay in the lower level: t_2g^5 e_g^0.
Number of unpaired electrons = 1 (low spin)''',
['weak field ligand / weak field','t_2g^3 e_g^2','strong field ligand / strong field','t_2g^5 e_g^0 / t_2g^5','pairing energy'],
'Compare Δ_o with P. If Δ_o < P, electrons go up to e_g; if Δ_o > P, they pair in t_2g.',**P('T10s'),**I)

# ---------- Exercises ----------
b.W('5.1',WE,'easy',4,"State the main postulates of Werner's theory and use them to explain the bonding in a coordination compound.",
'''1. A metal shows two types of valence: primary valence and secondary valence.
2. The primary valence is ionisable. It is satisfied by negative ions and is equal to the oxidation number of the metal.
3. The secondary valence is non-ionisable. It is satisfied by neutral molecules or negative ions and is equal to the coordination number, which is fixed for a metal.
4. The groups held by secondary valences are arranged in space in a definite way. This gives the complex its shape, for example octahedral for 6 and tetrahedral or square planar for 4.
Example: [Co(NH3)6]Cl3
Primary valence = 3, satisfied by three Cl^- ions. They are free in solution and give 3 mol of AgCl.
Secondary valence = 6, satisfied by six NH3 molecules placed at the corners of an octahedron.''',
['primary valence is ionisable / ionisable','oxidation number','non-ionisable / non ionisable','coordination number','arranged in space / definite way'],
'Primary valence = oxidation number. Secondary valence = coordination number.')

b.W('5.2',WE,'medium',3,'A solution made from FeSO4 and (NH4)2SO4 in the molar ratio 1:1 answers the test for Fe^2+. A solution made from CuSO4 and aqueous ammonia in the molar ratio 1:4 does not answer the test for Cu^2+. Why?',
'''FeSO4 and (NH4)2SO4 (1:1) form a double salt, Mohr's salt: FeSO4.(NH4)2SO4.6H2O.
A double salt breaks up completely into its simple ions in water. It gives Fe^2+, NH4^+ and SO4^2-, so the test for Fe^2+ works.
CuSO4 and NH3 (1:4) form a complex: CuSO4 + 4NH3 → [Cu(NH3)4]SO4
In water it gives [Cu(NH3)4]^2+ and SO4^2-. The complex ion is stable and does not break up into Cu^2+ and NH3.
There are almost no free Cu^2+ ions, so the test for Cu^2+ fails.''',
["double salt","Mohr's salt / FeSO4.(NH4)2SO4.6H2O",'[Cu(NH3)4]SO4 / [Cu(NH3)4]^2+','does not break up / complex ion is stable / stable'],
'A double salt loses its identity in solution; a complex keeps it.')

b.W('5.3',WE,'easy',5,'''Explain each term and give two examples of each.
(a) coordination entity
(b) ligand
(c) coordination number
(d) coordination polyhedron
(e) homoleptic complex
(f) heteroleptic complex''',
'''(a) Coordination entity: a central metal atom or ion with a fixed number of ions or molecules bonded to it. Examples: [Co(NH3)6]^3+, [Ni(CO)4]
(b) Ligand: an ion or molecule that is bonded to the metal by giving an electron pair. Examples: NH3, Cl^-
(c) Coordination number: the number of ligand donor atoms bonded directly to the metal. Examples: 6 in [Co(NH3)6]^3+, 4 in [PtCl4]^2-
(d) Coordination polyhedron: the shape made by the ligand atoms around the metal. Examples: [Co(NH3)6]^3+ is octahedral, [Ni(CO)4] is tetrahedral
(e) Homoleptic: the metal is bonded to only one kind of ligand. Examples: [Co(NH3)6]^3+, [Fe(CN)6]^4-
(f) Heteroleptic: the metal is bonded to more than one kind of ligand. Examples: [Co(NH3)4Cl2]^+, [Pt(NH3)2Cl2]''',
['central metal atom or ion / central metal','electron pair','donor atoms','octahedral / tetrahedral / shape','only one kind of ligand / one kind','more than one kind'],
'For the coordination number count donor atoms, not ligands. In [Co(en)3]^3+ there are 3 ligands but the coordination number is 6.',**P('N03s'))

b.W('5.4',WE,'easy',3,'What are unidentate, didentate and ambidentate ligands? Give two examples of each type.',
'''Unidentate ligand: it bonds to the metal through one donor atom. Examples: NH3, Cl^-
Didentate ligand: it bonds to the same metal through two donor atoms at the same time and forms a ring. Examples: ethane-1,2-diamine (H2NCH2CH2NH2, two N atoms), oxalate ion (C2O4^2-, two O atoms)
Ambidentate ligand: it has two different donor atoms, but uses only one of them at a time. Examples: NO2^- (through N or O), SCN^- (through S or N)''',
['one donor atom','two donor atoms','oxalate / C2O4^2- / ethane-1,2-diamine','two different donor atoms / one of them at a time','NO2^- / SCN^-'],
'A didentate ligand uses two donor atoms together. An ambidentate ligand has a choice of two but uses one.')

b.W('5.5',WE,'easy',5,'''Find the oxidation number of the metal in each of these.
(i) [Co(H2O)(CN)(en)2]^2+
(ii) [CoBr2(en)2]^+
(iii) [PtCl4]^2-
(iv) K3[Fe(CN)6]
(v) [Cr(NH3)3Cl3]''',
'''Let the oxidation number be x. H2O, NH3 and en are neutral. CN^-, Br^- and Cl^- are –1 each.
(i) x + 0 – 1 + 0 = +2, so Co = +3
(ii) x – 2 + 0 = +1, so Co = +3
(iii) x – 4 = –2, so Pt = +2
(iv) Three K^+ outside mean the complex ion is [Fe(CN)6]^3-. x – 6 = –3, so Fe = +3
(v) x + 0 – 3 = 0, so Cr = +3''',
['x + 0 – 1 + 0 = +2','x – 2 + 0 = +1','Pt = +2','Fe = +3','Cr = +3'],
'Sum of the oxidation number and the ligand charges = charge on the complex. Neutral ligands count as zero.')

b.W('5.6',NO,'easy',5,'''Write formulas for these coordination entities and compounds.
(i) tetrahydroxidozincate(II) ion
(ii) potassium tetrachloridopalladate(II)
(iii) diamminedichloridoplatinum(II)
(iv) potassium tetracyanidonickelate(II)
(v) pentaamminenitrito-O-cobalt(III) ion
(vi) hexaamminecobalt(III) sulphate
(vii) potassium trioxalatochromate(III)
(viii) hexaammineplatinum(IV) ion
(ix) tetrabromidocuprate(II) ion
(x) pentaamminenitrito-N-cobalt(III) ion''',
'''Charge on the complex = oxidation number of the metal + sum of the ligand charges
(i) +2 – 4 = –2: [Zn(OH)4]^2-
(ii) +2 – 4 = –2: K2[PdCl4]
(iii) +2 – 2 = 0: [Pt(NH3)2Cl2]
(iv) +2 – 4 = –2: K2[Ni(CN)4]
(v) +3 – 1 = +2, bonded through O: [Co(NH3)5(ONO)]^2+
(vi) charge +3, balanced by SO4^2-: [Co(NH3)6]2(SO4)3
(vii) +3 – 6 = –3: K3[Cr(C2O4)3]
(viii) charge +4: [Pt(NH3)6]^4+
(ix) +2 – 4 = –2: [CuBr4]^2-
(x) +3 – 1 = +2, bonded through N: [Co(NH3)5(NO2)]^2+''',
['[Zn(OH)4]^2-','[Co(NH3)5(ONO)]^2+','[Co(NH3)6]2(SO4)3','K3[Cr(C2O4)3]','[Pt(NH3)6]^4+','[Co(NH3)5(NO2)]^2+'],
'The ending "ate" tells you that the complex is an anion. Write ONO when O is the donor atom and NO2 when N is the donor atom.')

b.W('5.7',NO,'easy',5,'''Write the IUPAC name of each of these.
(i) [Co(NH3)6]Cl3
(ii) [Pt(NH3)2Cl(NH2CH3)]Cl
(iii) [Ti(H2O)6]^3+
(iv) [Co(NH3)4Cl(NO2)]Cl (NO2 is bonded through N)
(v) [Mn(H2O)6]^2+
(vi) [NiCl4]^2-
(vii) [Ni(NH3)6]Cl2
(viii) [Co(en)3]^3+
(ix) [Ni(CO)4]''',
'''(i) hexaamminecobalt(III) chloride
(ii) diamminechlorido(methanamine)platinum(II) chloride
(iii) hexaaquatitanium(III) ion
(iv) Co: x – 1 – 1 = +1, x = +3. The name is tetraamminechloridonitrito-N-cobalt(III) chloride
(v) hexaaquamanganese(II) ion
(vi) Ni: x – 4 = –2, x = +2. The name is tetrachloridonickelate(II) ion
(vii) hexaamminenickel(II) chloride
(viii) tris(ethane-1,2-diamine)cobalt(III) ion
(ix) tetracarbonylnickel(0)''',
['hexaaquatitanium(III)','tetraamminechloridonitrito-N-cobalt(III) chloride','hexaaquamanganese(II)','tetrachloridonickelate(II)','tris(ethane-1,2-diamine)cobalt(III)','tetracarbonylnickel(0)'],
'Use "tris" and not "tri" for en, because its name already contains "di". Only an anionic complex gets the ending "ate".')

b.W('5.8',IS,'medium',5,'Name the types of isomerism found in coordination compounds. Give one example of each type.',
'''A. Stereoisomerism (same bonds, different arrangement in space)
1. Geometrical isomerism: ligands are cis (neighbouring) or trans (opposite). Example: cis and trans [Pt(NH3)2Cl2]
2. Optical isomerism: the complex and its mirror image cannot be superimposed. Example: d and l forms of [Co(en)3]^3+
B. Structural isomerism (different bonds)
3. Linkage isomerism: an ambidentate ligand bonds through different atoms. Example: [Co(NH3)5(NO2)]Cl2 and [Co(NH3)5(ONO)]Cl2
4. Coordination isomerism: ligands are exchanged between the cationic and anionic complexes. Example: [Co(NH3)6][Cr(CN)6] and [Cr(NH3)6][Co(CN)6]
5. Ionisation isomerism: a ligand and a counter ion change places. Example: [Co(NH3)5(SO4)]Br and [Co(NH3)5Br]SO4
6. Solvate isomerism: a solvent molecule is a ligand in one isomer and is free in the crystal in the other. Example: [Cr(H2O)6]Cl3 and [Cr(H2O)5Cl]Cl2.H2O''',
['Geometrical isomerism','Optical isomerism','Linkage isomerism','Coordination isomerism','Ionisation isomerism','Solvate isomerism / hydrate isomerism'],
'Two types are stereoisomerism (geometrical, optical) and four are structural (linkage, coordination, ionisation, solvate).',**P('N08s'))

b.W('5.9',IS,'easy',2,'Find the number of geometrical isomers of (i) [Cr(C2O4)3]^3- and (ii) [Co(NH3)3Cl3].',
'''(i) [Cr(C2O4)3]^3- has three identical didentate ligands. They can be placed around Cr in only one geometrical way.
Number of geometrical isomers = nil (it has only optical isomers).
(ii) [Co(NH3)3Cl3] is of the type MA3B3. It has two geometrical isomers:
fac (facial): the three Cl are at the corners of one face of the octahedron.
mer (meridional): the three Cl are in one plane that passes through the metal.''',
['nil / no geometrical / only one geometrical','two geometrical isomers','fac / facial','mer / meridional'],
'MA3B3 gives fac and mer, not cis and trans. A complex with three identical symmetrical didentate ligands shows only optical isomerism.',**P('N09s'))

b.W('5.10',IS,'medium',3,'''Draw the pair of optical isomers for each ion.
(i) [Cr(C2O4)3]^3-
(ii) [PtCl2(en)2]^2+
(iii) [Cr(NH3)2Cl2(en)]^+''',
'''Draw one form that has no plane of symmetry, then draw its mirror image.
(i) [Cr(C2O4)3]^3-: the three oxalate rings are arranged like the blades of a propeller. The d and l forms are mirror images.
(ii) [PtCl2(en)2]^2+: only the cis form is optically active. Put the two Cl at neighbouring corners.
(iii) [Cr(NH3)2Cl2(en)]^+: the active form has the two Cl cis to each other and the two NH3 also cis to each other.
In each case the two drawings cannot be superimposed.''',
['mirror image / mirror images','only the cis form / cis form is optically active / cis','two NH3 also cis / NH3 also cis','cannot be superimposed'],
'If the two Cl or the two NH3 are trans, the ion has a plane of symmetry and is inactive.',**P('N10s'))

b.W('5.11',IS,'hard',5,'''Draw every geometrical and optical isomer of these ions.
(i) [CoCl2(en)2]^+
(ii) [Co(NH3)Cl(en)2]^2+
(iii) [Co(NH3)2Cl2(en)]^+''',
'''(i) [CoCl2(en)2]^+
trans form: the two Cl are opposite; optically inactive.
cis form: the two Cl are neighbours; it exists as d and l forms.
Total = 3 stereoisomers
(ii) [Co(NH3)Cl(en)2]^2+
trans form: NH3 and Cl are opposite; optically inactive.
cis form: NH3 and Cl are neighbours; it exists as d and l forms.
Total = 3 stereoisomers
(iii) [Co(NH3)2Cl2(en)]^+
Form 1: the two Cl are trans; optically inactive.
Form 2: the two NH3 are trans; optically inactive.
Form 3: the two Cl are cis and the two NH3 are cis; it exists as d and l forms.
Total = 4 stereoisomers''',
['d and l forms','optically inactive','Total = 3','two Cl are trans','two NH3 are trans','Total = 4'],
'In (iii) both Cl and both NH3 cannot be trans together, because en must hold two neighbouring corners.',**P('N11as N11bs'))

b.W('5.12',IS,'medium',3,'The complex [Pt(NH3)(Br)(Cl)(py)] is square planar (py = pyridine). List all its geometrical isomers. How many of them are optically active?',
'''The complex is of the type MABCD, with four different ligands.
Fix NH3 at one corner. The ligand opposite (trans) to it can be any one of the other three.
Isomer 1: NH3 trans to Cl
Isomer 2: NH3 trans to Br
Isomer 3: NH3 trans to py
So there are 3 geometrical isomers.
None of them is optically active. The metal and the four donor atoms lie in one plane, and this plane is a plane of symmetry.''',
['NH3 trans to Cl','NH3 trans to Br','NH3 trans to py','3 geometrical isomers / three','None of them is optically active / none','plane of symmetry'],
'For square planar MABCD, count the choices for the ligand opposite to one fixed ligand: there are three.',**P('N12s'))

b.W('5.13',CA,'medium',3,'Blue aqueous copper sulphate gives (i) a green precipitate when aqueous KF is added and (ii) a bright green solution when aqueous KCl is added. Explain both observations.',
'''Aqueous CuSO4 is blue because it contains the complex ion [Cu(H2O)4]^2+.
The H2O ligands are held weakly, so other ligands can replace them.
(i) With KF, F^- ions replace the water and [CuF4]^2- is formed. It is seen as a green precipitate.
[Cu(H2O)4]^2+ + 4F^- → [CuF4]^2- + 4H2O
(ii) With KCl, Cl^- ions replace the water and [CuCl4]^2- is formed. It gives a bright green solution.
[Cu(H2O)4]^2+ + 4Cl^- → [CuCl4]^2- + 4H2O''',
['[Cu(H2O)4]^2+','replace the water / replace','[CuF4]^2-','[CuCl4]^2-'],
'The metal ion stays the same. A change of ligand changes the splitting of the d orbitals, so the colour changes.')

b.W('5.14',CA,'medium',3,'Excess aqueous KCN is added to copper sulphate solution. Which complex ion forms? H2S gas is then passed through the solution, but no copper sulphide appears. Why?',
'''Cyanide ions replace the water ligands:
[Cu(H2O)4]^2+ + 4CN^- → [Cu(CN)4]^2- + 4H2O
The coordination entity formed is [Cu(CN)4]^2-, present as K2[Cu(CN)4].
CN^- is a strong ligand, so this complex is very stable. It gives almost no free Cu^2+ ions in solution.
CuS needs free Cu^2+ ions. The concentration is too low to reach the solubility product of CuS, so no precipitate forms.''',
['[Cu(CN)4]^2-','strong ligand','very stable / stable','no free Cu^2+ / free Cu^2+'],
'This is the usual board answer. In practice CN^- also reduces copper(II) to copper(I), and the final complex is [Cu(CN)4]^3-. The reason for no CuS is the same: almost no free copper ions.')

b.W('5.15',VB,'medium',4,'''Use valence bond theory to describe the bonding in each ion. Give the hybridisation, the shape and the magnetic nature.
(i) [Fe(CN)6]^4-
(ii) [FeF6]^3-
(iii) [Co(C2O4)3]^3-
(iv) [CoF6]^3-''',
'''(i) [Fe(CN)6]^4-: Fe^2+ is 3d^6. CN^- is a strong ligand and pairs all six electrons. Two 3d orbitals become empty.
Hybridisation d2sp3, octahedral, inner orbital complex, diamagnetic
(ii) [FeF6]^3-: Fe^3+ is 3d^5. F^- is a weak ligand, so no pairing takes place. The outer 4d orbitals are used.
Hybridisation sp3d2, octahedral, outer orbital complex, paramagnetic with 5 unpaired electrons
(iii) [Co(C2O4)3]^3-: Co^3+ is 3d^6. All six electrons pair up in this complex. Each oxalate ion gives two electron pairs, so there are six Co–O bonds.
Hybridisation d2sp3, octahedral, inner orbital complex, diamagnetic
(iv) [CoF6]^3-: Co^3+ is 3d^6. F^- is a weak ligand, so no extra pairing takes place.
Hybridisation sp3d2, octahedral, outer orbital complex, paramagnetic with 4 unpaired electrons''',
['d2sp3','sp3d2','octahedral','diamagnetic','5 unpaired electrons','4 unpaired electrons'],
'All four are octahedral. The difference is which d orbitals are used: inner 3d after pairing, or outer 4d without pairing.',**P('N15s'))

b.W('5.16',CF,'easy',3,'Draw a labelled diagram that shows how the five d orbitals split in an octahedral crystal field.',
'''In a free metal ion the five d orbitals have the same energy.
A spherical field of negative charge raises the energy of all five equally.
In an octahedral field the six ligands come along the x, y and z axes.
d_x^2–y^2 and d_z^2 point straight at the ligands. They are repelled more and go up in energy: the e_g set.
d_xy, d_yz and d_xz lie between the axes. They are repelled less and go down in energy: the t_2g set.
The energy gap between the two sets is Δ_o. The e_g set is 0.6 Δ_o above and the t_2g set is 0.4 Δ_o below the average energy.''',
['same energy','e_g set / e_g','t_2g set / t_2g','Δ_o','0.6','0.4'],
'The total energy is balanced: two orbitals go up by 0.6 Δ_o and three go down by 0.4 Δ_o (2 × 0.6 = 3 × 0.4).',**P('N16s'))

b.W('5.17',CF,'easy',3,'Define the spectrochemical series. How does a weak field ligand differ from a strong field ligand?',
'''The spectrochemical series is the arrangement of ligands in order of increasing field strength, that is, increasing crystal field splitting Δ_o. It is found from the light absorbed by complexes.
Part of the series: I^- < Br^- < Cl^- < F^- < OH^- < C2O4^2- < H2O < NH3 < en < CN^- < CO
Weak field ligand: it gives a small splitting, Δ_o < P (P = pairing energy). Electrons do not pair up in t_2g before e_g is occupied. It forms high spin complexes. Examples: Cl^-, F^-
Strong field ligand: it gives a large splitting, Δ_o > P. Electrons pair up in t_2g. It forms low spin complexes. Examples: CN^-, CO''',
['increasing field strength / increasing crystal field splitting','small splitting / Δ_o < P','high spin','large splitting / Δ_o > P','low spin'],
'Weak or strong refers to the size of the splitting, not to how strong the bond is.',**P('N17s'))

b.W('5.18',CF,'medium',3,'What does the term crystal field splitting energy mean? Explain how the size of Δ_o fixes the arrangement of d electrons in an octahedral complex.',
'''When ligands come near the metal ion, the d orbitals split into two sets of different energy. The energy gap between these sets is the crystal field splitting energy. For an octahedral field it is written Δ_o.
Let P be the energy needed to pair two electrons in one orbital.
The electrons of d^1, d^2 and d^3 ions go singly into t_2g in every case. The choice starts with d^4:
If Δ_o < P (weak field ligand), the fourth electron goes to e_g. The configuration is t_2g^3 e_g^1, high spin.
If Δ_o > P (strong field ligand), the fourth electron pairs up in t_2g. The configuration is t_2g^4 e_g^0, low spin.
The same comparison decides the arrangement for d^5, d^6 and d^7 ions.''',
['energy gap / gap between','Δ_o < P','t_2g^3 e_g^1','Δ_o > P','t_2g^4 e_g^0 / t_2g^4'],
'The electron takes the cheaper way: jump up by Δ_o or pay the pairing energy P.',**P('N18s'))

b.W('5.19',VB,'medium',3,'Why does [Cr(NH3)6]^3+ show paramagnetism while [Ni(CN)4]^2- shows diamagnetism?',
'''[Cr(NH3)6]^3+: Cr^3+ is 3d^3. The three electrons are in three different 3d orbitals, and the other two 3d orbitals are already empty.
The hybridisation is d2sp3 (octahedral). Three unpaired electrons remain, so the ion is paramagnetic.
μ = √(3 × 5) = √15 = 3.87 BM
[Ni(CN)4]^2-: Ni^2+ is 3d^8 with two unpaired electrons in the free ion. CN^- is a strong ligand and makes them pair up. One 3d orbital becomes empty.
The hybridisation is dsp2 (square planar). No unpaired electron is left, so the ion is diamagnetic.''',
['3d^3','Three unpaired electrons','3d^8','dsp2','No unpaired electron'],
'In 3d^3, all electrons sit singly even with a strong ligand, so octahedral Cr^3+ complexes are always paramagnetic.',**P('N19s'))

b.W('5.20',CF,'medium',3,'An aqueous solution of [Ni(H2O)6]^2+ is green, but a solution of [Ni(CN)4]^2- has no colour. Explain.',
'''Both contain Ni^2+ (3d^8). The colour depends on the splitting of the d orbitals, and this depends on the ligand.
[Ni(H2O)6]^2+: H2O is a weak field ligand and the splitting is small. Electrons can jump from the lower to the higher d level (d–d transition) by absorbing visible light, mainly red. The solution shows the complementary colour, green.
[Ni(CN)4]^2-: CN^- is a strong field ligand and the splitting is very large. All d electrons are paired in the lower d orbitals.
A d–d transition now needs more energy than visible light has. No visible light is absorbed, so the solution is colourless.''',
['weak field ligand / weak field','d–d transition / d-d transition','complementary colour / absorbing visible light','strong field ligand / strong field','No visible light is absorbed'],
'Paired electrons alone do not make a complex colourless: [Co(NH3)6]^3+ is diamagnetic but coloured. What matters is the energy gap.')

b.W('5.21',CF,'medium',2,'Dilute solutions of [Fe(CN)6]^4- and [Fe(H2O)6]^2+ do not have the same colour, although both contain Fe^2+. Why?',
'''Both ions contain Fe^2+ (3d^6), but the ligands are different.
CN^- is a strong field ligand, so Δ_o is large in [Fe(CN)6]^4-. H2O is a weak field ligand, so Δ_o is small in [Fe(H2O)6]^2+.
The energy absorbed in a d–d transition is equal to Δ_o = hc ÷ λ.
As Δ_o is different, the two ions absorb light of different wavelengths. So they show different complementary colours.''',
['3d^6','strong field ligand','weak field ligand','Δ_o is different / Δ_o','different wavelengths / different wavelength'],
'Same metal ion + different ligand = different Δ_o = different colour.')

b.W('5.22',CA,'medium',3,'Describe the bonding between the metal and carbon monoxide in metal carbonyls.',
'''The metal–carbon bond in a metal carbonyl has both σ and π character.
1. σ bond: the carbon atom of CO donates its lone pair of electrons into a vacant orbital of the metal.
2. π bond: the metal donates a pair of electrons from a filled d orbital into the vacant antibonding π* orbital of CO. This is called back bonding.
The two donations help each other. The σ donation makes the metal richer in electrons, so it can give more back to CO. This is the synergic effect.
Result: the bond between the metal and CO becomes stronger, and the C–O bond becomes a little weaker.
Example: [Ni(CO)4]''',
['lone pair','vacant orbital of the metal / vacant orbital','filled d orbital','antibonding π* orbital / π* / antibonding','synergic effect / synergic'],
'σ: ligand to metal. π: metal to ligand. The electrons that go back enter an antibonding orbital of CO, so the C–O bond becomes weaker.',**P('N22s'))

b.W('5.23',CF,'medium',4,'''For each complex, find the oxidation state of the metal, its d electron arrangement in the crystal field and its coordination number.
(i) K3[Co(C2O4)3]
(ii) cis-[CrCl2(en)2]Cl
(iii) (NH4)2[CoF4]
(iv) [Mn(H2O)6]SO4''',
'''(i) K3[Co(C2O4)3]: x – 6 = –3, x = +3. Co^3+ is 3d^6, low spin: t_2g^6 e_g^0. Three didentate ligands, so coordination number = 6
(ii) cis-[CrCl2(en)2]Cl: x – 2 = +1, x = +3. Cr^3+ is 3d^3: t_2g^3 e_g^0. Two Cl and two didentate en, so coordination number = 6
(iii) (NH4)2[CoF4]: x – 4 = –2, x = +2. Co^2+ is 3d^7. The ion is tetrahedral, so the lower level is e: e^4 t_2^3. Coordination number = 4
(iv) [Mn(H2O)6]SO4: x = +2. Mn^2+ is 3d^5, high spin because H2O is a weak field ligand: t_2g^3 e_g^2. Coordination number = 6''',
['t_2g^6 e_g^0 / t_2g^6','t_2g^3 e_g^0 / t_2g^3','3d^7 / e^4 t_2^3','t_2g^3 e_g^2','coordination number = 6','Coordination number = 4'],
'In a tetrahedral field the splitting is upside down: e is below t_2. Some answer keys write t_2g^5 e_g^2 for (iii); that is the octahedral arrangement. Both have 3 unpaired electrons.')

b.W('5.24',NO,'hard',5,'''For each complex give the IUPAC name, the oxidation state and d configuration of the metal, the coordination number, the stereochemistry and the spin-only magnetic moment.
(i) K[Cr(H2O)2(C2O4)2].3H2O
(ii) [Co(NH3)5Cl]Cl2
(iii) [CrCl3(py)3]
(iv) Cs[FeCl4]
(v) K4[Mn(CN)6]''',
'''μ = √(n(n + 2)) BM, where n = number of unpaired electrons.
(i) Name: potassium diaquadioxalatochromate(III) trihydrate
Cr is +3, 3d^3 (t_2g^3). Coordination number 6, octahedral; cis and trans forms exist and the cis form is optically active. n = 3, μ = √15 = 3.87 BM
(ii) Name: pentaamminechloridocobalt(III) chloride
Co is +3, 3d^6 (t_2g^6, low spin). Coordination number 6, octahedral; only one geometrical form. n = 0, μ = 0
(iii) Name: trichloridotripyridinechromium(III)
Cr is +3, 3d^3 (t_2g^3). Coordination number 6, octahedral; fac and mer forms exist. n = 3, μ = √15 = 3.87 BM
(iv) Name: caesium tetrachloridoferrate(III)
Fe is +3, 3d^5 (e^2 t_2^3, high spin). Coordination number 4, tetrahedral; no isomers. n = 5, μ = √35 = 5.92 BM
(v) Name: potassium hexacyanidomanganate(II)
Mn is +2, 3d^5 (t_2g^5, low spin). Coordination number 6, octahedral; no isomers. n = 1, μ = √3 = 1.73 BM''',
['diaquadioxalatochromate(III)','pentaamminechloridocobalt(III) chloride','trichloridotripyridinechromium(III)','tetrachloridoferrate(III)','hexacyanidomanganate(II)','3.87 BM','5.92 BM','1.73 BM'],
'Fe^3+ in (iv) and Mn^2+ in (v) are both 3d^5. Cl^- is weak and CN^- is strong, so n is 5 in one and 1 in the other.')

b.W('5.25',CF,'easy',3,'The ion [Ti(H2O)6]^3+ is violet. Use crystal field theory to explain its colour.',
'''Ti^3+ has only one d electron (3d^1). In the octahedral field of six H2O ligands the d orbitals split into t_2g and e_g.
In the ground state the electron is in the lower level: t_2g^1 e_g^0.
The ion absorbs blue-green light (about 498 nm). Its energy is equal to Δ_o, so the electron jumps to the higher level: t_2g^0 e_g^1. This is a d–d transition.
The light that is left has the complementary colour, violet. So the solution looks violet.''',
['3d^1 / one d electron','t_2g^1 e_g^0 / t_2g^1','blue-green / blue green','d–d transition / d-d transition / t_2g^0 e_g^1','complementary colour / complementary'],
'We see the light that is not absorbed. Without ligands there is no splitting and no colour, so anhydrous CuSO4 is white.',**P('N25s'))

b.W('5.26',CA,'easy',2,'Explain the chelate effect with one example.',
'''When a didentate or polydentate ligand holds the same metal ion through two or more donor atoms, a ring is formed. This is called chelation.
Complexes with such rings are more stable than similar complexes with unidentate ligands. This extra stability is the chelate effect.
Example: [Ni(en)3]^2+ is much more stable than [Ni(NH3)6]^2+.
Both have six Ni–N bonds, but en (ethane-1,2-diamine) forms three five-membered rings and NH3 forms none.
log β for [Ni(NH3)6]^2+ is about 8.6 and for [Ni(en)3]^2+ about 18.3 (β = overall stability constant).''',
['ring is formed / rings','more stable','didentate or polydentate / didentate','[Ni(en)3]^2+'],
'Compare complexes with the same metal and the same donor atoms. The one with chelate rings is more stable; five- and six-membered rings are the best.')

b.W('5.27',AP,'easy',4,'''Give a short account, with an example, of the use of coordination compounds in each field.
(i) biological systems
(ii) medicinal chemistry
(iii) analytical chemistry
(iv) extraction of metals''',
'''(i) Biological systems: haemoglobin, the red pigment of blood, is a complex of iron and carries oxygen. Chlorophyll, needed for photosynthesis, is a complex of magnesium. Vitamin B12 is a complex of cobalt.
(ii) Medicinal chemistry: cis-platin, [Pt(NH3)2Cl2], stops the growth of tumours. EDTA is used to treat lead poisoning, because it forms a stable complex with lead that leaves the body.
(iii) Analytical chemistry: the hardness of water is found by titration with Na2EDTA, which forms stable complexes with Ca^2+ and Mg^2+. Ni^2+ is detected by the red complex it forms with dimethylglyoxime (DMG).
(iv) Extraction of metals: gold dissolves in cyanide solution in the presence of oxygen and water as [Au(CN)2]^-. Zinc is then added to get gold metal. Impure nickel is purified through [Ni(CO)4], which breaks up on heating to give pure nickel.''',
['haemoglobin / chlorophyll / Vitamin B12','cis-platin / EDTA','hardness of water / dimethylglyoxime / DMG','[Au(CN)2]^- / [Ni(CO)4]'],
'Write one named complex for each field, with its metal and what it does.')

b.M('5.28',WE,'easy','One formula unit of the complex Co(NH3)6Cl2 is dissolved in water. How many ions does it give?',
['6','4','3','2'],2,
'Cobalt has coordination number 6, so the six NH3 molecules are bonded to it. The formula is [Co(NH3)6]Cl2. In water it gives one [Co(NH3)6]^2+ ion and two Cl^- ions, which makes 3 ions.',
['Six is the number of NH3 ligands. They stay bonded to cobalt and are not ions. Tip: ligands inside the bracket do not come out.',
'Four needs three counter ions, as in [Co(NH3)6]Cl3. Here there are only two Cl^-. Tip: read the formula carefully, cobalt is +2 here.',
'Two counts the two Cl^- ions only, or counts one cation and one anion. Tip: add the complex ion to all the counter ions.'],g='exercise')

b.W('5.29',CF,'easy',2,'Which of these three ions has the largest magnetic moment: [Cr(H2O)6]^3+, [Fe(H2O)6]^2+ or [Zn(H2O)6]^2+? Show how you decide.',
'''μ = √(n(n + 2)) BM, so the ion with the most unpaired electrons (n) has the largest moment. H2O is a weak field ligand, so the electrons stay unpaired as far as possible.
[Cr(H2O)6]^3+: Cr^3+ is 3d^3, n = 3, μ = √15 = 3.87 BM
[Fe(H2O)6]^2+: Fe^2+ is 3d^6, n = 4, μ = √24 = 4.90 BM
[Zn(H2O)6]^2+: Zn^2+ is 3d^10, n = 0, μ = 0
Answer: [Fe(H2O)6]^2+ has the largest magnetic moment.''',
['n = 3 / 3.87','n = 4 / 4.90','n = 0','[Fe(H2O)6]^2+ has the largest / [Fe(H2O)6]^2+'],
'Compare the number of unpaired electrons, not the total number of d electrons. Zn^2+ has ten d electrons, but all are paired.')

b.M('5.30',CA,'easy','Which one of these iron(III) complexes is the most stable?',
['[Fe(H2O)6]^3+','[Fe(NH3)6]^3+','[Fe(C2O4)3]^3-','[FeCl6]^3-'],2,
'The oxalate ion is a didentate ligand, so three oxalate ions form three chelate rings around Fe^3+. The other three complexes have only unidentate ligands and no rings. Chelate rings give extra stability, so [Fe(C2O4)3]^3- is the most stable.',
['H2O is unidentate and forms no ring. Tip: when the metal ion is the same, look first for a chelating ligand.',
'NH3 is higher than oxalate in the spectrochemical series, but it is unidentate. Tip: that series gives the splitting, not the stability from chelation.',
'Opposite charges attract, but six unidentate Cl^- ions form no ring and are weak ligands. Tip: chelate rings make the larger difference.'],g='exercise')

b.W('5.31',CF,'medium',2,'[Ni(NO2)6]^4-, [Ni(NH3)6]^2+ and [Ni(H2O)6]^2+ all absorb visible light. Arrange them in order of increasing wavelength of the light absorbed.',
'''The metal ion is Ni^2+ in all three, so the splitting depends only on the ligand.
Order of field strength: H2O < NH3 < NO2^-
Order of splitting energy: [Ni(H2O)6]^2+ < [Ni(NH3)6]^2+ < [Ni(NO2)6]^4-
Energy absorbed E = hc ÷ λ, so a larger splitting means a shorter wavelength.
Order of wavelength absorbed: [Ni(NO2)6]^4- < [Ni(NH3)6]^2+ < [Ni(H2O)6]^2+''',
['H2O < NH3 < NO2^-','E = hc ÷ λ / shorter wavelength','[Ni(NO2)6]^4- < [Ni(NH3)6]^2+ < [Ni(H2O)6]^2+'],
'Energy and wavelength are opposite: the strongest ligand absorbs the shortest wavelength.')
