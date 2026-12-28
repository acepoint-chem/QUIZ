import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-8','ncert')
NS,PR,PP,NA,OR,AL,PC,AC=range(8)
S=dict(g='solved'); T=dict(g='intext')
P=lambda n:'c12-8-'+n

b.W('8.1',PR,'medium',3,'Which reagent will you use for each of these changes?\n(i) hexan-1-ol → hexanal\n(ii) cyclohexanol → cyclohexanone\n(iii) p-fluorotoluene → p-fluorobenzaldehyde\n(iv) ethanenitrile → ethanal\n(v) allyl alcohol → propenal\n(vi) but-2-ene → ethanal',
'''(i) PCC (pyridinium chlorochromate). It stops the oxidation of the 1° alcohol at the aldehyde.
(ii) Anhydrous CrO3. A 2° alcohol gives a ketone.
(iii) CrO2Cl2 in CS2, then H2O (Etard reaction). CrO3 in acetic anhydride, then hydrolysis, also works.
(iv) DIBAL-H (diisobutylaluminium hydride), then H2O. The nitrile is reduced to an imine, and water changes the imine to the aldehyde.
(v) PCC. It oxidises –CH2OH but does not touch the C=C bond.
(vi) O3, then Zn dust and H2O (ozonolysis). The C=C bond breaks and gives two molecules of ethanal.''',
['PCC','Anhydrous CrO3','CrO2Cl2 / CrO3 in acetic anhydride','DIBAL-H','O3','Zn dust'],
'Strong oxidising agents such as acidified KMnO4 would take a 1° alcohol all the way to the carboxylic acid. Mild reagents stop at the aldehyde.',aimg=P('S01s'),**S)

b.W('8.2',PP,'easy',2,'Put these compounds in order of increasing boiling point and explain the order:\nCH3CH2CH2CHO, CH3CH2CH2CH2OH, C2H5–O–C2H5, CH3CH2CH2CH3',
'''Compare the forces between the molecules.
Butane, CH3CH2CH2CH3: only weak van der Waals forces, so the lowest boiling point.
Ethoxyethane, C2H5–O–C2H5: slightly polar, with weak dipole–dipole forces.
Butanal, CH3CH2CH2CHO: the C=O group is strongly polar, so the dipole–dipole forces are stronger than in the ether.
Butan-1-ol, CH3CH2CH2CH2OH: the –OH groups form hydrogen bonds between molecules, so the highest boiling point.
Increasing order:
CH3CH2CH2CH3 < C2H5–O–C2H5 < CH3CH2CH2CHO < CH3CH2CH2CH2OH''',
['van der Waals','dipole–dipole','hydrogen bonds','CH3CH2CH2CH3 < C2H5–O–C2H5 < CH3CH2CH2CHO < CH3CH2CH2CH2OH'],
'For molecules of similar size: hydrocarbon < ether < aldehyde or ketone < alcohol. The aldehyde has no H on O, so its molecules cannot hydrogen bond with one another.',**S)

b.W('8.3',NA,'medium',2,'Benzaldehyde and propanal both take part in nucleophilic addition. Which of the two reacts less readily? Explain.',
'''Benzaldehyde is less reactive than propanal.
In nucleophilic addition, the nucleophile attacks the carbon of the C=O group. The more positive this carbon is, the faster the attack.
In benzaldehyde the C=O group is joined to the benzene ring. The ring sends electrons to the C=O group by resonance. So the carbonyl carbon is less positive (less electrophilic).
In propanal there is no such resonance. The C2H5 group has only a weak +I effect, so the carbonyl carbon stays more positive.''',
['Benzaldehyde is less reactive','resonance','carbonyl carbon is less positive / less electrophilic'],
'The size of the ring also makes the attack a little harder. A strong electron withdrawing group on the ring, such as p-NO2, raises the reactivity again.',aimg=P('S03s'),**S)

b.W('8.4',OR,'hard',5,'Compound (A), C8H8O, behaves as follows:\n• with 2,4-DNP reagent it gives an orange-red precipitate\n• when warmed with I2 and NaOH it gives a yellow precipitate\n• it does not reduce Tollens’ reagent or Fehling’s solution\n• it does not decolourise bromine water or Baeyer’s reagent\n• strong oxidation with chromic acid gives a carboxylic acid (B), C7H6O2\nIdentify (A) and (B), and write the reactions.',
'''1. The 2,4-DNP test is positive, so (A) has a C=O group. It is an aldehyde or a ketone.
2. Tollens’ and Fehling’s tests are negative, so (A) is a ketone.
3. The yellow precipitate is iodoform, CHI3. So (A) has a CH3CO– group.
4. Degree of unsaturation of C8H8O = (2 × 8 + 2 – 8) ÷ 2 = 5. But bromine water and Baeyer’s reagent do not react, so there is no C=C of an alkene. The unsaturation is due to a benzene ring (4) and the C=O group (1).
5. (B), C7H6O2, is an aromatic acid with one –COOH: benzoic acid, C6H5COOH. So the ring in (A) has only one side group.
(A) is acetophenone (1-phenylethanone), C6H5COCH3. (B) is benzoic acid.
Reactions:
C6H5COCH3 + H2N–NH–C6H3(NO2)2 → C6H5C(CH3)=N–NH–C6H3(NO2)2 + H2O
C6H5COCH3 + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O
C6H5COCH3 → C6H5COOH (H2CrO4, heat)''',
['ketone','CH3CO– group / methyl ketone','iodoform / CHI3','acetophenone','benzoic acid','benzene ring'],
'High unsaturation with no reaction towards bromine water is the usual sign of a benzene ring.',aimg=P('S04s'),**S)

b.W('8.5',PC,'medium',5,'Give the reagents and steps for these conversions:\n(i) butan-1-ol to butanoic acid\n(ii) benzyl alcohol to phenylethanoic acid\n(iii) 3-nitrobromobenzene to 3-nitrobenzoic acid\n(iv) 4-methylacetophenone to benzene-1,4-dicarboxylic acid\n(v) cyclohexene to hexane-1,6-dioic acid\n(vi) butanal to butanoic acid',
'''(i) Oxidise with CrO3 and H2SO4 (Jones reagent).
CH3CH2CH2CH2OH → CH3CH2CH2COOH
(ii) One carbon must be added, so go through the nitrile.
C6H5CH2OH → C6H5CH2Br (HBr)
C6H5CH2Br → C6H5CH2CN (KCN)
C6H5CH2CN → C6H5CH2COOH (H3O^+, heat)
(iii) Change –Br to –CN and hydrolyse the nitrile.
3-NO2–C6H4–Br → 3-NO2–C6H4–CN (CuCN, heat)
3-NO2–C6H4–CN → 3-NO2–C6H4–COOH (H3O^+, heat)
The path commonly written in school answers is: Mg in dry ether, then CO2 (dry ice), then H3O^+.
(iv) Heat with KMnO4 and KOH, then add dilute H2SO4. Both –CH3 and –COCH3 change to –COOH.
Product: HOOC–C6H4–COOH (para), terephthalic acid
(v) Heat with KMnO4 and H2SO4. The C=C bond breaks and each end becomes –COOH.
Cyclohexene → HOOC–(CH2)4–COOH
(vi) Warm with Tollens’ reagent (ammoniacal AgNO3), then acidify.
CH3CH2CH2CHO → CH3CH2CH2COOH''',
['CrO3 / Jones reagent','KCN','CuCN / CO2','KMnO4 and KOH','KMnO4 and H2SO4','Tollens’ reagent / ammoniacal AgNO3'],
'In (iii), the Grignard path is weak in practice because the –NO2 group itself reacts with Grignard reagents. The nitrile path avoids this problem.',aimg=P('S05s'),**S)

b.W('8.1',NS,'easy',3,'Draw the structure of each compound:\n(i) α-methoxypropionaldehyde\n(ii) 3-hydroxybutanal\n(iii) 2-hydroxycyclopentanecarbaldehyde\n(iv) 4-oxopentanal\n(v) di-sec-butyl ketone\n(vi) 4-fluoroacetophenone',
'''(i) The α carbon is next to –CHO: CH3–CH(OCH3)–CHO
(ii) Count from the –CHO carbon: CH3–CH(OH)–CH2–CHO
(iii) A five-membered ring with –CHO on C-1 and –OH on C-2.
(iv) “Oxo” means a C=O inside the chain: CH3–CO–CH2–CH2–CHO
(v) Two sec-butyl groups on C=O: CH3CH2CH(CH3)–CO–CH(CH3)CH2CH3
(vi) A benzene ring with –COCH3 on C-1 and F on C-4: 4-F–C6H4–CO–CH3
The picture shows all the structures.''',
['CH3–CH(OCH3)–CHO','CH3–CH(OH)–CH2–CHO','CH3–CO–CH2–CH2–CHO','CH3CH2CH(CH3)–CO–CH(CH3)CH2CH3','4-F–C6H4–CO–CH3'],
'In names with numbers, the –CHO carbon is C-1. In names with Greek letters, counting starts from the next carbon, which is α.',aimg=P('T01s'),**T)

b.W('8.2',PR,'medium',4,'Complete the four reactions in the picture. Give the structure and the name of the main organic product in each.',
'''(i) Friedel–Crafts acylation. The C2H5CO– group replaces one H of the ring.
C6H6 + C2H5COCl → C6H5–CO–C2H5 + HCl
Product: 1-phenylpropan-1-one (propiophenone)
(ii) A dialkylcadmium changes an acid chloride to a ketone.
(C6H5CH2)2Cd + 2CH3COCl → 2C6H5CH2–CO–CH3 + CdCl2
Product: 1-phenylpropan-2-one
(iii) Water adds to the triple bond by Markovnikov’s rule. The enol formed first changes to a ketone.
CH3–C≡CH + H2O → CH3–C(OH)=CH2 → CH3–CO–CH3
Product: propanone
(iv) Etard reaction. The –CH3 group on the ring becomes –CHO.
Product: 4-NO2–C6H4–CHO, 4-nitrobenzaldehyde''',
['1-phenylpropan-1-one / propiophenone','1-phenylpropan-2-one','propanone','4-nitrobenzaldehyde','Etard'],
'In (iii), the product is a ketone, not propanal, because –OH goes to the middle carbon. Only ethyne gives an aldehyde in this reaction.',img=P('T02'),aimg=P('T02s'),**T)

b.W('8.3',PP,'easy',2,'Write these compounds in order of increasing boiling point, with reasons:\nCH3CHO, CH3CH2OH, CH3OCH3, CH3CH2CH3',
'''The molar masses are close (44 to 46 g mol^-1), so the forces between the molecules decide the order.
CH3CH2CH3 (propane): nearly non-polar, only weak van der Waals forces.
CH3OCH3 (methoxymethane): slightly polar, weak dipole–dipole forces.
CH3CHO (ethanal): the C=O group is very polar, so dipole–dipole forces are stronger.
CH3CH2OH (ethanol): hydrogen bonds between molecules, the strongest forces here.
Increasing order:
CH3CH2CH3 < CH3OCH3 < CH3CHO < CH3CH2OH''',
['van der Waals','dipole–dipole','hydrogen bonds','CH3CH2CH3 < CH3OCH3 < CH3CHO < CH3CH2OH'],
'First check that the molar masses are close. Only then can you compare boiling points by the type of force alone.',**T)

b.W('8.4',NA,'medium',3,'Nucleophiles add to the C=O group of these compounds. Write each set in order of increasing reactivity, using steric and electronic effects.\n(i) ethanal, propanal, propanone, butanone\n(ii) benzaldehyde, p-tolualdehyde, p-nitrobenzaldehyde, acetophenone',
'''Reactivity is high when the carbonyl carbon is more positive (electronic effect) and less crowded (steric effect).
(i) Alkyl groups have a +I effect and also crowd the carbon. A ketone has two alkyl groups, an aldehyde has only one. Larger groups lower the reactivity more.
Butanone < Propanone < Propanal < Ethanal
(ii) Acetophenone is a ketone, so it is the least reactive.
In p-tolualdehyde, the –CH3 group gives electrons to the ring and makes the carbonyl carbon less positive than in benzaldehyde.
In p-nitrobenzaldehyde, the –NO2 group withdraws electrons and makes the carbonyl carbon more positive.
Acetophenone < p-Tolualdehyde < Benzaldehyde < p-Nitrobenzaldehyde''',
['Butanone < Propanone < Propanal < Ethanal','Acetophenone < p-Tolualdehyde < Benzaldehyde < p-Nitrobenzaldehyde','+I effect / gives electrons','withdraws electrons','steric / crowd'],
'Some answer keys put p-tolualdehyde and benzaldehyde together with only a comma. p-Tolualdehyde is the less reactive of the two.',**T)

b.W('8.5',NA,'medium',4,'The picture shows four carbonyl compounds, each with a reagent of the type H2N–Z. Predict the product of each reaction.',
'''The general reaction is C=O + H2N–Z → C=N–Z + H2O. The O of C=O and two H atoms of –NH2 leave as water.
(i) Cyclopentanone + NH2OH → cyclopentanone oxime, (CH2)4C=N–OH
(ii) Cyclohexanone + 2,4-dinitrophenylhydrazine → cyclohexanone 2,4-dinitrophenylhydrazone, (CH2)5C=N–NH–C6H3(NO2)2
(iii) Semicarbazide reacts through the –NH2 group that is joined to –NH, not the one next to C=O.
R–CH=CH–CHO + H2N–NH–CO–NH2 → R–CH=CH–CH=N–NH–CO–NH2 + H2O (a semicarbazone)
(iv) Acetophenone + ethylamine → an imine (Schiff’s base)
C6H5–CO–CH3 + H2N–C2H5 → C6H5–C(CH3)=N–C2H5 + H2O''',
['oxime','2,4-dinitrophenylhydrazone','R–CH=CH–CH=N–NH–CO–NH2 / semicarbazone','C6H5–C(CH3)=N–C2H5 / imine','H2O'],
'The rings in (i) and (ii) stay saturated. Some answer keys draw an extra C=C bond in the ring of (ii); this is a misprint.',img=P('T05'),aimg=P('T05s'),**T)

b.W('8.6',NS,'easy',2,'Look at the four acids, (i) to (iv), in the picture and write their IUPAC names.',
'''The –COOH carbon is C-1 in an open chain. If –COOH is on a ring, the ring carbon that holds it is C-1.
(i) C6H5–CH2–CH2–COOH: 3-phenylpropanoic acid
(ii) (CH3)2C=CH–COOH: 3-methylbut-2-enoic acid
(iii) –CH3 is on the ring carbon next to C-1: 2-methylcyclopentanecarboxylic acid
(iv) –NO2 groups on C-2, C-4 and C-6: 2,4,6-trinitrobenzoic acid''',
['3-phenylpropanoic acid','3-methylbut-2-enoic acid','2-methylcyclopentanecarboxylic acid','2,4,6-trinitrobenzoic acid'],
'Count the –COOH carbon in the chain (…oic acid), but not in the ring (…carboxylic acid).',img=P('T06'),**T)

b.W('8.7',PC,'medium',4,'How can benzoic acid be made from each of these? Give reagents.\n(i) ethylbenzene\n(ii) acetophenone\n(iii) bromobenzene\n(iv) phenylethene (styrene)',
'''(i) Heat with alkaline KMnO4. The whole side chain becomes –COOK. Then add acid.
C6H5CH2CH3 → C6H5COOK (KMnO4, KOH, heat)
C6H5COOK → C6H5COOH (H3O^+)
(ii) Do the same with acetophenone.
C6H5COCH3 → C6H5COOK → C6H5COOH
(iii) Make the Grignard reagent, add CO2, then hydrolyse.
C6H5Br + Mg → C6H5MgBr (dry ether)
C6H5MgBr + CO2 → C6H5COOMgBr
C6H5COOMgBr + H3O^+ → C6H5COOH
(iv) Heat with alkaline KMnO4, then add acid.
C6H5CH=CH2 → C6H5COOK → C6H5COOH''',
['KMnO4','C6H5COOK / potassium benzoate','C6H5MgBr','CO2','H3O^+'],
'KMnO4 cuts the side chain next to the ring, whatever its length, if the carbon on the ring has at least one H or is already oxidised. The –Br on a ring needs the Grignard path.',aimg=P('T07s'),**T)

b.W('8.8',AC,'medium',4,'Choose the stronger acid in each pair and give the reason.\n(i) CH3COOH and CH2FCOOH\n(ii) CH2FCOOH and CH2ClCOOH\n(iii) CH2FCH2CH2COOH and CH3CHFCH2COOH\n(iv) the two acids in the picture',
'''An electron withdrawing group spreads out the negative charge of the carboxylate ion and makes the ion more stable. So the acid is stronger.
(i) CH2FCOOH. F has a strong –I effect, while CH3 is electron releasing.
(ii) CH2FCOOH. F is more electronegative than Cl, so its –I effect is stronger.
(iii) CH3CHFCH2COOH. F is on C-3 here, but on C-4 in the other acid. The –I effect becomes weaker with distance.
(iv) The acid with –CF3, 4-(trifluoromethyl)benzoic acid. –CF3 withdraws electrons, while –CH3 releases electrons.''',
['CH2FCOOH','CH3CHFCH2COOH','electron withdrawing','–I effect','distance','4-(trifluoromethyl)benzoic acid / acid with –CF3'],
'Check two things: how strongly the group pulls electrons, and how close it is to –COOH.',img=P('T08'),**T)

b.W('8.1',NA,'medium',5,'Explain each term and give one reaction as an example:\n(i) cyanohydrin (ii) acetal (iii) semicarbazone (iv) aldol (v) hemiacetal (vi) oxime (vii) ketal (viii) imine (ix) 2,4-DNP derivative (x) Schiff’s base',
'''(i) Cyanohydrin: has –OH and –CN on the same carbon. It forms when HCN adds to C=O.
CH3CHO + HCN → CH3CH(OH)CN
(ii) Acetal: has two –OR groups on a carbon that came from an aldehyde. It forms with two moles of alcohol and dry HCl.
CH3CHO + 2C2H5OH → CH3CH(OC2H5)2 + H2O
(iii) Semicarbazone: forms from an aldehyde or ketone and semicarbazide.
(CH3)2C=O + H2N–NH–CO–NH2 → (CH3)2C=N–NH–CO–NH2 + H2O
(iv) Aldol: a β-hydroxy aldehyde (or ketone). It forms when two carbonyl molecules, at least one with an α-H, join in dilute alkali.
2CH3CHO → CH3CH(OH)CH2CHO
(v) Hemiacetal: has one –OH and one –OR group on the same carbon. It forms with one mole of alcohol.
CH3CHO + C2H5OH → CH3CH(OH)(OC2H5)
(vi) Oxime: has the C=N–OH group. It forms with hydroxylamine.
CH3CHO + NH2OH → CH3CH=N–OH + H2O
(vii) Ketal: has two –OR groups on a carbon that came from a ketone. Ethylene glycol gives a cyclic ketal (dry HCl).
(CH3)2C=O + HOCH2CH2OH → cyclic ketal + H2O
(viii) Imine: has a C=N bond. It forms with ammonia or a primary amine.
CH3CHO + NH3 → CH3CH=NH + H2O
(ix) 2,4-DNP derivative: a yellow, orange or red solid. It forms with 2,4-dinitrophenylhydrazine.
CH3CHO + H2N–NH–C6H3(NO2)2 → CH3CH=N–NH–C6H3(NO2)2 + H2O
(x) Schiff’s base: an imine with a carbon group on N. It forms with a primary amine.
C6H5CHO + H2N–C6H5 → C6H5CH=N–C6H5 + H2O''',
['–OH and –CN','two –OR groups','semicarbazide','β-hydroxy','hydroxylamine / NH2OH','primary amine'],
'(i), (ii), (v) and (vii) keep single bonds at the old C=O carbon. In (iii), (vi), (viii), (ix) and (x), C=O becomes C=N and water is lost.',aimg=[P('N01as'),P('N01bs')])

b.W('8.2',NS,'medium',4,'Write the IUPAC name of each compound:\n(i) CH3CH(CH3)CH2CH2CHO\n(ii) CH3CH2COCH(C2H5)CH2CH2Cl\n(iii) CH3CH=CHCHO\n(iv) CH3COCH2COCH3\n(v) CH3CH(CH3)CH2C(CH3)2COCH3\n(vi) (CH3)3CCH2COOH\n(vii) OHC–C6H4–CHO (para)',
'''(i) 5 carbons with –CHO as C-1 and CH3 on C-4: 4-methylpentanal
(ii) 6 carbons. C=O is C-3, C2H5 is on C-4 and Cl on C-6: 6-chloro-4-ethylhexan-3-one
(iii) 4 carbons with a C=C bond from C-2 to C-3: but-2-enal
(iv) C=O at C-2 and C-4: pentane-2,4-dione
(v) 6 carbons. C=O is C-2, two CH3 on C-3 and one CH3 on C-5: 3,3,5-trimethylhexan-2-one
(vi) 4 carbons with two CH3 on C-3: 3,3-dimethylbutanoic acid
(vii) Two –CHO groups on a benzene ring: benzene-1,4-dicarbaldehyde''',
['4-methylpentanal','6-chloro-4-ethylhexan-3-one','but-2-enal','pentane-2,4-dione','3,3,5-trimethylhexan-2-one','3,3-dimethylbutanoic acid'],
'Start numbering from the –CHO or –COOH carbon. For a ketone, start from the end nearer to C=O.',aimg=P('N02s'))

b.W('8.3',NS,'medium',4,'Draw the structure of each compound:\n(i) 3-methylbutanal\n(ii) p-nitropropiophenone\n(iii) p-methylbenzaldehyde\n(iv) 4-methylpent-3-en-2-one\n(v) 4-chloropentan-2-one\n(vi) 3-bromo-4-phenylpentanoic acid\n(vii) p,p’-dihydroxybenzophenone\n(viii) hex-2-en-4-ynoic acid',
'''(i) CH3–CH(CH3)–CH2–CHO
(ii) 4-NO2–C6H4–CO–CH2–CH3
(iii) 4-CH3–C6H4–CHO
(iv) CH3–CO–CH=C(CH3)–CH3
(v) CH3–CO–CH2–CHCl–CH3
(vi) CH3–CH(C6H5)–CHBr–CH2–COOH
(vii) HO–C6H4–CO–C6H4–OH (each –OH is para to C=O)
(viii) CH3–C≡C–CH=CH–COOH
The picture shows all the structures.''',
['CH3–CH(CH3)–CH2–CHO','4-NO2–C6H4–CO–CH2–CH3','CH3–CO–CH=C(CH3)–CH3','CH3–CO–CH2–CHCl–CH3','CH3–CH(C6H5)–CHBr–CH2–COOH','CH3–C≡C–CH=CH–COOH'],
'Write the parent chain first and number it. Then add the double and triple bonds, and last the side groups.',aimg=P('N03s'))

b.W('8.4',NS,'medium',3,'Give the IUPAC name of each compound. Add the common name where there is one.\n(i) CH3CO(CH2)4CH3\n(ii) CH3CH2CHBrCH2CH(CH3)CHO\n(iii) CH3(CH2)5CHO\n(iv) C6H5–CH=CH–CHO\n(v) the compound in the picture\n(vi) C6H5–CO–C6H5',
'''(i) Heptan-2-one; common name: methyl n-pentyl ketone
(ii) 4-Bromo-2-methylhexanal; common name: γ-bromo-α-methylcaproaldehyde
(iii) Heptanal; common name: n-heptyl aldehyde (enanthaldehyde)
(iv) 3-Phenylprop-2-enal; common name: cinnamaldehyde
(v) Cyclopentanecarbaldehyde
(vi) Diphenylmethanone; common name: benzophenone''',
['Heptan-2-one','4-Bromo-2-methylhexanal','Heptanal','3-Phenylprop-2-enal','Cyclopentanecarbaldehyde','Diphenylmethanone'],
'When –CHO is joined to a ring, the ending is “carbaldehyde”. The –CHO carbon is then not counted in the ring.',img=P('N04'))

b.W('8.5',NA,'medium',3,'Draw the structure of each derivative:\n(i) 2,4-dinitrophenylhydrazone of benzaldehyde\n(ii) oxime of cyclopropanone\n(iii) dimethyl acetal of acetaldehyde\n(iv) semicarbazone of cyclobutanone\n(v) ethylene ketal of hexan-3-one\n(vi) methyl hemiacetal of formaldehyde',
'''(i) C6H5–CH=N–NH–C6H3(NO2)2, with –NO2 groups on C-2 and C-4 of the second ring
(ii) A three-membered ring with C=N–OH on one carbon: (CH2)2C=N–OH
(iii) CH3–CH(OCH3)2
(iv) A four-membered ring with C=N–NH–CO–NH2 on one carbon: (CH2)3C=N–NH–CO–NH2
(v) C-3 of hexane is joined to both O atoms of –O–CH2–CH2–O–, so a five-membered ring forms. The C-3 carbon also holds –C2H5 and –CH2CH2CH3.
(vi) HO–CH2–OCH3
The picture shows all the structures.''',
['C6H5–CH=N–NH–C6H3(NO2)2','C=N–OH','CH3–CH(OCH3)2','C=N–NH–CO–NH2','five-membered ring','HO–CH2–OCH3'],
'For H2N–Z reagents, replace O of C=O by N–Z. For alcohols, replace O of C=O by two –OR groups, or by one –OH and one –OR in a hemiacetal.',aimg=P('N05s'))

b.W('8.6',NA,'medium',5,'Cyclohexanecarbaldehyde, C6H11CHO, is treated with each of these. What is the product?\n(i) PhMgBr, then H3O^+\n(ii) Tollens’ reagent\n(iii) semicarbazide in weak acid\n(iv) excess ethanol and acid\n(v) zinc amalgam and dilute HCl',
'''(i) Ph^- of the Grignard reagent adds to C=O, and acid then gives a 2° alcohol.
C6H11CHO → C6H11–CH(OH)–C6H5, cyclohexyl(phenyl)methanol
(ii) –CHO is oxidised and a silver mirror forms.
C6H11CHO + 2[Ag(NH3)2]^+ + 3OH^- → C6H11COO^- + 2Ag + 4NH3 + 2H2O
Product: cyclohexanecarboxylate ion
(iii) C6H11CHO + H2N–NH–CO–NH2 → C6H11–CH=N–NH–CO–NH2 + H2O (semicarbazone)
(iv) C6H11CHO + 2C2H5OH ⇌ C6H11–CH(OC2H5)2 + H2O (diethyl acetal)
(v) Clemmensen reduction: C=O becomes CH2, so –CHO becomes –CH3.
C6H11CHO + 4[H] → C6H11–CH3 + H2O, methylcyclohexane''',
['C6H11–CH(OH)–C6H5 / cyclohexyl(phenyl)methanol','cyclohexanecarboxylate ion / C6H11COO^-','semicarbazone','acetal','methylcyclohexane'],
'Tollens’ reagent works in an alkaline solution, so the product is the carboxylate ion. The free acid is obtained only after adding acid.',aimg=P('N06s'))

b.W('8.7',AL,'hard',5,'Sort these compounds into three groups: those that show aldol condensation, those that show the Cannizzaro reaction, and those that show neither. Give the structures of the products of both reactions.\n(i) methanal (ii) 2-methylpentanal (iii) benzaldehyde (iv) benzophenone (v) cyclohexanone (vi) 1-phenylpropanone (vii) phenylacetaldehyde (viii) butan-1-ol (ix) 2,2-dimethylbutanal',
'''Aldol condensation needs an aldehyde or ketone with at least one α-H. The Cannizzaro reaction needs an aldehyde with no α-H.
Aldol condensation: (ii), (v), (vi), (vii)
(ii) CH3CH2CH2CH(CH3)–CH(OH)–C(CH3)(C3H7)–CHO, 3-hydroxy-2,4-dimethyl-2-propylheptanal
(v) 2-(1-hydroxycyclohexyl)cyclohexan-1-one. On heating it loses water and gives 2-cyclohexylidenecyclohexan-1-one.
(vi) C6H5–CO–CH(CH3)–C(OH)(C2H5)–C6H5, 3-hydroxy-2-methyl-1,3-diphenylpentan-1-one
(vii) C6H5–CH2–CH(OH)–CH(C6H5)–CHO, 3-hydroxy-2,4-diphenylbutanal
Cannizzaro reaction (concentrated NaOH): (i), (iii), (ix)
(i) 2HCHO + NaOH → CH3OH + HCOONa
(iii) 2C6H5CHO + NaOH → C6H5CH2OH + C6H5COONa
(ix) 2CH3CH2C(CH3)2CHO + NaOH → CH3CH2C(CH3)2CH2OH + CH3CH2C(CH3)2COONa
Neither: (iv), (viii)
Benzophenone is a ketone without α-H. Butan-1-ol is an alcohol and has no C=O group.''',
['at least one α-H','no α-H','3-hydroxy-2,4-dimethyl-2-propylheptanal','3-hydroxy-2,4-diphenylbutanal','CH3OH + HCOONa','C6H5CH2OH + C6H5COONa'],
'The aldol in (ii) has no H left on its α carbon, so it cannot lose water to form an α,β-unsaturated aldehyde. The other three can lose water on heating.',aimg=P('N07s'))

b.W('8.8',AL,'medium',3,'Starting from ethanal, how will you prepare:\n(i) butane-1,3-diol\n(ii) but-2-enal\n(iii) but-2-enoic acid',
'''The first step is the same in all three: aldol reaction with dilute NaOH.
2CH3CHO → CH3CH(OH)CH2CHO (3-hydroxybutanal)
(i) Reduce the –CHO group with NaBH4 (or H2 with Ni).
CH3CH(OH)CH2CHO → CH3CH(OH)CH2CH2OH
(ii) Heat the aldol. It loses water.
CH3CH(OH)CH2CHO → CH3CH=CHCHO + H2O
(iii) Oxidise but-2-enal with Tollens’ reagent, then acidify.
CH3CH=CHCHO → CH3CH=CHCOO^- → CH3CH=CHCOOH''',
['dilute NaOH','3-hydroxybutanal','NaBH4 / H2 with Ni','loses water','Tollens’ reagent'],
'In (iii), use a mild oxidising agent. KMnO4 would also break the C=C bond.',aimg=P('N08s'))

b.W('8.9',AL,'hard',4,'A mixture of propanal and butanal is warmed with dilute NaOH. Write the structures and names of the four aldol condensation products. In each case, tell which aldehyde is the nucleophile and which is the electrophile.',
'''The aldehyde that loses an α-H forms an enolate ion and is the nucleophile. Its α carbon joins the C=O carbon of the other molecule, the electrophile. Loss of water then gives the product.
1. Nucleophile: propanal. Electrophile: propanal.
CH3CH2CH=C(CH3)CHO, 2-methylpent-2-enal
2. Nucleophile: butanal. Electrophile: butanal.
CH3CH2CH2CH=C(C2H5)CHO, 2-ethylhex-2-enal
3. Nucleophile: butanal. Electrophile: propanal.
CH3CH2CH=C(C2H5)CHO, 2-ethylpent-2-enal
4. Nucleophile: propanal. Electrophile: butanal.
CH3CH2CH2CH=C(CH3)CHO, 2-methylhex-2-enal''',
['2-methylpent-2-enal','2-ethylhex-2-enal','2-ethylpent-2-enal','2-methylhex-2-enal','α-H','enolate'],
'The –CHO group in the product always comes from the nucleophile. Propanal as nucleophile leaves –CH3 on C-2, and butanal leaves –C2H5 on C-2.',aimg=P('N09s'))

b.W('8.10',OR,'medium',3,'A compound C9H10O gives a 2,4-DNP derivative, reduces Tollens’ reagent and shows the Cannizzaro reaction. Vigorous oxidation changes it to benzene-1,2-dicarboxylic acid. What is the compound? Give your reasoning.',
'''1. It gives a 2,4-DNP derivative, so it has a C=O group.
2. It reduces Tollens’ reagent, so it is an aldehyde.
3. It shows the Cannizzaro reaction, so –CHO has no α-H. Here –CHO is joined directly to the benzene ring.
4. Oxidation gives benzene-1,2-dicarboxylic acid, so the ring has two side groups at ortho positions.
5. C9H10O minus C6H4 and CHO leaves C2H5. So the second group is ethyl.
The compound is 2-ethylbenzaldehyde, 2-C2H5–C6H4–CHO.''',
['aldehyde','no α-H','ortho','ethyl / C2H5','2-ethylbenzaldehyde'],
'Vigorous oxidation turns any alkyl side chain that has a benzylic H into –COOH. So the acid shows only where the groups are, not how long they are.',aimg=P('N10s'))

b.W('8.11',AC,'medium',4,'Compound (A), C8H16O2, is hydrolysed by dilute H2SO4 to a carboxylic acid (B) and an alcohol (C). Chromic acid oxidises (C) to (B). Dehydration of (C) gives but-1-ene. Identify (A), (B) and (C), and write the equations.',
'''1. (A) gives an acid and an alcohol on hydrolysis, so it is an ester.
2. (C) is oxidised to (B) without loss of carbon, so both have the same number of carbon atoms: 8 ÷ 2 = 4 each.
3. (C) gives a carboxylic acid with 4 carbons on oxidation and but-1-ene on dehydration, so it is butan-1-ol.
(A) = butyl butanoate, (B) = butanoic acid, (C) = butan-1-ol
Equations:
CH3CH2CH2COOCH2CH2CH2CH3 + H2O → CH3CH2CH2COOH + CH3CH2CH2CH2OH (dilute H2SO4)
CH3CH2CH2CH2OH + 2[O] → CH3CH2CH2COOH + H2O (chromic acid)
CH3CH2CH2CH2OH → CH3CH2CH=CH2 + H2O (dehydration)''',
['ester','butyl butanoate','butanoic acid','butan-1-ol','CH3CH2CH=CH2'],
'If oxidation of the alcohol gives the same acid, the ester carbons are shared equally between the acid and the alcohol.',aimg=P('N11s'))

b.W('8.12',AC,'medium',5,'Write each set in increasing order of the property given, with reasons.\n(i) reactivity towards HCN: acetaldehyde, acetone, di-tert-butyl ketone, methyl tert-butyl ketone\n(ii) acid strength: CH3CH2CH(Br)COOH, CH3CH(Br)CH2COOH, (CH3)2CHCOOH, CH3CH2CH2COOH\n(iii) acid strength: benzoic acid, 4-nitrobenzoic acid, 3,4-dinitrobenzoic acid, 4-methoxybenzoic acid',
'''(i) CN^- attacks the carbonyl carbon. Large groups block the attack, and alkyl groups with +I effect make this carbon less positive.
Di-tert-butyl ketone < Methyl tert-butyl ketone < Acetone < Acetaldehyde
(ii) Br has a –I effect and makes the acid stronger. The effect is stronger when Br is closer to –COOH. The (CH3)2CH– group has a stronger +I effect than CH3CH2CH2–, so its acid is the weakest.
(CH3)2CHCOOH < CH3CH2CH2COOH < CH3CH(Br)CH2COOH < CH3CH2CH(Br)COOH
(iii) –OCH3 at the para position releases electrons and lowers the acid strength. –NO2 withdraws electrons and raises it; two –NO2 groups raise it more.
4-Methoxybenzoic acid < Benzoic acid < 4-Nitrobenzoic acid < 3,4-Dinitrobenzoic acid''',
['Di-tert-butyl ketone < Methyl tert-butyl ketone < Acetone < Acetaldehyde','(CH3)2CHCOOH < CH3CH2CH2COOH < CH3CH(Br)CH2COOH < CH3CH2CH(Br)COOH','4-Methoxybenzoic acid < Benzoic acid < 4-Nitrobenzoic acid < 3,4-Dinitrobenzoic acid','–I effect','+I effect'],
'Electron releasing groups weaken a carboxylic acid and electron withdrawing groups strengthen it. For reactivity towards HCN, also look at crowding.')

b.W('8.13',OR,'medium',5,'Suggest a simple chemical test to tell apart the two compounds in each pair:\n(i) propanal and propanone\n(ii) acetophenone and benzophenone\n(iii) phenol and benzoic acid\n(iv) benzoic acid and ethyl benzoate\n(v) pentan-2-one and pentan-3-one\n(vi) benzaldehyde and acetophenone\n(vii) ethanal and propanal',
'''(i) Tollens’ test. Propanal gives a silver mirror. Propanone does not.
(ii) Iodoform test (I2 and NaOH, warm). Acetophenone has a CH3CO– group and gives a yellow precipitate of CHI3. Benzophenone does not.
(iii) NaHCO3 solution. Benzoic acid gives brisk effervescence of CO2. Phenol does not. (Neutral FeCl3 also works: phenol gives a violet colour, benzoic acid a buff precipitate.)
(iv) NaHCO3 solution. Benzoic acid gives effervescence of CO2. Ethyl benzoate does not.
(v) Iodoform test. Pentan-2-one has a CH3CO– group and gives a yellow precipitate. Pentan-3-one does not.
(vi) Tollens’ test. Benzaldehyde gives a silver mirror. Acetophenone does not. (Acetophenone gives the iodoform test, benzaldehyde does not.)
(vii) Iodoform test. Ethanal has a CH3CO– group and gives a yellow precipitate. Propanal does not.
Main reactions:
RCHO + 2[Ag(NH3)2]^+ + 3OH^- → RCOO^- + 2Ag + 4NH3 + 2H2O
RCOCH3 + 3I2 + 4NaOH → RCOONa + CHI3 + 3NaI + 3H2O
C6H5COOH + NaHCO3 → C6H5COONa + CO2 + H2O''',
['Tollens’ test','silver mirror','Iodoform test','yellow precipitate','NaHCO3','effervescence'],
'Do not use Fehling’s solution for benzaldehyde: aromatic aldehydes do not reduce it. In every answer, write what is seen for both compounds.')

b.W('8.14',PC,'hard',5,'Benzene is the starting material. You may use any inorganic reagents, but an organic reagent must not have more than one carbon atom. How will you prepare:\n(i) methyl benzoate\n(ii) m-nitrobenzoic acid\n(iii) p-nitrobenzoic acid\n(iv) phenylacetic acid\n(v) p-nitrobenzaldehyde',
'''First make two useful compounds from benzene.
Benzoic acid: C6H6 → C6H5Br (Br2, FeBr3) → C6H5MgBr (Mg, dry ether) → C6H5COOH (CO2, then H3O^+)
Toluene: C6H6 + CH3Cl → C6H5CH3 + HCl (anhydrous AlCl3)
(i) Heat benzoic acid with methanol and a little concentrated H2SO4.
C6H5COOH + CH3OH ⇌ C6H5COOCH3 + H2O
(ii) Nitrate benzoic acid with concentrated HNO3 and concentrated H2SO4. –COOH is meta directing.
C6H5COOH → 3-NO2–C6H4–COOH
(iii) Nitrate toluene. –CH3 is ortho and para directing. Separate p-nitrotoluene from the ortho product. Then oxidise with KMnO4 and KOH, and acidify.
C6H5CH3 → 4-NO2–C6H4–CH3 → 4-NO2–C6H4–COOH
(iv) Brominate the side chain of toluene in light, then use KCN, then hydrolyse.
C6H5CH3 → C6H5CH2Br → C6H5CH2CN → C6H5CH2COOH
(v) Make p-nitrotoluene as in (iii). Treat it with CrO2Cl2 in CS2, then H3O^+ (Etard reaction).
4-NO2–C6H4–CH3 → 4-NO2–C6H4–CHO''',
['Mg, dry ether / C6H5MgBr','CO2','CH3Cl','meta directing','p-nitrotoluene','C6H5CH2CN','CrO2Cl2'],
'The order of steps fixes the position of –NO2. Nitrate after making –COOH for the meta product, but while –CH3 is still present for the para product. Acetic anhydride has four carbons, so CrO3 with acetic anhydride is not allowed in (v).',aimg=P('N14s'))

b.W('8.15',PR,'hard',5,'Carry out each conversion in two steps or fewer:\n(i) propanone to propene\n(ii) benzoic acid to benzaldehyde\n(iii) ethanol to 3-hydroxybutanal\n(iv) benzene to m-nitroacetophenone\n(v) benzaldehyde to benzophenone\n(vi) bromobenzene to 1-phenylethanol\n(vii) benzaldehyde to 3-phenylpropan-1-ol\n(viii) benzaldehyde to α-hydroxyphenylacetic acid\n(ix) benzoic acid to m-nitrobenzyl alcohol',
'''(i) NaBH4 gives propan-2-ol. Then heat with concentrated H2SO4.
CH3COCH3 → CH3CH(OH)CH3 → CH3CH=CH2
(ii) SOCl2 gives benzoyl chloride. Then H2 with Pd–BaSO4 (Rosenmund reduction).
C6H5COOH → C6H5COCl → C6H5CHO
(iii) PCC (or Cu at 573 K) gives ethanal. Then cold dilute NaOH.
CH3CH2OH → CH3CHO → CH3CH(OH)CH2CHO
(iv) CH3COCl with anhydrous AlCl3, then nitration with concentrated HNO3 and concentrated H2SO4.
C6H6 → C6H5COCH3 → 3-NO2–C6H4–COCH3
(v) C6H5MgBr, then H3O^+, gives diphenylmethanol. Then oxidise with CrO3.
C6H5CHO → (C6H5)2CHOH → (C6H5)2CO
(vi) Mg in dry ether, then CH3CHO followed by H3O^+.
C6H5Br → C6H5MgBr → C6H5CH(OH)CH3
(vii) CH3CHO with dilute NaOH and heat, then H2 with Ni.
C6H5CHO → C6H5CH=CHCHO → C6H5CH2CH2CH2OH
(viii) HCN, then hydrolysis with H3O^+ and heat.
C6H5CHO → C6H5CH(OH)CN → C6H5CH(OH)COOH
(ix) Nitration, then B2H6 followed by H3O^+.
C6H5COOH → 3-NO2–C6H4–COOH → 3-NO2–C6H4–CH2OH''',
['NaBH4','SOCl2','H2 with Pd–BaSO4 / Rosenmund','anhydrous AlCl3','C6H5MgBr','HCN','B2H6'],
'In (ix), diborane reduces –COOH but leaves –NO2 alone. In (iv), put –COCH3 on first: nitrobenzene does not undergo Friedel–Crafts reactions.',aimg=[P('N15as'),P('N15bs')])

b.W('8.16',AL,'medium',4,'Write a short note with an example on:\n(i) acetylation\n(ii) Cannizzaro reaction\n(iii) cross aldol condensation\n(iv) decarboxylation',
'''(i) Acetylation: an H atom of –OH, –NH2 or a benzene ring is replaced by the acetyl group, CH3CO–. Acetyl chloride or acetic anhydride is used.
Salicylic acid + (CH3CO)2O → aspirin + CH3COOH (H^+)
(ii) Cannizzaro reaction: an aldehyde with no α-H is heated with concentrated alkali. One molecule is reduced to an alcohol and another is oxidised to the salt of the acid (disproportionation).
2C6H5CHO + NaOH → C6H5CH2OH + C6H5COONa
(iii) Cross aldol condensation: aldol condensation between two different aldehydes or ketones. If both have α-H, four products form. It is useful when only one of them has α-H.
C6H5CHO + CH3CHO → C6H5CH=CHCHO + H2O (dilute NaOH, heat)
(iv) Decarboxylation: a carboxylic acid loses CO2. Its sodium salt is heated with soda lime (NaOH and CaO in the ratio 3 : 1), and a hydrocarbon forms.
CH3COONa + NaOH → CH4 + Na2CO3''',
['acetyl group','no α-H','one molecule is reduced / disproportionation','two different aldehydes or ketones','loses CO2','soda lime'],
'The hydrocarbon made by decarboxylation has one carbon less than the acid. This reaction is used to shorten a carbon chain.',aimg=P('N16s'))

b.W('8.17',OR,'hard',5,'Each reaction in the picture, (i) to (xi), has a “?” in place of a product, a reagent or a starting material. Find what is missing in each.',
'''(i) Potassium benzoate, C6H5COOK. The side chain is oxidised in alkaline solution.
(ii) The diacid chloride, 1,2-C6H4(COCl)2 (phthaloyl chloride)
(iii) Benzaldehyde semicarbazone, C6H5CH=N–NH–CO–NH2
(iv) Benzoyl chloride, C6H5COCl, with anhydrous AlCl3 (Friedel–Crafts acylation)
(v) 4-Oxocyclohexanecarboxylate ion. Only –CHO is oxidised; the ketone C=O and the ring do not change.
(vi) The cyanohydrin, 2-[CH(OH)CN]–C6H4–COOH. HCN adds to –CHO and –COOH stays as it is.
(vii) C6H5CH=C(CH3)CHO, 2-methyl-3-phenylprop-2-enal (cross aldol). Some CH3CH2CH=C(CH3)CHO also forms, because propanal reacts with itself.
(viii) CH3CH(OH)CH2COOC2H5, ethyl 3-hydroxybutanoate. NaBH4 reduces the ketone but not the ester.
(ix) Cyclohexanone
(x) 1. B2H6, 2. H2O2 and NaOH, 3. PCC. Hydroboration–oxidation gives cyclohexylmethanol, and PCC oxidises it to the aldehyde.
(xi) Cyclohexylidenecyclohexane: two cyclohexane rings joined by a C=C bond''',
['Potassium benzoate / C6H5COOK','C6H4(COCl)2','semicarbazone','C6H5COCl','cyanohydrin','C6H5CH=C(CH3)CHO','CH3CH(OH)CH2COOC2H5'],
'Some answer keys draw double bonds inside the ring in (v) and leave out those of the benzene ring in (vi). These are misprints: neither reaction changes the ring.',img=P('N17'),aimg=P('N17s'))

b.W('8.18',NA,'medium',3,'Give a reason for each statement:\n(i) Cyclohexanone gives a cyanohydrin in good yield, but 2,2,6-trimethylcyclohexanone does not.\n(ii) Semicarbazide has two –NH2 groups, but only one of them takes part in making a semicarbazone.\n(iii) When an ester is made from a carboxylic acid and an alcohol with an acid catalyst, the water or the ester is removed as it forms.',
'''(i) CN^- must reach the carbonyl carbon. In 2,2,6-trimethylcyclohexanone, three CH3 groups on the two α carbons crowd the C=O group and block CN^- (steric hindrance). In cyclohexanone there is no such crowding.
(ii) In H2N–CO–NH–NH2, the lone pair of the –NH2 group joined directly to C=O is used in resonance with C=O. This N is a poor nucleophile. The –NH2 group at the other end, joined to –NH, keeps its lone pair free, so it attacks the C=O group of the aldehyde or ketone.
(iii) Esterification is reversible:
RCOOH + R’OH ⇌ RCOOR’ + H2O
If water or the ester is removed, the equilibrium shifts to the right (Le Chatelier’s principle). This gives more ester and stops its hydrolysis.''',
['steric hindrance / crowd','lone pair','resonance','poor nucleophile','reversible','equilibrium shifts to the right'],
'In (ii), follow the lone pairs: a lone pair shared with C=O by resonance is not free to attack.',aimg=P('N18s'))

b.W('8.19',OR,'hard',4,'A compound has 69.77% carbon and 11.63% hydrogen; the rest is oxygen. Its molar mass is 86 g mol^-1. It gives an addition compound with NaHSO3 and a positive iodoform test, but does not reduce Tollens’ reagent. Strong oxidation gives ethanoic acid and propanoic acid. Find its structure.',
'''Oxygen = 100 – 69.77 – 11.63 = 18.60%
Moles of atoms in 100 g:
C = 69.77 ÷ 12 = 5.814
H = 11.63 ÷ 1 = 11.63
O = 18.60 ÷ 16 = 1.1625
Divide by 1.1625: C = 5.00, H = 10.0, O = 1
Empirical formula = C5H10O, with mass 86. This equals the molar mass, so the molecular formula is C5H10O.
It adds NaHSO3, so it has a C=O group. It does not reduce Tollens’ reagent, so it is a ketone.
The iodoform test is positive, so it has a CH3CO– group.
Oxidation breaks the bond between C-2 and C-3 and gives CH3COOH (2 carbons) and CH3CH2COOH (3 carbons). So the chain is straight.
The compound is pentan-2-one, CH3–CO–CH2–CH2–CH3.''',
['18.60%','C5H10O','ketone','CH3CO– group','pentan-2-one'],
'3-Methylbutan-2-one also has a CH3CO– group and the same formula, but it cannot give propanoic acid because its chain is branched.',aimg=P('N19s'))

b.W('8.20',AC,'medium',3,'The phenoxide ion has more resonance structures than the carboxylate ion. Even so, carboxylic acids are stronger acids than phenol. Explain.',
'''The strength of an acid depends on how stable its anion is. The quality of the resonance structures matters more than their number.
Carboxylate ion: it has two resonance structures, and they are equivalent. In both, the negative charge is on an oxygen atom, which is electronegative. So the charge is shared equally by two O atoms, and the ion is very stable.
Phenoxide ion: its structures are not all equivalent. In three of them the negative charge is on carbon, which is less electronegative. These structures add little to the stability. The charge is effectively on only one O atom.
So the carboxylate ion is more stable than the phenoxide ion. A carboxylic acid loses H^+ more easily and is the stronger acid.''',
['equivalent','two O atoms','negative charge is on carbon','less electronegative','carboxylate ion is more stable'],
'Do not only count resonance structures. Look at which atom carries the negative charge in each one.',aimg=P('N20s'))
