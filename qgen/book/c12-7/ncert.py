import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-7','ncert')
CL,PA,PP,PH,RA,RP,CI,ET=range(8)
S=dict(g='solved'); T=dict(g='intext')
P=lambda n:'c12-7-'+n

b.W('7.1',CL,'easy',2,'The picture shows four compounds, (i) to (iv). Work out the IUPAC name of each one.',
'''(i) The carbon chain with –OH has 5 carbons. Count from the –OH end: CH3 on C-2 and C-3, Cl on C-4.
Name: 4-chloro-2,3-dimethylpentan-1-ol
(ii) This is an ether. The larger group (3 carbons) is the parent, and –OC2H5 is on its C-2.
Name: 2-ethoxypropane
(iii) This is a phenol. The carbon with –OH is C-1, so the CH3 groups are on C-2 and C-6.
Name: 2,6-dimethylphenol
(iv) The parent is cyclohexane. The groups are on neighbouring carbons. Ethoxy comes before nitro in the alphabet, so it gets number 1.
Name: 1-ethoxy-2-nitrocyclohexane''',
['4-chloro-2,3-dimethylpentan-1-ol','2-ethoxypropane','2,6-dimethylphenol','1-ethoxy-2-nitrocyclohexane'],
'–OH decides the ending of the name and gets the lowest number. An –OR group never gives an ending; it is only a prefix (alkoxy).',img=P('S01'),**S)

b.W('7.2',PA,'easy',3,'Write the structure and the IUPAC name of the alcohol formed when:\n(a) butanal is reduced with H2 and a metal catalyst\n(b) water adds to propene in dilute H2SO4\n(c) propanone reacts with CH3MgBr and the adduct is then hydrolysed',
'''(a) H2 adds to C=O. An aldehyde gives a 1° alcohol.
CH3CH2CH2CHO + H2 → CH3CH2CH2CH2OH, butan-1-ol
(b) Markovnikov rule: H joins the end CH2 carbon and OH joins the middle carbon.
CH3CH=CH2 + H2O → CH3CH(OH)CH3, propan-2-ol
(c) The CH3 group of CH3MgBr joins the C=O carbon. A ketone gives a 3° alcohol.
(CH3)2C=O + CH3MgBr → (CH3)3C–OMgBr
(CH3)3C–OMgBr + H2O → (CH3)3C–OH + Mg(OH)Br
Product: 2-methylpropan-2-ol''',
['butan-1-ol','propan-2-ol','2-methylpropan-2-ol','Markovnikov','(CH3)3C–OMgBr'],
'With a Grignard reagent, methanal gives a 1° alcohol, any other aldehyde gives a 2° alcohol, and a ketone gives a 3° alcohol.',aimg=P('S02s'),**S)

b.W('7.3',PH,'medium',3,'Write each set in order of increasing boiling point and give reasons.\n(a) methanol, ethanol, propan-1-ol, butan-1-ol, butan-2-ol, pentan-1-ol\n(b) n-butane, ethoxyethane, pentanal, pentan-1-ol',
'''(a) All are alcohols, so all form hydrogen bonds. The boiling point then depends on size and branching.
A longer chain has stronger van der Waals forces, so the boiling point rises with the number of carbons.
Butan-2-ol has a more compact shape and a smaller surface area than butan-1-ol, so it boils lower.
Order: methanol < ethanol < propan-1-ol < butan-2-ol < butan-1-ol < pentan-1-ol
(b) The molecular masses are not very different, so compare the forces between the molecules.
n-Butane: only weak van der Waals forces.
Ethoxyethane: slightly polar, weak dipole forces.
Pentanal: the polar C=O group gives stronger dipole–dipole forces.
Pentan-1-ol: hydrogen bonds, the strongest of these forces.
Order: n-butane < ethoxyethane < pentanal < pentan-1-ol''',
['methanol < ethanol < propan-1-ol < butan-2-ol < butan-1-ol < pentan-1-ol','n-butane < ethoxyethane < pentanal < pentan-1-ol','hydrogen bonds / hydrogen bonding','van der Waals forces','dipole–dipole forces / dipole forces'],
'Compare the type of force first: hydrogen bond > dipole–dipole > van der Waals. For molecules of the same type, compare chain length and then branching.',**S)

b.W('7.4',PH,'medium',3,'Place these compounds in order of increasing acid strength and give the reasons: phenol, propan-1-ol, 3-nitrophenol, 4-methylphenol, 3,5-dinitrophenol, 2,4,6-trinitrophenol.',
'''An acid is stronger when the ion left after losing H^+ is more stable.
1. Propan-1-ol is the weakest. Its alkoxide ion has no resonance, and the alkyl group pushes electrons towards O^-.
2. All phenols are stronger, because resonance spreads the negative charge of the phenoxide ion over the ring.
3. The –CH3 group releases electrons and makes the phenoxide ion less stable. So 4-methylphenol is weaker than phenol.
4. The –NO2 group withdraws electrons and makes the phenoxide ion more stable. So one meta –NO2 raises the acid strength and two raise it more.
5. In 2,4,6-trinitrophenol, three –NO2 groups are at the ortho and para positions. They take up the negative charge by resonance too. It is the strongest.
Order: propan-1-ol < 4-methylphenol < phenol < 3-nitrophenol < 3,5-dinitrophenol < 2,4,6-trinitrophenol''',
['propan-1-ol < 4-methylphenol < phenol < 3-nitrophenol < 3,5-dinitrophenol < 2,4,6-trinitrophenol','resonance','phenoxide ion','–CH3 group releases electrons / releases electrons','–NO2 group withdraws electrons / withdraws electrons'],
'Judge acids by the stability of the ion they form. 2,4,6-Trinitrophenol (picric acid) is a very strong acid for a phenol.',**S)

b.W('7.5',RP,'hard',4,'Give the structures of the main products formed in these nitrations:\n(a) one –NO2 group enters 3-methylphenol\n(b) two –NO2 groups enter 3-methylphenol\n(c) one –NO2 group enters phenyl methanoate, C6H5–O–CHO',
'''Both –OH and –CH3 direct to ortho and para. –OH is the stronger activating group, so it decides the position.
(a) Positions ortho and para to –OH are C-2, C-4 and C-6. C-2 lies between –OH and –CH3 and is crowded, so C-4 and C-6 are attacked.
Products: 3-methyl-4-nitrophenol and 5-methyl-2-nitrophenol
(b) –NO2 enters both of these positions.
Product: 5-methyl-2,4-dinitrophenol
(c) The O atom joined to the ring gives its lone pair to the ring, so –O–CHO directs to ortho and para. The para position is less crowded.
Product: 4-nitrophenyl methanoate, 4-O2N–C6H4–O–CHO''',
['3-methyl-4-nitrophenol','5-methyl-2-nitrophenol','5-methyl-2,4-dinitrophenol','4-nitrophenyl methanoate','ortho and para'],
'If the ring has two groups, the stronger activating group decides the position. In (c), some copies draw the product with –OCOCH3; the group must stay –OCHO, because the starting ester is a methanoate.',aimg=P('S05s'),**S)

b.W('7.6',ET,'medium',3,'A student wants to make tert-butyl ethyl ether from sodium ethoxide and 2-chloro-2-methylpropane, as in the picture. This plan does not work.\n(i) Which compound is the main product, and why?\n(ii) Suggest a pair of reactants that does give this ether.',
'''(i) Main product: 2-methylprop-1-ene (2-methylpropene).
The halide is tertiary, so its C–Cl carbon is too crowded for SN2 attack. Ethoxide ion is also a strong base. It removes H^+ from a CH3 group, Cl^- leaves, and a C=C bond forms. This is elimination.
(CH3)3C–Cl + C2H5ONa → (CH3)2C=CH2 + C2H5OH + NaCl
(ii) Put the crowded group in the alkoxide and use a primary halide:
(CH3)3C–ONa + CH3CH2Cl → (CH3)3C–O–C2H5 + NaCl''',
['2-methylprop-1-ene / 2-methylpropene','elimination','strong base','(CH3)3C–ONa / alkoxide','primary halide / CH3CH2Cl'],
'In Williamson synthesis the halide should be methyl or primary. The bulky group must come from the alkoxide.',img=P('S06'),aimg=P('S06s'),**S)

b.W('7.7',ET,'medium',3,'Each ether in the picture is heated with HI, one mole of HI for each mole of ether. Name the main products in each case and give their structures.',
'''First H^+ joins the O atom. Then one C–O bond breaks.
(i) Both groups are primary. I^- attacks the smaller, less crowded C2H5 group (SN2).
Products: CH3CH2CH(CH3)CH2OH (2-methylbutan-1-ol) + CH3CH2I (iodoethane)
(ii) One group is tertiary. The C–O bond on this side breaks to give a stable 3° carbocation, which takes I^- (SN1).
Products: CH3CH2CH2OH (propan-1-ol) + CH3CH2C(CH3)2I (2-iodo-2-methylbutane)
(iii) The bond between O and the phenyl ring is strong (partial double bond), so the CH2–O bond breaks.
Products: C6H5CH2I (iodomethylbenzene, benzyl iodide) + C6H5OH (phenol)''',
['2-methylbutan-1-ol','iodoethane','propan-1-ol','2-iodo-2-methylbutane','benzyl iodide / iodomethylbenzene','phenol'],
'Ask three questions in this order. Is one group aryl? It becomes the phenol. Is one group tertiary? It becomes the iodide. If not, the smaller group becomes the iodide.',img=P('S07'),aimg=P('S07s'),**S)

b.W('7.1',CL,'easy',2,'Look at the six alcohols (i) to (vi) in the picture. Sort them into primary, secondary and tertiary alcohols.',
'''Find the carbon that holds –OH and count the carbon atoms joined to it.
One carbon (–CH2OH): primary
(i) (CH3)3C–CH2OH, (ii) CH2=CH–CH2OH, (iii) CH3CH2CH2OH
Two carbons (>CH–OH): secondary
(iv) C6H5–CH(OH)–CH3, (v) C6H5–CH2–CH(OH)–CH3
Three carbons: tertiary
(vi) C6H5–CH=CH–C(OH)(CH3)2
Primary: (i), (ii), (iii). Secondary: (iv), (v). Tertiary: (vi).''',
['Primary: (i), (ii), (iii)','Secondary: (iv), (v)','Tertiary: (vi)'],
'Branching on the next carbon does not matter. So (i) is primary even though its second carbon is joined to three CH3 groups.',img=P('T01'),**T)

b.W('7.2',CL,'easy',2,'In an allylic alcohol, –OH is on an sp3 carbon that is next to a C=C bond. Which of the six alcohols in the picture are allylic? Explain.',
'''Look for the unit C=C–C–OH.
(ii) CH2=CH–CH2OH: the CH2 that holds –OH is next to C=C, so it is allylic.
(vi) C6H5–CH=CH–C(OH)(CH3)2: the carbon that holds –OH is next to C=C, so it is allylic.
(i) and (iii) have no C=C bond.
In (iv) and (v) the only double bonds are in the benzene ring. (iv) is a benzylic alcohol, because its C–OH carbon is joined to the ring.
Allylic alcohols: (ii) and (vi)''',
['Allylic alcohols: (ii) and (vi)','C=C–C–OH / next to C=C','benzylic alcohol / benzylic'],
'(ii) is a primary allylic alcohol and (vi) is a tertiary one. Allylic tells you what is next to the C–OH carbon; it does not replace 1°, 2° or 3°.',img=P('T01'),**T)

b.W('7.3',CL,'hard',4,'Give the IUPAC names of the five compounds, (i) to (v), shown in the picture.',
'''(i) The longest chain that contains the C–OH carbon has 5 carbons: HOCH2–CH–CH–CH2–CH3. C-2 holds –CH(CH3)2 and C-3 holds –CH2Cl.
Name: 3-(chloromethyl)-2-(propan-2-yl)pentan-1-ol
(ii) Chain of 6 carbons. –OH on C-1 and C-3, CH3 on C-2 and C-5.
Name: 2,5-dimethylhexane-1,3-diol
(iii) Ring carbon with –OH is C-1, so Br is on C-3.
Name: 3-bromocyclohexan-1-ol
(iv) Chain of 6 carbons. –OH gets the lowest number, C-3, and C=C starts at C-1.
Name: hex-1-en-3-ol
(v) Chain of 4 carbons. –OH on C-1, Br on C-2, C=C at C-2 and CH3 on C-3.
Name: 2-bromo-3-methylbut-2-en-1-ol''',
['3-(chloromethyl)-2-(propan-2-yl)pentan-1-ol','2,5-dimethylhexane-1,3-diol','3-bromocyclohexan-1-ol','hex-1-en-3-ol','2-bromo-3-methylbut-2-en-1-ol'],
'Some answer keys give (i) as 4-chloro-3-ethyl-2-(1-methylethyl)butan-1-ol. That name uses a chain of only 4 carbons; the longest chain with the C–OH carbon has 5, so pentan-1-ol is the correct parent.',img=P('T03'),**T)

b.W('7.4',PA,'medium',3,'The picture shows two alcohols. Show how each can be made from methanal (HCHO) and a suitable Grignard reagent.',
'''Methanal supplies the –CH2OH carbon. The rest of the molecule comes from the Grignard reagent.
R–MgBr + HCHO → R–CH2–OMgBr, then H2O → R–CH2OH + Mg(OH)Br
(i) R is (CH3)2CH–, so use isopropylmagnesium bromide:
(CH3)2CH–MgBr + HCHO → (CH3)2CH–CH2–OMgBr
(CH3)2CH–CH2–OMgBr + H2O → (CH3)2CH–CH2OH + Mg(OH)Br
Product: 2-methylpropan-1-ol
(ii) R is cyclohexyl, so use cyclohexylmagnesium bromide:
C6H11–MgBr + HCHO → C6H11–CH2–OMgBr
C6H11–CH2–OMgBr + H2O → C6H11–CH2OH + Mg(OH)Br
Product: cyclohexylmethanol''',
['isopropylmagnesium bromide / (CH3)2CH–MgBr','cyclohexylmagnesium bromide / C6H11–MgBr','2-methylpropan-1-ol','cyclohexylmethanol','Mg(OH)Br'],
'Cut the bond between –CH2OH and the rest of the molecule. The rest is R of the Grignard reagent, which has one carbon less than the alcohol.',img=P('T04'),aimg=P('T04s'),**T)

b.W('7.5',PA,'medium',3,'Work out the organic product of each reaction in the picture and write its structure.',
'''(i) Acid-catalysed addition of water follows the Markovnikov rule.
CH3–CH=CH2 + H2O → CH3–CH(OH)–CH3 (propan-2-ol)
(ii) NaBH4 reduces the ketone C=O to CH–OH. It does not reduce the ester group.
Product: the cyclohexane ring has –OH on one carbon and –CH2–COOCH3 on the next carbon.
Name: methyl 2-(2-hydroxycyclohexyl)ethanoate
(iii) NaBH4 reduces the aldehyde –CHO to –CH2OH.
CH3CH2CH(CH3)CHO → CH3CH2CH(CH3)CH2OH (2-methylbutan-1-ol)''',
['propan-2-ol / CH3–CH(OH)–CH3','ketone','does not reduce the ester','2-methylbutan-1-ol / CH3CH2CH(CH3)CH2OH'],
'NaBH4 is a mild reducing agent: it works on aldehydes and ketones but leaves esters and C=C bonds alone.',img=P('T05'),aimg=P('T05s'),**T)

b.W('7.6',RA,'medium',3,'Two alcohols are given: (i) butan-1-ol and (ii) 2-methylbutan-2-ol. Write the structure of the product when each one reacts with\n(a) HCl and ZnCl2\n(b) HBr\n(c) SOCl2',
'''In every case –OH is replaced by a halogen.
(i) Butan-1-ol, CH3CH2CH2CH2OH (1°)
(a) CH3CH2CH2CH2Cl, 1-chlorobutane. It forms only on heating, so no turbidity is seen at room temperature.
(b) CH3CH2CH2CH2Br, 1-bromobutane
(c) CH3CH2CH2CH2Cl, 1-chlorobutane, with SO2 and HCl gases
(ii) 2-Methylbutan-2-ol, CH3CH2C(OH)(CH3)2 (3°)
(a) CH3CH2C(Cl)(CH3)2, 2-chloro-2-methylbutane. Turbidity appears at once.
(b) CH3CH2C(Br)(CH3)2, 2-bromo-2-methylbutane
(c) CH3CH2C(Cl)(CH3)2, 2-chloro-2-methylbutane, with SO2 and HCl gases''',
['1-chlorobutane','1-bromobutane','2-chloro-2-methylbutane','2-bromo-2-methylbutane','Turbidity appears at once'],
'HCl with ZnCl2 is the Lucas reagent. It tells the classes apart: 3° alcohols turn cloudy at once, 2° in about 5 minutes, 1° only on heating.',aimg=P('T06s'),**T)

b.W('7.7',RA,'medium',3,'Which alkene is the main product when each alcohol loses water in the presence of an acid?\n(i) 1-methylcyclohexanol\n(ii) butan-1-ol',
'''(i) –OH leaves as water and gives a 3° carbocation at C-1. Loss of H^+ from the next ring carbon gives the more substituted alkene (Saytzeff rule).
Main product: 1-methylcyclohexene
(ii) The alcohol is protonated and loses water. This leads to a 1° carbocation, CH3CH2CH2CH2^+. A hydride ion (H^-) shifts from C-2 to C-1 and gives the more stable 2° carbocation, CH3CH2CH^+CH3.
This ion can lose H^+ in two ways, giving but-2-ene and but-1-ene. But-2-ene has more alkyl groups on C=C, so it is more stable.
Main product: but-2-ene, CH3CH=CHCH3''',
['1-methylcyclohexene','but-2-ene','2° carbocation','hydride ion shifts / hydride shift','Saytzeff rule / more substituted alkene'],
'A 1° alcohol does not always give the alk-1-ene. If a hydride shift can give a more stable carbocation, the double bond ends up inside the chain.',aimg=P('T07s'),**T)

b.W('7.8',PH,'hard',3,'2-Nitrophenol and 4-nitrophenol are stronger acids than phenol. Draw the resonance structures of the two nitrophenoxide ions and use them to explain this fact.',
'''Loss of H^+ from the phenol gives a phenoxide ion. The negative charge moves by resonance from O to the two ortho carbons and the para carbon of the ring.
2-Nitrophenoxide ion: –NO2 is on an ortho carbon. When the charge reaches this carbon, it can move further on to the O atoms of the –NO2 group: C=N^+(O^-)2.
4-Nitrophenoxide ion: –NO2 is on the para carbon. The charge can again move on to the O atoms of –NO2.
So each of these ions has one more important resonance structure than the phenoxide ion, with the charge on oxygen atoms.
The charge is spread out more, the ion is more stable, and H^+ is lost more easily. So both nitrophenols are stronger acids than phenol.''',
['two ortho carbons and the para carbon / ortho and para','O atoms of the –NO2 group','resonance','ion is more stable / more stable'],
'From the meta position, –NO2 cannot take up the charge by resonance. It helps only by its –I effect, so 3-nitrophenol is weaker than the other two.',aimg=P('T08s'),**T)

b.W('7.9',RP,'medium',4,'Write the equations for\n(i) the Reimer–Tiemann reaction\n(ii) Kolbe’s reaction',
'''(i) Reimer–Tiemann reaction: phenol is heated with CHCl3 and aqueous NaOH. A –CHO group enters the ortho position.
Step 1: C6H5OH + CHCl3 + aq. NaOH → 2-(CHCl2)–C6H4–O^-Na^+
Step 2: with NaOH, –CHCl2 changes to –CHO: 2-(CHO)–C6H4–O^-Na^+
Step 3: with H^+ → 2-(CHO)–C6H4–OH
Product: 2-hydroxybenzaldehyde (salicylaldehyde)
(ii) Kolbe’s reaction: sodium phenoxide reacts with CO2, and acid is then added. A –COOH group enters the ortho position.
Step 1: C6H5OH + NaOH → C6H5ONa + H2O
Step 2: C6H5ONa + CO2, then H^+ → 2-(COOH)–C6H4–OH
Product: 2-hydroxybenzoic acid (salicylic acid)''',
['CHCl3','NaOH','salicylaldehyde / 2-hydroxybenzaldehyde','CO2','salicylic acid / 2-hydroxybenzoic acid'],
'Both reactions go through the phenoxide ion, which is more reactive than phenol. CHCl3 brings in –CHO; CO2 brings in –COOH.',aimg=P('T09s'),**T)

b.W('7.10',ET,'medium',3,'You have ethanol and 3-methylpentan-2-ol. Show, with equations, how 2-ethoxy-3-methylpentane can be made from them by Williamson synthesis.',
'''The ether needs an alkoxide and an alkyl halide. The halide should be the primary one, so make it from ethanol.
Step 1: make the alkoxide from the secondary alcohol and sodium metal.
2CH3CH2CH(CH3)CH(CH3)OH + 2Na → 2CH3CH2CH(CH3)CH(CH3)ONa + H2
Step 2: make the primary halide from ethanol.
C2H5OH + HBr → C2H5Br + H2O
Step 3: join them (SN2).
CH3CH2CH(CH3)CH(CH3)ONa + C2H5Br → CH3CH2CH(CH3)CH(CH3)–O–C2H5 + NaBr
Product: 2-ethoxy-3-methylpentane''',
['alkoxide','sodium metal / 2Na','HBr','C2H5Br','NaBr'],
'If the secondary alcohol is changed to the halide instead, sodium ethoxide acts mostly as a base and an alkene forms.',aimg=P('T10s'),**T)

b.W('7.11',ET,'medium',2,'The picture shows two sets of reactants meant for making 1-methoxy-4-nitrobenzene. Which set is suitable? Give the reason.',
'''Set (ii) is suitable.
Sodium 4-nitrophenoxide is the nucleophile and CH3Br is a methyl halide, so an SN2 reaction takes place easily:
4-O2N–C6H4–ONa + CH3Br → 4-O2N–C6H4–OCH3 + NaBr
Set (i) is not suitable. In it, Br is joined to a ring carbon. The C–Br bond has partial double bond character because of resonance, and the ring blocks attack from the back. So the aryl halide does not react by SN2.''',
['Set (ii)','SN2','methyl halide / CH3Br','partial double bond','aryl halide'],
'To make an aryl alkyl ether, take the aryl part as the phenoxide and the alkyl part as the halide. The –NO2 group in set (i) does make Br easier to replace, but only at high temperature, so set (ii) is still the better choice.',img=P('T11'),aimg=P('T11s'),**T)

b.W('7.12',ET,'medium',4,'Predict the products of the four reactions, (i) to (iv), shown in the picture.',
'''(i) Both groups are primary or methyl, so Br^- attacks the smaller CH3 group.
CH3CH2CH2–O–CH3 + HBr → CH3CH2CH2OH + CH3Br (propan-1-ol and bromomethane)
(ii) The bond between O and the ring does not break.
C6H5–O–C2H5 + HBr → C6H5OH + C2H5Br (phenol and bromoethane)
(iii) –OC2H5 directs –NO2 to the ortho and para positions.
Products: 1-ethoxy-4-nitrobenzene (major) and 1-ethoxy-2-nitrobenzene (minor)
(iv) The tertiary group leaves as a stable 3° carbocation, which takes I^-.
(CH3)3C–O–C2H5 + HI → (CH3)3C–I + C2H5OH (2-iodo-2-methylpropane and ethanol)''',
['propan-1-ol / CH3CH2CH2OH','CH3Br / bromomethane','phenol','1-ethoxy-4-nitrobenzene','1-ethoxy-2-nitrobenzene','2-iodo-2-methylpropane / (CH3)3C–I'],
'(i) and (ii) follow the SN2 path, but (iv) follows the SN1 path. That is why the bulky group gets the halogen in (iv).',img=P('T12'),aimg=P('T12s'),**T)

b.W('7.1',CL,'medium',5,'Give the IUPAC names of the twelve compounds, (i) to (xii), in the picture.',
'''Alcohols: choose the longest chain with the –OH group(s) and give –OH the lowest numbers.
(i) 2,2,4-trimethylpentan-3-ol
(ii) 5-ethylheptane-2,4-diol
(iii) butane-2,3-diol
(iv) propane-1,2,3-triol
Phenols: the carbon with –OH is C-1.
(v) 2-methylphenol
(vi) 4-methylphenol
(vii) 2,5-dimethylphenol
(viii) 2,6-dimethylphenol
Ethers: the larger group is the parent and –OR is the prefix.
(ix) 1-methoxy-2-methylpropane
(x) ethoxybenzene
(xi) 1-phenoxyheptane
(xii) 2-ethoxybutane''',
['2,2,4-trimethylpentan-3-ol','5-ethylheptane-2,4-diol','propane-1,2,3-triol','2,5-dimethylphenol','1-methoxy-2-methylpropane','2-ethoxybutane'],
'In (i), –OH is on C-3 from both ends, so the CH3 groups decide the direction: 2,2,4 is lower than 2,4,4. In (xi) the heptyl chain (7 carbons) is larger than the ring (6 carbons), so heptane is taken as the parent.',img=P('N01'))

b.W('7.2',CL,'medium',5,'Draw the structure of each compound:\n(i) 2-methylbutan-2-ol\n(ii) 1-phenylpropan-2-ol\n(iii) 3,5-dimethylhexane-1,3,5-triol\n(iv) 2,3-diethylphenol\n(v) 1-ethoxypropane\n(vi) 2-ethoxy-3-methylpentane\n(vii) cyclohexylmethanol\n(viii) 3-cyclohexylpentan-3-ol\n(ix) cyclopent-3-en-1-ol\n(x) 4-chloro-3-ethylbutan-1-ol',
'''Draw the parent chain or ring first, then add the groups at the given numbers.
(i) CH3–C(OH)(CH3)–CH2–CH3
(ii) C6H5–CH2–CH(OH)–CH3
(iii) HOCH2–CH2–C(OH)(CH3)–CH2–C(OH)(CH3)–CH3
(iv) Benzene ring with –OH on C-1 and –C2H5 on C-2 and C-3
(v) CH3CH2–O–CH2CH2CH3
(vi) CH3–CH(OC2H5)–CH(CH3)–CH2–CH3
(vii) C6H11–CH2OH, where C6H11 is the cyclohexyl ring
(viii) CH3CH2–C(OH)(C6H11)–CH2CH3
(ix) Ring of 5 carbons with –OH on C-1 and C=C between C-3 and C-4
(x) HOCH2–CH2–CH(C2H5)–CH2Cl''',
['CH3–C(OH)(CH3)–CH2–CH3','C6H5–CH2–CH(OH)–CH3','CH3CH2–O–CH2CH2CH3','CH3–CH(OC2H5)–CH(CH3)–CH2–CH3','C6H11–CH2OH','HOCH2–CH2–CH(C2H5)–CH2Cl'],
'The name in (x) shows the structure clearly, but it is not the correct IUPAC name. The longest chain with the C–OH carbon has 5 carbons, so the correct name is 3-(chloromethyl)pentan-1-ol.',aimg=P('N02s'))

b.W('7.3',CL,'medium',5,'(i) Draw all the structural isomers of C5H12O that are alcohols and name them.\n(ii) Sort these alcohols into primary, secondary and tertiary.',
'''(i) Take each carbon skeleton of C5H12 and put –OH on every different type of carbon.
Straight chain:
1. CH3CH2CH2CH2CH2OH, pentan-1-ol
2. CH3CH2CH2CH(OH)CH3, pentan-2-ol
3. CH3CH2CH(OH)CH2CH3, pentan-3-ol
Chain of 4 carbons with one CH3 branch:
4. CH3CH2CH(CH3)CH2OH, 2-methylbutan-1-ol
5. (CH3)2CHCH2CH2OH, 3-methylbutan-1-ol
6. CH3CH2C(OH)(CH3)2, 2-methylbutan-2-ol
7. (CH3)2CHCH(OH)CH3, 3-methylbutan-2-ol
Chain of 3 carbons with two CH3 branches:
8. (CH3)3CCH2OH, 2,2-dimethylpropan-1-ol
So there are eight isomeric alcohols.
(ii) Primary: pentan-1-ol, 2-methylbutan-1-ol, 3-methylbutan-1-ol, 2,2-dimethylpropan-1-ol
Secondary: pentan-2-ol, pentan-3-ol, 3-methylbutan-2-ol
Tertiary: 2-methylbutan-2-ol''',
['pentan-1-ol','pentan-2-ol','pentan-3-ol','2,2-dimethylpropan-1-ol','3-methylbutan-2-ol','Tertiary: 2-methylbutan-2-ol'],
'The count is four 1°, three 2° and one 3°. C5H12O also has ether isomers, but the question asks only for alcohols.',aimg=P('N03s'))

b.W('7.4',PH,'easy',2,'Propanol and butane have nearly the same molecular mass, yet propanol boils at a much higher temperature. Why?',
'''Propanol has an –OH group. Its O–H bond is polar, so the H atom of one molecule is attracted to the O atom of the next molecule. These intermolecular hydrogen bonds hold the molecules together strongly.
Butane is non-polar. Only weak van der Waals forces act between its molecules.
Much more energy is needed to separate propanol molecules, so propanol has the higher boiling point.''',
['hydrogen bonds','polar','weak van der Waals forces / van der Waals forces','more energy'],
'Molar masses are 60 g mol^-1 for propanol and 58 g mol^-1 for butane, so size cannot explain the difference. The –OH group does.',aimg=P('N04s'))

b.W('7.5',PH,'easy',2,'Alcohols dissolve in water much better than hydrocarbons of similar molecular mass. Explain.',
'''Alcohol molecules have an –OH group, so they can form hydrogen bonds with water molecules. The energy released in this way makes up for the hydrogen bonds of water that must be broken. So the alcohol mixes with water.
Hydrocarbons are non-polar. They cannot form hydrogen bonds with water, so they cannot break into the network of hydrogen bonds between water molecules. They stay almost insoluble.''',
['–OH group','hydrogen bonds with water','non-polar','insoluble'],
'The alkyl part of an alcohol is water-hating (hydrophobic). So solubility falls as the carbon chain gets longer.',aimg=P('N05s'))

b.W('7.6',PA,'medium',3,'Explain the hydroboration–oxidation reaction and give one example.',
'''It is a two-step way of changing an alkene into an alcohol.
Step 1, hydroboration: diborane, (BH3)2, adds to the alkene and forms a trialkylborane. B joins the C=C carbon that has more H atoms.
Step 2, oxidation: the trialkylborane is oxidised by H2O2 in aqueous NaOH, and –OH takes the place of B.
Example: propene
3CH3CH=CH2 + BH3 → (CH3CH2CH2)3B
(CH3CH2CH2)3B + 3H2O2 → 3CH3CH2CH2OH + B(OH)3 (in the presence of OH^-)
Product: propan-1-ol
Overall, water is added to the alkene against the Markovnikov rule.''',
['diborane','trialkylborane / (CH3CH2CH2)3B','H2O2','propan-1-ol','against the Markovnikov rule'],
'Compare the two ways of adding water to propene: acid gives propan-2-ol, but hydroboration–oxidation gives propan-1-ol.',aimg=P('N06s'))

b.W('7.7',CL,'easy',3,'A monohydric phenol has the molecular formula C7H8O. Draw all its possible structures and write their IUPAC names.',
'''A monohydric phenol has one –OH joined directly to the benzene ring. C6H4 and OH leave one CH3 group, which can be ortho, meta or para to –OH.
1. 2-CH3–C6H4–OH: 2-methylphenol (o-cresol)
2. 3-CH3–C6H4–OH: 3-methylphenol (m-cresol)
3. 4-CH3–C6H4–OH: 4-methylphenol (p-cresol)''',
['2-methylphenol','3-methylphenol','4-methylphenol','joined directly to the benzene ring'],
'C6H5CH2OH (benzyl alcohol) and C6H5OCH3 (anisole) are also C7H8O, but neither has –OH on the ring, so they are not phenols.',aimg=P('N07s'))

b.W('7.8',PH,'medium',2,'A mixture of 2-nitrophenol and 4-nitrophenol is separated by steam distillation. Which isomer passes over with the steam, and why?',
'''2-Nitrophenol (the ortho isomer) is steam volatile.
In 2-nitrophenol, the –OH and –NO2 groups are next to each other. They form a hydrogen bond inside the same molecule (intramolecular). The molecules are not linked to one another, so they escape easily with the steam.
In 4-nitrophenol, the two groups are far apart. Its molecules are linked to each other by intermolecular hydrogen bonds. It is much less volatile and stays behind in the flask.''',
['2-nitrophenol / ortho','intramolecular','4-nitrophenol','intermolecular hydrogen bonds / intermolecular','less volatile'],
'Hydrogen bonds between molecules lower the volatility. A hydrogen bond inside one molecule does not.',aimg=P('N08s'))

b.W('7.9',PP,'medium',2,'Phenol is made on a large scale from cumene (isopropylbenzene). Write the equations for this method.',
'''Step 1: air (O2) oxidises cumene to cumene hydroperoxide.
C6H5–CH(CH3)2 + O2 → C6H5–C(CH3)2–O–O–H
Step 2: dilute acid breaks the hydroperoxide into phenol and propanone.
C6H5–C(CH3)2–O–O–H → C6H5OH + CH3COCH3 (with H^+ and H2O)''',
['cumene hydroperoxide','O2','dilute acid','C6H5OH / phenol','propanone / acetone'],
'Propanone (acetone) is a useful by-product, which is one reason why industry prefers this method.',aimg=P('N09s'))

b.W('7.10',PP,'easy',2,'How is phenol prepared from chlorobenzene? Write the chemical equations with the conditions.',
'''Step 1: chlorobenzene is heated with NaOH at 623 K and about 300 atm pressure.
C6H5Cl + 2NaOH → C6H5ONa + NaCl + H2O
Step 2: the sodium phenoxide is acidified.
C6H5ONa + HCl → C6H5OH + NaCl''',
['623 K','300 atm / 320 atm','C6H5ONa / sodium phenoxide','HCl','C6H5OH / phenol'],
'Such harsh conditions are needed because the C–Cl bond on a benzene ring has partial double bond character and is hard to break.',aimg=P('N10s'))

b.W('7.11',PA,'medium',3,'Ethene adds water in the presence of an acid and gives ethanol. Write the mechanism of this reaction step by step.',
'''H^+ from the acid joins water: H2O + H^+ → H3O^+
Step 1: the π electrons of ethene take H^+ from H3O^+. A carbocation forms (slow step).
CH2=CH2 + H3O^+ ⇌ CH3–CH2^+ + H2O
Step 2: a lone pair on the O atom of water attacks the carbocation.
CH3–CH2^+ + H2O ⇌ CH3–CH2–OH2^+
Step 3: another water molecule removes H^+.
CH3–CH2–OH2^+ + H2O ⇌ CH3–CH2–OH + H3O^+''',
['H3O^+','carbocation','CH3–CH2^+','CH3–CH2–OH2^+ / lone pair','removes H^+'],
'H^+ is used in step 1 and given back in step 3, so the acid is a catalyst. The picture shows the electron movement with curved arrows.',aimg=P('N11s'))

b.W('7.12',PP,'medium',3,'Only benzene, concentrated H2SO4 and NaOH are available. Write the equations for making phenol from them.',
'''Step 1: heat benzene with concentrated H2SO4 (sulphonation).
C6H6 + H2SO4 → C6H5SO3H + H2O
Step 2: neutralise the benzenesulphonic acid with NaOH.
C6H5SO3H + NaOH → C6H5SO3Na + H2O
Step 3: heat the salt with molten NaOH.
C6H5SO3Na + 2NaOH → C6H5ONa + Na2SO3 + H2O
Step 4: acidify the sodium phenoxide with dilute H2SO4.
2C6H5ONa + H2SO4 → 2C6H5OH + Na2SO4''',
['sulphonation','C6H5SO3H / benzenesulphonic acid','molten NaOH','C6H5ONa / sodium phenoxide','acidify'],
'NaOH does two jobs here: it first neutralises the acid, and then, when molten, it replaces the –SO3Na group.',aimg=P('N12s'))

b.W('7.13',PA,'medium',3,'Suggest a synthesis for each alcohol:\n(i) 1-phenylethanol, starting from an alkene\n(ii) cyclohexylmethanol, starting from an alkyl halide by the SN2 path\n(iii) pentan-1-ol, starting from an alkyl halide',
'''(i) Add water to phenylethene (styrene) in the presence of dilute acid. The –OH group joins the carbon next to the ring, because the benzylic carbocation is stable.
C6H5–CH=CH2 + H2O → C6H5–CH(OH)–CH3 (with H^+)
(ii) Heat (bromomethyl)cyclohexane, a primary halide, with aqueous NaOH.
C6H11–CH2Br + NaOH → C6H11–CH2OH + NaBr
(iii) Heat 1-bromopentane, a primary halide, with aqueous NaOH.
CH3CH2CH2CH2CH2Br + NaOH → CH3CH2CH2CH2CH2OH + NaBr''',
['phenylethene / styrene','(bromomethyl)cyclohexane','1-bromopentane','aqueous NaOH','primary halide'],
'Use aqueous NaOH, not alcoholic KOH, which would give an alkene. The chlorides or iodides can be used in place of the bromides.',aimg=P('N13s'))

b.W('7.14',PH,'medium',3,'Give two reactions which prove that phenol is acidic. Then compare its acid strength with that of ethanol.',
'''Reactions:
1. With sodium metal, phenol gives hydrogen gas.
2C6H5OH + 2Na → 2C6H5ONa + H2
2. With aqueous NaOH, phenol gives a salt and water.
C6H5OH + NaOH → C6H5ONa + H2O
Comparison: phenol is a much stronger acid than ethanol. Ethanol reacts with sodium, but it does not react to any useful extent with aqueous NaOH.
Reason: the phenoxide ion is stabilised by resonance, which spreads the negative charge over the ring. In the ethoxide ion the charge stays on O, and the C2H5 group pushes electrons towards it, so the ion is less stable.
The pK_a values are about 10.0 for phenol and 15.9 for ethanol, so phenol is nearly a million times more acidic.''',
['2C6H5OH + 2Na → 2C6H5ONa + H2','C6H5OH + NaOH → C6H5ONa + H2O','stronger acid than ethanol','resonance','phenoxide ion'],
'The reaction with NaOH is the better proof, because it separates phenol from ordinary alcohols. A smaller pK_a means a stronger acid.',aimg=P('N14s'))

b.W('7.15',PH,'medium',2,'2-Nitrophenol is a stronger acid than 2-methoxyphenol. Explain why.',
'''Compare the phenoxide ions formed when H^+ is lost.
–NO2 is an electron withdrawing group (–I and –R effects). It takes up part of the negative charge on its own O atoms by resonance, so the 2-nitrophenoxide ion is very stable. H^+ is lost easily.
–OCH3 is an electron releasing group by resonance (+R effect). It pushes electrons towards the ring, which already has a negative charge, so the 2-methoxyphenoxide ion is less stable. H^+ is lost less easily.
So 2-nitrophenol is the stronger acid.''',
['electron withdrawing','electron releasing','resonance','more stable / very stable','phenoxide ion / phenoxide ions'],
'Electron withdrawing groups raise the acid strength of phenol and electron releasing groups lower it. The effect is strongest from the ortho and para positions.',aimg=P('N15s'))

b.W('7.16',RP,'medium',3,'How does an –OH group on a benzene ring make the ring more reactive towards electrophiles? Explain with the help of resonance structures.',
'''The O atom of –OH has lone pairs. By resonance (+R effect) it gives one lone pair to the ring.
In the resonance structures, O carries a positive charge and a negative charge appears on the two ortho carbons and on the para carbon.
So the electron density of the ring increases, most of all at the ortho and para positions. An electrophile (E^+) is attracted more strongly to this ring than to benzene.
Also, after attack at ortho or para, the lone pair of O helps to stabilise the carbocation that forms.
So –OH activates the ring and directs E^+ to the ortho and para positions.''',
['lone pair','resonance','electron density of the ring increases / electron density','ortho and para','stabilise the carbocation'],
'–OH also has a –I effect, but its +R effect is stronger. That is why phenol reacts with bromine water without any catalyst.',aimg=P('N16s'))

b.W('7.17',RP,'medium',4,'Write equations for these reactions:\n(i) propan-1-ol is oxidised with alkaline KMnO4\n(ii) phenol reacts with bromine dissolved in CS2\n(iii) phenol reacts with dilute HNO3\n(iv) phenol is treated with CHCl3 and aqueous NaOH',
'''(i) CH3CH2CH2OH + 2[O] → CH3CH2COOH + H2O (alkaline KMnO4, then H^+)
Product: propanoic acid. In the alkaline solution it is present as its salt; acid sets it free.
(ii) C6H5OH + Br2 → C6H4(Br)OH + HBr (in CS2, 273 K)
Products: 4-bromophenol (major) and 2-bromophenol (minor)
(iii) C6H5OH + HNO3 → C6H4(NO2)OH + H2O (dilute HNO3, 298 K)
Products: 2-nitrophenol and 4-nitrophenol
(iv) Reimer–Tiemann reaction:
C6H5OH + CHCl3 + 3NaOH → 2-(CHO)–C6H4–OH + 3NaCl + 2H2O (acid is added at the end)
Product: 2-hydroxybenzaldehyde (salicylaldehyde)''',
['propanoic acid','4-bromophenol','2-bromophenol','2-nitrophenol','4-nitrophenol','salicylaldehyde / 2-hydroxybenzaldehyde'],
'The solvent matters in (ii). In CS2 only one Br enters, but bromine water gives 2,4,6-tribromophenol.',aimg=P('N17s'))

b.W('7.18',RP,'medium',5,'Write a short note, with an example, on each of these:\n(i) Kolbe’s reaction\n(ii) Reimer–Tiemann reaction\n(iii) Williamson ether synthesis\n(iv) unsymmetrical ether',
'''(i) Kolbe’s reaction: phenol is changed to sodium phenoxide with NaOH. The phenoxide reacts with CO2, a weak electrophile, and acid is then added. –COOH enters the ortho position.
C6H5ONa + CO2, then H^+ → 2-(COOH)–C6H4–OH (salicylic acid)
(ii) Reimer–Tiemann reaction: phenol is heated with CHCl3 and aqueous NaOH, and acid is then added. –CHO enters the ortho position.
C6H5OH + CHCl3 + aq. NaOH, then H^+ → 2-(CHO)–C6H4–OH (salicylaldehyde)
(iii) Williamson ether synthesis: an alkyl halide reacts with a sodium alkoxide or phenoxide. The RO^- ion replaces the halide ion by SN2 attack.
C2H5ONa + CH3I → C2H5–O–CH3 + NaI
(iv) Unsymmetrical ether: the two groups joined to the O atom are different.
Example: CH3–O–C2H5 (methoxyethane). In contrast, C2H5–O–C2H5 is a symmetrical ether.''',
['CO2','salicylic acid','CHCl3','salicylaldehyde','SN2','two groups joined to the O atom are different / different'],
'Williamson synthesis can make both symmetrical and unsymmetrical ethers. Dehydration of alcohols is useful mainly for symmetrical ones.',aimg=P('N18s'))

b.W('7.19',RA,'medium',3,'With concentrated H2SO4 at 443 K, ethanol loses water and gives ethene. Write the mechanism.',
'''Step 1: H^+ joins the O atom of ethanol and forms protonated ethanol (fast).
CH3–CH2–OH + H^+ ⇌ CH3–CH2–OH2^+
Step 2: water leaves and a carbocation forms. This is the slowest step, so it decides the rate.
CH3–CH2–OH2^+ ⇌ CH3–CH2^+ + H2O
Step 3: the carbocation loses H^+ from the CH3 group, and a C=C bond forms.
CH3–CH2^+ ⇌ CH2=CH2 + H^+''',
['protonated ethanol / CH3–CH2–OH2^+','carbocation','slowest step / slow','loses H^+','CH2=CH2 / ethene'],
'The acid used in step 1 comes back in step 3. Ethene is removed as it forms, which keeps the reaction moving forward. At 413 K the main product is ethoxyethane instead.',aimg=P('N19s'))

b.W('7.20',PA,'medium',4,'How can these changes be carried out? Give reagents and equations.\n(i) propene to propan-2-ol\n(ii) benzyl chloride to benzyl alcohol\n(iii) ethylmagnesium chloride to propan-1-ol\n(iv) methylmagnesium bromide to 2-methylpropan-2-ol',
'''(i) Add water with dilute H2SO4 (Markovnikov addition).
CH3CH=CH2 + H2O → CH3CH(OH)CH3
(ii) Heat with aqueous NaOH (nucleophilic substitution).
C6H5CH2Cl + NaOH → C6H5CH2OH + NaCl
(iii) React with methanal and then with water.
CH3CH2MgCl + HCHO → CH3CH2CH2OMgCl
CH3CH2CH2OMgCl + H2O → CH3CH2CH2OH + Mg(OH)Cl
(iv) React with propanone and then with water.
CH3MgBr + CH3COCH3 → (CH3)3C–OMgBr
(CH3)3C–OMgBr + H2O → (CH3)3C–OH + Mg(OH)Br''',
['dilute H2SO4','aqueous NaOH','methanal / HCHO','propanone / CH3COCH3','CH3CH2CH2OMgCl'],
'For Grignard steps, count the carbons: 2 + 1 from methanal gives propan-1-ol, and 1 + 3 from propanone gives 2-methylpropan-2-ol.',aimg=P('N20s'))

b.W('7.21',RA,'easy',3,'Which reagent is used for each change?\n(i) a primary alcohol to a carboxylic acid\n(ii) a primary alcohol to an aldehyde\n(iii) phenol to 2,4,6-tribromophenol\n(iv) benzyl alcohol to benzoic acid\n(v) propan-2-ol to propene\n(vi) butan-2-one to butan-2-ol',
'''(i) Acidified KMnO4 or acidified K2Cr2O7 (strong oxidising agents)
(ii) Pyridinium chlorochromate (PCC) in CH2Cl2, or CrO3 in an anhydrous medium
(iii) Bromine water
(iv) Alkaline KMnO4, then dilute acid (acidified KMnO4 also works)
(v) 85% H3PO4 at 440 K, or concentrated H2SO4 with heating
(vi) NaBH4 or LiAlH4, or H2 with a metal catalyst such as Ni''',
['Acidified KMnO4 / acidified K2Cr2O7','PCC / CrO3','Bromine water','Alkaline KMnO4','H3PO4 / H2SO4','NaBH4 / LiAlH4'],
'The aldehyde is oxidised further very easily. To stop at the aldehyde, use a mild reagent such as PCC and keep water out.')

b.W('7.22',PH,'easy',2,'Ethanol and methoxymethane have the same molecular formula, C2H6O. Why does ethanol boil at a higher temperature?',
'''In ethanol, C2H5–OH, an H atom is joined to the O atom. The O–H bond is polar, so ethanol molecules are linked by intermolecular hydrogen bonds.
In methoxymethane, CH3–O–CH3, no H atom is joined to O. Its molecules cannot form hydrogen bonds with one another. Only weak dipole–dipole and van der Waals forces act.
More energy is needed to separate ethanol molecules, so ethanol has the higher boiling point.''',
['hydrogen bonds','no H atom is joined to O','dipole–dipole / van der Waals forces','More energy'],
'An ether can form hydrogen bonds with water, but not with itself. So small ethers mix with water to some extent but still have low boiling points.')

b.W('7.23',CL,'medium',3,'The picture shows six ethers, (i) to (vi). Give the IUPAC name of each.',
'''Take the larger group as the parent and name the smaller –OR group as alkoxy.
(i) C2H5O–CH2–CH(CH3)2: 1-ethoxy-2-methylpropane
(ii) CH3O–CH2–CH2Cl: numbers 1 and 2 either way, and chloro comes first in the alphabet. So 1-chloro-2-methoxyethane
(iii) –OCH3 and –NO2 are para to each other: 1-methoxy-4-nitrobenzene (4-nitroanisole)
(iv) CH3CH2CH2–O–CH3: 1-methoxypropane
(v) The set 1,1,4 is lower than 1,4,4, so the carbon with two CH3 groups is C-1: 4-ethoxy-1,1-dimethylcyclohexane
(vi) C6H5–O–C2H5: ethoxybenzene''',
['1-ethoxy-2-methylpropane','1-chloro-2-methoxyethane','1-methoxy-4-nitrobenzene / 4-nitroanisole','1-methoxypropane','4-ethoxy-1,1-dimethylcyclohexane','ethoxybenzene'],
'Alkoxy, halo, nitro and alkyl groups have equal rank: use the lowest set of numbers, then the alphabet. Some answer keys give 2-chloro-1-methoxyethane for (ii) and 1-ethoxy-4,4-dimethylcyclohexane for (v); these break the numbering rules.',img=P('N23'))

b.W('7.24',ET,'medium',4,'Each of these ethers is to be made by Williamson synthesis. Name the reagents and write the equations.\n(i) 1-propoxypropane\n(ii) ethoxybenzene\n(iii) 2-methoxy-2-methylpropane\n(iv) 1-methoxyethane',
'''Use a sodium alkoxide (or phenoxide) and a methyl or primary halide.
(i) Sodium propoxide and 1-bromopropane:
CH3CH2CH2ONa + CH3CH2CH2Br → CH3CH2CH2–O–CH2CH2CH3 + NaBr
(ii) Sodium phenoxide and bromoethane:
C6H5ONa + C2H5Br → C6H5–O–C2H5 + NaBr
(iii) Sodium 2-methylpropan-2-olate (sodium tert-butoxide) and bromomethane:
(CH3)3C–ONa + CH3Br → (CH3)3C–O–CH3 + NaBr
(iv) Sodium ethoxide and bromomethane:
C2H5ONa + CH3Br → C2H5–O–CH3 + NaBr''',
['Sodium propoxide','1-bromopropane','Sodium phenoxide','sodium tert-butoxide / (CH3)3C–ONa','bromomethane','Sodium ethoxide'],
'In (ii) and (iii) the choice matters: an aryl halide or a tertiary halide would not give the ether. The compound in (iv) is usually just called methoxyethane.',aimg=P('N24s'))

b.W('7.25',ET,'medium',3,'Williamson synthesis cannot be used for every ether. Discuss its limitations with examples.',
'''The method needs SN2 attack of RO^- on the carbon that holds the halogen. It fails when this attack is difficult.
1. Tertiary halides. The carbon is crowded, and the alkoxide ion is also a strong base. So elimination takes place and an alkene forms.
(CH3)3C–Br + CH3ONa → (CH3)2C=CH2 + CH3OH + NaBr
To make (CH3)3C–O–CH3, use (CH3)3C–ONa and CH3Br. Secondary halides also give a good amount of alkene.
2. Aryl and vinyl halides. The C–X bond has partial double bond character, so X is not replaced.
C6H5Br + CH3ONa → no reaction
To make C6H5–O–CH3, use C6H5ONa and CH3Br.
3. For the same reasons, an ether with two tertiary groups or two aryl groups cannot be made well by this method.''',
['SN2','Tertiary halides','elimination','strong base','Aryl and vinyl halides / Aryl','partial double bond'],
'The best halide is methyl or primary. If the ether has a crowded or aryl group, bring that group in as the alkoxide or phenoxide.',aimg=P('N25s'))

b.W('7.26',ET,'medium',3,'How can propan-1-ol be changed into 1-propoxypropane? Write the mechanism.',
'''Heat propan-1-ol with a small amount of concentrated H2SO4 at about 413 K, keeping the alcohol in excess.
2CH3CH2CH2OH → CH3CH2CH2–O–CH2CH2CH3 + H2O
Mechanism (SN2):
Step 1: the alcohol is protonated.
CH3CH2CH2–OH + H^+ ⇌ CH3CH2CH2–OH2^+
Step 2: the O atom of a second alcohol molecule attacks the CH2 carbon, and water leaves.
CH3CH2CH2–OH + CH3CH2CH2–OH2^+ → (CH3CH2CH2)2OH^+ + H2O
Step 3: H^+ is lost.
(CH3CH2CH2)2OH^+ → CH3CH2CH2–O–CH2CH2CH3 + H^+''',
['H2SO4','413 K','protonated','second alcohol molecule attacks','water leaves','H^+ is lost'],
'Keep the temperature near 413 K. At a higher temperature elimination wins and propene forms. Williamson synthesis with sodium propoxide and 1-bromopropane is another route.',aimg=P('N26s'))

b.W('7.27',ET,'medium',2,'Heating with an acid is not a good way of making ethers from secondary or tertiary alcohols. Why?',
'''Ether formation needs one alcohol molecule to attack the carbon of a protonated alcohol molecule (SN2). In secondary and tertiary alcohols this carbon is crowded, so the attack is difficult.
These alcohols also form fairly stable 2° and 3° carbocations, which lose H^+ easily. So elimination is faster than substitution, and an alkene forms in place of the ether.
Example: (CH3)3C–OH → (CH3)2C=CH2 + H2O (acid, heat)''',
['crowded','carbocations','elimination','alkene'],
'The method works well only for primary alcohols at a controlled temperature.')

b.W('7.28',ET,'medium',3,'Write the equation for the reaction of HI (one mole for each mole of ether) with\n(i) 1-propoxypropane\n(ii) methoxybenzene\n(iii) benzyl ethyl ether',
'''(i) Both groups are the same.
CH3CH2CH2–O–CH2CH2CH3 + HI → CH3CH2CH2OH + CH3CH2CH2I
Products: propan-1-ol and 1-iodopropane
(ii) The bond between O and the ring is stronger, so the O–CH3 bond breaks.
C6H5–O–CH3 + HI → C6H5OH + CH3I
Products: phenol and iodomethane
(iii) The benzylic C–O bond breaks, because the benzyl carbocation is stabilised by resonance.
C6H5CH2–O–C2H5 + HI → C6H5CH2I + C2H5OH
Products: benzyl iodide and ethanol''',
['propan-1-ol','1-iodopropane','phenol','iodomethane','benzyl iodide','ethanol'],
'With excess HI and heat, propan-1-ol and ethanol also change into iodides. Phenol does not, because its C–O bond has partial double bond character.',aimg=P('N28s'))

b.W('7.29',ET,'medium',3,'In an aryl alkyl ether such as anisole, C6H5–OCH3, explain why the alkoxy group\n(i) makes the benzene ring more reactive towards electrophiles\n(ii) sends the incoming group to the ortho and para positions',
'''(i) The O atom of –OCH3 has lone pairs. It gives one lone pair to the ring by resonance (+R effect). This is stronger than its –I effect. So the electron density of the ring rises and electrophiles attack it more easily than they attack benzene.
(ii) In the resonance structures, the negative charge appears on the two ortho carbons and on the para carbon, but never on the meta carbons. So these positions are richer in electrons and are attacked by the electrophile.
Also, when attack is at ortho or para, the O atom can share its lone pair with the positive carbon of the intermediate. This makes the intermediate more stable.''',
['lone pair','+R effect / resonance','electron density of the ring rises / electron density','two ortho carbons and on the para carbon / ortho and para','never on the meta carbons','intermediate more stable'],
'Usually the para product is the major one, because the ortho positions are crowded by the alkoxy group.',aimg=P('N29s'))

b.W('7.30',ET,'medium',3,'Write the mechanism for the reaction between methoxymethane and HI.',
'''Overall: CH3–O–CH3 + HI → CH3OH + CH3I
Step 1: HI is a strong acid. It gives H^+ to the O atom of the ether.
CH3–O–CH3 + HI ⇌ (CH3)2OH^+ + I^-
Step 2: I^- is a good nucleophile. It attacks one CH3 carbon, and methanol leaves (SN2).
I^- + (CH3)2OH^+ → CH3I + CH3OH
With excess HI, methanol also reacts:
CH3OH + HI ⇌ CH3OH2^+ + I^-
I^- + CH3OH2^+ → CH3I + H2O''',
['(CH3)2OH^+','I^-','nucleophile','SN2','CH3I','CH3OH'],
'Protonation is needed first, because CH3O^- is a poor leaving group but CH3OH is a good one.',aimg=P('N30s'))

b.W('7.31',ET,'medium',4,'Write equations for these reactions of anisole (methoxybenzene):\n(i) Friedel–Crafts alkylation\n(ii) nitration\n(iii) bromination in ethanoic acid\n(iv) Friedel–Crafts acetylation',
'''–OCH3 directs to ortho and para. The para product is the major one in each case.
(i) C6H5OCH3 + CH3Cl → CH3–C6H4–OCH3 + HCl (anhydrous AlCl3, CS2)
Products: 4-methoxytoluene (major) and 2-methoxytoluene (minor)
(ii) C6H5OCH3 + HNO3 → O2N–C6H4–OCH3 + H2O (conc. HNO3 and conc. H2SO4)
Products: 4-nitroanisole (major) and 2-nitroanisole (minor)
(iii) C6H5OCH3 + Br2 → Br–C6H4–OCH3 + HBr (in ethanoic acid)
Products: 4-bromoanisole (major, about 90%) and 2-bromoanisole (minor)
(iv) C6H5OCH3 + CH3COCl → CH3CO–C6H4–OCH3 + HCl (anhydrous AlCl3)
Products: 4-methoxyacetophenone (major) and 2-methoxyacetophenone (minor)''',
['anhydrous AlCl3','4-methoxytoluene','4-nitroanisole','4-bromoanisole','4-methoxyacetophenone','ortho and para'],
'Bromination of anisole needs no FeBr3, because –OCH3 already makes the ring reactive enough.',aimg=P('N31s'))

b.W('7.32',PA,'medium',4,'The four alcohols in the picture are to be made from alkenes. For each one, choose a suitable alkene and write the reaction.',
'''Add water to the alkene in the presence of dilute H2SO4. By the Markovnikov rule, –OH joins the C=C carbon that has fewer H atoms.
(i) 1-Methylcyclohexene + H2O → 1-methylcyclohexanol
(ii) 4-Methylhept-3-ene, CH3CH2CH2C(CH3)=CHCH2CH3 + H2O → 4-methylheptan-4-ol, CH3CH2CH2C(OH)(CH3)CH2CH2CH3
(iii) Pent-1-ene, CH3CH2CH2CH=CH2 + H2O → pentan-2-ol, CH3CH2CH2CH(OH)CH3
(iv) 2-Cyclohexylbut-2-ene, C6H11–C(CH3)=CHCH3 + H2O → 2-cyclohexylbutan-2-ol, C6H11–C(OH)(CH3)CH2CH3''',
['1-Methylcyclohexene','4-Methylhept-3-ene','Pent-1-ene','2-Cyclohexylbut-2-ene','dilute H2SO4','Markovnikov rule'],
'Other alkenes can also work: methylenecyclohexane for (i) and 2-cyclohexylbut-1-ene for (iv). For (iii) avoid pent-2-ene, because it gives pentan-3-ol as well.',img=P('N32'),aimg=P('N32s'))

b.W('7.33',RA,'hard',4,'3-Methylbutan-2-ol reacts with HBr as shown in the picture. Br is found on a different carbon from the one that held –OH. Write a mechanism that explains this. (Hint: a 2° carbocation can change into a more stable 3° carbocation when H^- shifts from C-3.)',
'''Step 1: H^+ from HBr joins the –OH group.
(CH3)2CH–CH(OH)–CH3 + H^+ ⇌ (CH3)2CH–CH(OH2^+)–CH3
Step 2: water leaves and a 2° carbocation forms (slow step).
(CH3)2CH–CH(OH2^+)–CH3 → (CH3)2CH–CH^+–CH3 + H2O
Step 3: a hydride ion (H^-) shifts from C-3 to C-2. The positive charge moves to C-3 and a more stable 3° carbocation forms.
(CH3)2CH–CH^+–CH3 → (CH3)2C^+–CH2–CH3
Step 4: Br^- joins the 3° carbocation.
(CH3)2C^+–CH2–CH3 + Br^- → (CH3)2C(Br)–CH2–CH3
Product: 2-bromo-2-methylbutane''',
['water leaves','2° carbocation','hydride ion (H^-) shifts / hydride','3° carbocation','2-bromo-2-methylbutane'],
'Whenever a carbocation forms, check the next carbon. If moving H^- (or CH3^-) gives a more stable carbocation, the shift takes place before the halide ion joins.',img=P('N33'),aimg=P('N33s'))
