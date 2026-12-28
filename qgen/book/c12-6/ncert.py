import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-6','ncert')
CN,PR,PP,SN,EL_,AR_,PH=range(7)
S=dict(g='solved')
P=lambda n: 'c12-6-'+n

b.W('6.1',CN,'medium',4,'A bromoalkane has the formula C5H11Br. Without counting stereoisomers, it can have eight different structures. Draw all eight, give the IUPAC name of each, and say whether each is a 1°, 2° or 3° bromide.',
'''Take each carbon skeleton of C5H12 and put Br on every different type of carbon.
Straight chain of 5 carbons:
(i) CH3CH2CH2CH2CH2Br: 1-bromopentane, 1°
(ii) CH3CH2CH2CH(Br)CH3: 2-bromopentane, 2°
(iii) CH3CH2CH(Br)CH2CH3: 3-bromopentane, 2°
Chain of 4 carbons with one CH3 branch:
(iv) (CH3)2CHCH2CH2Br: 1-bromo-3-methylbutane, 1°
(v) (CH3)2CHCH(Br)CH3: 2-bromo-3-methylbutane, 2°
(vi) (CH3)2C(Br)CH2CH3: 2-bromo-2-methylbutane, 3°
(vii) CH3CH2CH(CH3)CH2Br: 1-bromo-2-methylbutane, 1°
Chain of 3 carbons with two CH3 branches:
(viii) (CH3)3CCH2Br: 1-bromo-2,2-dimethylpropane, 1°
Total: four 1°, three 2° and one 3° bromide.''',
['1-bromopentane','2-bromopentane','3-bromopentane','1-bromo-3-methylbutane','2-bromo-2-methylbutane','1-bromo-2,2-dimethylpropane'],
'To classify the bromide, look only at the carbon that holds Br and count the carbons joined to it. So (viii) is 1°, although its next carbon is fully branched.',aimg=P('S01s'),**S)

b.W('6.2',CN,'medium',3,'The picture shows six bromoalkenes, (i) to (vi). Give the IUPAC name of each one. You need not state E or Z.',
'''Choose the longest chain that contains the C=C bond. Number it so that C=C gets the lowest number. Then give the positions of Br and CH3.
(i) Chain of 5 carbons, C=C at C-2, Br on C-4: 4-bromopent-2-ene
(ii) Chain of 4 carbons, C=C at C-1, CH3 on C-2, Br on C-3: 3-bromo-2-methylbut-1-ene
(iii) Chain of 5 carbons, C=C at C-2, CH3 on C-3, Br on C-4: 4-bromo-3-methylpent-2-ene
(iv) Chain of 4 carbons, C=C at C-2 from either end. Numbering from the Br end gives Br and CH3 the numbers 1 and 2: 1-bromo-2-methylbut-2-ene
(v) Chain of 4 carbons, C=C at C-2 from either end. Br gets the lower number: 1-bromobut-2-ene
(vi) Chain of 3 carbons, C=C at C-1, CH3 on C-2, Br on C-3: 3-bromo-2-methylprop-1-ene''',
['4-bromopent-2-ene','3-bromo-2-methylbut-1-ene','4-bromo-3-methylpent-2-ene','1-bromo-2-methylbut-2-ene','1-bromobut-2-ene','3-bromo-2-methylprop-1-ene / 3-bromo-2-methylpropene'],
'C=C is numbered first; Br matters only when C=C gets the same number from both ends, as in (iv) and (v). In the picture, (i), (iii), (iv) and (v) are drawn in the E form, so their full names begin with (E).',img=P('S02'),**S)

b.W('6.3',PR,'medium',2,'2-Methylbutane, (CH3)2CHCH2CH3, reacts with chlorine in light so that only one H atom is replaced by Cl. Write the structures and names of all the structural isomers of C5H11Cl that can form.',
'''One product forms for each different type of H atom. 2-Methylbutane has four types of H:
(i) the 3 H atoms of the CH3 at the end of the CH2 group
(ii) the 2 H atoms of CH2
(iii) the 1 H atom of CH
(iv) the 6 H atoms of the two CH3 groups on CH (all alike)
Replace one H of each type by Cl:
(i) (CH3)2CHCH2CH2Cl: 1-chloro-3-methylbutane
(ii) (CH3)2CHCH(Cl)CH3: 2-chloro-3-methylbutane
(iii) (CH3)2C(Cl)CH2CH3: 2-chloro-2-methylbutane
(iv) ClCH2CH(CH3)CH2CH3: 1-chloro-2-methylbutane
So four monochloro structural isomers form.''',
['four types of H','1-chloro-3-methylbutane','2-chloro-3-methylbutane','2-chloro-2-methylbutane','1-chloro-2-methylbutane'],
'The two CH3 groups on the CH carbon are identical, so they give one product, not two. The reaction goes through free radicals, so a mixture of all four is obtained.',aimg=P('S03s'),**S)

b.W('6.4',PR,'medium',3,'Give the structure and name of the main product in each case:\n(i) C6H5–CH=CH2 + HBr\n(ii) CH3CH2CH=CH2 + HCl\n(iii) C6H5–CH2–CH=CH2 + HBr, with a peroxide present',
'''(i) No peroxide, so H^+ adds first. It joins the CH2 end and gives C6H5–CH^+–CH3, a benzylic carbocation stabilised by resonance. Br^- then joins this carbon.
Product: C6H5–CH(Br)–CH3, 1-bromo-1-phenylethane
(ii) Markovnikov rule: H joins the =CH2 carbon, which has more H atoms, and Cl joins the next carbon (2° carbocation).
Product: CH3CH2–CH(Cl)–CH3, 2-chlorobutane
(iii) HBr with peroxide adds by a free radical path (peroxide effect). The Br atom joins the end carbon first, because this gives the more stable 2° radical. H joins the next carbon.
Product: C6H5–CH2–CH2–CH2Br, 1-bromo-3-phenylpropane''',
['1-bromo-1-phenylethane / C6H5–CH(Br)–CH3','2-chlorobutane','1-bromo-3-phenylpropane / C6H5–CH2–CH2–CH2Br','Markovnikov','peroxide effect / free radical'],
'Look for two things before adding HX: is the acid HBr, and is a peroxide present? Only when both are true does the halogen go to the end carbon.',aimg=P('S04s'),**S)

b.W('6.5',SN,'medium',3,'An alkyl halide R–X gives mainly R–CN with potassium cyanide, but mainly R–NC with silver cyanide. Account for this difference.',
'''The cyanide group can attack through C or through N, because both atoms have a lone pair. It is an ambident nucleophile.
With KCN: KCN is ionic, so it gives free CN^- ions in solution. Both ends are free to attack. Attack takes place mainly through C, because the new C–C bond is more stable than a C–N bond.
R–X + KCN → R–CN + KX (alkyl cyanide)
With AgCN: AgCN is mainly covalent, and its carbon is held by silver. The lone pair on N is free, so attack takes place through N.
R–X + AgCN → R–NC + AgX (alkyl isocyanide)''',
['ambident nucleophile','ionic','through C','C–C bond is more stable','covalent','through N'],
'The nature of the M–CN bond decides the product: ionic KCN gives the cyanide, covalent AgCN gives the isocyanide.',**S)

b.W('6.6',SN,'easy',2,'The picture shows two pairs of halides. Pair 1 has two chlorides. Pair 2 has an iodide and a chloride. In each pair, pick the halide that reacts faster by the SN2 path and give the reason.',
'''In an SN2 reaction the nucleophile attacks from the back while the halide ion leaves, all in one step. Less crowding and a better leaving group make it faster.
Pair 1: (chloromethyl)cyclohexane, C6H11–CH2Cl, reacts faster. Its Cl is on a primary carbon. In chlorocyclohexane, Cl is on a secondary carbon of the ring, which is more crowded.
Pair 2: 1-iodobutane, CH3CH2CH2CH2I, reacts faster. Both halides are primary with the same chain, so only the leaving group matters. Iodide ion is larger than chloride ion and the C–I bond is weaker, so I^- leaves more easily.''',
['primary','secondary','less crowding / more crowded','1-iodobutane','leaving group','C–I bond is weaker / larger than chloride'],
'Compare the carbon skeleton first. If it is the same in both halides, compare the leaving groups: I > Br > Cl > F.',img=P('S06'),**S)

b.W('6.7',SN,'hard',5,'Arrange each set in order of reactivity, first for SN1 and then for SN2. Give reasons.\n(i) the four bromobutanes, C4H9Br\n(ii) C6H5CH2Br, C6H5CH(CH3)Br, C6H5CH(C6H5)Br and C6H5C(CH3)(C6H5)Br',
'''SN1: a more stable carbocation forms faster. SN2: a less crowded carbon is attacked faster.
(i) SN1: CH3CH2CH2CH2Br < (CH3)2CHCH2Br < CH3CH2CH(Br)CH3 < (CH3)3CBr
The carbocation stability is 1° < 2° < 3°. Of the two 1° bromides, (CH3)2CHCH2Br is placed higher because the (CH3)2CH– group has a greater +I effect.
SN2: CH3CH2CH2CH2Br > (CH3)2CHCH2Br > CH3CH2CH(Br)CH3 > (CH3)3CBr
Crowding around the C–Br carbon increases from left to right. In (CH3)2CHCH2Br the branch on the next carbon slows the attack.
(ii) SN1: C6H5C(CH3)(C6H5)Br > C6H5CH(C6H5)Br > C6H5CH(CH3)Br > C6H5CH2Br
The first is 3° with two phenyl groups. The next two are 2°, but the cation from C6H5CH(C6H5)Br is stabilised by resonance with two phenyl groups and the other with only one. The last gives a 1° benzylic cation.
SN2: C6H5CH2Br > C6H5CH(CH3)Br > C6H5CH(C6H5)Br > C6H5C(CH3)(C6H5)Br
Phenyl is bulkier than methyl, so C6H5CH(C6H5)Br is slower than C6H5CH(CH3)Br.''',
['CH3CH2CH2CH2Br < (CH3)2CHCH2Br < CH3CH2CH(Br)CH3 < (CH3)3CBr','C6H5CH2Br > C6H5CH(CH3)Br > C6H5CH(C6H5)Br > C6H5C(CH3)(C6H5)Br','carbocation stability / more stable carbocation','crowding / less crowded','two phenyl groups','phenyl is bulkier than methyl / bulkier'],
'In these two sets the SN2 order is the exact reverse of the SN1 order. In practice simple 1° bromides hardly react by SN1, so the order between the two 1° bromobutanes rests only on the +I effect.',aimg=P('S07s'),**S)

b.W('6.8',SN,'medium',3,'The picture shows three pairs of molecules: A and B, C and D, E and F. In each pair, find the chiral molecule and the achiral molecule. Give reasons.',
'''A carbon joined to four different groups is a chiral carbon. A molecule with one chiral carbon is chiral. It cannot be placed exactly on its mirror image.
Pair 1: A is chiral. Its carbon has H, CH3, Br and OH. B is achiral, because its carbon has two Br atoms.
Pair 2: C (pentan-2-ol) is chiral. Its C-2 has H, OH, CH3 and CH2CH2CH3. D (pentan-3-ol) is achiral, because its C-3 has two C2H5 groups.
Pair 3: E (2-bromobutane) is chiral. Its C-2 has H, Br, CH3 and C2H5. F (1-bromobutane) is achiral, because every carbon in it has at least two H atoms.
Chiral: A, C and E. Achiral: B, D and F.''',
['four different groups','A, C and E','B, D and F','two Br atoms','two C2H5 groups'],
'Wedges and dashes alone do not make a molecule chiral: B and D are also drawn with them. Always compare the whole groups, not only the atoms joined directly.',img=P('S08'),**S)

b.W('6.9',AR_,'hard',3,'In chlorobenzene, the Cl atom pulls electrons away from the ring. Even so, an electrophile (E^+) enters mainly at the ortho and para positions. Explain why.',
'''Cl has two opposite effects on the ring.
1. –I effect: Cl pulls electrons through the σ bond. This makes the intermediate carbocation less stable, whichever position is attacked. So the ring is deactivated.
2. +R effect: Cl gives a lone pair to the ring by resonance.
Attack at ortho or para: in one resonance form the + charge is on the carbon that holds Cl. Cl can share its lone pair with this carbon (C=Cl^+), so the carbocation gets extra stability.
Attack at meta: the + charge never comes on the carbon that holds Cl, so Cl cannot help by resonance.
The –I effect is stronger than the +R effect, so chlorobenzene reacts more slowly than benzene. But the +R effect partly cancels it at the ortho and para positions, so attack is easier there than at meta.
So the –I effect controls the reactivity and the +R effect controls the position.''',
['–I effect / inductive effect','+R effect / resonance','lone pair','the carbon that holds Cl','deactivated / more slowly than benzene','the +R effect controls the position'],
'Halogens are the special case: they deactivate the ring but are still ortho, para directing. Most other deactivating groups, such as –NO2, direct to meta.',aimg=P('S09s'),**S)
