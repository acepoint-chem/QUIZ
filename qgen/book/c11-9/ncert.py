import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-9','ncert')
AN,AE,AY,AR=range(4)
S=dict(g='solved')
P=lambda n: 'c11-9-'+n

b.W('9.1',AN,'medium',3,'An alkane has the formula C6H14. Its carbon skeleton can be straight or branched in several ways. Draw every chain isomer and name each one by the IUPAC system.',
'''Start with the longest chain. Shorten it by one carbon at a time and place the removed carbons as branches.
Chain of 6 carbons:
CH3CH2CH2CH2CH2CH3: hexane
Chain of 5 carbons with one CH3 branch:
(CH3)2CHCH2CH2CH3: 2-methylpentane
CH3CH2CH(CH3)CH2CH3: 3-methylpentane
Chain of 4 carbons with two CH3 branches:
(CH3)2CHCH(CH3)2: 2,3-dimethylbutane
(CH3)3CCH2CH3: 2,2-dimethylbutane
So there are 5 chain isomers.''',
['hexane / n-hexane','2-methylpentane','3-methylpentane','2,3-dimethylbutane','2,2-dimethylbutane','5 chain isomers / five'],
'A CH3 group on the end carbon only makes the chain longer. Also, 4-methylpentane is just 2-methylpentane numbered from the wrong end.',aimg=P('S01s'),**S)

b.W('9.2',AN,'hard',5,'Taking one H atom away from an alkane C5H12 leaves an alkyl group –C5H11. Draw all the isomeric –C5H11 groups. Then join an –OH group to the open bond of each and give the IUPAC name of the alcohol formed.',
'''Take each C5H12 skeleton and remove an H atom from every different type of carbon.
From pentane (3 groups):
(i) CH3CH2CH2CH2CH2– gives pentan-1-ol
(ii) CH3CH(–)CH2CH2CH3 gives pentan-2-ol
(iii) CH3CH2CH(–)CH2CH3 gives pentan-3-ol
From 2-methylbutane (4 groups):
(iv) (CH3)2CHCH2CH2– gives 3-methylbutan-1-ol
(v) CH3CH2CH(CH3)CH2– gives 2-methylbutan-1-ol
(vi) (CH3)2C(–)CH2CH3 gives 2-methylbutan-2-ol
(vii) (CH3)2CHCH(–)CH3 gives 3-methylbutan-2-ol
From 2,2-dimethylpropane (1 group):
(viii) (CH3)3CCH2– gives 2,2-dimethylpropan-1-ol
Total = 3 + 4 + 1 = 8 groups''',
['pentan-1-ol','pentan-2-ol','pentan-3-ol','3-methylbutan-1-ol','2-methylbutan-2-ol','8 groups / eight'],
'The number of alkyl groups equals the number of different types of H atoms in the parent alkanes. In the alcohol, the carbon carrying OH gets the lowest possible number.',aimg=[P('S02s'),P('S02t')],**S)

b.W('9.3',AN,'medium',3,'Give the IUPAC name of each alkane:\n(i) (CH3)3C–CH2–C(CH3)3\n(ii) (CH3)2C(C2H5)2\n(iii) tetra-tert-butylmethane, in which four –C(CH3)3 groups are joined to one carbon atom',
'''Find the longest chain first, then number it and name the branches.
(i) The longest chain has 5 carbons: C–C–C–C–C. There are two CH3 groups on C-2 and two on C-4.
Name: 2,2,4,4-tetramethylpentane
(ii) The longest chain runs from one ethyl group to the other through the central carbon, so it has 5 carbons. Both CH3 groups are on C-3.
Name: 3,3-dimethylpentane
(iii) The longest chain is CH3–C–C–C–CH3, through two of the tert-butyl groups, so it has 5 carbons. C-2 and C-4 carry two CH3 groups each. C-3 carries the other two tert-butyl groups.
Name: 3,3-di-tert-butyl-2,2,4,4-tetramethylpentane''',
['2,2,4,4-tetramethylpentane','3,3-dimethylpentane','3,3-di-tert-butyl-2,2,4,4-tetramethylpentane','longest chain'],
'The longest chain need not be written in one straight line. In alphabetical order, di, tetra and tert are ignored, so butyl comes before methyl.',aimg=P('S03s'),**S)

b.W('9.4',AN,'easy',2,'Draw the structures that these IUPAC names stand for:\n(i) 3,4,4,5-tetramethylheptane\n(ii) 2,5-dimethylhexane',
'''(i) Heptane means a chain of 7 carbons. Put one CH3 on C-3, two CH3 on C-4 and one CH3 on C-5. Then add H atoms so that each carbon has 4 bonds.
CH3–CH2–CH(CH3)–C(CH3)2–CH(CH3)–CH2–CH3
Check: 7 + 4 = 11 carbons, so the formula is C11H24.
(ii) Hexane means a chain of 6 carbons. Put one CH3 on C-2 and one on C-5.
CH3–CH(CH3)–CH2–CH2–CH(CH3)–CH3
Check: 6 + 2 = 8 carbons, so the formula is C8H18.''',
['CH3–CH2–CH(CH3)–C(CH3)2–CH(CH3)–CH2–CH3 / C11H24','CH3–CH(CH3)–CH2–CH2–CH(CH3)–CH3 / C8H18','7 carbons / chain of 7','6 carbons / chain of 6'],
'Counting the carbons and checking the alkane formula at the end catches a missing branch or an extra hydrogen.',aimg=P('S04s'),**S)

b.W('9.5',AN,'medium',3,'A student wrote these two names. Draw the structure each name describes, point out the mistake in the name, and write the right IUPAC name.\n(i) 2-Ethylpentane\n(ii) 5-Ethyl-3-methylheptane',
'''(i) Structure: CH3–CH(C2H5)–CH2–CH2–CH3
Mistake: the longest chain was not chosen. Counting through the ethyl group gives a chain of 6 carbons, not 5.
The parent alkane is hexane, and a CH3 group is on C-3.
Correct name: 3-methylhexane
(ii) Structure: CH3–CH2–CH(CH3)–CH2–CH(C2H5)–CH2–CH3
The chain of 7 carbons is right, but the numbering is wrong.
From either end the branches are on C-3 and C-5, so the numbers tie.
In a tie, the group that comes first in the alphabet gets the lower number. Ethyl comes before methyl, so ethyl is on C-3.
Correct name: 3-ethyl-5-methylheptane''',
['3-methylhexane','chain of 6 carbons / 6 carbons','3-ethyl-5-methylheptane','ethyl comes before methyl / alphabet'],
'In an alkane name, an ethyl group on C-2 always signals a wrong name, because the chain through that ethyl group is longer.',aimg=P('S05s'),**S)

b.W('9.6',AN,'easy',2,'Propane can be made by heating the sodium salt of a carboxylic acid with soda lime. Name the acid whose salt you would take, and write the equation.',
'''Soda lime is NaOH mixed with CaO. It removes the –COONa group as Na2CO3 (decarboxylation).
So the alkane has one carbon less than the acid.
Propane has 3 carbons, so the acid must have 3 + 1 = 4 carbons.
Acid: butanoic acid, CH3CH2CH2COOH
Equation (CaO, heat): CH3CH2CH2COONa + NaOH → CH3CH2CH3 + Na2CO3''',
['butanoic acid','one carbon less','CH3CH2CH2COONa + NaOH','Na2CO3','decarboxylation'],
'In decarboxylation the carbon of –COONa leaves as carbonate. Do not mix this up with Kolbe electrolysis, where two alkyl groups join together.',**S)

b.W('9.7',AE,'hard',4,'The picture shows four alkenes, (i) to (iv). Write the IUPAC name of each.',
'''Choose the longest chain that contains the C=C bonds. Number it so that the double bonds get the lowest numbers.
(i) (CH3)2CH–CH=CH–CH2–CH=CH–CH(CH3)–CH2–CH3
The chain has 10 carbons. Counted from the (CH3)2CH end, the double bonds start at C-3 and C-6. From the other end they start at C-4 and C-7. So number from the (CH3)2CH end. CH3 groups are on C-2 and C-8.
Name: 2,8-dimethyldeca-3,6-diene
(ii) CH2=CH–CH=CH–CH=CH–CH=CH2
The chain has 8 carbons and four double bonds.
Name: octa-1,3,5,7-tetraene
(iii) CH2=C(CH2CH2CH3)2
The chain with the C=C bond has 5 carbons. The other propyl group is a branch on C-2.
Name: 2-propylpent-1-ene
(iv) CH3CH2CH2CH2–CH(CH3)–CH=C(C2H5)–CH2–CH(CH3)–CH3
The chain has 10 carbons. Counted from the (CH3)2CH end, the double bond starts at C-4. From the other end it starts at C-6. So number from the (CH3)2CH end.
Name: 4-ethyl-2,6-dimethyldec-4-ene''',
['2,8-dimethyldeca-3,6-diene','octa-1,3,5,7-tetraene','2-propylpent-1-ene','4-ethyl-2,6-dimethyldec-4-ene'],
'The double bond decides the numbering, not the branches. In (iv), branches are named in alphabetical order, so ethyl comes before methyl.',img=P('S07'),**S)

b.W('9.8',AE,'medium',4,'How many σ bonds and how many π bonds does one molecule of each alkene (i) to (iv) in the picture have?',
'''Every single bond is 1 σ bond. Every C=C bond is 1 σ + 1 π bond.
In an open chain, C–C σ bonds = number of C atoms – 1. C–H σ bonds = number of H atoms.
(i) C12H22: σ bonds = 11 + 22 = 33; π bonds = 2
(ii) C8H10: σ bonds = 7 + 10 = 17; π bonds = 4
(iii) C8H16: σ bonds = 7 + 16 = 23; π bonds = 1
(iv) C14H28: σ bonds = 13 + 28 = 41; π bonds = 1''',
['11 + 22 = 33','7 + 10 = 17','7 + 16 = 23','13 + 28 = 41','1 σ + 1 π'],
'For any open-chain hydrocarbon, σ bonds = C atoms + H atoms – 1. You only need the molecular formula. The C–H bonds are not shown in a line structure, so do not forget them.',img=P('S07'),**S)

b.W('9.9',AE,'medium',3,'Work out all the structural isomers with the formula C5H10 that are alkenes. Draw each one and give its IUPAC name.',
'''Straight chain of 5 carbons: the double bond can start at C-1 or C-2.
(a) CH2=CHCH2CH2CH3: pent-1-ene
(b) CH3CH=CHCH2CH3: pent-2-ene
Chain of 4 carbons with one CH3 branch:
(c) CH2=C(CH3)CH2CH3: 2-methylbut-1-ene
(d) (CH3)2C=CHCH3: 2-methylbut-2-ene
(e) (CH3)2CHCH=CH2: 3-methylbut-1-ene
Chain of 3 carbons with two CH3 branches: not possible, because the middle carbon would need 5 bonds.
So there are 5 structural isomers.''',
['pent-1-ene','pent-2-ene','2-methylbut-1-ene','2-methylbut-2-ene','3-methylbut-1-ene','5 structural isomers / five'],
'Pent-2-ene also has cis and trans forms, but these are geometrical isomers. They count as one structural isomer.',aimg=P('S09s'),**S)

b.W('9.10',AE,'medium',3,'Each of these alkenes has a cis form and a trans form. Draw both forms and name them.\n(i) CHCl=CHCl\n(ii) C2H5C(CH3)=C(CH3)C2H5',
'''Compare the two carbons of C=C. If the identical groups are on the same side, the form is cis. If they are on opposite sides, it is trans.
(i) Each carbon has one H and one Cl.
Both Cl atoms on the same side: cis-1,2-dichloroethene
Cl atoms on opposite sides: trans-1,2-dichloroethene
(ii) The longest chain has 6 carbons, with C=C at C-3 and CH3 groups on C-3 and C-4.
Both CH3 groups on the same side: cis-3,4-dimethylhex-3-ene
CH3 groups on opposite sides: trans-3,4-dimethylhex-3-ene''',
['cis-1,2-dichloroethene','trans-1,2-dichloroethene','cis-3,4-dimethylhex-3-ene','trans-3,4-dimethylhex-3-ene','same side','opposite sides'],
'In (ii) the two C2H5 groups are part of the main chain, so the parent name is hexene, not butene.',aimg=P('S10s'),**S)

b.W('9.11',AE,'medium',3,'Pick out the compounds that can exist as cis and trans isomers. Give a reason for each choice.\n(i) (CH3)2C=CH–C2H5\n(ii) CH2=CBr2\n(iii) C6H5CH=CH–CH3\n(iv) CH3CH=CCl–CH3',
'''Condition: each carbon of the C=C bond must carry two different groups.
(i) One carbon has two CH3 groups. No cis–trans isomers.
(ii) One carbon has two H atoms and the other has two Br atoms. No cis–trans isomers.
(iii) One carbon has C6H5 and H; the other has H and CH3. Both have different groups. It shows cis–trans isomerism.
(iv) One carbon has CH3 and H; the other has Cl and CH3. Both have different groups. It shows cis–trans isomerism.
Answer: (iii) and (iv)''',
['two different groups','two CH3 groups','two H atoms','(iii) and (iv)'],
'If even one carbon of the double bond has two identical groups, swapping them gives the same molecule. So there is only one form.',aimg=P('S11s'),**S)

b.W('9.12',AE,'easy',3,'Hex-1-ene reacts with HBr (i) with no peroxide present and (ii) with a peroxide present. Give the IUPAC name of the main product each time, and state the rule or effect that decides it.',
'''Hex-1-ene is CH2=CH–CH2CH2CH2CH3. C-1 has more H atoms than C-2.
(i) No peroxide: Markovnikov rule. H joins C-1 and Br joins C-2, through the more stable 2° carbocation.
CH2=CHCH2CH2CH2CH3 + HBr → CH3CHBrCH2CH2CH2CH3
Product: 2-bromohexane
(ii) With peroxide: peroxide effect (Kharasch effect), a free radical addition. Br joins C-1 and H joins C-2, through the more stable 2° free radical.
CH2=CHCH2CH2CH2CH3 + HBr → BrCH2CH2CH2CH2CH2CH3
Product: 1-bromohexane''',
['2-bromohexane','1-bromohexane','Markovnikov','peroxide effect / Kharasch effect'],
'Only HBr shows the peroxide effect. HCl and HI give the Markovnikov product even when a peroxide is present.',aimg=P('S12s'),**S)

b.W('9.13',AY,'hard',5,'Ethyne is the first member of the alkyne series.\n(a) Find the molecular formula of the fifth member.\n(b) Draw all its alkyne isomers and name them.\n(c) State the types of structural isomerism these isomers show, with examples.',
'''(a) Members in order: C2H2, C3H4, C4H6, C5H8, C6H10. The fifth member is C6H10.
(b) Chain of 6 carbons:
HC≡CCH2CH2CH2CH3: hex-1-yne
CH3C≡CCH2CH2CH3: hex-2-yne
CH3CH2C≡CCH2CH3: hex-3-yne
Chain of 5 carbons with one CH3 branch:
HC≡CCH(CH3)CH2CH3: 3-methylpent-1-yne
HC≡CCH2CH(CH3)2: 4-methylpent-1-yne
CH3C≡CCH(CH3)2: 4-methylpent-2-yne
Chain of 4 carbons with two CH3 branches:
HC≡CC(CH3)3: 3,3-dimethylbut-1-yne
Total = 3 + 3 + 1 = 7 isomers
(c) Position isomers have the same carbon skeleton but a different place for the triple bond. Examples: hex-1-yne, hex-2-yne and hex-3-yne; also 4-methylpent-1-yne and 4-methylpent-2-yne.
Chain isomers have different carbon skeletons. Examples: hex-1-yne and 3-methylpent-1-yne; also hex-1-yne and 3,3-dimethylbut-1-yne.''',
['C6H10','7 isomers / seven','hex-1-yne','3,3-dimethylbut-1-yne','position isomers','chain isomers'],
'A carbon of the C≡C bond has room for only one more group. So a branch can never sit on a triply bonded carbon.',aimg=P('S13s'),**S)

b.W('9.14',AR,'hard',5,'Starting from ethanoic acid, show how benzene can be prepared. Give the reagents and conditions for every step.',
'''Plan: remove one carbon to get CH4, join two CH3 groups to get a C2 chain, change it to ethyne, then join three ethyne molecules.
1. Neutralise: CH3COOH + NaOH → CH3COONa + H2O
2. Decarboxylation (soda lime, heat): CH3COONa + NaOH → CH4 + Na2CO3
3. Chlorination (light): CH4 + Cl2 → CH3Cl + HCl
4. Wurtz reaction (dry ether): 2CH3Cl + 2Na → CH3–CH3 + 2NaCl
5. Chlorination (light): CH3CH3 + Cl2 → CH3CH2Cl + HCl
6. Alcoholic KOH, heat: CH3CH2Cl + KOH → CH2=CH2 + KCl + H2O
7. Add bromine: CH2=CH2 + Br2 → BrCH2CH2Br
8. Alcoholic KOH: BrCH2CH2Br + KOH → CH2=CHBr + KBr + H2O
9. Sodamide: CH2=CHBr + NaNH2 → HC≡CH + NaBr + NH3
10. Cyclic polymerisation (red-hot iron tube, 873 K): 3HC≡CH → C6H6''',
['soda lime','Wurtz reaction','alcoholic KOH','NaNH2 / sodamide','HC≡CH / ethyne','red-hot iron tube, 873 K / 873 K'],
'Work backwards: benzene comes from ethyne, and ethyne comes from ethene. A shorter start is Kolbe electrolysis of CH3COONa solution, which gives ethane in one step.',aimg=P('S14s'),**S)
