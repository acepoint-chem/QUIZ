import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-8','ncert')
ST,CL,HY,FG,NM,IS,ME,PU,DE,ES=range(10)
S=dict(g='solved')
P=lambda n: 'c11-8-'+n

b.W('8.1',HY,'easy',2,'Find the number of σ bonds and π bonds in:\n(a) HC≡C–CH=CH–CH3\n(b) CH2=C=CH–CH3',
'''Single bond = 1 σ
Double bond = 1 σ + 1 π
Triple bond = 1 σ + 2 π
(a) HC≡C–CH=CH–CH3
σ bonds: 4 C–C + 6 C–H = 10 σ bonds
π bonds: 2 in C≡C + 1 in C=C = 3 π bonds
(b) CH2=C=CH–CH3
σ bonds: 3 C–C + 6 C–H = 9 σ bonds
π bonds: 1 in each of the two C=C bonds = 2 π bonds''',
['10 σ bonds / 4 C–C + 6 C–H','3 π bonds','9 σ bonds / 3 C–C + 6 C–H','2 π bonds'],
'Open up every C–H bond before you count. Hydrogens hidden inside CH3 or CH2 are the ones most often missed.',aimg=P('S01s'),**S)

b.W('8.2',HY,'easy',3,'Name the hybrid state (sp, sp^2 or sp^3) of each carbon atom in:\n(a) CH3Cl\n(b) (CH3)2CO\n(c) CH3CN\n(d) HCONH2\n(e) CH3CH=CHCN',
'''Look at the bonds on each carbon:
only single bonds → sp^3
one double bond → sp^2
one triple bond (or two double bonds) → sp
(a) CH3Cl: the carbon is sp^3
(b) (CH3)2CO: both CH3 carbons are sp^3, the C=O carbon is sp^2
(c) CH3CN: the CH3 carbon is sp^3, the C≡N carbon is sp
(d) HCONH2: the only carbon has a C=O bond, so it is sp^2
(e) CH3CH=CHCN, from left to right: sp^3, sp^2, sp^2, sp''',
['both CH3 carbons are sp^3 / sp^3','C=O carbon is sp^2 / sp^2','C≡N carbon is sp / sp','sp^3, sp^2, sp^2, sp'],
'A double bond to O counts just like a double bond to C, and C≡N counts just like C≡C.',**S)

b.W('8.3',HY,'easy',3,'Three molecules are H2C=O, CH3F and HC≡N. For each one, give the hybridisation of carbon and the shape of the molecule.',
'''Count the σ bonds on carbon. It has no lone pair in these molecules.
(a) H2C=O: 3 σ bonds, so carbon is sp^2 hybridised. Shape: trigonal planar (angles about 120°).
(b) CH3F: 4 σ bonds, so carbon is sp^3 hybridised. Shape: tetrahedral (angles about 109.5°).
(c) HC≡N: 2 σ bonds, so carbon is sp hybridised. Shape: linear (180°).''',
['sp^2 hybridised / sp^2','trigonal planar','sp^3 hybridised / sp^3','tetrahedral','sp hybridised','linear'],
'The number of σ bonds on carbon decides the shape. The π bonds do not change it.',aimg=P('S03s'),**S)

b.W('8.4',ST,'easy',2,'Draw the complete structural formula, with every atom and every bond shown, for:\n(a) CH3CH2COCH2CH3\n(b) CH3CH=CH(CH2)3CH3',
'''(a) CH3CH2COCH2CH3 has a chain of 5 carbons. The middle carbon (C-3) has a C=O double bond and no hydrogen.
(b) (CH2)3 means three CH2 groups one after the other. So the chain has 7 carbons, with a C=C double bond between C-2 and C-3. Each of these two carbons has one hydrogen.
Check: every carbon has four bonds.
Both structures are drawn in the picture.''',
['chain of 5 carbons / 5 carbons','C=O double bond / C=O','7 carbons','between C-2 and C-3 / C-2 and C-3','four bonds'],
'In a condensed formula, CO in the middle of a chain means C=O. The O is not a link between two carbons.',aimg=P('S04s'),**S)

b.W('8.5',ST,'medium',3,'Give the short condensed formula and the bond-line formula of each compound:\n(a) HOCH2CH2CH2CH(CH3)CH(CH3)CH3\n(b) the compound shown in the picture',
'''Condensed formulas: put equal groups together in brackets.
(a) Three CH2 groups follow one another, and the last carbon chain ends in two CH3 groups: HO(CH2)3CH(CH3)CH(CH3)2
(b) Two CN groups and one OH group are on the same CH: HOCH(CN)2
Bond-line formulas: each corner and each free end is a carbon, and H on carbon is not written. OH and CN are written.
(a) A zigzag of 6 carbons with OH on C-1 and methyl branches on C-4 and C-5.
(b) One corner carbon joined to OH, CN and CN.
Both are drawn in the picture.''',
['HO(CH2)3CH(CH3)CH(CH3)2','HOCH(CN)2','zigzag of 6 carbons / 6 carbons','C-4 and C-5'],
'Only H on carbon is left out of a bond-line formula. The H of an OH group is always written.',img=P('S05'),aimg=P('S05s'),**S)

b.W('8.6',ST,'medium',4,'The picture shows four bond-line formulas. Redraw each one with all its carbon and hydrogen atoms.',
'''Put a C at every corner and every free end. Then add H atoms until each carbon has four bonds.
(a) Six ring carbons and a three-carbon side group: C9H18. Five ring carbons are CH2 and one is CH. The side group is –CH(CH3)2.
(b) A chain of 8 carbons: C8H18, that is CH3(CH2)6CH3.
(c) A chain of 5 carbons with a triple bond at one end: HC≡C–CH2–CH(OH)–CH3. The carbon at the inner end of the triple bond has no H.
(d) Two joined CH carbons with two CH3 groups on each: (CH3)2CH–CH(CH3)2.
The full structures are in the picture.''',
['C9H18','C8H18 / 8 carbons','HC≡C–CH2–CH(OH)–CH3','(CH3)2CH–CH(CH3)2','four bonds'],
'A triple bond line has a carbon at each of its two ends. Do not forget the carbon at the free end.',img=P('S06'),aimg=P('S06s'),**S)

b.W('8.7',NM,'medium',2,'Two hydrocarbons are drawn in the picture.\n(a) Its correct name is 2,5,6-trimethyloctane. Why is 3,4,7-trimethyloctane wrong?\n(b) Its correct name is 3-ethyl-5-methylheptane. Why is 5-ethyl-3-methylheptane wrong?',
'''(a) Numbering from one end gives the locants 2,5,6. Numbering from the other end gives 3,4,7.
Compare the first numbers: 2 is lower than 3.
So the lowest set of locants is 2,5,6, and 3,4,7 is wrong.
(b) The substituents are at positions 3 and 5 from both ends, so the locants do not decide.
In such a tie, the lower number goes to the group that comes first in alphabetical order.
Ethyl (e) comes before methyl (m), so ethyl gets 3 and methyl gets 5.''',
['lowest set of locants / lowest locants','2 is lower than 3','positions 3 and 5 from both ends / from both ends','alphabetical order'],
'Alphabetical order decides the numbering only when both directions give the same set of locants.',img=P('S07'),aimg=P('S07s'),**S)

b.W('8.8',NM,'medium',4,'Four structures, (i) to (iv), are shown in the picture. Work out the IUPAC name of each one and show how you got it.',
'''(i) Principal group: –OH, suffix -ol. Longest chain: 8 carbons, octane.
Number from the end nearer to OH: OH on C-3, CH3 on C-6.
Name: 6-methyloctan-3-ol
(ii) Principal group: two C=O groups (ketone), suffix -dione. Longest chain: 6 carbons, hexane.
Number from the right end: C=O on C-2 and C-4. The other end would give 3,5.
Name: hexane-2,4-dione
(iii) A ketone and a –COOH group are present. The acid has higher priority, so the suffix is -oic acid. The COOH carbon is C-1.
Chain: 6 carbons. The C=O on C-5 is named by the prefix oxo.
Name: 5-oxohexanoic acid
(iv) Two C=C bonds and one C≡C bond in a chain of 6 carbons.
Both directions give the set 1,3,5. In a tie the double bonds get the lower numbers: C=C at 1 and 3, C≡C at 5.
Name: hexa-1,3-dien-5-yne''',
['6-methyloctan-3-ol','hexane-2,4-dione','5-oxohexanoic acid','hexa-1,3-dien-5-yne'],
'The principal group decides both the suffix and the direction of numbering. A ketone becomes the prefix oxo when an acid is present.',img=P('S08'),aimg=P('S08s'),**S)

b.W('8.9',NM,'medium',5,'Turn each IUPAC name into a structure:\n(i) 2-chlorohexane\n(ii) pent-4-en-2-ol\n(iii) 3-nitrocyclohexene\n(iv) cyclohex-2-en-1-ol\n(v) 6-hydroxyheptanal',
'''(i) hex = 6 carbons, all single bonds, with Cl on C-2.
CH3CH(Cl)CH2CH2CH2CH3
(ii) pent = 5 carbons, OH on C-2 and a C=C bond from C-4 to C-5.
CH3CH(OH)CH2CH=CH2
(iii) A six-membered ring with one C=C bond. The C=C carbons are C-1 and C-2, so the NO2 group is on C-3, next to the double bond.
(iv) A six-membered ring. The carbon with OH is C-1, because -ol is the suffix. The C=C bond is from C-2 to C-3.
(v) hept = 7 carbons. The CHO carbon is C-1 and OH is on C-6.
CH3CH(OH)CH2CH2CH2CH2CHO
All five structures are in the picture.''',
['CH3CH(Cl)CH2CH2CH2CH3','CH3CH(OH)CH2CH=CH2','NO2 group is on C-3 / C-3','carbon with OH is C-1 / OH is C-1','CH3CH(OH)CH2CH2CH2CH2CHO'],
'In (iii) the ring numbering starts at the double bond because nitro is only a prefix. In (iv) it starts at the OH carbon.',aimg=P('S09s'),**S)

b.W('8.10',NM,'medium',4,'Draw the structure of each benzene derivative:\n(a) o-ethylanisole\n(b) p-nitroaniline\n(c) 2,3-dibromo-1-phenylpentane\n(d) 4-ethyl-1-fluoro-2-nitrobenzene',
'''(a) Anisole is methoxybenzene, C6H5OCH3. o- (ortho) means that the ethyl group is on the ring carbon next to the one with OCH3.
(b) Aniline is C6H5NH2. p- (para) means that NO2 is directly opposite NH2.
(c) The parent is pentane. C-1 carries a phenyl ring, and C-2 and C-3 carry one Br each: C6H5CH2CHBrCHBrCH2CH3
(d) On the ring, F is on C-1, NO2 is on C-2 (ortho to F) and C2H5 is on C-4 (para to F).
The structures are in the picture.''',
['methoxybenzene / C6H5OCH3','directly opposite / para','C6H5CH2CHBrCHBrCH2CH3','ortho to F / C-2','para to F / C-4'],
'ortho = 1,2; meta = 1,3; para = 1,4. In (c) the benzene ring is only a substituent (phenyl).',aimg=P('S10s'),**S)

b.W('8.11',ME,'medium',3,'The bond next to CH3 breaks heterolytically in each compound. Show it with a curved arrow and write the ions that form.\n(a) CH3–SCH3\n(b) CH3–CN\n(c) CH3–Cu',
'''In heterolysis both electrons of the bond go to the more electronegative atom. The curved arrow starts at the bond and points to that atom.
(a) S takes the pair: CH3–SCH3 → CH3^+ + CH3S^-
(b) The CN group takes the pair: CH3–CN → CH3^+ + CN^-
(c) Carbon is more electronegative than copper, so carbon takes the pair: CH3–Cu → CH3^- + Cu^+
The intermediate is a carbocation, CH3^+, in (a) and (b). It is a carbanion, CH3^-, in (c).
The arrows are shown in the picture.''',
['CH3^+ + CH3S^-','CH3^+ + CN^-','CH3^- + Cu^+','carbocation','carbanion'],
'With a metal, carbon is the negative end of the bond. So the arrow in (c) points to carbon.',aimg=P('S11s'),**S)

b.W('8.12',ME,'medium',3,'Sort these species into nucleophiles and electrophiles, and give your reason:\nHS^-, BF3, C2H5O^-, (CH3)3N, Cl^+, CH3–C^+=O, H2N^-, NO2^+',
'''A nucleophile gives an electron pair. An electrophile accepts an electron pair.
Nucleophiles: HS^-, C2H5O^-, (CH3)3N and H2N^-
Reason: S, O or N in these species has a lone pair that it can donate.
Electrophiles: BF3, Cl^+, CH3–C^+=O and NO2^+
Reason: their reactive atoms are electron deficient.
B in BF3, Cl in Cl^+ and the positive C in CH3–C^+=O have only six valence electrons.
In NO2^+ the N atom carries the positive charge. It accepts a pair when one N=O π pair moves to O.''',
['gives an electron pair','accepts an electron pair','lone pair','electron deficient','six valence electrons'],
'A nucleophile need not be negative: (CH3)3N is neutral. An electrophile need not be positive: BF3 is neutral.',**S)

b.W('8.13',ME,'easy',2,'Which carbon atom is the electrophilic centre in each molecule? Explain.\n(a) CH3CH=O\n(b) CH3CN\n(c) CH3I',
'''An electrophilic centre is an electron-poor atom that a nucleophile can attack.
(a) CH3CH=O: the carbon of the C=O group. Oxygen pulls the bonding electrons.
(b) CH3CN: the carbon of the C≡N group. Nitrogen pulls the bonding electrons.
(c) CH3I: the only carbon. Iodine pulls the C–I bonding electrons.
In each case the carbon has a partial positive charge (δ+) because its bond is polar.''',
['carbon of the C=O group','carbon of the C≡N group','C–I','partial positive charge / δ+'],
'Find the electronegative atom first. The carbon joined directly to it is the electrophilic centre.',aimg=P('S13s'),**S)

b.W('8.14',ME,'easy',3,'In each pair, pick the more polar of the two bonds and give the reason:\n(a) C–H in CH4 or C–Br in CH3Br\n(b) C–N in CH3NH2 or C–O in CH3OH\n(c) C–O in CH3OH or C–S in CH3SH\n(Electronegativity: H 2.20, C 2.55, S 2.58, Br 2.96, N 3.04, O 3.44)',
'''A bond is more polar when the electronegativity difference between its two atoms is larger.
(a) C–H: 2.55 – 2.20 = 0.35. C–Br: 2.96 – 2.55 = 0.41. The C–Br bond is more polar.
(b) C–N: 3.04 – 2.55 = 0.49. C–O: 3.44 – 2.55 = 0.89. The C–O bond is more polar.
(c) C–O: 3.44 – 2.55 = 0.89. C–S: 2.58 – 2.55 = 0.03. The C–O bond is more polar.''',
['C–Br bond is more polar','C–O bond is more polar','electronegativity difference'],
'The direction matters too: in C–Br carbon is the positive end (δ+), but in C–H carbon is slightly negative.',**S)

b.W('8.15',ME,'easy',2,'Bromine in CH3CH2CH2Br pulls electrons along the carbon chain. In which C–C bond is this inductive effect the weakest? Why?',
'''Number the carbons from the Br end: C-1 is joined to Br, then C-2, then C-3 (the CH3 carbon).
Br pulls electrons from C-1. C-1 then pulls a little from C-2, and C-2 pulls even less from C-3.
The inductive effect becomes weaker as the number of bonds between Br and the point increases.
So the effect is least in the C-2–C-3 bond, the C–C bond farthest from Br.''',
['C-2–C-3 bond','weaker','number of bonds / farthest from Br'],
'The inductive effect nearly disappears after three bonds. The C–H bonds of the CH3 group, which are even farther away, feel it less still.',aimg=P('S15s'),**S)

b.W('8.16',ME,'medium',2,'Draw the resonance structures of the acetate ion, CH3COO^-. Use curved arrows to show how the electrons move.',
'''Write the Lewis structure first: one O is joined by a double bond (2 lone pairs). The other O is joined by a single bond (3 lone pairs, charge –).
Arrow 1: a lone pair on O^- moves in to form a new C=O bond.
Arrow 2: the π pair of the old C=O bond moves out to the other O.
This gives the second structure, with the double bond and the negative charge exchanged.
The two structures are equivalent, so they contribute equally. In the real ion both C–O bonds are equal, and each O has half of the negative charge.''',
['lone pair on O^- moves / lone pair','π pair','equivalent','both C–O bonds are equal / C–O bonds are equal'],
'Both arrows are needed together. If only the lone pair moved in, carbon would have five bonds.',aimg=P('S16s'),**S)

b.W('8.17',ME,'hard',3,'Draw three resonance structures of propenal, CH2=CH–CHO, and arrange them in order of stability. Give reasons.',
'''I: CH2=CH–CH=O
II: ^+CH2–CH=CH–O^-
III: ^-CH2–CH=CH–O^+
Stability: I > II > III
I is the most stable. It has the most covalent bonds, every C and O atom has an octet, and there is no charge separation.
II has one bond less, a carbon with only six electrons, and separated charges. But the negative charge is on O (more electronegative) and the positive charge is on C, so it still contributes.
III is the least stable. The positive charge is on O, which has only six electrons, and the negative charge is on C. Its contribution is negligible.''',
['I > II > III','most covalent bonds','octet','charge separation / separated charges','negative charge is on O','positive charge is on O'],
'Check in this order: number of bonds and octets, then charge separation, then which atom carries which charge.',aimg=P('S17s'),**S)

b.W('8.18',ME,'medium',2,'Structures I and II in the picture are two resonance structures of methyl acetate, CH3COOCH3. Why does neither of them make a major contribution to the real molecule?',
'''Both I and II have separated positive and negative charges. The usual structure, CH3–C(=O)–O–CH3, is neutral with no charge separation, so it is more stable.
I is poorer still: the positively charged carbon has only six electrons (an incomplete octet), and I has one bond less.
II has complete octets, but the positive charge is on oxygen, an electronegative atom.
So the neutral structure is the major contributor. I and II are minor contributors.''',
['separated positive and negative charges / charge separation','incomplete octet / only six electrons','neutral','minor contributors / minor'],
'A minor contributor is not useless: II shows why the C–O bond of an ester has some double bond character.',img=P('S18'),**S)

b.W('8.19',ME,'medium',3,'Arrange CH3^+, CH3CH2^+ and (CH3)3C^+ in order of stability. Use hyperconjugation to explain why the first is the least stable and the last is the most stable.',
'''Order: (CH3)3C^+ > CH3CH2^+ > CH3^+
In hyperconjugation, the electrons of a C–H σ bond on the carbon next to C^+ (an α C–H bond) overlap with the empty p orbital of C^+. This spreads the positive charge.
More α C–H bonds give more hyperconjugation and more stability.
(CH3)3C^+ has 9 α C–H bonds.
CH3CH2^+ has 3 α C–H bonds.
CH3^+ has no α C–H bond. Its own C–H bonds lie in a plane at right angles to the empty p orbital, so they cannot overlap with it. It gets no stability from hyperconjugation.''',
['9 α C–H bonds','3 α C–H bonds','no α C–H bond / no stability from hyperconjugation','empty p orbital','at right angles / perpendicular'],
'Count the hydrogens on the carbons next to C^+, not on C^+ itself. The +I effect of the CH3 groups supports the same order.',aimg=P('S19s'),**S)

b.W('8.20',ES,'easy',3,'An organic compound weighing 0.246 g was burnt completely. It formed 0.198 g of CO2 and 0.1014 g of H2O. Find the percentages of carbon and hydrogen.',
'''44 g of CO2 contains 12 g of C, and 18 g of H2O contains 2 g of H.
% C = (12 ÷ 44) × (mass of CO2 ÷ mass of compound) × 100
= (12 × 0.198 × 100) ÷ (44 × 0.246)
= 21.95%
% H = (2 ÷ 18) × (mass of H2O ÷ mass of compound) × 100
= (2 × 0.1014 × 100) ÷ (18 × 0.246)
= 4.58%''',
['12 g of C / 12 ÷ 44','2 g of H / 2 ÷ 18','21.95','4.58'],
'One mole of water has two H atoms, so use 2 ÷ 18, not 1 ÷ 18. The rest of the mass is due to other elements.',**S)

b.W('8.21',ES,'medium',3,'0.3 g of a compound was analysed by the Dumas method. The nitrogen collected over water had a volume of 50 mL at 300 K and 715 mm pressure. Aqueous tension at 300 K is 15 mm. What percentage of the compound is nitrogen? (STP: 273 K, 760 mm; molar volume 22400 mL)',
'''Pressure of dry N2 = 715 – 15 = 700 mm
Volume at STP = (P1 × V1 × 273) ÷ (760 × T1)
= (700 × 50 × 273) ÷ (760 × 300)
= 41.9 mL
22400 mL of N2 at STP has a mass of 28 g.
Mass of N2 = (28 × 41.9) ÷ 22400 g
% N = (28 × 41.9 × 100) ÷ (22400 × 0.3)
= 17.46%''',
['700 mm','41.9 mL','22400 mL','17.46'],
'The gas is wet, so subtract the aqueous tension before you use the gas equation.',**S)

b.W('8.22',ES,'medium',2,'In a Kjeldahl estimation, 0.5 g of an organic compound gave ammonia that needed exactly 10 mL of 1 M H2SO4 for neutralisation. Calculate the percentage of nitrogen.',
'''2NH3 + H2SO4 → (NH4)2SO4
Moles of H2SO4 = 1 × 10 ÷ 1000 = 0.010 mol
Moles of NH3 = 2 × 0.010 = 0.020 mol
Each NH3 has one N atom, so moles of N = 0.020 mol
Mass of N = 0.020 × 14 = 0.28 g
% N = (0.28 ÷ 0.5) × 100 = 56%''',
['0.010 mol / 0.01 mol','0.020 mol / 0.02 mol','0.28 g','56'],
'H2SO4 is dibasic: 1 mol of it neutralises 2 mol of NH3. If you miss the factor 2, you get 28%.',**S)

b.W('8.23',ES,'easy',2,'0.15 g of a bromine compound was heated in a Carius tube with fuming HNO3 and AgNO3. The AgBr formed had a mass of 0.12 g. Calculate the percentage of bromine. (Ag = 108, Br = 80)',
'''Molar mass of AgBr = 108 + 80 = 188 g mol^-1
188 g of AgBr contains 80 g of Br.
Mass of Br in 0.12 g of AgBr = (80 × 0.12) ÷ 188 g
% Br = (80 × 0.12 × 100) ÷ (188 × 0.15)
= 34.04%''',
['188','80 g of Br','34.04'],
'All the bromine of the compound ends up in AgBr. Divide by the mass of the compound (0.15 g) at the end, not by the mass of AgBr.',**S)

b.W('8.24',ES,'easy',2,'The sulphur in 0.157 g of an organic compound was converted into BaSO4. The dry precipitate weighed 0.4813 g. Work out the percentage of sulphur in the compound. (Ba = 137, S = 32, O = 16)',
'''Molar mass of BaSO4 = 137 + 32 + 4 × 16 = 233 g mol^-1
233 g of BaSO4 contains 32 g of S.
Mass of S = (32 × 0.4813) ÷ 233 g
% S = (32 × 0.4813 × 100) ÷ (233 × 0.157)
= 42.10%''',
['233','32 g of S','42.10 / 42.1'],
'The precipitate can weigh more than the compound, because Ba and O come from the reagents. Only the S comes from the compound.',**S)
