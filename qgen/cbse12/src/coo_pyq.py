# CBSE 12 Coordination Compounds: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired).
from pqlib import Chap
WE,LI,NO,IS,VB,CF,CB=T=["Werner's Theory and Coordination Number",'Ligands and Basic Terms','IUPAC Nomenclature','Isomerism','Valence Bond Theory','Crystal Field Theory','Stability, Metal Carbonyls and Applications']
import re
S=Chap('c12-5',T); M=S.M
def alt(k):
    # accepted typing variants: 'hexaammine cobalt(III)', 't2g^3 eg^1', 't2g3eg1', 'd^2sp^3', 'd-d'
    o=k.split('/')
    for x in list(o):
        o.append(re.sub(r'-?(?<![ (])(cobalt|chromi|chromate|platin|pallad|nickel|ferrate|iron|zincate|silver|argent)',r' \1',x) if '(I' in x else x)
        if 't₂g^' in x or re.fullmatch(r'(d\^2|d)?sp[23](d\^2)?|3?d\^\d',x):
            o+=[re.sub(r'\^(\d)',r' \1',x).replace('sp3','sp 3').replace('sp2','sp 2'),x.replace(' eg','eg')]
        if 'd–d' in x: o.append(x.replace('d–d','d-d'))
    return '/'.join(dict.fromkeys(o))
def W(t,lv,mk,asked,ways,q,a,kw,ex,**z): S.W(t,lv,mk,asked,ways,q,a,[alt(k) for k in kw],ex,**z)
# ---------- Werner
W(WE,'easy',2,"2026:56/3,56/7 C;2025:56/5,56/6,VI",
 ["MCQ: which statement about primary valences is right? They are satisfied by negative ions. (2026)","MCQ: which statement about secondary valences is wrong? That they are ionisable. (2026 Compartment)","MCQ: which statement agrees with Werner's theory? Primary valences are ionisable. (2025)","Write one difference between primary and secondary valence. Primary is ionisable, secondary is non-ionisable. (2025)"],
 "Write two differences between the primary and secondary valences of a metal in a coordination compound.",
 "(1) Primary valences are ionisable; secondary valences are non-ionisable.\n(2) Primary valences are satisfied by negative ions; secondary valences are satisfied by neutral molecules or negative ions.\nAlso: primary valence = oxidation state (non-directional); secondary valence = coordination number (fixed for a metal, decides the shape).",
 ["ionisable","non-ionisable","negative ions","neutral molecules"],"Primary valence goes with the oxidation state, secondary valence with the coordination number.")
W(WE,'medium',3,"2023:56/3;2022:56/1",
 ["Write only the structural formula and the secondary valency of Ni. [Ni(H2O)6]Cl2 and 6. (2023)"],
 "One mole of the coordination compound NiCl2·6H2O gives 2 moles of AgCl with AgNO3 solution. Write (a) the structural formula of the complex, (b) the secondary valency of Ni, (c) its IUPAC name.",
 "Two Cl^- ions are free, so both are outside the bracket.\n(a) [Ni(H2O)6]Cl2\n(b) 6\n(c) Hexaaquanickel(II) chloride",
 ["[Ni(H2O)6]Cl2","6","hexaaquanickel(II) chloride"],"Moles of AgCl = number of Cl^- ions outside the square bracket.")
W(WE,'medium',3,"2026:56/5;2025:56/5",
 ["CrCl3·4H2O gives 1 mole of AgCl per mole. Write the structural formula and the secondary valency of Cr. [Cr(H2O)4Cl2]Cl and 6. (2025)"],
 "Samples of CrCl3·6H2O can give (a) three, (b) two or (c) one mole of AgCl per mole of compound with excess AgNO3 solution. Write the structural formula of the coordination compound in each case.",
 "The secondary valency of Cr is 6 in every case. The number of moles of AgCl is the number of Cl^- ions outside the bracket.\n(a) [Cr(H2O)6]Cl3\n(b) [Cr(H2O)5Cl]Cl2·H2O\n(c) [Cr(H2O)4Cl2]Cl·2H2O",
 ["[Cr(H2O)6]Cl3","[Cr(H2O)5Cl]Cl2·H2O/[CrCl(H2O)5]Cl2·H2O","[Cr(H2O)4Cl2]Cl·2H2O/[CrCl2(H2O)4]Cl·2H2O"],"When a Cl^- moves into the bracket, one H2O moves out, so the total stays 6 ligands.")
W(WE,'medium',3,"2026:56/4;2025:VI",
 ["Write its structural formula, IUPAC name and hybridisation only. (2025)"],
 "One mole of CoCl3·6NH3 gives 3 moles of AgCl with excess AgNO3 solution. Write the structural formula, IUPAC name, hybridisation and magnetic behaviour of the complex.\n(Atomic number of Co = 27)",
 "Formula: [Co(NH3)6]Cl3, because all three Cl^- ions are outside the bracket.\nName: hexaamminecobalt(III) chloride\nCo^3+ is 3d^6. NH3 pairs up the electrons, so two 3d orbitals become empty: hybridisation d^2sp3.\nNo unpaired electron: diamagnetic.",
 ["[Co(NH3)6]Cl3","hexaamminecobalt(III) chloride","d^2sp3","diamagnetic"],"Write 'ammine' with double m for NH3 as a ligand.")
W(WE,'medium',2,"2025:56/1,56/4;2023:56/1",
 ["PdCl2·2KCl gives no AgCl with AgNO3. Formula and name? K2[PdCl4], potassium tetrachloridopalladate(II). (2025)","PtCl2·2NH3 does not react with AgNO3. What is its formula? [Pt(NH3)2Cl2]. (2025, 2023)"],
 "PtCl4·2KCl does not give a precipitate of AgCl with AgNO3 solution. Write the structural formula and IUPAC name of the complex.",
 "No AgCl means there is no free Cl^- ion: all the Cl are inside the bracket.\nFormula: K2[PtCl6]\nName: potassium hexachloridoplatinate(IV)",
 ["K2[PtCl6]","potassium hexachloridoplatinate(IV)"],"Total Cl = 4 + 2 = 6, and the two K^+ ions balance the 2– charge.")
M(WE,'medium',"2025:56/7;2024:56/2",
 ["Moles of AgCl from one mole of [Co(NH3)3Cl3]: 0. (2025)","Moles of AgCl from one mole of [Co(NH3)6]Cl3: 3. (2025)","MCQ: which complex is non-ionisable: [Co(NH3)3Cl3], [Co(NH3)4Cl2]Cl, [Co(NH3)5Cl]Cl2 or [Co(NH3)6]Cl3? [Co(NH3)3Cl3]. (2024)"],
 "Excess AgNO3 solution is added to one mole of [Co(NH3)4Cl2]Cl. How many moles of AgCl are precipitated?",
 ["0","1","2","3"],1,
 "Only the one Cl^- outside the bracket is free to react. The two Cl inside are bonded to Co.\nKey idea: Look at what is written outside the square bracket.",["The Cl inside the bracket is not ionised, so it gives no AgCl."])
W(WE,'medium',2,"2024:56/3,VI",
 ["NiCl2·4NH3 gives 2 moles of AgCl per mole: secondary valency of Ni is 4. (2024)","CoCl3·5NH3 gives 2 moles of AgCl per mole: secondary valency of Co is 6. (2024)"],
 "One mole of CoCl3·4NH3 gives one mole of AgCl with AgNO3 solution. Find the secondary valency of Co. Show how you get it.",
 "One mole of AgCl means only one Cl^- is outside the bracket, so two Cl are inside.\nFormula: [Co(NH3)4Cl2]Cl\nSecondary valency = 4 NH3 + 2 Cl = 6",
 ["[Co(NH3)4Cl2]Cl/[CoCl2(NH3)4]Cl","6"],"Secondary valency = (Cl inside) + (neutral ligands inside). Do not count the Cl outside.")
W(WE,'easy',1,"2024:VI C;2023:56/3;2022:56/3,56/4",
 ["[Co(NH3)6]Cl2: 3 ions. (2022)","[PtCl2(NH3)4]Cl2: 3 ions. (2022)","MCQ: [Ni(NH3)6]Cl2: 3 ions. (2023)","[Cr(NH3)6]Cl2: 3 ions. (2024 Compartment)"],
 "How many ions does [Pt(NH3)6]Cl4 give in solution? Show the ionisation.",
 "[Pt(NH3)6]Cl4 → [Pt(NH3)6]^4+ + 4Cl^-\nNumber of ions = 1 + 4 = 5",
 ["5"],"The complex ion stays together and counts as one ion.")
W(WE,'medium',1,"2025:56/5;2024:56/1",[],
 "Arrange in increasing order of the conductivity of their solutions, with a reason: [Cr(NH3)5Cl]Cl2, [Cr(NH3)3Cl3], [Cr(NH3)6]Cl3",
 "[Cr(NH3)3Cl3] < [Cr(NH3)5Cl]Cl2 < [Cr(NH3)6]Cl3\nThey give 0, 3 and 4 ions in solution. More ions → higher conductivity, so the neutral complex conducts least.",
 ["[Cr(NH3)3Cl3] < [Cr(NH3)5Cl]Cl2 < [Cr(NH3)6]Cl3","0, 3 and 4 ions/0, 3, 4/zero, three, four/conducts least/non-electrolyte/no ions","more ions/greater number of ions/number of ions/higher conductivity"],"[Cr(NH3)3Cl3] is neutral with no ion outside, so it is a non-electrolyte.")
M(WE,'medium',"2026:56/1,56/4,VI,56/7 C;2025:56/6,VI C;2024:56/2,56/4,56/5;2023:56/1,56/2,56/C C,VI",
 ["Co in [Co(en)3]^3+: 6. (2026, 2024, 2023) Co in [Co(en)3]2(SO4)3: 6. (2026)","Co in [Co(en)2Cl2]^+: 6. (2026, 2024, 2023) Pt in [Pt(en)2Cl2]^2+: 6. (2026)","Co in [Co(NH3)5(NO2)]^2+: 6. (2026) Co in [Co(NH3)4Cl2]^+: 6. (2024)","Co in [Co(NH3)6]Cl3: 6. (2025 Compartment) Co in [Co(NH3)5Cl]Cl2: 6. (2023 Compartment)","Cr in [Cr(NH3)3Cl3]: 6. (2026 Compartment)","Ag in [Ag(NH3)2]Cl: 2. (2023)","Primary and secondary valences of Co in [Co(en)3]Cl3: 3 and 6. (2025)"],
 "What is the coordination number (secondary valency) of Fe in [Fe(C2O4)3]^3-?",
 ["3","4","5","6"],3,
 "Each oxalate ion is didentate and forms two bonds: 3 × 2 = 6.\nKey idea: Count donor atoms, not ligands.",["en (ethane-1,2-diamine) and oxalate each count as two."])
M(WE,'easy',"2026:56/3;2024:56/5;2023:56/2,56/4,56/C C",
 ["Co in [Co(en)3]2(SO4)3: +3. Co in [Co(NH3)5(ONO)]SO4: +3. Pt in [Pt(en)2Cl2]^2+: +4. (2026)","Find the coordination number and oxidation state of the metal: Cr in Na3[Cr(C2O4)3] is 6 and +3; Co in [Co(H2O)(CN)(en)2]^2+ is 6 and +3. (2024)","Fe in [Fe(CO)5]: 0. (2023)","Co in [Co(NH3)4(H2O)2]Cl3: +3. (2023 Compartment)","Which has the central atom in +4 state: K2[Ni(CN)4], [Cu(NH3)4]^2+, [Pt(NH3)2Cl2] or [Pt(en)2Cl2]^2+? [Pt(en)2Cl2]^2+. (2023)"],
 "In which of these does the central atom have the oxidation state +3?",
 ["K2[Ni(CN)4]","K4[Fe(CN)6]","[Fe(C2O4)3]^3-","[Cu(NH3)4]^2+"],2,
 "Fe + 3(–2) = –3, so Fe is +3. The others are Ni +2, Fe +2 and Cu +2.\nKey idea: Metal charge + ligand charges = charge on the complex.",["NH3, H2O, CO and en are neutral, so they add 0."])
W(LI,'easy',1,"2026:56/3,56/5;2025:56/5,56/6",
 ["Define a double salt with an example. A salt of two or more stable compounds in a fixed ratio that breaks up fully into simple ions in water, e.g. Mohr's salt, FeSO4·(NH4)2SO4·6H2O. (2026)"],
 "What is the difference between a double salt and a complex?",
 "A double salt dissociates completely into simple ions in water, e.g. Mohr's salt.\nA complex does not dissociate completely into simple ions: the complex ion stays together, e.g. K4[Fe(CN)6] gives K^+ and [Fe(CN)6]^4-, not Fe^2+ and CN^-.",
 ["dissociates completely/completely","simple ions","complex ion stays together/does not dissociate"],"Both are stable solids made from simple salts. The difference appears only in water.")
W(WE,'easy',1,"2026:56/2",[],
 "Define coordination number.",
 "It is the number of ligand donor atoms to which the metal atom or ion is directly bonded.",
 ["donor atoms","directly bonded/bonded"],"In [Co(en)3]^3+ it is 6, not 3, because en has two donor atoms.")
# ---------- Ligands
W(LI,'easy',1,"2026:56/3,VI;2025:VI C;2024:56/3,56/4,56/5,VI,VI C;2023:56/2,VI C;2022:56/5,VI",
 ["What type of ligand has two different donor atoms? Ambidentate. (2025 Compartment)","MCQ: which is ambidentate: CO, NO2^-, NH3 or H2O? NO2^-. (2023, 2023 Compartment)","MCQ: which is ambidentate: CO, SCN^-, NH3 or H2O? SCN^-. (2024)","Assertion–Reason: linkage isomerism arises with ambidentate ligands; an ambidentate ligand has two same donor atoms. A is true, R is false: the donor atoms are different. (2024)"],
 "What is an ambidentate ligand? Give one example.",
 "It is a unidentate ligand that has two different donor atoms, and either of the two can bond to the metal.\nExample: NO2^- (bonds through N or O) or SCN^- (bonds through S or N).",
 ["two different donor atoms","either of the two/either/one at a time","NO2^-/SCN^-/CN^-"],"Only one of the two donor atoms bonds at a time.")
W(LI,'easy',2,"2026:VI C;2025:56/6;2024:56/3;2022:56/2",
 ["Explain didentate and ambidentate ligands with one example each. (2026 Compartment)"],
 "What is the difference between a didentate (bidentate) ligand and an ambidentate ligand? Give one example of each.",
 "Didentate ligand: bonds to the same metal through two donor atoms at the same time, e.g. ethane-1,2-diamine (en) or C2O4^2-.\nAmbidentate ligand: has two different donor atoms but bonds through only one of them at a time, e.g. NO2^- or SCN^-.",
 ["two donor atoms at the same time/two donor atoms","two different donor atoms/different donor atoms","only one/one of them"],"Didentate forms two bonds, ambidentate forms only one bond.")
W(LI,'easy',1,"2026:56/2;2024:56/4",
 ["What is a unidentate ligand? It bonds through a single donor atom, e.g. NH3, H2O or Cl^-. (2024)"],
 "What is a didentate ligand? Give one example.",
 "A ligand that bonds to the metal atom or ion through two donor atoms.\nExample: ethane-1,2-diamine, H2N–CH2–CH2–NH2, or oxalate ion, C2O4^2-.",
 ["two donor atoms","ethane-1,2-diamine/oxalate/C2O4^2-/en"],"Denticity = number of donor atoms that bond to the metal at the same time.")
W(LI,'medium',1,"2026:56/5;2025:56/5;2024:56/2;2023:56/1,56/3,56/5",
 ["Define a polydentate ligand with an example. Several donor atoms are present in one ligand, e.g. EDTA^4-. (2026)","MCQ: EDTA^4- is a polydentate ligand. (2024)","MCQ: which is polydentate: NH3, H2N–CH2–CH2–NH2, EDTA^4- or C2O4^2-? EDTA^4-. (2023)","Assertion–Reason: EDTA is hexadentate; it has 2 N and 4 O donor atoms. Both true, and R explains A. (2023)","Assertion–Reason: EDTA is used to find the hardness of water; EDTA is a bidentate ligand. A is true, R is false: it is hexadentate. (2023)"],
 "Name a hexadentate ligand and describe its structure.",
 "Ethylenediaminetetraacetate ion, EDTA^4-.\nStructure: (^-OOC–CH2)2N–CH2–CH2–N(CH2–COO^-)2\nIt bonds through 2 nitrogen atoms and 4 oxygen atoms.",
 ["EDTA^4-/EDTA","2 nitrogen/two nitrogen/2 N","4 oxygen/four oxygen/4 O"],"EDTA forms stable complexes with Ca^2+ and Mg^2+, so it is used to measure the hardness of water.")
W(LI,'easy',1,"2023:56/3,56/5",
 ["MCQ: which species is not expected to be a ligand: CO, NH4^+, NH3 or H2O? NH4^+. (2023)"],
 "Which of these cannot act as a ligand, and why? OH^-, NH4^+, CH3NH2, H2O",
 "NH4^+. A ligand must have a lone pair of electrons to donate to the metal. The N atom in NH4^+ has no lone pair.",
 ["NH4^+/ammonium","no lone pair/lone pair"],"In NH4^+ the lone pair of NH3 is already used to bond with H^+.")
W(LI,'easy',2,"2026:56/2,56/5;2025:56/1;2024:56/2,VI;2023:56/2;2022:56/5",
 ["What are homoleptic complexes? (2022) What are heteroleptic complexes? Give an example. (2023, 2022)","MCQ: which is heteroleptic: [Co(NH3)6]^3+, [Cr(NH3)6]^3+, [Ni(H2O)6]^2+ or [Co(NH3)4Cl2]^+? [Co(NH3)4Cl2]^+. (2026)","Which is heteroleptic and why: [Co(NH3)6]^3+ or [Co(NH3)4Cl2]^+? [Co(NH3)4Cl2]^+, because the metal is bound to two kinds of ligands. (2024)","Assertion–Reason: [Cr(H2O)6]Cl3 and [Fe(H2O)6]Cl3 are homoleptic because all the ligands on the metal are the same. Both true, and R explains A. (2025)"],
 "Differentiate between homoleptic and heteroleptic complexes. Give one example of each.",
 "Homoleptic: the metal is bound to only one kind of donor group (ligand), e.g. [Co(NH3)6]^3+.\nHeteroleptic: the metal is bound to more than one kind of donor group (ligand), e.g. [Co(NH3)4Cl2]^+.",
 ["only one kind/one kind","more than one kind/more than one"],"Look only inside the bracket. The Cl^- in [Cr(H2O)6]Cl3 is not a ligand.")
W(LI,'easy',1,"2026:56/5;2024:56/2,VI;2023:56/2,56/3,VI",
 ["MCQ: which ligand forms a chelate complex: C2O4^2-, Cl^-, NO2^- or NH3? C2O4^2-. (2024) Ammonia, water, NO2^- or oxalate ion? Oxalate ion. (2026)","MCQ: which is a chelate complex: [Co(NH3)6]^3+, [Co(en)3]^3+, [Co(NH3)4Cl2]^+ or [CoF6]^3-? [Co(en)3]^3+. (2023)","Define a chelate ligand. A di- or polydentate ligand that uses two or more donor atoms at the same time to bind one metal ion. (2024)"],
 "What is a chelate complex? Give one example.",
 "A complex in which a didentate or polydentate ligand bonds to a single metal ion through two or more donor atoms and forms a ring.\nExample: [Co(en)3]^3+ or [Co(ox)3]^3-.",
 ["didentate or polydentate/didentate/polydentate","ring/single metal ion","[Co(en)3]^3+/[Co(ox)3]^3-"],"One en ligand with Co makes a five-membered ring: Co, N, C, C, N.")
# ---------- Nomenclature
W(NO,'medium',3,"2024:56/5;2023:56/1,56/4,56/C C;2022:56/4,56/5,VI,56/6 C",
 [],
 "Write the IUPAC names:\n(a) [Co(NH3)6]Cl3\n(b) [Co(NH3)5Cl]Cl2\n(c) [Pt(NH3)6]Cl4\n(d) [Ni(NH3)6]Cl2",
 "(a) Hexaamminecobalt(III) chloride\n(b) Pentaamminechloridocobalt(III) chloride\n(c) Hexaammineplatinum(IV) chloride\n(d) Hexaamminenickel(II) chloride",
 ["hexaamminecobalt(III) chloride","pentaamminechloridocobalt(III) chloride","hexaammineplatinum(IV) chloride","hexaamminenickel(II) chloride"],"Do not write 'trichloride' or 'dichloride': the oxidation number already tells how many Cl^- are outside.")
W(NO,'medium',4,"2026:56/5;2025:56/2;2023:56/4;2022:56/2,56/4",
 [],
 "Write the IUPAC names:\n(a) [Co(NH3)4(H2O)Cl]Cl2\n(b) [CrCl2(H2O)4]Cl\n(c) [Cr(NH3)3(H2O)3]Cl3\n(d) [Co(NH3)4(H2O)Br]SO4",
 "(a) Tetraammineaquachloridocobalt(III) chloride\n(b) Tetraaquadichloridochromium(III) chloride\n(c) Triamminetriaquachromium(III) chloride\n(d) Tetraammineaquabromidocobalt(III) sulphate",
 ["tetraammineaquachloridocobalt(III) chloride","tetraaquadichloridochromium(III) chloride","triamminetriaquachromium(III) chloride","tetraammineaquabromidocobalt(III) sulphate/tetraammineaquabromidocobalt(III) sulfate"],"Ligands go in alphabetical order (ammine, aqua, bromido, chlorido). Ignore di, tri, tetra while ordering.")
W(NO,'medium',3,"2026:56/3,56/4;2025:56/1,56/2,56/6,56/7,56/S C;2024:56/2,56/5;2023:56/4,VI,VI C;2022:56/3",
 ["[Co(en)2Cl2]^+: dichloridobis(ethane-1,2-diamine)cobalt(III) ion. (2023)","[PtCl2(en)2]^2+: dichloridobis(ethane-1,2-diamine)platinum(IV) ion. (2025, 2024, 2023)","[PtCl2(en)2](NO3)2: dichloridobis(ethane-1,2-diamine)platinum(IV) nitrate. (2024)","[CrCl2(en)2]Cl: dichloridobis(ethane-1,2-diamine)chromium(III) chloride. (2025)","[Fe(en)2Cl2]^+: dichloridobis(ethane-1,2-diamine)iron(III) ion. With Cl^- outside it is the chloride. (2025)","[CoCl2(en)2]SO4: dichloridobis(ethane-1,2-diamine)cobalt(IV) sulphate. (2025)"],
 "Write the IUPAC names:\n(a) [CoBr2(en)2]^+\n(b) [PtCl2(en)2]SO4\n(c) [Co(en)3]2(SO4)3",
 "(a) Dibromidobis(ethane-1,2-diamine)cobalt(III) ion\n(b) Dichloridobis(ethane-1,2-diamine)platinum(IV) sulphate\n(c) Tris(ethane-1,2-diamine)cobalt(III) sulphate",
 ["dibromidobis(ethane-1,2-diamine)cobalt(III)","dichloridobis(ethane-1,2-diamine)platinum(IV)","tris(ethane-1,2-diamine)cobalt(III)"],"Use bis and tris (not di and tri) for ethane-1,2-diamine, because its name already has a number word in it.")
W(NO,'medium',1,"2025:56/1,56/S C;2024:56/3;2023:56/4",
 [],
 "Write the IUPAC name of [Co(H2O)(CN)(en)2]^2+.",
 "Aquacyanidobis(ethane-1,2-diamine)cobalt(III) ion\nCheck: x + 0 – 1 + 0 = +2, so Co is +3.",
 ["aquacyanidobis(ethane-1,2-diamine)cobalt(III)"],"The name begins with aqua, then cyanido, then ethane-1,2-diamine: a, c, e.")
W(NO,'medium',3,"2026:56/4;2025:56/1,VI,56/S C;2024:56/5,56/S C;2023:56/2,56/4;2022:56/3",
 ["[Co(NH3)4Cl(ONO)]Cl: tetraamminechloridonitrito-O-cobalt(III) chloride. (2024)","[Cr(NH3)4Cl(ONO)]^+: tetraamminechloridonitrito-O-chromium(III) ion. (2025) As the nitrate [Cr(NH3)4(ONO)Cl]NO3: tetraamminechloridonitrito-O-chromium(III) nitrate. (2026)","[Pt(NH3)2Cl(ONO)]: diamminechloridonitrito-O-platinum(II). (2025)","MCQ: [Co(NH3)5(NO2)]Cl2 is pentaamminenitrito-N-cobalt(III) chloride; [Co(NH3)5(ONO)]Cl2 is pentaamminenitrito-O-cobalt(III) chloride. (2024 Compartment)"],
 "Write the IUPAC names:\n(a) [Co(NH3)5(ONO)]^2+\n(b) [Co(NH3)4Cl(NO2)]Cl\n(c) [Pt(NH3)2Cl(NO2)]",
 "(a) Pentaamminenitrito-O-cobalt(III) ion\n(b) Tetraamminechloridonitrito-N-cobalt(III) chloride\n(c) Diamminechloridonitrito-N-platinum(II)",
 ["pentaamminenitrito-O-cobalt(III)","tetraamminechloridonitrito-N-cobalt(III) chloride","diamminechloridonitrito-N-platinum(II)"],"The donor atom is written first in the formula: NO2 means nitrito-N, ONO means nitrito-O.")
W(NO,'easy',2,"2026:56/1,56/5;2025:56/1,56/6;2024:56/5;2023:56/4,56/C C,VI C;2022:56/5",
 ["K3[Co(C2O4)3]: potassium trioxalatocobaltate(III). (2023 Compartment)","K3[Al(C2O4)3]: potassium trioxalatoaluminate(III). (2023)","[Cr(C2O4)3]^3-: trioxalatochromate(III) ion. (2025)"],
 "Write the IUPAC names:\n(a) K3[Cr(C2O4)3]\n(b) K3[Fe(C2O4)3]",
 "(a) Potassium trioxalatochromate(III)\n(b) Potassium trioxalatoferrate(III)",
 ["potassium trioxalatochromate(III)","potassium trioxalatoferrate(III)"],"When the complex ion is negative, the metal name ends in -ate; iron becomes ferrate.")
W(NO,'medium',4,"2026:56/3,56/4,56/5;2025:56/1,56/2;2024:56/5,VI C;2023:56/2,56/C C,VI;2022:56/5,56/6 C",
 ["[NiCl4]^2-: tetrachloridonickelate(II) ion. (2022 Compartment)","[Ni(CN)4]^2-: tetracyanidonickelate(II) ion. (2025) K2[Ni(CN)4]: potassium tetracyanidonickelate(II). (2023 Compartment)","[PtCl4]^2-: tetrachloridoplatinate(II) ion. (2025)","[Zn(OH)4]^2-: tetrahydroxidozincate(II) ion. (2024)","K2[NiCl4]: potassium tetrachloridonickelate(II). (2023)","K4[Mn(CN)6]: potassium hexacyanidomanganate(II). (2024 Compartment)","Na[Ag(CN)2]: sodium dicyanidoargentate(I). (2026)"],
 "Write the IUPAC names:\n(a) K3[Fe(CN)6]\n(b) K2[PdCl4]\n(c) K2[Zn(OH)4]\n(d) (NH4)2[CoF4]",
 "(a) Potassium hexacyanidoferrate(III)\n(b) Potassium tetrachloridopalladate(II)\n(c) Potassium tetrahydroxidozincate(II)\n(d) Ammonium tetrafluoridocobaltate(II)",
 ["potassium hexacyanidoferrate(III)","potassium tetrachloridopalladate(II)","potassium tetrahydroxidozincate(II)","ammonium tetrafluoridocobaltate(II)"],"Negative ligands end in -ido: cyanido, chlorido, hydroxido, fluorido.")
W(NO,'medium',1,"2026:56/1,56/4,56/7 C",
 [],
 "Write the IUPAC name of [Ag(NH3)2][Ag(CN)2].",
 "Diamminesilver(I) dicyanidoargentate(I)",
 ["diamminesilver(I) dicyanidoargentate(I)"],"Here the cation and the anion are both complex ions. Name the cation first; only the anion takes -ate.")
M(NO,'easy',"2026:56/2;2025:56/1;2024:56/4;2022:56/4",
 ["[Pt(NH3)2Cl2]^2+: diamminedichloridoplatinum(IV) ion. (2025, 2024)"],
 "What is the correct IUPAC name of [Pt(NH3)2Cl2]?",
 ["Diamminedichloridoplatinum(IV)","Dichloridodiammineplatinum(II)","Diamminedichloridoplatinum(II)","Dichloridodiammineplatinum(IV)"],2,
 "The complex is neutral: x + 0 + 2(–1) = 0, so Pt is +2. Ammine comes before chlorido in alphabetical order.\nKey idea: Check two things: the order of ligands and the oxidation state.",["With charge 2+ on the same complex, Pt becomes +4."])
W(NO,'medium',4,"2026:56/7 C;2025:56/1,56/7;2024:VI;2022:56/5,VI,56/6 C,VI C",
 ["Hexaammineplatinum(II) chloride: [Pt(NH3)6]Cl2. (2022) Hexaammineplatinum(IV) chloride: [Pt(NH3)6]Cl4. (2024)","Hexaamminenickel(II) chloride: [Ni(NH3)6]Cl2. (2026 Compartment)","Write the IUPAC name of [Co(NH3)5(CO3)]Cl: pentaamminecarbonatocobalt(III) chloride. (2025)"],
 "Write the formulas:\n(a) Hexaamminecobalt(III) chloride\n(b) Pentaamminechloridocobalt(III) chloride\n(c) Pentaamminecarbonatocobalt(III) chloride\n(d) Pentaamminenitrito-N-cobalt(III) ion",
 "(a) [Co(NH3)6]Cl3\n(b) [Co(NH3)5Cl]Cl2\n(c) [Co(NH3)5(CO3)]Cl\n(d) [Co(NH3)5(NO2)]^2+",
 ["[Co(NH3)6]Cl3","[Co(NH3)5Cl]Cl2/[CoCl(NH3)5]Cl2","[Co(NH3)5(CO3)]Cl/[Co(NH3)5CO3]Cl/[Co(CO3)(NH3)5]Cl","[Co(NH3)5(NO2)]^2+/[Co(NH3)5NO2]^2+/[Co(NO2)(NH3)5]^2+"],"First find the charge on the complex ion, then add enough Cl^- to balance it. In (c): +3 – 2 = +1, so one Cl^-.")
W(NO,'medium',2,"2026:56/4;2023:56/2;2022:56/1",
 [],
 "Write the formulas:\n(a) Dichloridobis(ethane-1,2-diamine)cobalt(III) ion\n(b) Dichloridobis(ethane-1,2-diamine)platinum(IV) nitrate",
 "(a) [CoCl2(en)2]^+\n(b) [PtCl2(en)2](NO3)2\nHere en = ethane-1,2-diamine, H2N–CH2–CH2–NH2.",
 ["[CoCl2(en)2]^+/[Co(en)2Cl2]^+","[PtCl2(en)2](NO3)2/[Pt(en)2Cl2](NO3)2"],"Pt is +4 and the two Cl^- take away 2, so the cation is 2+ and needs two NO3^- ions.")
W(NO,'easy',1,"2024:56/1,VI;2022:56/5",
 ["Tetrahydroxidozincate(II) ion: [Zn(OH)4]^2-. (2022)"],
 "Write the formula of potassium tetrahydroxidozincate(II).",
 "Zn^2+ with 4 OH^- gives the ion [Zn(OH)4]^2-, so two K^+ are needed.\nFormula: K2[Zn(OH)4]",
 ["K2[Zn(OH)4]"],"The ending -ate tells you that the complex ion is negative.")
M(NO,'medium',"2023:56/1,56/2",
 ["Write the formula of iron(III) hexacyanidoferrate(II): Fe4[Fe(CN)6]3. (2023)"],
 "What is the formula of iron(III) hexacyanidoferrate(II)?",
 ["Fe4[Fe(CN)6]3","Fe2[Fe(CN)6]3","Fe[Fe(CN)6]","Fe3[Fe(CN)6]2"],0,
 "The cation is Fe^3+ and the anion is [Fe(CN)6]^4-. To balance 3+ and 4–, take 4 cations and 3 anions.\nKey idea: Find the two charges first, then cross them.",["The anion has Fe in the +2 state, so its charge is +2 – 6 = –4."])
W(NO,'hard',1,"2026:56/4",
 [],
 "Write the formula of mercury(I) tetrathiocyanato-S-cobaltate(III).",
 "Hg[Co(SCN)4]\nThe ligand is SCN^- bonded through S. Co^3+ with 4 SCN^- gives the ion [Co(SCN)4]^-, which needs one Hg(I).",
 ["Hg[Co(SCN)4]"],"This is the simplest formula, as in NCERT and the CBSE marking scheme. The mercury(I) ion really exists as Hg2^2+, so the full formula is Hg2[Co(SCN)4]2.")
# ---------- Isomerism
W(IS,'easy',1,"2026:VI C;2025:56/S C;2024:56/5;2023:56/1,56/3,56/4,VI,56/C C",
 ["MCQ: [Co(NH3)5Br]SO4 and [Co(NH3)5SO4]Br: ionisation isomerism. (2023, 2023 Compartment)","MCQ: [Co(NH3)5(NO3)]SO4 and [Co(NH3)5(SO4)]NO3: ionisation isomerism. (2026 Compartment, 2023)","[Cr(H2O)5Br]SO4 shows ionisation isomerism with [Cr(H2O)5SO4]Br. (2023)","[Co(NH3)5Br]SO4 alone: ionisation isomerism. (2025 Compartment)","Write the IUPAC name of the ionisation isomer of [Co(NH3)5(SO4)]Cl: pentaamminechloridocobalt(III) sulphate. (2023)"],
 "What type of isomerism is shown by [Co(NH3)5Cl]SO4 and [Co(NH3)5SO4]Cl? Why?",
 "Ionisation isomerism.\nThe ligand and the counter ion have changed places, so the two compounds give different ions in solution: SO4^2- from the first and Cl^- from the second.",
 ["ionisation isomerism/ionization isomerism/ionisation","different ions"],"Swap the ion outside the bracket with a ligand inside, and you have the ionisation isomer.")
W(IS,'medium',1,"2026:56/1;2024:VI C;2023:56/5",
 ["Assertion–Reason: [Co(NH3)5SO4]Cl gives a white precipitate with AgNO3; it dissociates to give Cl^- and SO4^2- ions. A is true, R is false: SO4 is inside the bracket and is not set free. (2024 Compartment, 2023)"],
 "Give a chemical test to show that [Co(NH3)5SO4]Cl and [Co(NH3)5Cl]SO4 are ionisation isomers.",
 "Add AgNO3 solution: [Co(NH3)5SO4]Cl gives a white precipitate of AgCl; [Co(NH3)5Cl]SO4 does not.\nOr add BaCl2 solution: [Co(NH3)5Cl]SO4 gives a white precipitate of BaSO4; [Co(NH3)5SO4]Cl does not.",
 ["AgNO3/BaCl2","white precipitate","AgCl/BaSO4"],"Only the ion outside the bracket is free, so only that ion gives a test.")
W(IS,'easy',1,"2026:VI;2025:56/2,56/6,VI C;2024:56/1,56/3;2023:56/3,56/4",
 ["MCQ: which shows linkage isomerism: [Co(NH3)3Cl3], [Co(NH3)5(CO3)]Cl, [Co(NH3)5NO2](NO3)2 or [Co(en)3]Cl3? [Co(NH3)5NO2](NO3)2. (2023)","MCQ: which shows linkage isomerism: [Co(NH3)5Cl]^2+, [Co(NH3)4Cl2]Br2, [Co(H2O)6]^3+ or [Co(NH3)5(ONO)]^2+? [Co(NH3)5(ONO)]^2+. (2025)","MCQ: which ligand can show linkage isomerism: NH3, SO4^2-, NO2^- or C2O4^2-? NO2^-. (2024)","[Co(NH3)5(SCN)]^2+: linkage isomerism. (2025 Compartment)","Name the isomerism shown when an ambidentate ligand is attached to the metal. Linkage. Example of the ligand: CN^-, NO2^- or SCN^-. (2023)"],
 "What type of isomerism is shown by [Co(NH3)5(NO2)]^2+ and [Co(NH3)5(ONO)]^2+? Why?",
 "Linkage isomerism.\nNO2^- is an ambidentate ligand. It bonds to Co through N in the first complex and through O in the second.",
 ["linkage isomerism/linkage","ambidentate","through N/N","through O/O"],"In NCERT, the red form of [Co(NH3)5(NO2)]Cl2 is bonded through O and the yellow form through N.")
W(IS,'medium',1,"2025:56/7;2023:56/5",
 [],
 "Write the IUPAC name of the linkage isomer of [Co(NH3)5(NO2)]Cl2.",
 "In the isomer the ligand bonds through O: [Co(NH3)5(ONO)]Cl2.\nName: pentaamminenitrito-O-cobalt(III) chloride",
 ["pentaamminenitrito-O-cobalt(III) chloride"],"Read the question twice: it asks for the name of the isomer, not of the given compound (nitrito-N).")
W(IS,'easy',1,"2025:56/1,56/4,56/S C;2024:56/2;2023:56/4",
 ["MCQ: [Co(NH3)6][Cr(CN)6] and [Cr(NH3)6][Co(CN)6]: coordination isomerism. (2023)","Name the isomerism only. (2025, 2025 Compartment, 2024)"],
 "Name the type of isomerism shown by [Co(NH3)6][Cr(CN)6] and write the formula of its isomer.",
 "Coordination isomerism.\nIsomer: [Cr(NH3)6][Co(CN)6]\nThe ligands are exchanged between the two metal ions.",
 ["coordination isomerism/coordination","[Cr(NH3)6][Co(CN)6]"],"It is possible only when both the cation and the anion are complex ions.")
M(IS,'easy',"2024:56/5;2023:56/4,VI C",
 ["[Cr(H2O)6]Cl3 and [Cr(H2O)5Cl]Cl2·H2O: hydrate (solvate) isomerism. (2024)","MCQ: how many hydrate isomers are possible for CrCl3·6H2O: six, four, three or two? CBSE key: three, the ones known: [Cr(H2O)6]Cl3, [Cr(H2O)5Cl]Cl2·H2O and [Cr(H2O)4Cl2]Cl·2H2O. (2023 Compartment)"],
 "Which isomerism is shown by [Cr(H2O)6]Cl3, [Cr(H2O)5Cl]Cl2·H2O and [Cr(H2O)4Cl2]Cl·2H2O?",
 ["Linkage isomerism","Geometrical isomerism","Ionisation isomerism","Hydrate isomerism"],3,
 "They differ in how many water molecules are bonded to Cr and how many are free in the crystal.\nKey idea: See what happens to the H2O molecules from one formula to the next.",["Hydrate isomerism is also called solvate isomerism when the solvent is water."])
W(IS,'easy',1,"2026:56/2,56/5;2025:56/4,56/S C;2024:56/1;2023:56/C C",
 ["MCQ: [Co(en)3]^3+ shows optical isomerism. (2023 Compartment)","Draw the isomers. Two mirror-image forms, d and l: in each, three en rings join six corners of the octahedron, turned like a propeller in opposite directions. (2025)"],
 "What type of isomerism is shown by [Co(en)3]Cl3? Give the reason.",
 "Optical isomerism.\nThe ion [Co(en)3]^3+ has no plane of symmetry, so its mirror image cannot be superimposed on it. It exists as d and l forms.",
 ["optical isomerism/optical","mirror image/non-superimposable/plane of symmetry"],"All three ligands are the same, so there are no cis and trans forms.")
W(IS,'easy',1,"2026:56/2,56/5;2023:56/C C",
 ["MCQ: [Pt(NH3)2Cl2] shows geometrical isomerism. (2023 Compartment)","[Pt(NH3)2Cl2]: geometrical (cis–trans) isomerism. (2026)"],
 "What type of isomerism is shown by the square planar complex [Pt(NH3)(H2O)Cl2]? Describe the isomers.",
 "Geometrical (cis–trans) isomerism.\ncis: the two Cl are next to each other (90°).\ntrans: the two Cl are opposite each other (180°).",
 ["geometrical isomerism/geometrical/cis-trans","cis","trans"],"Square planar MA2B2 and MA2BC types both show cis–trans isomerism.")
M(IS,'medium',"2025:56/6;2024:56/2,56/3",
 ["[CoCl2(en)2]^+ shows geometrical isomerism: Cl atoms cis or trans. (2024)"],
 "Which complex shows geometrical isomerism?",
 ["[Co(NH3)6]^3+","[Co(NH3)4Cl2]^+","[Co(NH3)5Cl]^2+","[Co(NH3)5(ONO)]^2+"],1,
 "The two Cl can be next to each other (cis) or opposite (trans). In the others, all positions of the ligand are the same.\nKey idea: Check if two like ligands can sit in different relative positions.",["Octahedral MA5B has only one arrangement."])
W(IS,'medium',2,"2024:56/4,56/S C",
 ["The same for [Pt(NH3)2Cl2]^2+: cis (Cl next to each other) and trans (Cl opposite). (2024)","The same for [MnBr2Cl2]^2-. Marking scheme: cis and trans square planar forms. In fact Mn^2+ with Br^- and Cl^- is tetrahedral, and a tetrahedral complex has no geometrical isomers. (2024 Compartment)"],
 "Describe the structures of the geometrical isomers of [Pt(NH3)2Cl2].",
 "The complex is square planar with Pt at the centre.\ncis isomer: the two Cl are at neighbouring corners (90° apart), and the two NH3 are also neighbours.\ntrans isomer: the two Cl are at opposite corners (180° apart), and the two NH3 are also opposite.",
 ["square planar","cis","trans","opposite","neighbouring corners/neighbouring/neighbours/adjacent"],"In your drawing, keep like ligands on the same side for cis and across the metal for trans.")
W(IS,'medium',3,"2025:56/4,56/5,56/7;2024:56/4;2023:56/2,56/4",
 ["Draw the geometrical isomers of [PtCl2(en)2]^2+: cis (Cl–Pt–Cl 90°) and trans (Cl–Pt–Cl 180°). (2024, 2023)","Draw the geometrical isomer of [Pt(en)2Cl2]^2+ that is optically inactive: trans, with the two Cl opposite. (2025)","Why is trans-[Co(en)2Cl2]^+ optically inactive? It has a plane of symmetry, so its mirror image is superimposable. (2025)","Draw the possible isomers of [Co(en)2Cl2]^+: trans, and cis as a d and l pair. (2025)"],
 "Describe the geometrical isomers of [Co(en)2Cl2]^+. Which one is optically inactive, and why?",
 "The complex is octahedral.\ncis isomer: the two Cl are next to each other (90°).\ntrans isomer: the two Cl are opposite each other (180°), and the two en rings lie in one plane around Co.\nThe trans isomer is optically inactive. It has a plane of symmetry, so its mirror image is superimposable on it.",
 ["cis","trans","trans isomer is optically inactive/inactive","plane of symmetry/superimposable"],"For M(en)2X2 remember: cis is optically active, trans is not. With Co^3+ the charge of this ion is 1+.")
W(IS,'medium',2,"2026:56/7 C;2025:56/1;2024:56/2",
 ["Is there an optical isomer of [Fe(en)2Cl2]Cl? Yes, the cis form exists as a d and l pair. (2025)","Draw the geometrical isomer of [CoCl2(en)2]^+ that is optically active: cis, with the two Cl next to each other. (2026 Compartment)"],
 "Describe the structures of the optical isomers of [PtCl2(en)2]^2+.",
 "Only the cis form is optically active.\nIn it the two Cl are next to each other (90°) and the two en rings take the other four positions.\nIt has no plane of symmetry, so there are two non-superimposable mirror images: the d form and the l form.",
 ["cis","two Cl next to each other/next to each other","mirror images","d form/l form/d and l"],"Draw one cis structure, put a mirror line beside it, and draw the reflection.")
M(IS,'medium',"2025:56/6;2023:56/3,56/5",
 ["MCQ: optical isomerism is not shown by which one: trans-[Co(en)2Cl2]^+, cis-[Co(en)2Cl2]^+, [Cr(ox)3]^3- or [Cr(en)3]^3+? The trans form. (2023)","Assertion–Reason: trans-[CrCl2(ox)2]^3- shows optical isomerism; optical isomerism is common in octahedral complexes with didentate ligands. A is false, R is true. (2023)"],
 "Which complex ion is not optically active?",
 ["trans-[Co(en)2Cl2]^+","cis-[Co(en)2Cl2]^+","[Co(ox)3]^3-","[Co(en)3]^3+"],0,
 "The trans form has a plane of symmetry, so its mirror image is the same as itself. The other three have no plane of symmetry.\nKey idea: Look for a plane of symmetry.",["Having didentate ligands is not enough: the arrangement matters."])
M(IS,'hard',"2026:56/4",
 [],
 "How many stereoisomers are possible for [Co(en)2Cl2]Cl?",
 ["1","2","3","4"],2,
 "There is one trans form (optically inactive), and the cis form exists as a d and l pair: 1 + 2 = 3.\nKey idea: Count geometrical isomers first, then the mirror images of each.",["Do not stop at cis and trans: the cis form counts twice."])
W(IS,'medium',2,"2026:56/4;2025:56/4",
 ["Name the isomerism of [Co(NH3)3(NO2)3] and describe the isomers. Geometrical: facial (three NO2 at the corners of one face) and meridional (three NO2 around the middle of the octahedron). (2025)"],
 "How many geometrical isomers are possible for (a) [Cr(C2O4)3]^3- and (b) [Co(NH3)3Cl3]? Explain.",
 "(a) Zero. All three ligands are the same and didentate, so only one arrangement is possible (it shows optical isomerism).\n(b) Two:\nfacial (fac): the three Cl are at the corners of one face of the octahedron;\nmeridional (mer): the three Cl lie around the meridian of the octahedron.",
 ["zero/nil/no/0","two/2","facial/fac","meridional/mer"],"fac and mer isomers appear only in octahedral MA3B3 complexes.")
W(IS,'medium',1,"2026:VI;2024:56/3",
 [],
 "Why is geometrical isomerism not possible in tetrahedral complexes that have two different types of unidentate ligands?",
 "In a tetrahedron all four positions are next to each other. The relative positions of the ligands around the metal are the same in every arrangement, so cis and trans forms are not possible.",
 ["relative positions/all four positions are next to each other/equivalent/adjacent","cis and trans"],"Square planar MA2B2 has neighbouring and opposite corners, so it does show cis–trans isomerism.")
# ---------- VBT
W(VB,'medium',3,"2026:56/4,VI C;2025:56/2,VI;2024:56/2,56/4;2023:56/C C;2022:56/2,VI C",
 ["Is [Co(NH3)6]^3+ an inner or outer orbital complex? Inner: it uses 3d orbitals (d^2sp3). (2024)","Write only the hybridisation and magnetic character: d^2sp3, diamagnetic. (2026 Compartment, 2025, 2022)","The same for [Co(ox)3]^3-: oxalate pairs up the electrons of Co^3+, so d^2sp3, diamagnetic. (2022 Compartment)","MCQ: which hybridisation goes with a low spin complex: sp3d, sp3, sp3d^2 or d^2sp3? d^2sp3. (2024)"],
 "Using valence bond theory, give the hybridisation, shape and magnetic behaviour of [Co(NH3)6]^3+. Is it a high spin or a low spin complex?\n(Atomic number of Co = 27)",
 "Co^3+: 3d^6. NH3 makes the six 3d electrons pair up, so two 3d orbitals become empty.\nHybridisation: d^2sp3\nShape: octahedral\nNo unpaired electron: diamagnetic\nIt is a low spin (inner orbital) complex.",
 ["d^2sp3","octahedral","diamagnetic","low spin"],"d^2sp3 means inner 3d orbitals are used; sp3d^2 means outer 4d orbitals are used.")
W(VB,'medium',3,"2024:56/3,56/4;2023:56/2,VI C;2022:56/3,56/6 C",
 ["Is [CoF6]^3- diamagnetic or paramagnetic, and why? Paramagnetic: F^- does not pair the electrons, so unpaired electrons are present. (2024)","Which is the high spin complex: [CoF6]^3- or [Co(C2O4)3]^3-? [CoF6]^3-. (2024)","Write only the hybridisation and magnetic behaviour: sp3d^2, paramagnetic. (2023, 2023 Compartment, 2022)"],
 "Write the hybridisation, shape and magnetic character of [CoF6]^3-.\n(Atomic number of Co = 27)",
 "Co^3+: 3d^6. F^- is a weak field ligand and does not pair up the electrons, so outer 4d orbitals are used.\nHybridisation: sp3d^2\nShape: octahedral\nFour unpaired electrons: paramagnetic (high spin)",
 ["sp3d^2","octahedral","paramagnetic"],"Same Co^3+ ion as in [Co(NH3)6]^3+. Only the strength of the ligand is different.")
W(VB,'medium',2,"2026:VI,VI C;2023:VI;2022:56/2,VI C",
 [],
 "Write the hybridisation and magnetic behaviour of [FeF6]^3-.\n(Atomic number of Fe = 26)",
 "Fe^3+: 3d^5. F^- is a weak field ligand, so the five electrons stay unpaired and outer 4d orbitals are used.\nHybridisation: sp3d^2\nMagnetic behaviour: paramagnetic (5 unpaired electrons)",
 ["sp3d^2","paramagnetic"],"With d^5 and a weak ligand, every 3d orbital has one electron, so no 3d orbital is empty.")
W(VB,'medium',2,"2026:56/7 C;2025:56/2,56/6,VI,56/S C;2024:56/2,56/3;2023:56/3,VI C;2022:56/3",
 ["Predict the hybridisation only: sp3. (2025)","Write the geometry and magnetic behaviour: tetrahedral, diamagnetic. (2024, 2023)"],
 "Using valence bond theory, explain the hybridisation, geometry and magnetic behaviour of [Ni(CO)4].\n(Atomic number of Ni = 28)",
 "Ni is in the zero oxidation state: 3d^8 4s^2. CO is a strong field ligand and pushes the 4s electrons into 3d, giving 3d^10.\nThe empty 4s and three 4p orbitals mix: sp3 hybridisation, tetrahedral geometry.\nNo unpaired electron: diamagnetic",
 ["sp3","tetrahedral","diamagnetic"],"Nickel is Ni(0) here, not Ni^2+. Start from the 10 outer electrons.")
W(VB,'medium',2,"2026:VI;2025:56/S C;2024:56/S C;2023:56/1;2022:56/1,VI",
 ["MCQ: the geometry of the diamagnetic complex [Ni(CN)4]^2- is square planar. (2024 Compartment)","Write the hybridisation and geometry: dsp2, square planar. (2022)"],
 "Predict the hybridisation, geometry and magnetic character of [Ni(CN)4]^2-.\n(Atomic number of Ni = 28)",
 "Ni^2+: 3d^8. CN^- is a strong field ligand and pairs up the two unpaired electrons, so one 3d orbital becomes empty.\nHybridisation: dsp2\nGeometry: square planar\nNo unpaired electron: diamagnetic",
 ["dsp2","square planar","diamagnetic"],"dsp2 uses one 3d, one 4s and two 4p orbitals: four orbitals for four ligands.")
W(VB,'medium',2,"2026:VI C;2025:56/1,56/2,56/5,56/S C;2024:56/S C;2022:56/2",
 ["MCQ: the geometry of the paramagnetic complex [NiCl4]^2- is tetrahedral. (2024 Compartment)"],
 "Explain the hybridisation, geometry and magnetic character of [NiCl4]^2- using valence bond theory.\n(Atomic number of Ni = 28)",
 "Ni^2+: 3d^8. Cl^- is a weak field ligand and cannot pair the two unpaired 3d electrons, so no 3d orbital is free.\nOne 4s and three 4p orbitals mix: sp3 hybridisation, tetrahedral geometry.\nTwo unpaired electrons: paramagnetic",
 ["sp3","tetrahedral","paramagnetic","two unpaired electrons/2 unpaired electrons/unpaired electrons"],"sp3 does not tell you the magnetic behaviour: [Ni(CO)4] is also sp3 but diamagnetic.")
W(VB,'medium',2,"2026:56/1,56/5;2023:56/3,56/4",
 ["Write the oxidation state and hybridisation of Fe in [Fe(CN)6]^3-: +3, d^2sp3. (2026)","Predict its geometry and magnetic nature: octahedral, paramagnetic. (2023)"],
 "Explain the hybridisation, geometry and magnetic behaviour of [Fe(CN)6]^3- using valence bond theory.\n(Atomic number of Fe = 26)",
 "Fe^3+: 3d^5. CN^- is a strong field ligand and pairs up the electrons, so two 3d orbitals become empty.\nHybridisation: d^2sp3\nGeometry: octahedral\nOne unpaired electron is left: paramagnetic",
 ["d^2sp3","octahedral","paramagnetic","one unpaired electron/1 unpaired electron"],"Five electrons can never all pair up, so a d^5 complex is always paramagnetic.")
W(VB,'medium',2,"2025:56/1;2023:VI C;2022:56/4",
 ["Why is [Fe(CN)6]^3- weakly paramagnetic but [Fe(CN)6]^4- diamagnetic? Fe^3+ (3d^5) keeps one unpaired electron after pairing; in Fe^2+ (3d^6) all electrons are paired. (2022)"],
 "Write the hybridisation and magnetic behaviour of [Fe(CN)6]^4-.\n(Atomic number of Fe = 26)",
 "Fe^2+: 3d^6. CN^- pairs up all six electrons in three 3d orbitals, so two 3d orbitals become empty.\nHybridisation: d^2sp3\nNo unpaired electron: diamagnetic",
 ["d^2sp3","diamagnetic"],"Check the charge: 4– means Fe^2+ (d^6), 3– means Fe^3+ (d^5).")
W(VB,'medium',2,"2026:56/5",
 [],
 "Write the oxidation state and hybridisation of the central metal in (a) [Fe(H2O)6]^3+ and (b) [Cr(NH3)6]^3+.\n(Atomic numbers: Cr = 24, Fe = 26)",
 "(a) Fe is +3 (3d^5). H2O does not pair up the electrons: sp3d^2.\n(b) Cr is +3 (3d^3). Two 3d orbitals are already empty: d^2sp3.",
 ["+3/Fe^3+/Cr^3+","sp3d^2","d^2sp3"],"Cr^3+ always has two empty 3d orbitals, so no pairing is needed for d^2sp3.")
W(VB,'hard',5,"2025:56/1",
 [],
 "For the complex [Fe(en)2Cl2]Cl give:\n(a) the oxidation number of iron\n(b) the hybridisation and shape\n(c) the magnetic behaviour\n(d) whether it has an optical isomer; if yes, describe it\n(e) the IUPAC name\n(Atomic number of Fe = 26)",
 "(a) x + 0 – 2 = +1, so Fe is +3\n(b) d^2sp3, octahedral\n(c) Paramagnetic: 3d^5 has one unpaired electron after pairing\n(d) Yes. The cis isomer (two Cl next to each other) has a non-superimposable mirror image.\n(e) Dichloridobis(ethane-1,2-diamine)iron(III) chloride",
 ["+3/Fe^3+","d^2sp3","octahedral","paramagnetic","cis","dichloridobis(ethane-1,2-diamine)iron(III) chloride"],"The trans isomer has a plane of symmetry, so it has no optical isomer.")
W(VB,'medium',2,"2026:56/1;2025:56/4;2023:56/4,VI C",
 [],
 "[NiCl4]^2- is paramagnetic while [Ni(CO)4] is diamagnetic, though both are tetrahedral. Why?\n(Atomic number of Ni = 28)",
 "In [NiCl4]^2-, Ni is +2 (3d^8). Cl^- is a weak field ligand and does not pair the electrons, so two unpaired electrons remain: paramagnetic.\nIn [Ni(CO)4], Ni is zero (3d^8 4s^2). CO is a strong field ligand and pairs up all the electrons (3d^10): diamagnetic.",
 ["Cl^- is a weak field ligand/weak field","CO is a strong field ligand/strong field","unpaired electrons/unpaired"],"Write three things for each complex: oxidation state, ligand strength, unpaired electrons.")
W(VB,'medium',3,"2026:56/3;2022:56/4",
 ["For both ions write the hybridisation, the inner or outer orbital type and the magnetic behaviour. [NiCl4]^2-: sp3, outer, paramagnetic. [Ni(CN)4]^2-: dsp2, inner, diamagnetic. (2026)"],
 "[Ni(CN)4]^2- is square planar and diamagnetic, but [NiCl4]^2- is tetrahedral and paramagnetic. Explain. Which one is the inner orbital complex?\n(Atomic number of Ni = 28)",
 "Ni is +2 (3d^8) in both.\n[Ni(CN)4]^2-: CN^- is a strong field ligand and pairs the electrons. One 3d orbital is free, so dsp2: square planar, diamagnetic.\n[NiCl4]^2-: Cl^- is a weak field ligand and cannot pair the electrons. So sp3: tetrahedral, two unpaired electrons, paramagnetic.\n[Ni(CN)4]^2- is the inner orbital complex because it uses a 3d orbital.",
 ["dsp2","sp3","strong field","weak field","[Ni(CN)4]^2- is the inner orbital complex/inner orbital"],"The metal ion is the same in both; the ligand decides everything here.")
W(VB,'medium',2,"2025:56/5;2023:56/5",
 ["Both are diamagnetic, but one is tetrahedral and the other square planar. Explain. (2023)"],
 "Why is [Ni(CN)4]^2- square planar while [Ni(CO)4] is tetrahedral, though both are diamagnetic?\n(Atomic number of Ni = 28)",
 "[Ni(CN)4]^2-: Ni is +2 (3d^8). CN^- pairs the electrons and leaves one 3d orbital empty, so the hybridisation is dsp2: square planar.\n[Ni(CO)4]: Ni is zero. CO pushes the 4s electrons into 3d, giving 3d^10. No 3d orbital is empty, so the hybridisation is sp3: tetrahedral.\nBoth have no unpaired electron, so both are diamagnetic.",
 ["dsp2","sp3","zero/0","+2/Ni^2+/3d^8"],"The oxidation state of Ni is the real difference: +2 against 0.")
W(VB,'medium',2,"2026:56/4;2025:56/2;2024:56/4;2023:56/3;2022:56/4",
 ["Find the shape and hybridisation of [Ni(NH3)6]^2+: octahedral, sp3d^2. (2024)"],
 "Explain why [Co(NH3)6]^3+ is an inner orbital complex but [Ni(NH3)6]^2+ is an outer orbital complex.\n(Atomic numbers: Co = 27, Ni = 28)",
 "Co^3+ is 3d^6. NH3 pairs up the electrons and leaves two 3d orbitals empty, so it forms d^2sp3 with inner 3d orbitals.\nNi^2+ is 3d^8. Pairing can empty only one 3d orbital, but two are needed. So it uses outer 4d orbitals: sp3d^2.",
 ["d^2sp3","sp3d^2","two 3d orbitals/3d orbitals","outer 4d orbitals/4d orbitals"],"The ligand is the same, so here the number of d electrons decides.")
W(VB,'medium',2,"2026:56/2,56/7 C;2025:56/6;2024:56/1;2023:56/5",
 ["The same with [Fe(CN)6]^3- and [Fe(H2O)6]^3+: H2O is a weak ligand, so sp3d^2, outer orbital. (2024)","Why is [Fe(H2O)6]^3+ strongly paramagnetic but [Fe(CN)6]^3- weakly paramagnetic? With H2O, 5 unpaired electrons stay; with CN^-, pairing leaves only 1. (2026)","For [FeF6]^3- and [Fe(CN)6]^4- write the hybridisation, the inner or outer orbital type and the magnetic behaviour. [FeF6]^3-: sp3d^2, outer, paramagnetic. [Fe(CN)6]^4-: d^2sp3, inner, diamagnetic. (2025)"],
 "Explain why [Fe(CN)6]^3- is an inner orbital complex whereas [FeF6]^3- is an outer orbital complex.\n(Atomic number of Fe = 26)",
 "Fe^3+ is 3d^5 in both.\n[Fe(CN)6]^3-: CN^- is a strong field ligand and pairs up the electrons. Two 3d orbitals become empty: d^2sp3, inner orbital.\n[FeF6]^3-: F^- is a weak field ligand and does not pair the electrons. Outer 4d orbitals are used: sp3d^2, outer orbital.",
 ["strong field","weak field","d^2sp3","sp3d^2"],"Inner orbital = (n–1)d orbitals used; outer orbital = nd orbitals used.")
W(VB,'medium',2,"2026:56/2;2025:VI C",
 [],
 "[Co(NH3)6]^3+ is diamagnetic whereas [CoF6]^3- is paramagnetic. Explain.\n(Atomic number of Co = 27)",
 "Co^3+ is 3d^6 in both.\nNH3 acts as a strong field ligand and pairs up all the electrons: no unpaired electron, so diamagnetic.\nF^- is a weak field ligand and cannot cause pairing: 4 unpaired electrons, so paramagnetic.",
 ["NH3 acts as a strong field ligand/strong field","F^- is a weak field ligand/weak field","no unpaired electron","4 unpaired electrons/four unpaired electrons/unpaired electrons"],"Name the ligand strength and the number of unpaired electrons to get both marks.")
W(VB,'medium',2,"2025:VI;2024:56/1",
 [],
 "[Cr(NH3)6]^3+ is paramagnetic while [Ni(CN)4]^2- is diamagnetic. Explain why.\n(Atomic numbers: Cr = 24, Ni = 28)",
 "Cr^3+ is 3d^3. The three electrons are in three different orbitals (t₂g^3), so there are 3 unpaired electrons: paramagnetic.\nNi^2+ is 3d^8. CN^- is a strong field ligand and pairs up the electrons: no unpaired electron, diamagnetic.",
 ["3 unpaired electrons/three unpaired electrons","strong field","no unpaired electron"],"With d^3, even a strong ligand cannot cause pairing because three t₂g orbitals are available.")
W(VB,'medium',2,"2026:56/2;2025:56/1",
 ["Explain the hybridisation, shape and magnetic property of [Fe(H2O)6]^2+: sp3d^2, octahedral, paramagnetic with 4 unpaired electrons. (2025)"],
 "[Fe(H2O)6]^2+ is paramagnetic whereas [Fe(CO)5] is diamagnetic. Explain.\n(Atomic number of Fe = 26)",
 "[Fe(H2O)6]^2+: Fe^2+ is 3d^6. H2O is a weak field ligand and the electrons do not pair up, so 4 unpaired electrons remain: paramagnetic.\n[Fe(CO)5]: Fe is zero (3d^6 4s^2). CO is a strong field ligand and pairs up all the electrons: diamagnetic.",
 ["weak field","strong field","pairs up/paired/pairing","unpaired electrons"],"In metal carbonyls such as [Fe(CO)5] the metal is in the zero oxidation state.")
W(VB,'medium',2,"2023:56/5;2022:56/4",
 ["[FeF6]^3-: n = 5, μ = 5.92 BM. (2022)","[Fe(H2O)6]^2+: n = 4, μ = 4.90 BM. (2022)","MCQ: magnetic moment of [NiCl4]^2-: n = 2, μ = 2.82 BM. (2023)"],
 "Calculate the spin only magnetic moment of [CoF6]^3-.\n(Atomic number of Co = 27)",
 "Co^3+ is 3d^6. F^- is a weak field ligand, so there is no pairing beyond the first pair: n = 4 unpaired electrons.\nμ = √[n(n + 2)] = √(4 × 6) = √24 = 4.90 BM",
 ["n = 4/4 unpaired electrons","4.90/4.9/4.89"],"First decide if the ligand is weak or strong, then count n. The formula comes last.")
M(VB,'medium',"2025:56/2;2024:56/3",
 ["MCQ: Co^3+ is diamagnetic in which case: octahedral with a strong field ligand, octahedral with a weak field ligand, square planar or tetrahedral? Octahedral with a strong field ligand (t₂g^6). (2024)"],
 "Which species is diamagnetic? (Atomic numbers: Fe = 26, Co = 27, Ni = 28)",
 ["[NiCl4]^2-","[Fe(CN)6]^3-","[Ni(CN)4]^2-","[CoF6]^3-"],2,
 "In [Ni(CN)4]^2-, CN^- pairs up all eight 3d electrons. Unpaired electrons in the others: [NiCl4]^2- 2, [Fe(CN)6]^3- 1, [CoF6]^3- 4.\nKey idea: An odd number of d electrons can never be diamagnetic.",["CN^- in the formula is not enough: [Fe(CN)6]^3- still has one unpaired electron."])
W(VB,'hard',1,"2025:56/1",
 [],
 "Co^2+ is easily oxidised to Co^3+ in the presence of a strong field ligand. Why?\n(Atomic number of Co = 27)",
 "Co^2+ is d^7. With a strong field ligand it becomes t₂g^6 eg^1, with one electron in the high energy eg level. This electron is lost easily.\nCo^3+ is then d^6 with the stable, completely filled t₂g^6 configuration.",
 ["d^7/3d^7/t₂g^6 eg^1","d^6/3d^6","t₂g^6/stable"],"Without a strong ligand, Co^2+ is the more stable ion in water.")
# ---------- CFT
W(CF,'easy',1,"2026:VI,VI C;2025:56/1,56/5,56/7,VI,56/S C,VI C;2024:56/1,VI,VI C;2022:56/5",
 [],
 "What is crystal field splitting energy?",
 "It is the energy difference between the two sets of d orbitals, t₂g and eg, that form when ligands approach the metal ion and split the degenerate d orbitals.\nIt is written Δ_o for octahedral and Δ_t for tetrahedral complexes.",
 ["energy difference/difference/energy required","t₂g and eg","degenerate d orbitals/d orbitals"],"Degenerate means having the same energy. Without ligands all five d orbitals are degenerate.")
W(CF,'easy',2,"2025:56/1,56/4,56/7,56/S C;2023:VI C;2022:56/5",
 ["How does the strength of the ligand affect the spin of the complex? Strong field: electrons pair up, low spin. Weak field: no pairing, high spin. (2025)","How can Δ_o and P tell a strong field ligand from a weak field ligand? Strong: Δ_o > P. Weak: Δ_o < P. (2025)"],
 "What is the spectrochemical series? Write the difference between a weak field ligand and a strong field ligand.",
 "Spectrochemical series: the arrangement of ligands in increasing order of field strength.\nWeak field ligand: small splitting, Δ_o < P, no pairing, forms high spin complexes, e.g. Cl^-, F^-.\nStrong field ligand: large splitting, Δ_o > P, electrons pair up, forms low spin complexes, e.g. CN^-, CO.",
 ["increasing order of field strength/field strength","small splitting/high spin/no pairing","large splitting/low spin/electrons pair up"],"The series is found by experiment, from the light absorbed by complexes with different ligands.")
W(CF,'easy',2,"2026:56/2,VI C;2025:56/5,VI;2024:56/2,56/4,56/5,56/S C;2023:56/5;2022:56/1,56/4,56/5",
 ["Is the d^4 complex with Δ_o < P high spin or low spin? High spin. (2024)","Only the case Δ_o < P: t₂g^3 eg^1. (2026, 2024, 2024 Compartment, 2022)","Only the case Δ_o > P: t₂g^4 eg^0. (2026, 2025, 2024, 2024 Compartment, 2023, 2022)"],
 "Using crystal field theory, write the electronic configuration of a d^4 ion in an octahedral field when (a) Δ_o < P and (b) Δ_o > P.",
 "(a) Δ_o < P: t₂g^3 eg^1. The fourth electron goes to eg (weak field, high spin).\n(b) Δ_o > P: t₂g^4 eg^0. The fourth electron pairs up in t₂g (strong field, low spin).",
 ["t₂g^3 eg^1","t₂g^4 eg^0/t₂g^4"],"P is the energy needed to pair two electrons in one orbital. The electron takes the cheaper way.")
W(CF,'easy',2,"2026:56/2;2025:56/2,56/6,56/S C;2024:56/3,56/4,VI,VI C;2023:56/5;2022:56/4,56/5",
 ["Only the case Δ_o < P: t₂g^3 eg^2. (2026, 2025, 2025 Compartment, 2024, 2023, 2022)","Only the case Δ_o > P: t₂g^5 eg^0. (2025, 2023, 2022)","Write the configuration of the central metal in K4[Mn(CN)6]: Mn^2+ is 3d^5 and CN^- is a strong field ligand, so t₂g^5 eg^0. (2024 Compartment)"],
 "On the basis of crystal field theory, write the electronic configuration of a d^5 ion in an octahedral field when (a) Δ_o > P and (b) Δ_o < P.",
 "(a) Δ_o > P: t₂g^5 eg^0 (strong field, low spin, 1 unpaired electron)\n(b) Δ_o < P: t₂g^3 eg^2 (weak field, high spin, 5 unpaired electrons)",
 ["t₂g^5 eg^0/t₂g^5","t₂g^3 eg^2"],"Check the total: the two powers must add up to 5.")
W(CF,'medium',2,"2025:56/4;2023:VI C",
 ["Write the configurations of Fe^3+ in an octahedral complex: strong field t₂g^5 eg^0, weak field t₂g^3 eg^2. (2023 Compartment)"],
 "How many unpaired electrons are there in octahedral complexes of Fe^3+ with (a) a strong field ligand and (b) a weak field ligand? Use crystal field theory.\n(Atomic number of Fe = 26)",
 "Fe^3+ is 3d^5.\n(a) Strong field: Δ_o > P, t₂g^5 eg^0: 1 unpaired electron\n(b) Weak field: Δ_o < P, t₂g^3 eg^2: 5 unpaired electrons",
 ["t₂g^5","1 unpaired electron/one unpaired electron","t₂g^3 eg^2","5 unpaired electrons/five unpaired electrons"],"Fe loses its two 4s electrons first, then one 3d electron.")
W(CF,'medium',1,"2026:56/1",
 [],
 "Using crystal field theory, write the electronic configuration of the central metal ion in (a) [CoF6]^3- and (b) [Co(NH3)6]^3+.\n(Atomic number of Co = 27)",
 "Co^3+ is 3d^6 in both.\n(a) F^- is a weak field ligand: t₂g^4 eg^2\n(b) NH3 pairs up the electrons: t₂g^6 eg^0",
 ["t₂g^4 eg^2","t₂g^6 eg^0/t₂g^6"],"t₂g^4 eg^2 has 4 unpaired electrons; t₂g^6 has none.")
W(CF,'medium',1,"2026:56/3,VI;2025:56/1,56/5,56/7;2023:56/1,56/3;2022:VI",
 ["Assertion–Reason: low spin tetrahedral complexes are rarely observed; the splitting energy is less than the pairing energy in tetrahedral complexes. Both true, and R explains A. (2023)"],
 "Why are low spin tetrahedral complexes rarely formed?",
 "In tetrahedral complexes the crystal field splitting energy is small (Δ_t < P). It is not large enough to force the electrons to pair up, so the complexes are high spin.",
 ["splitting energy is small/small/low/less than pairing energy","pair up/pairing"],"Δ_t is only 4/9 of Δ_o for the same metal, ligands and distances.")
M(CF,'easy',"2025:56/S C,VI C;2024:56/2;2023:56/4",
 ["Write the relation between Δ_t and Δ_o: Δ_t = (4/9) Δ_o. (2025 Compartment, 2024)"],
 "How is the crystal field splitting energy of a tetrahedral field (Δ_t) related to that of an octahedral field (Δ_o) for the same metal and ligands?",
 ["Δ_t = (4/9) Δ_o","Δ_t = (9/4) Δ_o","Δ_t = (3/4) Δ_o","Δ_t = 2 Δ_o"],0,
 "A tetrahedral complex has fewer ligands and they do not point directly at the d orbitals, so the splitting is smaller: 4/9 of Δ_o.\nKey idea: The tetrahedral splitting is always the smaller one.")
W(CF,'medium',2,"2026:56/5;2025:56/7,VI C;2024:56/1;2023:56/C C,VI C;2022:56/5",
 ["Why is [Ni(H2O)6]^2+ coloured? It has unpaired d electrons, so d–d transition is possible. (2026)","Why is [Sc(H2O)6]^3+ colourless? Sc^3+ is d^0: no electron for a d–d transition. (2026, 2022)","Why is [Ti(H2O)6]^4+ colourless? Ti^4+ is d^0, so no d–d transition. (2023 Compartment)"],
 "On the basis of crystal field theory, explain the violet colour of [Ti(H2O)6]^3+.\n(Atomic number of Ti = 22)",
 "Ti^3+ is 3d^1, so its one electron is in t₂g (t₂g^1 eg^0).\nThe electron absorbs light of the blue-green region and jumps to the eg level (t₂g^0 eg^1). This is a d–d transition.\nThe light that is not absorbed makes the complex look violet.",
 ["one electron/unpaired electron/3d^1/d^1","d–d transition/t₂g^0 eg^1","absorbs light/absorbs"],"The colour seen is the complementary colour of the light absorbed.")
W(CF,'medium',1,"2025:56/6,56/7",
 [],
 "What happens to the colour of [Ti(H2O)6]Cl3 when it is heated? Give the reason.",
 "It becomes colourless. On heating, water (the ligand) is lost. Without the ligand there is no crystal field splitting, so no d–d transition can take place.",
 ["colourless","water is lost/lost/removed/without the ligand/absence of ligand","no crystal field splitting/splitting"],"Anhydrous CuSO4 is white for the same reason; CuSO4·5H2O is blue.")
W(CF,'medium',2,"2026:56/7 C;2025:56/1;2024:56/S C;2023:56/5",
 ["The same with [Ni(H2O)6]^2+ (green) and [Ni(CO)4] (colourless): CO pairs all electrons (3d^10), so no d–d transition. (2023)","Why is [CoF6]^3- coloured but [Ni(CN)4]^2- colourless? [CoF6]^3- has 4 unpaired electrons and shows d–d transition; [Ni(CN)4]^2- has none. (2024 Compartment)"],
 "A solution of [Ni(H2O)6]^2+ is green but a solution of [Ni(CN)4]^2- is colourless. Explain.\n(Atomic number of Ni = 28)",
 "Ni^2+ is 3d^8 in both.\nH2O is a weak field ligand, so two unpaired electrons remain. They absorb visible light by d–d transition, and the solution looks green.\nCN^- is a strong field ligand and pairs up the electrons. There is no unpaired electron and no d–d transition in visible light, so the solution is colourless.",
 ["weak field","strong field","unpaired electrons","d–d transition"],"[Ni(H2O)6]^2+ absorbs red light, so it looks green, the complementary colour.")
W(CF,'medium',1,"2024:56/3,56/S C",
 ["MCQ: highest excitation energy among [Co(H2O)6]^3+, [Co(NH3)6]^3+, [Co(CN)6]^3- and [CoCl6]^3-: [Co(CN)6]^3-. (2024 Compartment)","MCQ: lowest excitation energy in the same list: [CoCl6]^3-. (2024 Compartment)"],
 "Arrange in increasing order of crystal field splitting energy (Δ_o), with the reason: [Co(NH3)6]^3+, [CoF6]^3-, [Co(CN)6]^3-",
 "[CoF6]^3- < [Co(NH3)6]^3+ < [Co(CN)6]^3-\nThe metal ion is the same, so Δ_o depends on ligand strength: F^- < NH3 < CN^-.\nF^- is the weakest ligand (smallest splitting) and CN^- is the strongest (largest splitting).",
 ["[CoF6]^3- < [Co(NH3)6]^3+ < [Co(CN)6]^3-","CN^- is the strongest/CN^- strong/cyanide strongest/cyanide strong/largest splitting","F^- is the weakest/F^- weak/fluoride weakest/fluoride weak/smallest splitting"],"Part of the series to remember: Cl^- < F^- < H2O < NH3 < en < CN^- < CO.")
W(CF,'medium',1,"2025:56/S C",
 [],
 "Arrange [Co(CN)6]^3-, [Co(NH3)6]^3+ and [Cu(H2O)4]^2+ in increasing order of the wavelength of light absorbed. Give the reason.\nColour of light absorbed: [Co(CN)6]^3- ultraviolet, [Co(NH3)6]^3+ blue, [Cu(H2O)4]^2+ red.",
 "[Co(CN)6]^3- (310 nm) < [Co(NH3)6]^3+ (475 nm) < [Cu(H2O)4]^2+ (600 nm)\nUltraviolet light has the shortest wavelength and red light the longest.\nA larger crystal field splitting means that more energy is absorbed, so the wavelength is shorter (E = hc/λ). CN^- is the strongest ligand here, so [Co(CN)6]^3- absorbs the shortest wavelength.",
 ["[Co(CN)6]^3- < [Co(NH3)6]^3+ < [Cu(H2O)4]^2+","ultraviolet light has the shortest wavelength/ultraviolet shortest/UV shortest/CN^- strongest/310","larger crystal field splitting/larger splitting/more energy/higher energy"],"Energy and wavelength run in opposite directions, so the order of Δ is the reverse. The wavelengths are the values in the NCERT table.")
W(CF,'medium',2,"2026:56/1,56/4",
 ["MCQ: which d orbitals are repelled more in an octahedral field? d(x²–y²) and d(z²). (2026)","MCQ: which d orbitals are repelled more in a tetrahedral field? d(xy), d(yz) and d(xz). (2026)"],
 "In an octahedral crystal field, which d orbitals rise in energy when the ligands approach the metal ion? Give the reason.",
 "The d(x²–y²) and d(z²) orbitals (the eg set).\nThe ligands approach along the x, y and z axes. These two orbitals point along the axes towards the ligands, so their electrons are repelled more.\nThe d(xy), d(yz) and d(xz) orbitals lie between the axes and are repelled less.",
 ["d(x²–y²)/x2-y2/eg","d(z²)/z2/eg","along the axes/axes","repelled more/repelled/repulsion"],"In a tetrahedral field the order is reversed: the t₂ set is higher.")
# ---------- Stability, carbonyls, applications
W(CB,'easy',2,"2026:56/1,56/3;2025:56/1;2024:56/5,VI C;2022:56/5,VI",
 ["Why are chelate complexes more stable than complexes with unidentate ligands? Ring formation gives stronger metal–ligand binding. (2022)","How does the chelate effect change the stability of a complex? It increases the stability. (2024)"],
 "What is meant by the chelate effect? Give an example.",
 "When a didentate or polydentate ligand binds a metal ion through two or more donor atoms and forms a ring, the complex is more stable than a similar complex with unidentate ligands. This extra stability is called the chelate effect.\nExample: [Co(en)3]^3+ is more stable than [Co(NH3)6]^3+.",
 ["didentate or polydentate/polydentate/didentate","ring","more stable/stability","[Co(en)3]^3+"],"Five- and six-membered chelate rings are usually the most stable.")
W(CB,'easy',1,"2026:VI,56/7 C;2025:VI;2024:56/3;2022:56/2,56/3,56/4",
 ["[Fe(H2O)6]^3+ or [Fe(C2O4)3]^3-? [Fe(C2O4)3]^3-. (2022) [Fe(NH3)6]^3+ or [Fe(C2O4)3]^3-? [Fe(C2O4)3]^3-. (2022)","[CoF6]^3- or [Co(C2O4)3]^3-? [Co(C2O4)3]^3-. (2024, 2022) [CoF6]^3- or [Co(en)3]^3+? [Co(en)3]^3+. (2022)","Assertion–Reason: [Co(en)3]^3+ is more stable than [Co(CN)6]^3-; ethane-1,2-diamine is a chelating ligand. CBSE key: both true, and R explains A. By measured stability constants, [Co(CN)6]^3- is in fact the more stable one. (2026 Compartment)"],
 "Which complex is more stable, [Co(en)3]^3+ or [Co(NH3)6]^3+? Why?",
 "[Co(en)3]^3+ is more stable.\nen is a didentate ligand and forms rings with Co^3+ (chelate effect). NH3 is unidentate and forms no ring.",
 ["[Co(en)3]^3+","chelate effect/didentate/rings"],"In such pairs, look for the chelating ligand: en, C2O4^2- or EDTA^4-.")
M(CB,'medium',"2026:VI C;2024:VI C,56/S C;2023:56/3,VI",
 ["MCQ with [Fe(CN)6]^3-, [Fe(CO)5], [Fe(C2O4)3]^3- and [Fe(H2O)6]^3+: CBSE key is [Fe(C2O4)3]^3- because of chelation. By measured stability constants, [Fe(CN)6]^3- is in fact more stable. (2024 Compartment, 2023)","MCQ with [Pt(NH3)2Cl2], [Ag(NH3)2]Cl, [Pt(en)2Cl2]^2+ and K4[Fe(CN)6]: CBSE key is [Pt(en)2Cl2]^2+, the only chelate. (2024 Compartment)","MCQ with a nitrosyl cyanide complex, K3[Fe(CN)6], [Cr(NH3)6]^3+ and Na2[Ni(EDTA)]: CBSE key is Na2[Ni(EDTA)], the only chelate. (2024 Compartment)"],
 "Which of these complexes is the most stable?",
 ["[FeCl6]^3-","[Fe(NH3)6]^3+","[Fe(H2O)6]^3+","[Fe(C2O4)3]^3-"],3,
 "Oxalate is a didentate ligand and forms rings with Fe^3+. This chelate effect makes the complex the most stable of the four.\nKey idea: Find the ligand that can hold the metal at two points.",["This rule is safe only when the other ligands are ordinary unidentate ones such as Cl^-, H2O and NH3."])
W(CB,'hard',1,"2025:56/4",
 [],
 "CO is a stronger complexing agent than NH3. Why?",
 "NH3 forms only a σ bond with the metal.\nCO forms a σ bond by donating the lone pair of C, and also a π bond: the metal gives d electrons back into the empty π* orbital of CO. This synergic effect makes the metal–CO bond stronger.",
 ["σ bond/sigma/CO forms a σ bond","π bond/pi/also a π bond","synergic effect/synergic"],"Back-donation is possible only when the ligand has an empty orbital of the right kind. NH3 has none.")
W(CB,'easy',1,"2026:56/4",
 [],
 "Write the formula of Wilkinson catalyst and one use of it.",
 "Formula: [(Ph₃P)3RhCl]\nUse: catalyst for the hydrogenation of alkenes",
 ["[(Ph₃P)3RhCl]/[RhCl(PPh₃)3]/[Rh(PPh₃)3Cl]","hydrogenation of alkenes/hydrogenation"],"Ph₃P is triphenylphosphine; the metal is rhodium in the +1 state.")
M(CB,'easy',"2026:56/4",
 [],
 "Which chelating ligand is used to treat lead poisoning?",
 ["Oxalate ion","EDTA","Dimethylglyoxime","Ethane-1,2-diamine"],1,
 "EDTA forms a stable complex with lead, which is then removed from the body.\nKey idea: The best remover grips the metal at the most points.",["Dimethylglyoxime is used to test for Ni^2+, not as a medicine."])
W(CB,'easy',1,"2026:56/3,VI;2023:VI",
 ["Write the role of coordination compounds in biological systems with an example: chlorophyll (a complex of Mg) helps in photosynthesis, haemoglobin (Fe) carries oxygen. (2023)","MCQ: vitamin B12 is a complex of which ion? Co^3+. (2026)"],
 "Name two coordination compounds that are important in biological systems. Which metal does each contain?",
 "Any two:\nHaemoglobin: iron (carries oxygen in blood)\nChlorophyll: magnesium (photosynthesis)\nVitamin B12: cobalt (prevents pernicious anaemia)",
 ["haemoglobin/chlorophyll/vitamin B12","iron/magnesium/cobalt"],"Memory line: Fe in blood, Mg in leaves, Co in B12.")
W(CB,'easy',1,"2023:VI",
 [],
 "How are coordination compounds useful in the extraction of metals? Give an example.",
 "Some metals are taken out of the ore as a soluble complex.\nExample: gold combines with cyanide in the presence of oxygen and water to form [Au(CN)2]^-. Zinc is then added, and it displaces the gold as metal.",
 ["complex","gold/silver","cyanide/[Au(CN)2]^-","zinc"],"Silver is extracted in the same way, through [Ag(CN)2]^-.")
P=S.build()
