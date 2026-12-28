# CBSE 12 Aldehydes, Ketones and Carboxylic Acids: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired).
from pqlib import Chap
NM,PR,NA,RO,AH,CA,DT,CV=T=['Naming and Physical Properties','Preparation of Aldehydes and Ketones','Nucleophilic Addition Reactions','Reduction and Oxidation','Aldol, Cannizzaro and Other Reactions','Carboxylic Acids','Distinguishing Tests','Conversions and Unknown Compounds']
S=Chap('c12-8',T); W,M=S.W,S.M
# ---------- naming and physical properties
W(NM,'medium',2,"2025:56/2;2024:56/1;2022:56/5,56/6 C",
 ["IUPAC name of CH3COCH2COCH3: pentane-2,4-dione. (2022 Compartment)","IUPAC name of CH3CH2CH2CHO: butanal. (2022 Compartment)","IUPAC name of the benzene ring with CHO and OH on neighbouring carbons: 2-hydroxybenzaldehyde. (2022 Compartment)"],
 "Write the IUPAC names of:\n(a) CH3–CH=CH–CHO\n(b) CH3–CO–CH2–CHO\n(c) a benzene ring with CHO on C-1 and Br on C-3",
 "(a) But-2-enal\n(b) 3-Oxobutanal\n(c) 3-Bromobenzaldehyde",
 ["but-2-enal","3-oxobutanal","3-bromobenzaldehyde/m-bromobenzaldehyde"],"The CHO carbon is always C-1. When a chain has both CHO and C=O, the aldehyde is the main group and the keto oxygen is named 'oxo'.")
W(NM,'medium',2,"2025:VI;2024:56/1;2022:56/3,56/4,56/6 C",
 ["MCQ: which has the highest boiling point: CH3CHO, CH3COCl, CH3COCH3 or CH3COOH? CH3COOH. (2024)","Increasing boiling point of CH3COCH3, CH3CH2OH and CH3COOH: CH3COCH3 < CH3CH2OH < CH3COOH. (2022 Compartment)"],
 "Arrange in increasing order of boiling point and give the reason: CH3CH2OH, CH3CHO, CH3COOH.",
 "CH3CHO < CH3CH2OH < CH3COOH\nEthanal has only dipole–dipole forces. Ethanol has hydrogen bonds. Ethanoic acid has stronger hydrogen bonds and exists as dimers.",
 ["CH3CHO < CH3CH2OH < CH3COOH/ethanal ethanol ethanoic acid","dipole/dipole-dipole","hydrogen bonds/hydrogen bonding/H-bonding/H-bonds/H bonds/H bonding","dimers/dimer/dimerise/dimeric"],"Order to remember for similar masses: aldehyde or ketone < alcohol < carboxylic acid.")
W(NM,'medium',2,"2026:56/2;2024:56/5;2023:56/5;2022:56/5",
 ["Increasing boiling point of CH3CHO, CH3CH2OH and CH3CH2CH3: CH3CH2CH3 < CH3CHO < CH3CH2OH. (2022)","Propane, ethanol, dimethyl ether, propanal: propane < dimethyl ether < propanal < ethanol. (2024)","Ethoxyethane, butanal, butanol, n-butane: n-butane < ethoxyethane < butanal < butanol. (2023)"],
 "Arrange in increasing order of boiling point: CH3OCH3, CH3CH2CH3, CH3CH2OH, CH3CHO. Give the reason.",
 "CH3CH2CH3 < CH3OCH3 < CH3CHO < CH3CH2OH\nPropane has only weak van der Waals forces. The ether is slightly polar. The aldehyde has stronger dipole–dipole forces. The alcohol has hydrogen bonds between its molecules.",
 ["CH3CH2CH3 < CH3OCH3 < CH3CHO < CH3CH2OH/propane ether aldehyde alcohol","dipole–dipole/dipole/dipole-dipole","hydrogen bonds/hydrogen bonding/H-bonding/H-bonds/H bonds/H bonding"],"Aldehydes cannot form hydrogen bonds with each other, because they have no H on oxygen.")
W(NM,'easy',1,"2026:56/1,56/4,VI;2024:56/S C;2023:56/5",
 ["Why are the boiling points of aldehydes and ketones lower than those of the corresponding carboxylic acids? They have only dipole–dipole forces; acids have strong hydrogen bonds. (2024 Compartment, 2023)"],
 "Why do carboxylic acids have higher boiling points than alcohols of comparable molecular mass?",
 "Carboxylic acid molecules are held together by more extensive intermolecular hydrogen bonding than alcohols. Most of them exist as dimers, even in the vapour phase.",
 ["hydrogen bonding/hydrogen bonds/H-bonding/H-bonds/H bonds/H bonding","dimers/dimer/dimerise/dimeric"],"In a dimer, two acid molecules are joined by two hydrogen bonds.")
W(NM,'easy',1,"2025:56/5",
 ["Assertion–Reason: the solubility of aldehydes and ketones in water decreases as the alkyl group gets bigger; they have dipole–dipole forces. Both true, but R does not explain A. (2025)"],
 "Why does the solubility of aldehydes and ketones in water decrease as the alkyl group becomes larger?",
 "The C=O oxygen forms hydrogen bonds with water, so small members dissolve. A larger alkyl group is hydrophobic (water-repelling), so solubility falls quickly.",
 ["hydrogen bonds with water/hydrogen bonds/hydrogen bonding/H-bonding/H-bonds/H bonds/H bonding","hydrophobic/water-repelling/non-polar"],"Dipole–dipole forces between their own molecules explain the boiling point, not the fall in solubility.")
# ---------- preparation
W(PR,'easy',1,"2026:56/2,VI,VI C;2025:56/4,56/5,VI,VI C;2024:56/4,VI C;2023:56/1,56/4,VI;2022:56/1,56/2,56/3,VI C",
 ["Which reagent changes benzoyl chloride to benzaldehyde? H2 with Pd–BaSO4. (2022)","MCQ: acetyl chloride with H2 and Pd–BaSO4 gives CH3CHO. (2023)","MCQ: the catalyst used in Rosenmund reduction is Pd–BaSO4. (2024)","How is acetaldehyde prepared from acetyl chloride? CH3COCl + H2 with Pd–BaSO4 → CH3CHO + HCl. (2025)"],
 "Write the equation for Rosenmund reduction, taking benzoyl chloride as the starting compound.",
 "C6H5COCl + H2 → C6H5CHO + HCl\nCatalyst: Pd–BaSO4\nThe acyl chloride is reduced to an aldehyde (benzaldehyde).",
 ["Pd–BaSO4/Pd/Pd-BaSO4","C6H5CHO/benzaldehyde/C6H5-CHO"],"BaSO₄ weakens the palladium catalyst, so the aldehyde is not reduced further to an alcohol.")
W(PR,'easy',1,"2023:56/C C;2022:56/2,56/5",
 [],
 "Write the equation for Stephen reaction.",
 "RCN + SnCl2 + HCl → RCH=NH (imine)\nRCH=NH + H3O^+ → RCHO\nExample: CH3CN gives CH3CHO.",
 ["SnCl2 + HCl/SnCl2","RCH=NH/imine","RCHO/CH3CHO/aldehyde/CH3-CHO"],"A nitrile becomes an aldehyde with the same number of carbon atoms.")
W(PR,'easy',1,"2026:56/1;2024:56/3;2022:56/2,VI C",
 ["Name the reagent for ethanenitrile → ethanal: DIBAL-H, then H2O. (2026)","Product of CH3CN with (i) DIBAL-H (ii) H2O: CH3CHO. (2022)"],
 "Which reagent converts CH3–CH=CH–CH2–CN into CH3–CH=CH–CH2–CHO?",
 "(i) DIBAL-H, i.e. AlH(i-Bu)2 (diisobutylaluminium hydride)\n(ii) H2O",
 ["DIBAL-H/AlH(i-Bu)2/diisobutylaluminium hydride","H2O/hydrolysis/water"],"DIBAL-H reduces the CN group but leaves the C=C bond alone.")
W(PR,'medium',1,"2026:56/3,56/4,56/5;2025:56/2,56/6,56/7;2023:56/4,VI C;2022:56/2",
 ["Toluene with CrO3 in acetic anhydride at 273–283 K gives C6H5CH(OCOCH3)2; this with H3O^+ gives benzaldehyde. (2025)","How is toluene converted into benzaldehyde? CrO2Cl2 in CS2, then H3O^+ (or CrO3 in acetic anhydride, then H3O^+). (2026, 2023 Compartment)","MCQ: toluene with CrO2Cl2 in CS2, then H3O^+, gives benzaldehyde. Name of the reaction: Etard reaction. (2023)","p-Fluorotoluene with CrO3 and acetic anhydride, then aqueous acid: p-F–C6H4–CH(OCOCH3)2 forms first, then p-fluorobenzaldehyde. (2026)"],
 "Write the reaction involved in Etard reaction.",
 "C6H5CH3 + CrO2Cl2 (in CS2) → brown chromium complex\nChromium complex + H3O^+ → C6H5CHO\nToluene gives benzaldehyde.",
 ["CrO2Cl2/chromyl chloride","H3O+/hydrolysis","C6H5CHO/benzaldehyde/C6H5-CHO"],"Strong oxidants such as KMnO₄ do not stop at the aldehyde; they give benzoic acid.")
W(PR,'medium',1,"2026:56/5;2025:56/4,56/6;2024:56/2,VI C;2023:56/2,56/3;2022:56/3",
 ["MCQ: which reagent changes CH3COCl into acetone? (CH3)2Cd. (2023)","Product of C6H5COCl with (CH3)2Cd: acetophenone, C6H5COCH3. (2026, 2025, 2024)","Convert CH3COOH to CH3COCH3 in two steps: SOCl2 (or PCl5) gives CH3COCl, then (CH3)2Cd. (2023)"],
 "Complete the reaction and name the product: 2CH3COCl + (CH3)2Cd →",
 "2CH3COCl + (CH3)2Cd → 2CH3COCH3 + CdCl2\nThe product is propanone (acetone).",
 ["2CH3COCH3/CH3COCH3/propanone/acetone/CH3-CO-CH3","CdCl2"],"Do not use CH₃MgBr here: it also adds to the ketone and gives a tertiary alcohol.")
W(PR,'easy',2,"2026:56/1,56/3,VI,56/7 C,VI C;2025:56/2,56/5,56/7;2024:56/1,56/4,VI,56/S C;2023:56/1,56/C C,VI C;2022:VI,56/6 C",
 ["How is propan-2-ol changed to propanone? Oxidise it with CrO3 (2026, 2024, 2022), or heat it with Cu at 573 K (2024 Compartment).","MCQ: a secondary alcohol with CrO3 gives a ketone. (2025, and as an equation in 2023 Compartment)","MCQ: which alcohol gives a ketone with CrO3? CH3CH2CH(OH)CH3, a secondary alcohol. (2024)","MCQ: CH3CH2OH is changed to CH3CHO by PCC. (2025, and as a conversion in 2023)","Which reagent oxidises an unsaturated primary alcohol to an aldehyde? PCC. (2026 Compartment)"],
 "(a) Name the reagent that converts allyl alcohol, CH2=CH–CH2OH, into propenal, CH2=CH–CHO.\n(b) What is formed when cyclohexanol is treated with CrO3?",
 "(a) PCC (pyridinium chlorochromate)\n(b) Cyclohexanone, because a secondary alcohol is oxidised to a ketone",
 ["PCC/pyridinium chlorochromate","cyclohexanone"],"PCC stops at the aldehyde and does not attack the C=C bond.")
W(PR,'medium',1,"2026:56/4,56/5;2023:56/2",
 ["How is acetonitrile converted into acetone? CH3CN + CH3MgBr in dry ether, then H3O^+ → CH3COCH3. (2026, 2023)"],
 "What happens when propanenitrile is treated with phenylmagnesium bromide and the product is hydrolysed? Write the reaction.",
 "CH3CH2CN + C6H5MgBr → CH3CH2C(C6H5)=NMgBr\nCH3CH2C(C6H5)=NMgBr + H3O^+ → C6H5COCH2CH3\nThe product is propiophenone (1-phenylpropan-1-one), a ketone.",
 ["C6H5COCH2CH3/propiophenone/1-phenylpropan-1-one/C6H5-CO-CH2-CH3","NMgBr/imine/hydrolysis/H3O+"],"Nitrile + Grignard reagent → ketone. Nitrile + DIBAL-H → aldehyde.")
W(PR,'medium',2,"2026:56/2,56/4,56/5;2025:56/2",
 ["Which reagents convert benzene into acetophenone? CH3COCl (or acetic anhydride) with anhydrous AlCl3. (2025)"],
 "How will you convert benzene into m-nitroacetophenone?",
 "Step 1 (Friedel–Crafts acylation): C6H6 + CH3COCl → C6H5COCH3 + HCl, with anhydrous AlCl3\nStep 2 (nitration): acetophenone + conc. HNO3 + conc. H2SO4 → m-nitroacetophenone",
 ["CH3COCl and AlCl3/CH3COCl AlCl3/acetic anhydride AlCl3","acetophenone/C6H5COCH3/C6H5-CO-CH3","conc. HNO3 + conc. H2SO4/HNO3 H2SO4/nitration/HNO3"],"Acylate first: the COCH₃ group then sends NO₂ to the meta position. Nitrobenzene itself does not give Friedel–Crafts reaction.")
W(PR,'medium',1,"2025:56/2",
 [],
 "An alkene gives only cyclohexanone (two molecules from one) on treatment with O3 followed by Zn–H2O. Identify the alkene.",
 "The alkene is cyclohexylidenecyclohexane: two cyclohexane rings joined to each other by a C=C bond.\nOzonolysis breaks this C=C bond and puts O on each carbon, so both halves become cyclohexanone.",
 ["cyclohexylidenecyclohexane/two cyclohexane rings joined C=C/two rings joined by double bond"],"To work backwards, remove the two O atoms and join the two C=O carbons by a double bond.")
W(PR,'hard',1,"2025:56/4",
 [],
 "Which reagents convert methylenecyclohexane (a cyclohexane ring with =CH2) into cyclohexanecarbaldehyde (cyclohexane ring with CHO)?",
 "(i) B2H6, then H2O2/OH^-: this gives cyclohexylmethanol (ring–CH2OH)\n(ii) PCC: this oxidises the CH2OH group to CHO",
 ["B2H6/BH3/diborane","H2O2","PCC"],"Hydroboration puts OH on the CH₂ carbon (against Markovnikov's rule), which is what we need here.")
# ---------- nucleophilic addition
W(NA,'medium',2,"2026:56/7 C;2025:VI,VI C;2023:56/2,56/3;2022:56/2,56/5,VI C",
 ["Methanal, ethanal, propanone: methanal is the most reactive. MCQ order: HCHO > CH3CHO > CH3COCH3. (2025, 2025 Compartment, 2023)","MCQ: most reactive among HCHO, CH3CHO, CH3COCH3 and CH3COC2H5: HCHO. (2023)","The same four compounds in order of reactivity towards HCN: butanone < propanone < propanal < ethanal. (2022)"],
 "Arrange in increasing order of reactivity towards nucleophilic addition and give the reason: ethanal, propanal, propanone, butanone.",
 "Butanone < propanone < propanal < ethanal\nReason: alkyl groups release electrons (+I effect) and make the carbonyl carbon less positive. They also crowd it (steric hindrance). A ketone has two alkyl groups and an aldehyde only one, and bigger groups lower the reactivity more.",
 ["butanone < propanone < propanal < ethanal","+I effect/release electrons/less positive/electron releasing/+I/inductive effect/electron-releasing/electron-donating/donates electrons","steric hindrance/crowd/steric/crowded/crowding/bulky"],"Methanal has no alkyl group, so it comes at the reactive end of every such list.")
W(NA,'hard',2,"2024:56/5,VI;2022:56/1,56/4,VI",
 ["Increasing reactivity of acetophenone, acetone, propanal and ethanal: acetophenone < acetone < propanal < ethanal. (2022)","Increasing reactivity of CH3COCH3, CH3CHO, HCHO and C6H5COCH3: C6H5COCH3 < CH3COCH3 < CH3CHO < HCHO. (2022)","Decreasing reactivity of propanal, acetone and benzaldehyde: propanal > benzaldehyde > acetone. (2024)","MCQ: most reactive among ethanal, acetone, benzaldehyde and acetophenone: ethanal. (2024)"],
 "Arrange in increasing order of reactivity towards HCN: acetaldehyde, benzaldehyde, acetophenone, acetone.",
 "Acetophenone < acetone < benzaldehyde < acetaldehyde\nAldehydes react faster than ketones. A benzene ring next to C=O lowers the reactivity, because resonance makes the carbonyl carbon less positive.",
 ["acetophenone < acetone < benzaldehyde < acetaldehyde","aldehydes faster than ketones/aldehydes react faster/aldehydes more reactive","resonance"],"The 2022 marking scheme placed acetone above benzaldehyde, but the 2024 scheme placed benzaldehyde above acetone. The 2024 order follows NCERT: aldehydes are more reactive than ketones.")
W(NA,'medium',2,"2026:56/1,56/2,56/3;2024:56/2;2023:56/2;2022:56/3",
 ["Increasing reactivity towards CH3MgBr or HCN of CH3CHO, CH3COCH3 and (CH3)3C–CO–CH3: (CH3)3C–CO–CH3 < CH3COCH3 < CH3CHO. (2026, 2024, 2023, 2022)"],
 "Arrange in increasing order of reactivity towards HCN and give the reason: di-tert-butyl ketone, acetaldehyde, acetone.",
 "Di-tert-butyl ketone < acetone < acetaldehyde\nReason: the large tert-butyl groups cause steric hindrance, so the nucleophile cannot reach the carbonyl carbon easily. Their +I effect also makes this carbon less positive.",
 ["di-tert-butyl ketone < acetone < acetaldehyde","steric hindrance/steric/crowding/crowded/bulky","+I effect/less positive/+I/inductive effect"],"The bigger the groups around C=O, the slower the addition.")
W(NA,'easy',2,"2026:56/5,VI;2025:56/5,56/7,56/S C;2024:56/3,56/S C;2023:56/3,VI;2022:56/3",
 ["Which reacts faster with nucleophiles, acetaldehyde or propanone? Acetaldehyde. (2022)","Why is CH3CHO more reactive than acetone towards HCN? The same two reasons. (2026, 2024, 2024 Compartment)","Why is HCHO more reactive than CH3CHO towards HCN? HCHO has no +I alkyl group, so its carbon is more positive and less crowded. (2025)"],
 "Why is propanal more reactive than propanone towards nucleophilic addition?",
 "(1) Electronic: propanone has two electron-releasing alkyl groups on the C=O carbon and propanal has only one. So the carbonyl carbon of propanal is more electrophilic (more positive).\n(2) Steric: propanal has a small H atom on the C=O carbon, so there is less steric hindrance.",
 ["more electrophilic/more positive/electrophilic/greater positive charge/less positive","less steric hindrance/steric/less crowded/less crowding/crowded"],"The same two reasons explain why aldehydes in general are more reactive than ketones.")
W(NA,'medium',2,"2025:56/1;2022:56/4",
 [],
 "Is benzaldehyde more or less reactive than propanal in nucleophilic addition? Justify.",
 "Benzaldehyde is less reactive.\nThe benzene ring gives electrons to the C=O group by resonance. So the polarity of the C=O bond is reduced, and the carbonyl carbon is less electrophilic than in propanal.",
 ["less reactive","resonance","less electrophilic/less positive/polarity reduced/electrophilic/electrophilicity decreases/lower positive charge"],"Compare the positive charge on the C=O carbon: resonance lowers it.")
W(NA,'medium',1,"2025:56/6;2023:56/1,56/3,VI;2022:56/1,56/4",
 ["Why is the carboxyl carbon less electrophilic than the carbonyl carbon of aldehydes and ketones? Because of resonance with the OH group. (2023)","Why do carboxylic acids not give nucleophilic addition reactions like aldehydes and ketones? The same reason. (2022)"],
 "Why do carboxylic acids not give the characteristic reactions of the carbonyl group?",
 "In –COOH, the lone pair on the OH oxygen is in resonance with the C=O group. This makes the carboxyl carbon less electrophilic (less positive), so nucleophiles do not add to it easily.",
 ["resonance","less electrophilic/less positive/electrophilicity decreases/lower positive charge"],"A reagent such as 2,4-DNP reacts with aldehydes and ketones but not with acids.")
W(NA,'medium',2,"2024:56/1,56/4",
 ["MCQ: the formation of cyanohydrin from an aldehyde is an example of nucleophilic addition. (2024)"],
 "Write the steps in the mechanism of nucleophilic addition to a carbonyl compound.",
 "Step 1 (slow): the nucleophile Nu^- attacks the electrophilic (partly positive) carbon of C=O from above or below the plane. The carbon changes from sp2 to sp3, and a tetrahedral alkoxide ion, Nu–C–O^-, forms.\nStep 2 (fast): the alkoxide ion takes up H^+ and gives the neutral product, Nu–C–OH.",
 ["nucleophile attacks carbon/nucleophile attacks/attack of nucleophile","tetrahedral","alkoxide","takes up H+/H+/proton/protonation"],"The net result is that Nu and H add across the C=O bond.")
W(NA,'medium',1,"2025:56/2;2024:56/5,VI,VI C;2022:56/2,VI,VI C",
 ["Ethanal + HCN: CH3CH(OH)CN. (2024 Compartment, 2022 Compartment)","Propanal + HCN: CH3CH2CH(OH)CN. (2022)","Benzaldehyde + HCN: C6H5CH(OH)CN. (2022)","A ring with CHO and COOH on neighbouring carbons + NaCN/HCl: only CHO reacts and becomes CH(OH)CN. (benzene ring 2024, cyclohexane ring 2025)"],
 "What happens when propanone is treated with HCN? Write the equation.",
 "CH3COCH3 + HCN → (CH3)2C(OH)CN\nPropanone cyanohydrin (2-hydroxy-2-methylpropanenitrile) is formed.",
 ["(CH3)2C(OH)CN/cyanohydrin/2-hydroxy-2-methylpropanenitrile/(CH3)2C(OH)-CN"],"H goes to the oxygen and CN to the carbon of C=O. The chain gets one more carbon. For the 2025 ring question, the scheme printed a benzene ring in place of cyclohexane.")
W(NA,'medium',1,"2025:56/S C",
 [],
 "Why is a base added to make HCN react well with carbonyl compounds?",
 "HCN is a weak acid and gives very few CN^- ions. The base takes H^+ from HCN and generates CN^-, which is a stronger nucleophile and adds easily to the carbonyl carbon.",
 ["CN-/cyanide ion","stronger nucleophile/strong nucleophile/nucleophile"],"HCN + OH⁻ → CN⁻ + H₂O")
W(NA,'medium',1,"2025:56/S C",
 [],
 "Why does 2,2,6-trimethylcyclohexanone not form a cyanohydrin?",
 "It has three methyl groups on the carbons next to C=O. They cause steric hindrance, so CN^- cannot reach the carbonyl carbon.",
 ["steric hindrance/steric/crowded/crowding/bulky","three methyl groups/methyl groups"],"Cyclohexanone itself is not crowded and does form a cyanohydrin.")
W(NA,'medium',2,"2025:56/S C;2024:VI;2023:56/1",
 [],
 "Why is sodium hydrogensulphite (NaHSO3) used to separate and purify aldehydes?",
 "Aldehydes form a crystalline addition product with NaHSO3, which is water soluble and can be separated from impurities.\nOn warming with dilute acid or alkali, it gives back the pure aldehyde.",
 ["addition product/addition compound/crystalline/bisulphite","water soluble/crystalline/separated","dilute acid or alkali/dilute acid/gives back"],"RCHO + NaHSO₃ ⇌ RCH(OH)SO₃Na. Most ketones react less because of crowding; methyl ketones still give it.")
W(NA,'medium',2,"2026:56/3;2025:56/7,VI C;2023:56/2,56/4;2022:56/3",
 ["MCQ: which is an acetal: CH3CH2–OCH3, the ring compound from propanone and ethylene glycol, CH3CH(OCH3)2 or CH3CH(OH)OCH3? CH3CH(OCH3)2: it comes from an aldehyde and has two OR groups on one carbon. The first is an ether, the ring compound is a ketal (from a ketone) and the last is a hemiacetal. (2023)","Name the product formed from an aldehyde and excess alcohol in dry HCl: an acetal. (2023)","What happens when ethanal is treated with excess ethanol and acid? CH3CH(OC2H5)2 is formed. (2025 Compartment, 2022)"],
 "Write the structure of the product when:\n(a) 1 mol of ethanal reacts with 1 mol of CH3OH in dry HCl gas\n(b) ethanal reacts with excess ethanol in dry HCl gas\n(c) methanal forms its methyl hemiacetal",
 "(a) CH3CH(OH)OCH3, a hemiacetal\n(b) CH3CH(OC2H5)2, an acetal\n(c) H2C(OH)OCH3",
 ["CH3CH(OH)OCH3/hemiacetal/1-methoxyethanol/CH3-CH(OH)OCH3","CH3CH(OC2H5)2/acetal/1,1-diethoxyethane/CH3-CH(OC2H5)2","H2C(OH)OCH3/CH2(OH)OCH3/HOCH2OCH3/methoxymethanol/CH3OCH2OH"],"One alcohol molecule → hemiacetal (one OH and one OR). Two alcohol molecules → acetal (two OR groups).")
W(NA,'medium',2,"2026:56/3,56/7 C;2025:56/4,56/5,VI C;2024:56/S C;2023:56/2,56/4,VI C;2022:56/3",
 ["Semicarbazone of acetone: (CH3)2C=N–NH–CO–NH2. (2026, 2024 Compartment)","Semicarbazone of benzaldehyde: C6H5CH=N–NH–CO–NH2. (2023)","Semicarbazone of cyclopentanone: the ring carbon of C=O becomes C=N–NH–CO–NH2. (2023)","Semicarbazone of methanal: CH2=N–NH–CO–NH2. (2023 Compartment)"],
 "Write the structures of the semicarbazones of (a) ethanal (b) cyclohexanone.",
 "The reagent is semicarbazide, H2N–NH–CO–NH2, in weakly acidic medium.\n(a) CH3CH=N–NH–CO–NH2\n(b) Cyclohexane ring in which the C=O carbon has become C=N–NH–CO–NH2",
 ["CH3CH=N–NH–CO–NH2/ethanal semicarbazone/acetaldehyde semicarbazone/CH3CH=NNHCONH2/CH3CH=N-NH-CO-NH2/CH3-CH=NNH-CONH2","C=N–NH–CO–NH2/NNHCONH2/=N-NH-CO-NH2/cyclohexanone semicarbazone/C=NNHCONH2/C=N-NH-CO-NH2/C=NNH-CONH2"],"Join the C of C=O to the N of the NH₂ that is away from the CO group. Water is lost.")
W(NA,'medium',2,"2026:56/5;2025:56/2;2023:56/1,56/2;2022:56/2,56/3,56/5",
 ["MCQ: aldehydes and ketones react with hydroxylamine to form oximes. (2023)","Benzaldehyde + NH2OH in weak acid: C6H5CH=N–OH. (2022)","Oxime of ethanal: CH3CH=N–OH. (2022)","Cyclopentanone + NH2OH/H^+: cyclopentanone oxime, ring C=N–OH. (2025)"],
 "Write the structure of (a) the oxime of acetone (b) the product of ethanal with hydrazine, NH2–NH2, in H^+.",
 "(a) (CH3)2C=N–OH, from acetone and NH2OH\n(b) CH3CH=N–NH2, ethanal hydrazone",
 ["(CH3)2C=N–OH/CH3 2C N OH/acetone oxime/propanone oxime/(CH3)2C=NOH/(CH3)2C=N-OH","CH3CH=N–NH2/hydrazone/CH3CH=NNH2/CH3CH=N-NH2/CH3-CH=NNH2"],"In every case, remove O from C=O and two H atoms from NH₂ as water, and join C=N.")
W(NA,'medium',1,"2026:56/1,56/4;2024:56/1,56/2;2023:56/4;2022:56/2",
 ["2,4-DNP derivative of propanone: (CH3)2C=N–NH–C6H3(NO2)2. (2022)","Equation when ethanal reacts with 2,4-dinitrophenylhydrazine: CH3CHO + H2N–NH–C6H3(NO2)2 → CH3CH=N–NH–C6H3(NO2)2 + H2O. (2024)"],
 "Write the structure of the 2,4-dinitrophenylhydrazone of benzaldehyde.",
 "C6H5–CH=N–NH–C6H3(NO2)2\nThe two NO2 groups are at positions 2 and 4 of the second ring, counted from the NH group.",
 ["C6H5CH=N–NH–C6H3(NO2)2/C6H5 CH N NH C6H3/C6H5CH=NNHC6H3(NO2)2/C6H5CH=N-NH-C6H3(NO2)2/C6H5-CH=NNHC6H3(NO2)2","NO2 at 2 and 4/2 and 4/2,4"],"This orange-red precipitate is the usual test for a C=O group in aldehydes and ketones.")
W(NA,'medium',1,"2026:VI;2025:56/7,56/S C;2024:56/3;2022:VI",
 [],
 "Semicarbazide has two –NH2 groups. Why does only one of them react to form a semicarbazone?",
 "In H2N–NH–CO–NH2, the lone pair of the –NH2 group attached to C=O is in resonance with the C=O group. So this –NH2 cannot act as a nucleophile. Only the other –NH2 group (on NH) reacts.",
 ["resonance","attached to C=O/C=O group/carbonyl group/CO","nucleophile"],"The free NH₂ is the one joined to the NH group.")
W(NA,'medium',1,"2026:56/1",
 [],
 "Why does the addition of ammonia and its derivatives to a carbonyl group not take place in strongly acidic medium?",
 "In strongly acidic medium, the nitrogen of the nucleophile is protonated (–NH2 becomes –NH3^+). Its lone pair is no longer free, so it cannot attack the carbonyl carbon.",
 ["protonated/protonation/NH3+","lone pair/cannot attack/not a nucleophile/cannot act as nucleophile"],"Weak acid (pH about 3.5) is best: it activates C=O but leaves enough free NH₂.")
W(NA,'medium',3,"2026:56/1,VI;2025:56/7,VI;2024:56/1,56/3,56/4,56/5,56/S C,VI C;2023:56/1,56/3,56/C C,VI C;2022:56/2,56/3,VI C",
 ["Propanone + CH3MgBr, then H3O^+: 2-methylpropan-2-ol (tert-butyl alcohol). (2024 Compartment, 2023, 2022, 2022 Compartment)","Ethanal + CH3MgBr, then H3O^+: propan-2-ol. (2026, 2025, 2024, 2022)","Propanal + CH3MgBr, then H3O^+: butan-2-ol, CH3CH2CH(OH)CH3. (2024)","Cyclohexylmagnesium bromide + ethanal, then H3O^+: 1-cyclohexylethanol, C6H11–CH(OH)CH3. (2024 Compartment)","Cyclohexylmagnesium bromide + methanal, then H3O^+: cyclohexylmethanol, C6H11–CH2OH. (2026, 2025, 2024, 2023)","Isopropylmagnesium bromide, (CH3)2CHMgBr + methanal, then H3O^+: 2-methylpropan-1-ol, (CH3)2CHCH2OH. (2024, 2023)","MCQ: HCHO + CH3MgI, then H2O gives ethanol, a primary alcohol. (2023 Compartment)","MCQ: a ketone with a Grignard reagent, then dilute acid gives a tertiary alcohol. (2024)"],
 "Write the product formed when each compound reacts with the Grignard reagent and is then hydrolysed:\n(a) methanal + CH3MgBr\n(b) propanal + C6H5MgBr\n(c) propanone + CH3MgBr",
 "(a) CH3CH2OH (ethanol), a primary alcohol\n(b) CH3CH2CH(OH)C6H5 (1-phenylpropan-1-ol), a secondary alcohol\n(c) (CH3)3COH (2-methylpropan-2-ol), a tertiary alcohol",
 ["CH3CH2OH/ethanol/CH3-CH2OH","CH3CH2CH(OH)C6H5/1-phenylpropan-1-ol/CH3-CH2-CH(OH)C6H5/CH3-CH2-CH(OH)-C6H5","(CH3)3COH/2-methylpropan-2-ol/tert-butyl alcohol/(CH3)3C-OH"],"Methanal → primary, other aldehydes → secondary, ketones → tertiary alcohol.")
W(CV,'medium',2,"2026:56/4,56/5;2024:56/3;2023:56/4",
 ["Convert benzaldehyde to 1-phenylethanol: C6H5CHO + CH3MgBr, then H3O^+. (2023)"],
 "How will you convert bromobenzene into 1-phenylethanol?",
 "C6H5Br + Mg → C6H5MgBr, in dry ether\nC6H5MgBr + CH3CHO → C6H5CH(OMgBr)CH3\nC6H5CH(OMgBr)CH3 + H3O^+ → C6H5CH(OH)CH3 (1-phenylethanol)",
 ["Mg, dry ether/C6H5MgBr/dry ether","CH3CHO/ethanal/CH3-CHO","C6H5CH(OH)CH3/H3O+/C6H5-CH(OH)-CH3"],"The same alcohol also comes from benzaldehyde and CH₃MgBr.")
# ---------- reduction and oxidation
W(RO,'easy',1,"2026:56/3,VI,VI C;2025:56/5,56/7,VI,56/S C,VI C;2024:56/1,56/S C,VI C;2023:56/1,VI C;2022:56/2,56/3,56/5,56/6 C,VI C",
 ["MCQ: which reagent is used in Clemmensen reduction? Zn–Hg and conc. HCl. (2023 Compartment)","Propanone → propane; ethanal → ethane; propanal → propane, each with Zn–Hg/conc. HCl. (2026, 2025 Compartment, 2024, 2024 Compartment, 2022)","Butan-2-one → butane. (2024, 2024 Compartment)","Butanal → butane. (2025)","Cyclohexanecarbaldehyde → methylcyclohexane. (2026)"],
 "Write the equation for Clemmensen reduction, taking acetophenone as the example.",
 "C6H5COCH3 → C6H5CH2CH3 + H2O, with Zn–Hg and conc. HCl\nThe C=O group becomes CH2: acetophenone gives ethylbenzene.",
 ["Zn–Hg/Zn(Hg)/zinc amalgam/Zn-Hg/Zn Hg/amalgamated zinc","conc. HCl/HCl","C6H5CH2CH3/ethylbenzene/CH2/C6H5-CH2-CH3"],"Clemmensen works in acid and Wolff–Kishner in strong base; both change C=O to CH₂.")
W(RO,'easy',1,"2026:56/5;2025:56/2,56/6;2024:56/1,56/2,VI C;2023:56/3,56/C C;2022:56/5",
 ["MCQ: which reaction converts a ketone into a hydrocarbon? Wolff–Kishner reduction. (2026)","Pentan-3-one with NH2NH2, then KOH in ethylene glycol with heat: pentane. (2024)"],
 "Write the reaction involved in Wolff–Kishner reduction.",
 "(CH3)2C=O + NH2NH2 → (CH3)2C=N–NH2 + H2O\n(CH3)2C=N–NH2 → CH3CH2CH3 + N2, on heating with KOH in ethylene glycol\nThe C=O group becomes CH2.",
 ["NH2NH2/hydrazine","KOH/ethylene glycol/NaOH","CH3CH2CH3/CH2/propane/CH3-CH2-CH3"],"Nitrogen gas leaves in the second step.")
W(RO,'easy',2,"2026:56/2,VI;2025:VI C;2024:56/4,VI C;2023:VI C;2022:56/2,VI C",
 ["How is propanone changed to propan-2-ol? NaBH4 or LiAlH4, or H2 with Ni/Pt. (2026, 2025 Compartment, 2023 Compartment)","Product of propanal + LiAlH4: propan-1-ol. (2022)","Convert acetyl chloride to ethanol: H2/Pd–BaSO4 gives ethanal, then NaBH4 or LiAlH4 gives ethanol. (2023 Compartment)"],
 "(a) What does ethanal give with LiAlH4?\n(b) Name a reagent that converts butan-2-one into butan-2-ol.",
 "(a) Ethanol: CH3CHO → CH3CH2OH\n(b) NaBH4 (or LiAlH4, or H2 with Ni catalyst)",
 ["ethanol/CH3CH2OH/CH3-CH2OH","NaBH4/LiAlH4/H2 Ni"],"Aldehydes give primary alcohols and ketones give secondary alcohols.")
W(RO,'medium',1,"2026:56/1;2025:56/4;2024:56/2;2023:56/4",
 ["The cyclohexanone ring with a side chain –CH2CH2–COOCH3 on C-2 is treated with NaBH4: only the ring C=O becomes CH–OH; the ester stays. (2025)","MCQ: CH3–CO–CH2–COOCH3 with NaBH4 gives CH3–CH(OH)–CH2–COOCH3. (2026)","MCQ: cyclohexanone with COOC2H5 on C-3, treated with NaBH4: only the ring C=O becomes CH–OH. (2023)"],
 "Write the main product: CH3–CO–CH2–COOC2H5 treated with (i) NaBH4 (ii) H^+.",
 "CH3–CH(OH)–CH2–COOC2H5 (ethyl 3-hydroxybutanoate)\nNaBH4 reduces the ketone group but not the ester group.",
 ["CH3–CH(OH)–CH2–COOC2H5/ethyl 3-hydroxybutanoate/CH3 CH OH CH2 COOC2H5/CH3CH(OH)CH2COOC2H5/CH3-CH(OH)-CH2-COOC2H5","not the ester/ester"],"LiAlH₄ is stronger and would reduce both groups.")
W(RO,'easy',1,"2026:VI,VI C;2024:56/2,56/5,VI;2023:VI;2022:56/2,56/4,VI",
 ["Why is oxidation of propanal easier than that of propanone? The same reason. (2026, 2022)"],
 "Why are aldehydes oxidised more easily than ketones?",
 "Aldehydes have an H atom on the C=O carbon, and only this C–H bond has to break. In ketones a C–C bond has to break, which is stronger and needs vigorous conditions.",
 ["C–H bond/H atom/C-H","C–C bond/vigorous/C-C"],"This is why mild oxidants such as Tollens' reagent react with aldehydes but not with ketones.")
W(RO,'medium',1,"2025:56/4;2024:56/1,56/5;2023:56/2;2022:56/2,56/3",
 ["Ethanal with Tollens' reagent: CH3COO^- and a silver mirror (Ag). (2022)","Benzaldehyde with Tollens' reagent: C6H5COO^- and Ag. (2022)","3-Oxocyclohexanecarbaldehyde with [Ag(NH3)2]^+: only CHO is oxidised; the C=O of the ring stays. (2023)"],
 "A cyclohexanone ring has a CHO group on C-4. Which product does it give with [Ag(NH3)2]^+ in OH^-? Why?",
 "4-Oxocyclohexanecarboxylate ion: the CHO group is oxidised to COO^-, and silver is deposited.\nThe ketone group does not change, because Tollens' reagent is a mild oxidising agent and oxidises only aldehydes.",
 ["COO-/carboxylate/COOH","ketone does not change/ketone/C=O stays","mild oxidising agent/only aldehydes/mild"],"RCHO + 2[Ag(NH₃)₂]⁺ + 3OH⁻ → RCOO⁻ + 2Ag + 4NH₃ + 2H₂O")
W(RO,'medium',2,"2026:56/5;2022:56/3",
 ["Assertion–Reason: all aliphatic aldehydes give a positive Fehling's test; aliphatic aldehydes are reduced by Fehling's reagent. A is true, R is false: they are oxidised. (2026)"],
 "(a) What is Fehling's reagent made of?\n(b) What happens to an aliphatic aldehyde in Fehling's test?",
 "(a) Fehling solution A is aqueous copper sulphate. Fehling solution B is alkaline sodium potassium tartrate (Rochelle salt). Equal volumes are mixed before use.\n(b) The aldehyde is oxidised to a carboxylate ion, and Cu^2+ is reduced to a red-brown precipitate of Cu2O.",
 ["copper sulphate/CuSO4","sodium potassium tartrate/Rochelle salt","oxidised/oxidation","Cu2O/red-brown/red"],"Aromatic aldehydes such as benzaldehyde do not give Fehling's test.")
# ---------- alpha hydrogen
W(AH,'easy',1,"2026:56/1,56/3,56/7 C;2025:VI,56/S C;2024:56/2,56/5,VI;2023:56/3,56/4,56/5;2022:56/1,VI",
 [],
 "Why are the α-hydrogens of aldehydes and ketones acidic?",
 "(1) The C=O group strongly withdraws electrons and weakens the α C–H bond.\n(2) The conjugate base (enolate ion) left after losing H^+ is stabilised by resonance.",
 ["withdraws electrons/electron withdrawing/electron-withdrawing/withdraws electron density","conjugate base/enolate","resonance"],"The α-carbon is the carbon next to the C=O group. This acidity is the start of the aldol reaction.")
W(AH,'medium',2,"2026:VI C;2025:56/1,56/5,VI;2024:VI,56/S C,VI C;2023:56/1,56/5,VI C;2022:56/2,56/3,56/5,VI C",
 ["Which reagent changes ethanal into 3-hydroxybutanal? Dilute NaOH. (2022)","Convert ethanal to but-2-enal: dilute NaOH, then heat. (2025, 2024 Compartment, 2023, 2023 Compartment, 2022)","Propanone with Ba(OH)2: (CH3)2C(OH)CH2COCH3, 4-hydroxy-4-methylpentan-2-one (a ketol). (2023)","Assertion–Reason: the final product in aldol condensation is always an α,β-unsaturated carbonyl compound; such compounds are stabilised by conjugation. Marking scheme: both true, and R explains A. (2023)"],
 "What is aldol condensation? Show it with ethanal.",
 "Aldehydes and ketones with at least one α-hydrogen react in dilute alkali to give a β-hydroxy aldehyde (aldol) or β-hydroxy ketone (ketol). On heating, water is lost and an α,β-unsaturated compound forms.\n2CH3CHO → CH3CH(OH)CH2CHO, with dilute NaOH (3-hydroxybutanal)\nCH3CH(OH)CH2CHO → CH3CH=CHCHO + H2O, on heating (but-2-enal)",
 ["α-hydrogen/hydrogen/alpha hydrogen/alpha-hydrogen/α-H","dilute NaOH/dilute alkali/dil. NaOH/dil. alkali","CH3CH(OH)CH2CHO/3-hydroxybutanal/CH3-CH(OH)-CH2-CHO","CH3CH=CHCHO/but-2-enal/CH3-CH=CH-CHO"],"Stop at 3-hydroxybutanal if the question does not mention heat.")
W(CV,'medium',1,"2025:56/7;2024:56/4",
 [],
 "How will you convert ethanol into 3-hydroxybutanal?",
 "CH3CH2OH → CH3CHO, with PCC (or Cu at 573 K)\n2CH3CHO → CH3CH(OH)CH2CHO, with dilute NaOH",
 ["PCC/Cu/CrO3","dilute NaOH/dil NaOH/dil. NaOH/dil. alkali"],"Two carbons become four, so think of the aldol reaction. Do not heat, or water is lost.")
W(AH,'medium',2,"2026:56/4;2024:56/3;2023:56/4;2022:56/3",
 ["MCQ: C6H5CHO + CH3COCH3 → C6H5CH=CH–COCH3 with OH^- and heat is called cross aldol condensation. (2023)","Benzaldehyde + ethanal in dilute NaOH: C6H5CH=CH–CHO, cinnamaldehyde (3-phenylprop-2-enal). (2022)","Benzaldehyde + acetophenone in dilute NaOH with heat: C6H5CH=CH–COC6H5 (benzalacetophenone). (2026)"],
 "Write the main product of the reaction and name the type of reaction: C6H5CHO + CH3COCH3, with dilute NaOH and heat.",
 "C6H5CH=CH–COCH3 (4-phenylbut-3-en-2-one) + H2O\nIt is a cross aldol condensation (Claisen–Schmidt reaction).",
 ["C6H5CH=CH–COCH3/4-phenylbut-3-en-2-one/C6H5CH=CHCOCH3/C6H5CH=CH-COCH3/C6H5-CH=CH-CO-CH3","cross aldol/Claisen-Schmidt/crossed aldol"],"Benzaldehyde has no α-hydrogen, so the other compound gives the carbanion.")
M(AH,'easy',"2026:56/2,56/7 C;2024:56/S C;2023:56/2;2022:56/6 C",
 ["Which of methanal, benzaldehyde and ethanal undergoes aldol condensation? Ethanal. (2022 Compartment)","Which of HCHO, C6H5CHO, CH3CHO and cyclohexanone undergo it? CH3CHO and cyclohexanone. (2026)","MCQ: which condenses with itself in dilute NaOH: C6H5CHO, CH3CH2CHO, (CH3)3C–CHO or HCHO? CH3CH2CHO. (2023)","Sort cyclohexanone, benzaldehyde, methanal and 2-methylpentanal. Aldol: cyclohexanone, 2-methylpentanal. Cannizzaro: benzaldehyde, methanal. (2026 Compartment)"],
 "Which compound does not undergo aldol condensation?",
 ["CH3CHO","CH3COCH3","C6H5CHO","CH3CH2CHO"],2,
 "Benzaldehyde has no α-hydrogen: its CHO group is joined to a ring carbon that carries no H. The other three have α-hydrogens.\nKey idea: Look for H on the carbon next to C=O.",["A ring aldehyde like cyclohexanecarbaldehyde does have one α-hydrogen, so it can give aldol."])
W(AH,'easy',1,"2026:VI,VI C;2024:VI;2022:56/4,VI C",
 ["Why does methanal not undergo aldol condensation? HCHO has no α-carbon, so it has no α-hydrogen. (2026, 2024)","Why does (CH3)3C–CHO not undergo it? The α-carbon has three CH3 groups and no H. (2022)"],
 "Why does benzaldehyde not undergo aldol condensation?",
 "Aldol condensation needs at least one α-hydrogen. Benzaldehyde has no α-hydrogen, so it cannot form the enolate ion.",
 ["no α-hydrogen/no hydrogen/α-hydrogen/no alpha hydrogen/no α-H/no alpha-H"],"Such aldehydes give Cannizzaro reaction with concentrated alkali.")
W(AH,'medium',2,"2026:56/2,56/3,VI,VI C;2025:56/2,VI,56/S C,VI C;2024:56/1,56/2,56/4,56/S C,VI C;2023:56/4,56/5,VI C;2022:56/1,56/2,56/3,56/5",
 ["MCQ: 2HCHO + conc. KOH gives methanol and potassium formate. (2024)","Methanal with conc. NaOH: CH3OH + HCOONa. (2023 Compartment, 2022)","2(CH3)3C–CHO + conc. NaOH: (CH3)3C–CH2OH + (CH3)3C–COONa. (2024)"],
 "What is Cannizzaro reaction? Write the equation with benzaldehyde.",
 "Aldehydes that have no α-hydrogen undergo self oxidation and reduction (disproportionation) when heated with concentrated alkali. One molecule is reduced to an alcohol and another is oxidised to the salt of an acid.\n2C6H5CHO + NaOH (conc.) → C6H5CH2OH + C6H5COONa\nProducts: benzyl alcohol and sodium benzoate.",
 ["no α-hydrogen/no hydrogen/no alpha hydrogen/no α-H/no alpha-H","concentrated alkali/conc NaOH/concentrated","C6H5CH2OH/benzyl alcohol/C6H5-CH2OH","C6H5COONa/sodium benzoate/C6H5-COONa"],"Dilute alkali + α-hydrogen → aldol. Concentrated alkali + no α-hydrogen → Cannizzaro.")
M(AH,'medium',"2026:56/7 C;2025:56/5;2023:56/2",
 ["Which does not give Cannizzaro reaction: (CH3)3C–CHO, (CH3)2CH–CHO, C6H5CHO or HCHO? (CH3)2CH–CHO, because it has an α-hydrogen. (2023)","Which of cyclohexanone, benzaldehyde, methanal and 2-methylpentanal give Cannizzaro reaction? Benzaldehyde and methanal. (2026 Compartment)"],
 "Which aldehyde will undergo Cannizzaro reaction?",
 ["CH3–CH(CH3)–CHO","(CH3)3C–CHO","CH3–CH2–CHO","CH3–CH(CH3)–CH(CH3)–CHO"],1,
 "In (CH3)3C–CHO the carbon next to CHO carries three CH3 groups and no H, so there is no α-hydrogen. The others have at least one.\nKey idea: This reaction needs an aldehyde without α-hydrogen.")
W(AH,'medium',2,"2026:VI C;2024:56/2",
 [],
 "What is haloform reaction? Write the products when acetophenone is treated with NaOH and I2.",
 "Aldehydes and ketones with a CH3–CO– group are oxidised by sodium hypohalite (NaOX, or X2 + NaOH) to the salt of an acid with one carbon less. The CH3 group becomes haloform, CHX3.\nC6H5COCH3 + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O\nProducts: sodium benzoate and iodoform (yellow precipitate).",
 ["CH3–CO– group/CH3CO/methyl ketone/CH3-CO","CHI3/iodoform","C6H5COONa/sodium benzoate/C6H5-COONa"],"Ethanal is the only aldehyde that gives this reaction. A C=C bond in the molecule is not attacked.")
M(AH,'easy',"2024:VI C",[],
 "Which compound gives the iodoform test?",
 ["Propan-1-ol","Ethyl chloride","Pentanal","Pentan-2-one"],3,
 "Pentan-2-one is CH3–CO–CH2CH2CH3. It has the CH3–CO– group needed for the test.\nKey idea: Look for CH3–CO– or CH3–CH(OH)–.",["The paper said only 'propanol'. Propan-2-ol does give the test; propan-1-ol does not."])
W(AH,'hard',2,"2026:56/5;2024:56/5",
 ["Convert but-3-en-2-one to prop-2-enoic acid: CH2=CH–COCH3 with NaOI, then H3O^+ → CH2=CH–COOH + CHI3. (2026)"],
 "Write the products when CH3–CH=C(CH3)–CO–CH3 is treated with NaOI.",
 "CH3–CH=C(CH3)–COONa and CHI3 (iodoform)\nThe CH3–CO– group is oxidised to COONa. The C=C bond is not affected.\nOn adding acid, the salt gives CH3–CH=C(CH3)–COOH (2-methylbut-2-enoic acid).",
 ["CH3–CH=C(CH3)–COONa/COONa/2-methylbut-2-enoic acid/CH3CH=C(CH3)COONa/CH3-CH=C(CH3)-COONa","CHI3/iodoform","C=C not affected/not affected"],"NaOI cuts off only the CH₃ of the CH₃–CO– group. KMnO₄ would also attack C=C.")
# ---------- tests
W(DT,'easy',1,"2026:56/2,56/4,VI,56/7 C,VI C;2025:56/2,56/4,56/S C;2024:56/3,56/4,56/S C;2023:56/1,56/2;2022:56/1,56/2,VI,56/6 C",
 ["Ethanal and propanone: Tollens' test. Ethanal gives a silver mirror; propanone does not. (2026 Compartment, 2022)","Pentanal and pentan-3-one: Tollens' test. Pentanal gives a silver mirror. (2024)","Butanal and butan-2-one: Tollens' test for butanal, or iodoform test for butan-2-one. (2025 Compartment, 2023)"],
 "Give a simple chemical test to distinguish between propanal and propanone.",
 "Warm each with Tollens' reagent (ammoniacal silver nitrate). Propanal gives a silver mirror; propanone does not.\nOR warm each with I2 and NaOH: propanone gives a yellow precipitate of iodoform; propanal does not.",
 ["Tollens' reagent/Tollens/iodoform/Fehling","silver mirror/yellow precipitate"],"Do not use the iodoform test for ethanal and propanone: both give it.")
W(DT,'easy',1,"2026:56/2;2025:56/5;2023:56/C C,VI C;2022:56/2,VI C",
 ["MCQ: pentan-2-one and pentan-3-one can be distinguished by the iodoform test. (2023 Compartment)"],
 "How will you distinguish between pentan-2-one and pentan-3-one by a chemical test?",
 "Iodoform test: warm each with I2 and NaOH. Pentan-2-one (it has CH3–CO–) gives a yellow precipitate of CHI3. Pentan-3-one does not.",
 ["iodoform/I2 and NaOH/I2 NaOH/iodine and NaOH","pentan-2-one gives/yellow precipitate"],"Tollens' test is of no use here, as both are ketones.")
W(DT,'easy',1,"2026:56/2;2024:56/3;2023:56/2;2022:56/2,56/4",
 ["MCQ: which reagent distinguishes acetophenone and benzophenone? I2 and NaOH. (2023)","Acetophenone and propiophenone, C6H5COCH2CH3: iodoform test. Only acetophenone gives the yellow precipitate. (2024)"],
 "How can you distinguish between acetophenone and benzophenone?",
 "Iodoform test: warm each with I2 and NaOH. Acetophenone, C6H5COCH3, gives a yellow precipitate of CHI3. Benzophenone, C6H5COC6H5, does not.",
 ["iodoform/I2 and NaOH/I2 NaOH/iodine and NaOH","acetophenone gives/yellow precipitate"],"2,4-DNP reacts with both ketones, so it cannot tell them apart.")
W(DT,'easy',1,"2025:56/5,VI C;2023:56/C C;2022:56/3",
 ["Benzaldehyde and propanone: propanone gives the iodoform test; benzaldehyde does not. (2023 Compartment)"],
 "Give a simple chemical test to distinguish between benzaldehyde and acetophenone.",
 "Iodoform test: warm each with I2 and NaOH. Acetophenone gives a yellow precipitate of CHI3; benzaldehyde does not.\nOR Tollens' test: benzaldehyde gives a silver mirror; acetophenone does not.",
 ["iodoform/Tollens/I2 NaOH/iodine and NaOH","yellow precipitate/silver mirror"],"Do not use Fehling's solution: benzaldehyde does not reduce it.")
W(DT,'medium',1,"2026:56/3,56/7 C;2025:VI,VI C;2024:56/2",
 ["Benzaldehyde and ethanal: ethanal gives the iodoform test (and Fehling's test); benzaldehyde gives neither. (2026 Compartment, 2024)"],
 "Give a chemical test to distinguish between ethanal and propanal.",
 "Iodoform test: warm each with I2 and NaOH. Ethanal (CH3CHO) gives a yellow precipitate of CHI3; propanal does not.",
 ["iodoform/I2 and NaOH/I2 NaOH/iodine and NaOH","ethanal gives/yellow precipitate"],"Tollens' and Fehling's tests are given by both, because both are aliphatic aldehydes.")
W(DT,'easy',1,"2026:VI C;2025:56/5,VI;2024:56/2,56/5,56/S C;2023:56/1,56/4,56/5,VI C",
 ["Ethanal and ethanoic acid: NaHCO3 gives effervescence only with ethanoic acid. (2024, 2023)","MCQ: CH3CH2CHO and CH3CH2COOH can be distinguished by the sodium bicarbonate test. (2025)"],
 "Write a chemical test to distinguish between benzoic acid and benzaldehyde.",
 "Add NaHCO3 solution to each. Benzoic acid gives brisk effervescence of CO2; benzaldehyde does not.\nOR warm each with Tollens' reagent: benzaldehyde gives a silver mirror.",
 ["NaHCO3/sodium bicarbonate/Tollens","effervescence/CO2/silver mirror"],"NaHCO₃ is the quickest test for a carboxylic acid.")
W(DT,'easy',1,"2026:VI;2025:56/S C;2024:56/4;2023:VI;2022:56/5",
 ["Benzaldehyde and phenol: neutral FeCl3 gives a violet colour with phenol only (or Tollens' test for benzaldehyde). (2025 Compartment)"],
 "Write a chemical test to distinguish between phenol and benzoic acid.",
 "Add neutral FeCl3 solution to each. Phenol gives a violet colour; benzoic acid does not.\nOR add NaHCO3: benzoic acid gives brisk effervescence of CO2; phenol does not.",
 ["neutral FeCl3/FeCl3/ferric chloride/NaHCO3","violet/effervescence"],"Phenol is too weak an acid to set free CO₂ from NaHCO₃.")
W(DT,'easy',1,"2026:56/1;2025:56/4",[],
 "Give a simple chemical test to distinguish between benzoic acid and ethyl benzoate.",
 "Add NaHCO3 solution to each. Benzoic acid gives brisk effervescence of CO2; ethyl benzoate does not.",
 ["NaHCO3/sodium bicarbonate/sodium hydrogencarbonate","effervescence/CO2"],"An ester has no acidic OH group, so it does not react with NaHCO₃.")
# ---------- carboxylic acids: preparation
W(CA,'easy',2,"2026:56/1;2025:56/2,56/4,VI C;2024:56/3,56/4;2023:56/2,56/3,56/4;2022:56/1",
 ["Toluene to benzoic acid: KMnO4/KOH and heat, then H3O^+. (2025, 2024, 2023)","Write the product of C6H5CH2CH3 with KMnO4/KOH, then acid: C6H5COOH. (2025, 2024, 2022)"],
 "How is ethylbenzene converted into benzoic acid?",
 "Heat it with alkaline KMnO4, then acidify:\nC6H5CH2CH3 → C6H5COOK, with KMnO4/KOH and heat\nC6H5COOK + H3O^+ → C6H5COOH",
 ["KMnO4/alkaline KMnO4","H3O+/acidify/acid","C6H5COOH/C6H5COOK/C6H5-COOH/C6H5-COOK"],"The whole side chain becomes COOH, whatever its length, if the benzylic carbon has at least one H.")
W(CV,'medium',2,"2026:56/1,56/5;2025:56/S C,VI C;2024:56/3;2023:56/3",[],
 "How is acetophenone converted into benzoic acid?",
 "Haloform reaction, then acid:\nC6H5COCH3 → C6H5COONa + CHI3, with I2 and NaOH (NaOI)\nC6H5COONa + H3O^+ → C6H5COOH\n(Heating with KMnO4/KOH and then adding acid also works.)",
 ["I2 and NaOH/NaOI/KMnO4/I2 NaOH/I2 + NaOH/iodine and NaOH","H3O+/acid","C6H5COOH/C6H5COONa/C6H5-COOH/C6H5-COONa"],"The acid has one carbon less than the ketone, which fits the haloform reaction.")
W(CA,'medium',2,"2026:56/5;2025:56/1,VI C;2024:56/1,56/2;2023:56/3;2022:56/2",
 ["Convert phenylmagnesium bromide to benzoic acid: dry ice (CO2), then H3O^+. (2024)","MCQ: CH3MgBr + CO2, then hydrolysis gives CH3COOH. (2024, 2022)","MCQ: propylmagnesium bromide + CO2, then acid gives C3H7COOH (butanoic acid). (2025)"],
 "How will you convert bromobenzene into benzoic acid?",
 "C6H5Br + Mg → C6H5MgBr, in dry ether\nC6H5MgBr + CO2 (dry ice) → C6H5COOMgBr\nC6H5COOMgBr + H3O^+ → C6H5COOH",
 ["Mg, dry ether/C6H5MgBr/dry ether","CO2/dry ice","H3O+"],"The acid has one carbon more than the Grignard reagent; the extra carbon comes from CO₂.")
W(CV,'medium',2,"2025:56/S C",[],
 "How will you convert benzyl chloride into phenylethanoic acid?",
 "C6H5CH2Cl + KCN → C6H5CH2CN + KCl\nC6H5CH2CN + H3O^+ → C6H5CH2COOH, on heating",
 ["KCN/NaCN","C6H5CH2CN/hydrolysis/H3O+/C6H5-CH2-CN","C6H5CH2COOH/C6H5-CH2-COOH"],"One more carbon is needed, so go through the cyanide.")
W(CA,'medium',3,"2026:56/7 C;2022:56/2",
 ["Product of benzamide, C6H5CONH2, with H3O^+ and heat: C6H5COOH (and NH4^+). (2022)"],
 "Complete the reactions:\n(a) C6H5CO–O–COCH3 + H2O →\n(b) C6H5COOC2H5 with H3O^+ →\n(c) CH3CH2CH2COOC2H5 with NaOH → A + C2H5OH; A with H3O^+ → B",
 "(a) C6H5COOH + CH3COOH\n(b) C6H5COOH + C2H5OH\n(c) A = CH3CH2CH2COONa (sodium butanoate), B = CH3CH2CH2COOH (butanoic acid)",
 ["C6H5COOH/benzoic acid/C6H5-COOH","CH3COOH/ethanoic acid/CH3-COOH","CH3CH2CH2COONa/sodium butanoate/CH3-CH2-CH2-COONa","CH3CH2CH2COOH/butanoic acid/CH3-CH2-CH2-COOH"],"Acid hydrolysis of an ester is reversible; alkaline hydrolysis goes to completion.")
# ---------- acidity
W(CA,'easy',2,"2026:56/2;2024:56/1,VI C;2023:56/C C,VI C;2022:56/2,56/3",
 ["Why is the pK_a of ClCH2COOH lower than that of CH3COOH? Cl has a –I effect, so ClCH2COOH is the stronger acid. (2023 Compartment)","Assertion–Reason: the pK_a of ethanoic acid is lower than that of ClCH2COOH; Cl shows –I effect and increases acidity. A is false, R is true. (2024)","Assertion–Reason: the pK_a of O2N–CH2–COOH is lower than that of CH3COOH; NO2 withdraws electrons and increases acidity. Both true, and R explains A. (2024)"],
 "Which is the stronger acid and why: FCH2COOH or CH3COOH?",
 "FCH2COOH is stronger.\nF withdraws electrons (–I effect). This spreads the negative charge and stabilises the conjugate base FCH2COO^-, so H^+ is lost more easily.",
 ["FCH2COOH/fluoroacetic acid/FCH2-COOH","–I effect/withdraws electrons/electron withdrawing/-I effect/inductive effect/electron-withdrawing/withdraws electron density","stabilises conjugate base/stabilises/conjugate base/more stable/stable"],"Stronger acid means larger K_a and smaller pK_a.")
W(CA,'easy',1,"2026:56/7 C;2024:56/1;2022:56/2",
 ["Assertion–Reason: fluoroacetic acid is a stronger acid than chloroacetic acid, because F withdraws electrons more than Cl. Both true, and R explains A. (2024)"],
 "Which acid is stronger and why: CH2FCOOH or CH2ClCOOH?",
 "CH2FCOOH. Fluorine is more electronegative and has a stronger –I effect than chlorine, so FCH2COO^- is more stable than ClCH2COO^-.",
 ["CH2FCOOH/FCH2COOH/FCH2-COOH","stronger –I effect/more electronegative/stronger I effect/-I effect/inductive effect"],"Order of strength: FCH2COOH > ClCH2COOH > BrCH2COOH > ICH2COOH. This is for halogen-substituted acids, not for HF, HCl, HBr and HI.")
W(CA,'medium',2,"2023:56/3;2022:56/2,56/3,56/6 C",
 ["Increasing acid strength of CH3COOH, ClCH2COOH and (CH3)2CHCOOH: (CH3)2CHCOOH < CH3COOH < ClCH2COOH. (2022)","Increasing acid strength of CCl3COOH, CF3COOH and (CH3)3C–COOH: (CH3)3C–COOH < CCl3COOH < CF3COOH. (2022)","Why is formic acid stronger than acetic acid? The CH3 group of acetic acid releases electrons (+I) and makes CH3COO^- less stable. (2023)"],
 "Arrange in increasing order of acid strength and give the reason: ClCH2COOH, Cl2CHCOOH, Cl3C–COOH.",
 "ClCH2COOH < Cl2CHCOOH < Cl3C–COOH\nEach Cl atom withdraws electrons (–I effect). More Cl atoms make the carboxylate ion more stable, so the acid is stronger.",
 ["ClCH2COOH < Cl2CHCOOH < Cl3CCOOH/ClCH2COOH Cl2CHCOOH Cl3C COOH","–I effect/withdraws electrons/-I effect/inductive effect/electron-withdrawing/withdraws electron density","more stable/stable"],"Alkyl groups do the opposite: their +I effect makes the acid weaker.")
W(CA,'medium',2,"2026:56/4;2025:VI C;2024:56/3;2023:56/3,56/5;2022:56/5,56/6 C",
 ["MCQ: lowest pK_a among CH3COOH, O2N–CH2–COOH, ClCH2COOH and HCOOH: O2N–CH2–COOH. (2023)","Decreasing acid strength: O2N–CH2–COOH > HCOOH > CH3COOH. (2024)","Increasing acid strength: CH3COOH < FCH2COOH < O2N–CH2–COOH. (2025 Compartment)","Increasing acid strength: CH3COOH < ClCH2COOH < FCH2COOH. (2022)","Increasing acid strength: C6H5COOH < FCH2COOH < O2N–CH2–COOH. (2022 Compartment)","Increasing acid strength: C6H5COOH < HCOOH < O2N–CH2–COOH < CF3–COOH. (2026)"],
 "Arrange in increasing order of acidic character: O2N–CH2–COOH, F–CH2–COOH, NC–CH2–COOH. Give the reason.",
 "F–CH2–COOH < NC–CH2–COOH < O2N–CH2–COOH\nA stronger electron-withdrawing group (–I effect) makes the carboxylate ion more stable and the acid stronger. The –I effect increases as F < CN < NO2.",
 ["F–CH2–COOH < NC–CH2–COOH < O2N–CH2–COOH/F CN NO2","–I effect/electron-withdrawing/-I effect/inductive effect","more stable/stable"],"NCERT order of the effect on acid strength: F < CN < NO₂ < CF₃.")
W(CA,'medium',2,"2026:56/5,56/7 C;2024:56/4,56/S C;2023:56/C C;2022:56/4",
 ["Which is stronger: CH2FCH2CH2COOH or CH3CHFCH2COOH? CH3CHFCH2COOH, because F is closer to COOH. (2026 Compartment, 2024, 2023 Compartment)","Increasing acid strength of CH3CH(Br)CH2COOH, (CH3)2CHCOOH and CH3CH2CH(Br)COOH: (CH3)2CHCOOH < CH3CH(Br)CH2COOH < CH3CH2CH(Br)COOH. (2026, 2022)"],
 "Arrange in increasing order of acid strength and give the reason: CH3CH2CH2COOH, BrCH2CH2CH2COOH, CH3CHBrCH2COOH, CH3CH2CHBrCOOH.",
 "CH3CH2CH2COOH < BrCH2CH2CH2COOH < CH3CHBrCH2COOH < CH3CH2CHBrCOOH\nBr has a –I effect, which becomes weaker with distance. The closer Br is to the COOH group, the stronger the acid.",
 ["CH3CH2CH2COOH < BrCH2CH2CH2COOH < CH3CHBrCH2COOH < CH3CH2CHBrCOOH","–I effect/-I effect/inductive effect","closer/distance/nearer/close"],"α-halogen acid > β-halogen acid > γ-halogen acid > acid without halogen.")
W(CA,'medium',2,"2026:56/7 C;2024:56/1,56/S C,VI C;2023:56/4;2022:56/2,56/3,56/4,56/5",
 ["Why is 4-nitrobenzoic acid stronger than benzoic acid? NO2 withdraws electrons and stabilises the carboxylate ion. (2022)","Which is stronger: p-F3C–C6H4–COOH or p-H3C–C6H4–COOH? The CF3 acid, because CF3 withdraws electrons. (2026 Compartment, 2023)","Which is stronger: p-nitrobenzoic acid or p-methylbenzoic acid? p-Nitrobenzoic acid. (2024 Compartment)","MCQ: strongest among p-Cl–, p-OH–, p-NO2– and unsubstituted benzoic acid: p-O2N–C6H4–COOH. (2024)","Increasing order: 4-methoxybenzoic < benzoic < 4-nitrobenzoic < 2,4-dinitrobenzoic acid. (2022)"],
 "Arrange in increasing order of acid strength and give the reason: benzoic acid, 4-methoxybenzoic acid, 4-nitrobenzoic acid, 3,4-dinitrobenzoic acid.",
 "4-Methoxybenzoic acid < benzoic acid < 4-nitrobenzoic acid < 3,4-dinitrobenzoic acid\nThe NO2 group withdraws electrons and stabilises the carboxylate ion, so it increases acidity. The OCH3 group at the para position releases electrons and decreases acidity.",
 ["4-methoxybenzoic acid < benzoic acid < 4-nitrobenzoic acid < 3,4-dinitrobenzoic acid","withdraws electrons/electron withdrawing/electron-withdrawing/withdraws electron density","releases electrons/electron releasing/electron donating/electron-releasing/electron-donating/donates electrons"],"Two NO₂ groups pull more strongly than one.")
W(CA,'medium',2,"2026:VI C;2025:56/5,56/6;2023:56/2,VI;2022:56/2,VI",
 ["Why is ethanoic acid a stronger acid than ethanol? The ethanoate ion is stabilised by resonance; the ethoxide ion is not. (2025)","Which is stronger, phenol or CH3COOH? CH3COOH. (2022)"],
 "Why is a carboxylic acid a stronger acid than phenol?",
 "In the carboxylate ion, the negative charge is shared equally by two electronegative oxygen atoms (two equivalent resonance structures). In the phenoxide ion, the charge is on one oxygen and on the less electronegative carbon atoms of the ring. So the carboxylate ion is more stable.",
 ["two oxygen atoms/two electronegative/two oxygens/equivalent resonance structures/two equivalent","carboxylate ion more stable/more stable","phenoxide"],"Count of resonance structures is not enough: phenoxide has more, but they are not equivalent.")
W(CA,'hard',1,"2025:56/7",[],
 "A vinyl group joined directly to COOH should lower the acidity because of resonance, but it actually raises it. Why?",
 "The COOH group is joined to an sp2 carbon. An sp2 carbon is more electronegative than an sp3 carbon, so it withdraws electrons and stabilises the carboxylate ion.",
 ["sp2 carbon/sp2/sp2 hybridised","more electronegative/electronegative"],"The same reason works for a phenyl group: benzoic acid is stronger than acetic acid.")
# ---------- reactions of acids
W(CA,'medium',2,"2026:56/2,VI C;2025:56/5,VI,VI C;2024:56/3,VI C;2023:56/1,56/3,56/5,56/C C,VI C;2022:56/2,56/3,56/6 C,VI C",
 ["Ethanoic acid to 2-chloroethanoic acid: Cl2 with red P, then H2O → ClCH2COOH. (2025, 2022, 2022 Compartment)","Propanoic acid to 2-chloropropanoic acid: Cl2/red P, then H2O → CH3CHClCOOH. (2023)","Assertion–Reason: acetic acid but not formic acid can be halogenated with red P and Cl2; acetic acid is a weaker acid than formic acid. Both true, but R does not explain A: formic acid has no α-hydrogen. (2023)"],
 "Write the general equation for Hell–Volhard–Zelinsky (HVZ) reaction. Which acids give it?",
 "R–CH2–COOH → R–CH(X)–COOH, with (i) X2/red phosphorus (ii) H2O; X = Cl or Br\nOnly acids that have an α-hydrogen give this reaction. The product is an α-halo acid.",
 ["R–CH(X)–COOH/α-halo acid/RCH(X)COOH/R-CH(X)-COOH/RCH(X)-COOH","red phosphorus/red P","X2/Cl2/Br2","α-hydrogen/hydrogen/alpha hydrogen/alpha-hydrogen/α-H"],"The halogen always goes to the carbon next to COOH.")
W(CV,'medium',2,"2022:56/5",[],
 "How will you convert propan-1-ol into 2-bromopropanoic acid?",
 "CH3CH2CH2OH → CH3CH2COOH, with alkaline KMnO4, then H3O^+ (or Jones reagent)\nCH3CH2COOH → CH3CH(Br)COOH, with (i) Br2/red phosphorus (ii) H2O",
 ["KMnO4/CrO3/Jones","CH3CH2COOH/propanoic acid/CH3-CH2-COOH","Br2/red phosphorus/Br2 red P"],"Bromine on the carbon next to COOH points to the HVZ reaction.")
W(CA,'easy',2,"2026:56/5,VI,VI C;2025:56/1,56/6;2024:56/1,56/2;2023:56/2,VI C;2022:56/2,56/3",
 ["Sodium benzoate heated with soda lime gives benzene. (2026, and as an MCQ in 2024)","Benzoic acid to benzene: NaOH gives sodium benzoate; then NaOH + CaO and heat. (2026, 2023)","Sodium cyclohexanecarboxylate + NaOH/CaO with heat: cyclohexane. (2022)","Propanoic acid to ethane: NaOH, then soda lime with heat. (2025)"],
 "What is decarboxylation? Write the reaction with an example.",
 "Loss of CO2 from a carboxylic acid is called decarboxylation. The sodium salt of the acid is heated with soda lime (NaOH + CaO).\nCH3COONa + NaOH → CH4 + Na2CO3, with CaO and heat",
 ["loss of CO2/CO2/removal of CO2","soda lime/NaOH CaO","CH4/Na2CO3/hydrocarbon"],"The hydrocarbon has one carbon less than the acid.")
M(CA,'easy',"2025:56/2,56/5;2024:56/1",
 ["CH3COOH + PCl5 → R. R = CH3COCl, ethanoyl chloride. (2025)","Cyclohexane-1,2-dicarboxylic acid with SOCl2 and heat: both COOH groups become COCl, giving cyclohexane-1,2-dicarbonyl chloride. (2025)"],
 "What does acetic acid give with PCl5?",
 ["ClCH2COCl","ClCH2COOH","CCl3COOH","CH3COCl"],3,
 "PCl5 replaces the OH of COOH by Cl: CH3COOH + PCl5 → CH3COCl + POCl3 + HCl.\nKey idea: The change takes place in the COOH group, not in the CH3 group.",["Cl2 with red P puts Cl on the α-carbon; PCl5 and SOCl2 do not."])
W(CA,'medium',1,"2026:56/3,VI C;2025:56/6",
 ["What is acetylation? Putting an acetyl group, CH3CO–, in place of an H atom, using acetyl chloride or acetic anhydride, e.g. salicylic acid → aspirin. (2026 Compartment)"],
 "Write the product when ethanoic acid is heated with P2O5 (or P4O10).",
 "2CH3COOH → (CH3CO)2O + H2O\nEthanoic anhydride is formed, because P2O5 removes water.",
 ["(CH3CO)2O/ethanoic anhydride/acetic anhydride/(CH3-CO)2O"],"Two acid molecules lose one molecule of water.")
W(CA,'medium',2,"2026:56/4;2025:56/5,56/6,56/7;2022:56/2",
 ["Ethanoic acid to ethanamide: NH3, then heat → CH3CONH2. (2022)","P + NH3 → CH3COO^-NH4^+; this on heating gives Q; P + PCl5 gives R. P = CH3COOH, Q = CH3CONH2, R = CH3COCl. (2025)","Benzene-1,2-dicarboxamide (phthalamide) on strong heating: phthalimide + NH3. (2025)"],
 "What happens when phthalic acid is treated with NH3 and then heated strongly? Write the reactions.",
 "Phthalic acid + 2NH3 → ammonium phthalate\nAmmonium phthalate → phthalamide + 2H2O, on heating\nPhthalamide → phthalimide + NH3, on strong heating\nThe final product is phthalimide.",
 ["ammonium phthalate","phthalamide","phthalimide"],"An acid with one COOH stops at the amide: CH₃COOH → CH₃COONH₄ → CH₃CONH₂.")
W(CA,'medium',2,"2026:56/4,56/7 C;2025:56/7;2024:56/4;2022:56/4",
 ["Assertion–Reason: aromatic carboxylic acids do not undergo Friedel–Crafts reaction; the COOH group is deactivating and AlCl3 gets bonded to it. Both true, and R explains A. (2026 Compartment, 2024)"],
 "Why does benzoic acid not undergo Friedel–Crafts reaction?",
 "(1) The carboxyl group is deactivating: it withdraws electrons from the benzene ring.\n(2) The catalyst AlCl3 (a Lewis acid) gets bonded to the carboxyl group.",
 ["deactivating/withdraws electrons/electron-withdrawing/withdraws electron density","AlCl3/catalyst","bonded/bonds/forms a bond/bonding/complex"],"Aniline and nitrobenzene also fail to give this reaction.")
W(CA,'medium',2,"2024:56/3,VI;2023:56/1,56/5",
 ["Product of benzoic acid with Br2/FeBr3: 3-bromobenzoic acid. (2024)","Assertion–Reason: bromination of benzoic acid gives m-bromobenzoic acid; the COOH group increases the electron density at the meta position. A is true, R is false. (2023)","Assertion–Reason: the same assertion; the COOH group is deactivating and meta-directing. Both true, and R explains A. (2024)"],
 "Why is the carboxyl group in benzoic acid meta-directing?",
 "The COOH group withdraws electrons from the ring by resonance. This lowers the electron density mainly at the ortho and para positions. The meta position has relatively more electron density, so the electrophile attacks there.",
 ["withdraws electrons/electron withdrawing/electron-withdrawing/withdraws electron density","ortho and para","meta"],"It does not increase electron density at meta; it only lowers it less there.")
W(AH,'medium',1,"2024:VI C;2022:56/2",[],
 "What happens when benzaldehyde is treated with a mixture of conc. HNO3 and conc. H2SO4 at 273–283 K?",
 "m-Nitrobenzaldehyde (3-nitrobenzaldehyde) is formed by nitration of the ring. The CHO group is deactivating and meta-directing.",
 ["m-nitrobenzaldehyde/3-nitrobenzaldehyde","meta-directing/meta"],"This is electrophilic substitution in the ring; the CHO group itself does not change.")
# ---------- conversions
W(CV,'medium',2,"2026:56/2;2024:56/3,56/S C;2022:56/5,VI",[],
 "How will you convert benzoic acid into benzaldehyde?",
 "C6H5COOH + SOCl2 → C6H5COCl + SO2 + HCl\nC6H5COCl + H2 → C6H5CHO + HCl, with Pd–BaSO4 (Rosenmund reduction)",
 ["SOCl2/PCl5","C6H5COCl/benzoyl chloride/C6H5-COCl","Pd–BaSO4/Pd/Pd-BaSO4"],"Acids are not reduced directly to aldehydes; go through the acid chloride.")
W(CV,'medium',2,"2026:56/2;2024:56/S C",[],
 "How will you convert propanone into propene?",
 "CH3COCH3 → CH3CH(OH)CH3, with NaBH4 or LiAlH4\nCH3CH(OH)CH3 → CH3CH=CH2 + H2O, on heating with conc. H2SO4 (or 85% H3PO4) at 440 K",
 ["NaBH4/LiAlH4/H2 Ni","propan-2-ol/CH3CH(OH)CH3/CH3-CH(OH)-CH3","conc. H2SO4/H3PO4/H2SO4"],"First reduce C=O to CH–OH, then remove water.")
W(CV,'hard',3,"2025:56/2;2024:56/3;2023:VI",
 ["Convert ethanol to propan-2-ol: PCC gives ethanal; then CH3MgBr and H3O^+. (2025, 2023)"],
 "How will you convert ethanal into propanone?",
 "CH3CHO + CH3MgBr → CH3CH(OMgBr)CH3, in dry ether\nCH3CH(OMgBr)CH3 + H3O^+ → CH3CH(OH)CH3\nCH3CH(OH)CH3 → CH3COCH3, with CrO3 (or Cu at 573 K)",
 ["CH3MgBr","propan-2-ol/CH3CH(OH)CH3/CH3-CH(OH)-CH3","CrO3/Cu/oxidation"],"Aldehyde + Grignard gives a secondary alcohol, and oxidation then gives a ketone with one more carbon.")
W(CV,'hard',3,"2025:56/2",[],
 "How will you convert propanal into 2-hydroxypropanoic acid?",
 "CH3CH2CHO → CH3CH2COOH, with KMnO4/H^+\nCH3CH2COOH → CH3CH(Cl)COOH, with Cl2/red P, then H2O (HVZ reaction)\nCH3CH(Cl)COOH → CH3CH(OH)COOH, with aqueous NaOH, then H3O^+",
 ["KMnO4/K2Cr2O7/oxidation","Cl2, red P/HVZ/Br2 red P","aqueous NaOH/aqueous KOH/NaOH"],"The number of carbons does not change, so the cyanohydrin route (one extra carbon) is wrong here.")
W(CV,'hard',3,"2025:56/4",[],
 "How will you convert benzaldehyde into (a) benzophenone (b) 3-phenylpropan-1-ol?",
 "(a) C6H5CHO → C6H5COOH, with K2Cr2O7/H^+\nC6H5COOH → C6H5COCl, with SOCl2\nC6H5COCl + C6H6 → C6H5COC6H5 + HCl, with anhydrous AlCl3\n(b) C6H5CHO + CH3CHO → C6H5CH=CH–CHO + H2O, with dilute NaOH and heat\nC6H5CH=CH–CHO + 2H2 → C6H5CH2CH2CH2OH, with Ni",
 ["K2Cr2O7/KMnO4","SOCl2","AlCl3","CH3CHO/dilute NaOH/CH3-CHO","H2, Ni/2H2/Ni"],"In (b), two extra carbons come from ethanal; H₂/Ni then reduces both C=C and CHO.")
# ---------- unknown compounds
W(CV,'hard',3,"2023:56/3;2022:56/1,VI",
 ["The same compound was also tested with NaHSO3: CH3C(OH)(SO3Na)CH2CH2CH3 forms. (2022)","MCQ: C5H10O forms a phenylhydrazone, gives negative Tollens' and iodoform tests, and is reduced to n-pentane: pentan-3-one. (2023)"],
 "Compound X, C5H10O, forms a 2,4-DNP derivative, does not reduce Tollens' reagent but gives the iodoform test. On vigorous oxidation it gives ethanoic acid and propanoic acid.\n(a) Identify X.\n(b) Write its product with 2,4-DNP.\n(c) Write its products with I2 and NaOH.",
 "2,4-DNP positive → C=O group. Tollens' negative → ketone. Iodoform positive → CH3–CO–.\n(a) X = CH3COCH2CH2CH3, pentan-2-one\n(b) CH3CH2CH2C(CH3)=N–NH–C6H3(NO2)2, with NO2 at positions 2 and 4\n(c) CH3CH2CH2COONa + CHI3",
 ["pentan-2-one/CH3COCH2CH2CH3/CH3-CO-CH2-CH2-CH3","C=N–NH/N NH C6H3","CH3CH2CH2COONa/sodium butanoate/CH3-CH2-CH2-COONa","CHI3/iodoform"],"Oxidation breaks the C–C bond on the CH₂ side of C=O: 2 + 3 carbons.")
W(CV,'hard',3,"2026:56/1;2025:56/7;2023:56/3",
 ["Structure that gives negative Tollens' and iodoform tests but undergoes aldol condensation: pentan-3-one, CH3CH2COCH2CH3. (2026)"],
 "Compound X has the formula C5H10O. Write its structure if it:\n(a) gives a positive iodoform test\n(b) shows Cannizzaro reaction\n(c) reduces Tollens' reagent and has a chiral carbon",
 "(a) CH3COCH2CH2CH3 (pentan-2-one) or CH3COCH(CH3)2 (3-methylbutan-2-one)\n(b) (CH3)3C–CHO (2,2-dimethylpropanal), which has no α-hydrogen\n(c) CH3CH2CH(CH3)CHO (2-methylbutanal); C-2 is chiral",
 ["pentan-2-one/3-methylbutan-2-one/CH3COCH2CH2CH3/CH3-CO-CH2-CH2-CH3","(CH3)3C–CHO/2,2-dimethylpropanal/(CH3)3CCHO/(CH3)3C-CHO","2-methylbutanal/CH3CH2CH(CH3)CHO/CH3-CH2-CH(CH3)-CHO"],"Iodoform → CH₃CO–; Cannizzaro → no α-H; Tollens → CHO; chiral → four different groups.")
W(CV,'hard',3,"2025:56/4,56/5",
 ["Compound A, C4H8O, with the same tests: A = butan-2-one, B = CHI3 (triiodomethane), C = ethanoic acid. (2025)"],
 "Aromatic compound A, C8H8O, gives the 2,4-DNP test but not Tollens' or Fehling's test. With NaOH and I2 it gives a yellow precipitate B. Drastic oxidation gives a carboxylic acid C, C7H6O2. Identify A, B and C and write the reactions.",
 "A = C6H5COCH3, acetophenone (1-phenylethanone)\nB = CHI3, iodoform (triiodomethane)\nC = C6H5COOH, benzoic acid\nC6H5COCH3 + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O\nC6H5COCH3 → C6H5COOH, with KMnO4/KOH, then H3O^+",
 ["C6H5COCH3/acetophenone/1-phenylethanone/C6H5-CO-CH3","CHI3/iodoform","C6H5COOH/benzoic acid/C6H5-COOH"],"2,4-DNP positive and Tollens' negative means a ketone; a yellow precipitate means CH₃–CO–.")
W(CV,'hard',4,"2025:56/S C",[],
 "Compound P (C8H10O) is oxidised to Q. Q is also formed from benzene and acetyl chloride with anhydrous AlCl3. Q with I2 and aqueous NaOH gives R and a yellow compound S. Identify P, Q, R and S.",
 "P = C6H5CH(OH)CH3, 1-phenylethanol\nQ = C6H5COCH3, acetophenone\nR = C6H5COONa, sodium benzoate\nS = CHI3, iodoform",
 ["1-phenylethanol/C6H5CH(OH)CH3/C6H5-CH(OH)-CH3","acetophenone/C6H5COCH3/C6H5-CO-CH3","sodium benzoate/C6H5COONa/C6H5-COONa","iodoform/CHI3/I2 NaOH/iodine and NaOH"],"Start from the clue you know: benzene + CH₃COCl is Friedel–Crafts acylation, so Q is a ketone.")
W(CV,'medium',3,"2022:56/4",[],
 "Compound A (C2H4O) is oxidised to B (C2H4O2). A gives the iodoform reaction and reacts with HCN to form C. C on hydrolysis gives 2-hydroxypropanoic acid. Identify A, B and C and write the reactions.",
 "A = CH3CHO (ethanal), B = CH3COOH (ethanoic acid), C = CH3CH(OH)CN (ethanal cyanohydrin)\nCH3CHO → CH3COOH, with [O]\nCH3CHO + 3I2 + 4NaOH → HCOONa + CHI3 + 3NaI + 3H2O\nCH3CHO + HCN → CH3CH(OH)CN\nCH3CH(OH)CN → CH3CH(OH)COOH, with H3O^+",
 ["CH3CHO/ethanal/CH3-CHO","CH3COOH/ethanoic acid/CH3-COOH","CH3CH(OH)CN/cyanohydrin/CH3-CH(OH)-CN","CHI3/iodoform"],"Ethanal is the only aldehyde that gives iodoform.")
W(CV,'medium',2,"2025:VI;2024:VI;2023:VI",
 ["The same question with C4H8O: A = butanal, B = butan-2-one. B with NaOH and I2 gives CH3CH2COONa + CHI3. (2025)"],
 "A and B are functional isomers of formula C3H6O. On heating with NaOH and I2, B gives a yellow precipitate of iodoform but A does not. Identify A and B.",
 "A = CH3CH2CHO, propanal\nB = CH3COCH3, propanone\nOnly propanone has the CH3–CO– group.",
 ["propanal/CH3CH2CHO/CH3-CH2-CHO","propanone/CH3COCH3/acetone/CH3-CO-CH3"],"Functional isomers have the same formula but different functional groups.")
W(CV,'medium',3,"2023:56/1;2022:56/6 C",
 ["A (C3H8O) heated with Cu at 573 K gives B. B does not reduce Fehling's solution but gives a yellow precipitate C with I2/NaOH: A = propan-2-ol, B = propanone, C = CHI3. (2023)"],
 "Alcohol A, C3H8O, on oxidation gives B. B gives a negative Tollens' test. B gives C with hydrazine, and a yellow precipitate D with NaOH and I2. Identify A, B, C and D.",
 "A = CH3CH(OH)CH3, propan-2-ol\nB = CH3COCH3, propanone\nC = (CH3)2C=N–NH2, propanone hydrazone\nD = CHI3, iodoform",
 ["propan-2-ol/CH3CH(OH)CH3/CH3-CH(OH)-CH3","propanone/CH3COCH3/acetone/CH3-CO-CH3","hydrazone/(CH3)2C=N–NH2/(CH3)2C=NNH2/(CH3)2C=N-NH2","iodoform/CHI3/I2 NaOH/iodine and NaOH"],"Propan-1-ol would give propanal, which reduces Tollens' reagent.")
W(CV,'hard',4,"2023:56/C C",[],
 "Compound A undergoes Rosenmund reduction to give B, C7H6O. B does not give Fehling's test but reacts with conc. NaOH to give C and D. Identify A, B, C and D and write the reactions.",
 "A = C6H5COCl (benzoyl chloride), B = C6H5CHO (benzaldehyde)\nC = C6H5CH2OH (benzyl alcohol), D = C6H5COONa (sodium benzoate)\nC6H5COCl + H2 → C6H5CHO + HCl, with Pd–BaSO4\n2C6H5CHO + NaOH → C6H5CH2OH + C6H5COONa",
 ["C6H5COCl/benzoyl chloride/C6H5-COCl","C6H5CHO/benzaldehyde/C6H5-CHO","C6H5CH2OH/benzyl alcohol/C6H5-CH2OH","C6H5COONa/sodium benzoate/C6H5-COONa"],"No Fehling's test plus Cannizzaro reaction points to an aromatic aldehyde.")
W(CV,'medium',4,"2023:56/C C",[],
 "Compound A (C2H6O) is oxidised by PCC to B. B with dilute alkali gives a β-hydroxy aldehyde C. B on oxidation with KMnO4 gives D. Identify A, B, C and D and write the equations.",
 "A = CH3CH2OH (ethanol), B = CH3CHO (ethanal)\nC = CH3CH(OH)CH2CHO (3-hydroxybutanal), D = CH3COOH (ethanoic acid)\nCH3CH2OH → CH3CHO, with PCC\n2CH3CHO → CH3CH(OH)CH2CHO, with dilute NaOH\nCH3CHO → CH3COOH, with KMnO4",
 ["ethanol/CH3CH2OH/CH3-CH2OH","ethanal/CH3CHO/CH3-CHO","3-hydroxybutanal/CH3CH(OH)CH2CHO/CH3-CH(OH)-CH2-CHO","ethanoic acid/CH3COOH/CH3-COOH"],"The printed paper used the letter C twice; the acid is called D here, as in the marking scheme.")
W(CV,'hard',3,"2025:56/1;2023:56/1",[],
 "An alkene A, C5H10, gives B and C on ozonolysis. B gives Fehling's test and also reacts with I2 and NaOH. C does not give Fehling's test but forms iodoform. Identify A, B and C.",
 "B is an aldehyde with CH3–CO–, so B = CH3CHO (ethanal)\nC is a methyl ketone with the other three carbons, so C = CH3COCH3 (propanone)\nA = (CH3)2C=CH–CH3 (2-methylbut-2-ene)",
 ["2-methylbut-2-ene/(CH3)2C=CHCH3/(CH3)2C=CH-CH3","ethanal/CH3CHO/CH3-CHO","propanone/CH3COCH3/acetone/CH3-CO-CH3"],"Join the two C=O carbons by a double bond to get the alkene back.")
W(CV,'hard',3,"2023:56/5",[],
 "Compound A, C5H8O2, is reduced to n-pentane by hydrazine followed by NaOH and glycol. It forms a dioxime with hydroxylamine and gives positive iodoform and Tollens' tests. Identify A and write its reactions in the two tests.",
 "A straight chain, two C=O groups, one CH3–CO– and one CHO:\nA = CH3–CO–CH2–CH2–CHO, 4-oxopentanal\nTollens': CH3COCH2CH2CHO + 2[Ag(NH3)2]^+ + 3OH^- → CH3COCH2CH2COO^- + 2Ag + 4NH3 + 2H2O\nIodoform: CH3COCH2CH2CHO + I2/NaOH → CHI3 + NaOOC–CH2CH2–COONa (the CHO group is also oxidised)",
 ["4-oxopentanal/CH3COCH2CH2CHO/CH3-CO-CH2-CH2-CHO","CHI3/iodoform","CH3COCH2CH2COO-/Ag/silver"],"Dioxime means two C=O groups; Tollens' test shows that one of them is CHO.")
W(CV,'hard',3,"2023:56/5",[],
 "Compound A, C4H8O2, gives B and C on acid hydrolysis. Oxidation of C with acidified KMnO4 also gives B. The sodium salt of B gives methane with soda lime.\n(a) Identify A, B and C.\n(b) Which of B and C has the higher boiling point? Why?",
 "(a) Methane comes from CH3COONa, so B = CH3COOH (ethanoic acid)\nC = CH3CH2OH (ethanol)\nA = CH3COOC2H5 (ethyl ethanoate)\n(b) B, because ethanoic acid has more extensive hydrogen bonding and forms dimers.",
 ["ethyl ethanoate/CH3COOC2H5/ethyl acetate/CH3-COOC2H5","ethanoic acid/CH3COOH/acetic acid/CH3-COOH","ethanol/CH3CH2OH/C2H5OH/CH3-CH2OH","hydrogen bonding/hydrogen bonds/dimers/H-bonding/H-bonds/H bonds/H bonding"],"If the alcohol can be oxidised to the same acid, the ester has equal carbon numbers on both sides.")
W(CV,'hard',5,"2025:56/1",[],
 "Compound A, C8H16O2, is hydrolysed by dilute H2SO4 to an acid B and an alcohol C. Oxidation of C with chromic acid gives B. C on dehydration gives but-1-ene. Identify A, B and C and write the equations.",
 "A = CH3CH2CH2COOCH2CH2CH2CH3 (butyl butanoate)\nB = CH3CH2CH2COOH (butanoic acid)\nC = CH3CH2CH2CH2OH (butan-1-ol)\nCH3CH2CH2COOC4H9 + H2O → CH3CH2CH2COOH + C4H9OH, with dilute H2SO4\nCH3CH2CH2CH2OH → CH3CH2CH2COOH, with chromic acid\nCH3CH2CH2CH2OH → CH3CH2CH=CH2 + H2O, with conc. H2SO4 and heat",
 ["butyl butanoate/CH3CH2CH2COOCH2CH2CH2CH3/CH3-CH2-CH2-COO-CH2-CH2-CH2-CH3","butanoic acid/CH3CH2CH2COOH/CH3-CH2-CH2-COOH","butan-1-ol/CH3CH2CH2CH2OH/CH3-CH2-CH2-CH2OH"],"But-1-ene and an acid with the same carbon number show that C is a primary alcohol with four carbons.")
W(CV,'hard',3,"2024:56/1",[],
 "Compound A (C6H12O2) with LiAlH4 gives B and C. B with PCC gives D. D with dilute NaOH and then heat gives E. E on catalytic hydrogenation gives C. D is oxidised to a monobasic acid F of molar mass 60. Identify A to F.",
 "F = CH3COOH (molar mass 60)\nD = CH3CHO (ethanal), B = CH3CH2OH (ethanol)\nE = CH3CH=CHCHO (but-2-enal)\nC = CH3CH2CH2CH2OH (butan-1-ol)\nA = CH3COOCH2CH2CH2CH3 (butyl ethanoate) or CH3CH2CH2COOCH2CH3 (ethyl butanoate)",
 ["butyl ethanoate/ethyl butanoate/CH3COOCH2CH2CH2CH3/CH3CH2CH2COOCH2CH3/butyl acetate/CH3-COO-CH2-CH2-CH2-CH3/CH3-CH2-CH2-COO-CH2-CH3","ethanol/CH3CH2OH/CH3-CH2OH","butan-1-ol/CH3CH2CH2CH2OH/CH3-CH2-CH2-CH2OH","ethanal/CH3CHO/CH3-CHO","but-2-enal/CH3CH=CHCHO/CH3-CH=CH-CHO","CH3COOH/ethanoic acid/CH3-COOH"],"Start from F, molar mass 60, and work backwards. Both esters are correct, because LiAlH4 gives ethanol and butan-1-ol from each of them.")
W(CV,'hard',4,"2026:56/4,56/5,56/7 C;2024:56/5",
 ["C8H8O with the same tests, giving benzene-1,2-dicarboxylic acid: 2-methylbenzaldehyde. Cannizzaro products: 2-methylbenzyl alcohol and sodium 2-methylbenzoate. (2026)","The 2024 paper said that this compound reduces Fehling's solution. Aromatic aldehydes do not give Fehling's test. (2024)"],
 "Compound A, C9H10O, forms a 2,4-DNP derivative, reduces Tollens' reagent and undergoes Cannizzaro reaction. On vigorous oxidation it gives benzene-1,2-dicarboxylic acid. Identify A and write its reactions with Tollens' reagent, 2,4-DNP and conc. NaOH.",
 "A = o-C2H5–C6H4–CHO, 2-ethylbenzaldehyde\nTollens': C2H5C6H4CHO + 2[Ag(NH3)2]^+ + 3OH^- → C2H5C6H4COO^- + 2Ag + 4NH3 + 2H2O\n2,4-DNP: C2H5C6H4CHO + H2N–NH–C6H3(NO2)2 → C2H5C6H4CH=N–NH–C6H3(NO2)2 + H2O\nCannizzaro: 2C2H5C6H4CHO + NaOH → C2H5C6H4CH2OH + C2H5C6H4COONa",
 ["2-ethylbenzaldehyde/o-ethylbenzaldehyde","C2H5C6H4COO-/2Ag/silver","C2H5C6H4CH2OH/C2H5C6H4-CH2OH","C2H5C6H4COONa/C2H5C6H4-COONa"],"The 1,2-diacid shows two side chains on neighbouring ring carbons: one is CHO, the other holds the remaining carbons. The Fehling's clue in the 2024 paper is wrong: aromatic aldehydes do not reduce it.")
W(CV,'hard',3,"2025:56/6",[],
 "Compound A, C4H5N, gives B with DIBAL-H followed by hydrolysis. B gives Tollens' test but not the iodoform test. B is also formed when ethanal is treated with dilute NaOH and heated. Identify A and B and write the reaction of A.",
 "Ethanal gives but-2-enal by aldol condensation, so B = CH3CH=CH–CHO (but-2-enal)\nA = CH3CH=CH–CN (but-2-enenitrile)\nCH3CH=CH–CN → CH3CH=CH–CHO, with (i) DIBAL-H (ii) H2O",
 ["but-2-enal/CH3CH=CHCHO/CH3-CH=CH-CHO","but-2-enenitrile/CH3CH=CHCN/CH3CH=CH–CN/CH3-CH=CH-CN/CH3CH=CH-CN","DIBAL-H"],"DIBAL-H does not touch the C=C bond.")
W(CV,'hard',3,"2026:56/3",[],
 "Compound A, C3H5N, reacts with C6H5MgBr and then water to give B. B gives an orange-red precipitate with 2,4-DNP but no iodoform, Tollens' or Fehling's test. Drastic oxidation of B gives an acid C, C7H6O2. Identify A, B and C and write the reaction of A.",
 "A = CH3CH2CN (propanenitrile)\nB = C6H5COCH2CH3 (1-phenylpropan-1-one, propiophenone)\nC = C6H5COOH (benzoic acid)\nCH3CH2CN + C6H5MgBr → CH3CH2C(C6H5)=NMgBr, in dry ether\nCH3CH2C(C6H5)=NMgBr + H3O^+ → C6H5COCH2CH3",
 ["propanenitrile/CH3CH2CN/CH3-CH2-CN","1-phenylpropan-1-one/propiophenone/C6H5COCH2CH3/C6H5-CO-CH2-CH3","benzoic acid/C6H5COOH/C6H5-COOH"],"No iodoform test means the ketone has no CH₃–CO– group, so it cannot be a methyl ketone.")
W(CV,'medium',3,"2025:56/2;2023:56/1",
 ["CH3COOH + SOCl2 → A; A + H2/Pd–BaSO4 → B; B + H2N–NH2 → C: A = CH3COCl, B = CH3CHO, C = CH3CH=N–NH2. (2025)"],
 "Identify A to D:\nCH3COOH + PCl5 → A\nA + H2 (Pd–BaSO4) → B\nB + CH3MgBr, then H3O^+ → C\nB + LiAlH4 → D",
 "A = CH3COCl (ethanoyl chloride)\nB = CH3CHO (ethanal)\nC = CH3CH(OH)CH3 (propan-2-ol)\nD = CH3CH2OH (ethanol)",
 ["CH3COCl/ethanoyl chloride/acetyl chloride/CH3-COCl","CH3CHO/ethanal/CH3-CHO","propan-2-ol/CH3CH(OH)CH3/CH3-CH(OH)-CH3","ethanol/CH3CH2OH/CH3-CH2OH"],"Name the reaction at each arrow first: acid chloride, Rosenmund, Grignard, reduction.")
W(CV,'medium',2,"2024:56/S C",[],
 "Identify A, B, C and D:\nCH3CHO + [O] → A\nA + PCl5 → B\nB + (CH3)2Cd → C\nC + Zn–Hg/conc. HCl → D",
 "A = CH3COOH (ethanoic acid)\nB = CH3COCl (ethanoyl chloride)\nC = CH3COCH3 (propanone)\nD = CH3CH2CH3 (propane)",
 ["CH3COOH/ethanoic acid/CH3-COOH","CH3COCl/ethanoyl chloride/CH3-COCl","CH3COCH3/propanone/CH3-CO-CH3","CH3CH2CH3/propane/CH3-CH2-CH3"],"(CH₃)₂Cd stops at the ketone, so C still has C=O for the Clemmensen step.")
W(CV,'medium',3,"2025:56/2;2022:56/5",
 ["CH3CN with (i) AlH(i-Bu)2 (ii) H2O gives A; A with H2N–OH/H^+ gives B: A = CH3CHO, B = CH3CH=N–OH. (2022)"],
 "Write the structures of A, B and C:\nCH3CN + DIBAL-H, then H2O → A\nA + dilute NaOH → B\nB on heating → C",
 "A = CH3CHO (ethanal)\nB = CH3CH(OH)CH2CHO (3-hydroxybutanal)\nC = CH3CH=CHCHO (but-2-enal)",
 ["CH3CHO/ethanal/CH3-CHO","CH3CH(OH)CH2CHO/3-hydroxybutanal/CH3-CH(OH)-CH2-CHO","CH3CH=CHCHO/but-2-enal/CH3-CH=CH-CHO"],"AlH(i-Bu)₂ is another way to write DIBAL-H.")
W(CV,'hard',3,"2025:56/6",[],
 "Identify A, B and C:\nC6H5CH3 + CrO3, in (CH3CO)2O at 273–283 K → A\nA + H3O^+ → B\nB + conc. NaOH → C + C6H5COONa",
 "A = C6H5CH(OCOCH3)2 (benzylidene diacetate)\nB = C6H5CHO (benzaldehyde)\nC = C6H5CH2OH (benzyl alcohol)",
 ["C6H5CH(OCOCH3)2/benzylidene diacetate/C6H5-CH(OCO-CH3)2","C6H5CHO/benzaldehyde/C6H5-CHO","C6H5CH2OH/benzyl alcohol/C6H5-CH2OH"],"The diacetate protects the carbon from being oxidised further to benzoic acid.")
P=S.build()
