# CBSE 12 Alcohols, Phenols and Ethers: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired). The 2022 papers (Term 2) had only a few parts, set with aldehydes and ketones.
from pqlib import Chap
ST,PA,PP,PH,AC,RA,RP,ET=T=['Structure and Naming','Preparation of Alcohols','Preparation of Phenols','Physical Properties','Acidity of Alcohols and Phenols','Reactions of Alcohols','Reactions of Phenols','Ethers']
S=Chap('c12-7',T); W,M=S.W,S.M
# ---------- structure and naming
W(ST,'easy',1,"2023:56/5",[],
 "Why is the C–O bond in phenol shorter than the C–O bond in methanol?",
 "In phenol, a lone pair on oxygen is in resonance with the benzene ring, so the C–O bond has partial double bond character. Also, the carbon is sp2 hybridised in phenol but sp3 in methanol. Methanol has no resonance.",
 ["partial double bond / resonance/partial double bond","sp2"],"Bond lengths: 136 pm in phenol, 142 pm in methanol.")
W(ST,'easy',1,"2026:56/5;2025:56/6",
 ["Assertion–Reason: the C–O–C angle in ethers is slightly more than the tetrahedral angle, because the two bulky alkyl groups repel each other. Both true, and R explains A. (2025)"],
 "Why is the C–O–C bond angle in ethers slightly larger than the tetrahedral angle?",
 "The two bulky alkyl (R) groups repel each other. This repulsion opens the C–O–C angle to a little more than 109.5° (111.7° in methoxymethane).",
 ["repulsion between bulky alkyl groups/repel/repulsion","bulky/alkyl groups"],"In alcohols the C–O–H angle is slightly less than 109.5°, because the lone pairs repel more.")
W(ST,'easy',1,"2025:56/4",
 ["IUPAC name of tert-butyl methyl ether, (CH3)3C–O–CH3: 2-methoxy-2-methylpropane. (2025)","IUPAC name of tert-butyl propyl ether, (CH3)3C–O–CH2CH2CH3: 2-methyl-2-propoxypropane. (2025)"],
 "Write the IUPAC name of tert-butyl ethyl ether, (CH3)3C–O–C2H5.",
 "2-Ethoxy-2-methylpropane",
 ["2-ethoxy-2-methylpropane"],"The larger group is the parent chain (propane); the smaller one is the alkoxy group (ethoxy).")
# ---------- preparation of alcohols
W(PA,'medium',2,"2026:56/1;2025:56/7;2024:56/1,56/3;2023:56/3,56/C C,VI C",
 ["Methanal + (CH3)2CHMgBr, then water: (CH3)2CHCH2OH, 2-methylpropan-1-ol. (2023)","Methanal + CH3MgBr or CH3MgI, then water: ethanol. (2023)","MCQ: which carbonyl compound gives a primary alcohol with CH3MgI? HCHO. (2023)","MCQ: which Grignard reagent and methanal give (CH3)2CHCH2OH? (CH3)2CHMgBr. (2024)","MCQ: which Grignard reagent and methanal give cyclohexylmethanol? Cyclohexylmagnesium bromide. (2026, 2024)"],
 "How will you prepare cyclohexylmethanol, C6H11–CH2OH, from methanal and a suitable Grignard reagent? What class of alcohol does methanal always give?",
 "Use cyclohexylmagnesium bromide, C6H11MgBr:\nHCHO + C6H11MgBr → C6H11–CH2–OMgBr\nC6H11–CH2–OMgBr + H2O (H^+) → C6H11–CH2OH + Mg(OH)Br\nMethanal always gives a primary alcohol.",
 ["cyclohexylmagnesium bromide/C6H11MgBr","primary / 1°/primary"],"The CH2 of CH2OH comes from methanal, so the Grignard reagent has one carbon less than the alcohol.")
W(PA,'medium',2,"2026:56/4,56/5,VI;2025:VI;2024:56/3,56/5,56/S C;2023:56/1,56/4;2022:56/2",
 ["CH3COOH → A with PCl5; A → B with H2, Pd–BaSO4; B → C with CH3MgBr, then H3O^+. A = CH3COCl, B = CH3CHO, C = CH3CH(OH)CH3, propan-2-ol. (2023)","Propanal + C6H5MgBr, then H3O^+: 1-phenylpropan-1-ol, C6H5–CH(OH)–CH2CH3. (2022)","Propanal + CH3MgBr, then water: butan-2-ol. (2024)","Cyclohexylmagnesium bromide + ethanal, then water: 1-cyclohexylethanol, C6H11–CH(OH)–CH3. (2024)","Benzaldehyde to 1-phenylethanol: CH3MgBr, then H3O^+. (2023)","Bromobenzene to 1-phenylethanol: Mg in dry ether, then CH3CHO, then H3O^+. (2026, 2024)"],
 "What is formed when ethanal is treated with CH3MgBr and the product is hydrolysed? Write the equations.",
 "Propan-2-ol, a secondary alcohol, is formed.\nCH3CHO + CH3MgBr → (CH3)2CH–OMgBr\n(CH3)2CH–OMgBr + H2O (H^+) → (CH3)2CHOH + Mg(OH)Br",
 ["propan-2-ol/CH3CH(OH)CH3/(CH3)2CHOH/2-propanol/isopropanol/isopropyl alcohol","(CH3)2CH–OMgBr/OMgBr"],"Any aldehyde other than methanal gives a secondary alcohol with RMgX.")
W(PA,'easy',2,"2024:56/4,56/S C,VI C;2023:56/1;2022:56/3,VI C",
 ["MCQ: a ketone + Grignard reagent, then dilute acid, gives a tertiary alcohol. (2024)","CH3MgBr + cyclohexanone, then water: 1-methylcyclohexanol. (2024)"],
 "How do you convert propanone into 2-methylpropan-2-ol? What class of alcohol is it?",
 "CH3COCH3 + CH3MgBr → (CH3)3C–OMgBr\n(CH3)3C–OMgBr + H2O (H^+) → (CH3)3C–OH + Mg(OH)Br\nIt is a tertiary alcohol.",
 ["CH3MgBr/methylmagnesium bromide","tertiary / 3°/tertiary/3°"],"Ketone + RMgX always gives a tertiary alcohol.")
W(PA,'medium',2,"2026:56/2;2025:56/2;2024:56/1,56/4,56/5;2023:56/1,56/3,56/4,56/5,VI C",
 ["MCQ: reagents for propene → propan-1-ol: B2H6, then H2O2/OH^-. (2023)","But-1-ene with B2H6, then 3H2O2/OH^-: butan-1-ol. (2024)","Write hydroboration–oxidation with an example. (2024, 2023)"],
 "How is propene converted into propan-1-ol? Write the equations and name the reaction.",
 "Hydroboration–oxidation:\n6CH3CH=CH2 + B2H6 → 2(CH3CH2CH2)3B\n(CH3CH2CH2)3B + 3H2O2 → 3CH3CH2CH2OH + B(OH)3 (in the presence of OH^-)",
 ["hydroboration–oxidation/hydroboration","B2H6/BH3/diborane","H2O2/3H2O2"],"The alcohol looks as if water has added against Markovnikov's rule. H2O/H^+ would give propan-2-ol.")
W(PA,'medium',3,"2026:56/2;2025:56/5;2023:56/3",[],
 "Write the mechanism of the acid catalysed hydration of ethene to ethanol.",
 "Step 1: Protonation of the alkene by H3O^+ gives a carbocation.\nCH2=CH2 + H3O^+ ⇌ CH3–CH2^+ + H2O\nStep 2: Water, a nucleophile, attacks the carbocation.\nCH3–CH2^+ + H2O ⇌ CH3–CH2–OH2^+\nStep 3: Deprotonation gives the alcohol.\nCH3–CH2–OH2^+ + H2O ⇌ CH3–CH2–OH + H3O^+",
 ["protonation of alkene/protonation/protonated","carbocation","attack of water/nucleophile/water","deprotonation/loss of proton/proton is lost/loses a proton/removal of proton/loss of H^+"],"These are the steps of dehydration of an alcohol in reverse.")
W(PA,'easy',1,"2024:56/5,VI;2023:56/1,56/3,56/C C",
 ["Hydration of but-1-ene with dilute H2SO4: butan-2-ol. (2024)","1-Methylcyclohexanol from a suitable alkene: 1-methylcyclohexene + H2O with H^+. (2023)"],
 "How will you convert propene into propan-2-ol? Write the equation.",
 "By adding water in the presence of an acid:\nCH3CH=CH2 + H2O → CH3CH(OH)CH3 (H^+ as catalyst)\nThe addition follows Markovnikov's rule.",
 ["H2O / H^+/H2O/water","CH3CH(OH)CH3","Markovnikov"],"H goes to the carbon that already has more H atoms; OH goes to the other one.")
M(PA,'easy',"2024:56/5;2023:56/4",
 ["Four test tubes hold propene, but-1-ene, but-2-ene and 2-methylpropene. Which one gives tert-butyl alcohol with water and acid? 2-Methylpropene. (2024)"],
 "Which alkene gives a tertiary alcohol on acid catalysed hydration?",
 ["But-1-ene","But-2-ene","2-Methylpropene","Propene"],2,
 "(CH3)2C=CH2 + H2O → (CH3)3C–OH. The proton adds to CH2 and gives the stable tertiary carbocation, which takes up water.\nKey idea: Find the alkene that can form a 3° carbocation.",["Propene, but-1-ene and but-2-ene all give secondary alcohols."])
W(PA,'easy',2,"2026:56/2,VI;2025:VI C;2024:56/4,VI C;2023:56/1,VI C;2022:56/2,VI C",
 ["Butan-2-one to butan-2-ol: name the reagent. NaBH4, LiAlH4 or H2 with Ni, Pt or Pd. (2026, 2024)","Ethanal + LiAlH4: ethanol. (2023, 2022)","Propanal + LiAlH4: propan-1-ol. (2022)","Acetyl chloride to ethanol: reduce with H2, Pd–BaSO4 to ethanal, then with NaBH4. (2023)"],
 "How do you convert propanone into propan-2-ol? Name two reagents that can be used.",
 "By reduction: CH3COCH3 + 2[H] → CH3CH(OH)CH3\nReagents (any two): NaBH4, LiAlH4, H2 with Ni, Pt or Pd.",
 ["reduction/CH3CH(OH)CH3","NaBH4 / LiAlH4 / H2, Ni/NaBH4/LiAlH4/Ni"],"Aldehydes are reduced to primary alcohols, ketones to secondary alcohols.")
W(PA,'medium',2,"2026:56/1;2025:56/4;2024:56/2;2023:56/4",
 ["MCQ: CH3–CO–CH2–COOCH3 + NaBH4: CH3–CH(OH)–CH2–COOCH3. (2026)","CH3–CO–CH2–COOC2H5 + NaBH4, then H^+: CH3–CH(OH)–CH2–COOC2H5, ethyl 3-hydroxybutanoate. (2024)","MCQ: ethyl 3-oxocyclohexanecarboxylate + NaBH4: ethyl 3-hydroxycyclohexanecarboxylate. (2023)","Methyl 3-(2-oxocyclohexyl)propanoate + NaBH4: methyl 3-(2-hydroxycyclohexyl)propanoate. (2025)"],
 "A compound has a cyclohexanone ring with the side chain –CH2CH2–COOCH3 on C-2. It is treated with NaBH4. What is the product, and why?",
 "Only the ketone group is reduced: the ring C=O becomes CH–OH and the side chain –CH2CH2–COOCH3 does not change. The product is methyl 3-(2-hydroxycyclohexyl)propanoate.\nReason: NaBH4 reduces aldehydes and ketones, but not esters.",
 ["ketone reduced to CH–OH/ketone group is reduced/CH–OH/hydroxy","ester not reduced/not esters/does not change"],"LiAlH4 is stronger: it would also reduce the ester to –CH2OH.")
# ---------- preparation of phenols
W(PP,'medium',2,"2025:56/5,56/6;2023:56/3",
 ["MCQ: by-product in the manufacture of phenol from cumene: acetone. (2025)"],
 "How is phenol prepared from cumene? Write the equations and name the by-product.",
 "Cumene is oxidised by air to cumene hydroperoxide, which is then treated with dilute acid.\nC6H5–CH(CH3)2 + O2 → C6H5–C(CH3)2–O–O–H\nC6H5–C(CH3)2–O–O–H → C6H5OH + CH3COCH3 (H^+, H2O)\nBy-product: acetone (propanone).",
 ["cumene hydroperoxide/hydroperoxide","C6H5OH","acetone/propanone/CH3COCH3"],"Cumene is isopropylbenzene (2-phenylpropane).")
W(PP,'easy',1,"2024:56/2",[],
 "Write the equations for the preparation of phenol from chlorobenzene.",
 "C6H5Cl + 2NaOH → C6H5ONa + NaCl + H2O (623 K, 300 atm)\nC6H5ONa + HCl → C6H5OH + NaCl",
 ["NaOH/2NaOH","623 K/623","C6H5ONa/sodium phenoxide/phenoxide"],"High temperature and pressure are needed because the C–Cl bond has partial double bond character.")
W(PP,'easy',2,"2026:56/3,56/4,VI C;2025:56/5,56/6,VI,VI C;2024:56/5,56/S C;2023:56/3",
 ["p-Nitrotoluene → A with Fe + HCl; A → B with NaNO2 + HCl at 0–5 °C; B → C with H2O. A = p-toluidine, p-CH3–C6H4–NH2; B = p-CH3–C6H4–N2^+Cl^-; C = p-cresol, p-CH3–C6H4–OH. (2026)","MCQ: benzenediazonium chloride on hydrolysis gives phenol. (2025, 2023)","What happens when benzenediazonium chloride is warmed with water? Phenol, N2 and HCl are formed. (2026, 2024)"],
 "How will you convert aniline into phenol? Write the equations.",
 "Aniline is diazotised, and the diazonium salt is warmed with water.\nC6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O (273–278 K)\nC6H5N2^+Cl^- + H2O → C6H5OH + N2 + HCl (warm)",
 ["NaNO2 + HCl/NaNO2","273–278 K/273","C6H5N2^+Cl^-/diazonium","warm with water/warmed/H2O"],"Keep the first step ice cold: the diazonium salt decomposes to phenol on warming.")
# ---------- physical properties
W(PH,'easy',2,"2026:56/3;2025:56/1;2024:56/3;2023:VI,VI C",
 ["Why does propanol have a higher boiling point than propane? Hydrogen bonding in propanol. (2023)","Assertion–Reason: ethers boil lower than alcohols; this is due to hydrogen bonding in alcohols. Both true, and R explains A. (2026)","Assertion–Reason: ethanol boils higher than methoxymethane because ethanol has intramolecular hydrogen bonding. A is true, R is false: it is intermolecular. (2025)","Assertion–Reason: ethanol boils higher than dimethyl ether; dimethyl ether molecules are hydrogen bonded. A is true, R is false. (2024)","Assertion–Reason: ethanol boils lower than diethyl ether; ethanol molecules are hydrogen bonded, diethyl ether molecules are not. A is false, R is true. (2023)"],
 "Why is the boiling point of ethanol much higher than that of dimethyl ether, although both have the same molecular mass?",
 "Ethanol has an O–H group, so its molecules are joined by intermolecular hydrogen bonds, and more energy is needed to separate them. Dimethyl ether has no H on oxygen, so its molecules cannot form hydrogen bonds with each other.",
 ["intermolecular hydrogen bonds/intermolecular hydrogen bonding/hydrogen bond","ether cannot form hydrogen bonds/no H on oxygen/cannot form"],"Write intermolecular, not intramolecular.")
M(PH,'medium',"2026:56/2,VI;2023:56/1",
 ["Why do the boiling points of alcohols fall with more branching? Smaller surface area, so weaker van der Waals forces. (2023)","Increasing boiling point of propan-1-ol, ethanol, butan-2-ol and butan-1-ol: ethanol < propan-1-ol < butan-2-ol < butan-1-ol. (2026)"],
 "What is the increasing order of boiling points of butan-1-ol, butan-2-ol, propan-1-ol and pentan-1-ol?",
 ["Propan-1-ol < butan-2-ol < butan-1-ol < pentan-1-ol","Propan-1-ol < butan-1-ol < butan-2-ol < pentan-1-ol","Pentan-1-ol < butan-1-ol < butan-2-ol < propan-1-ol","Butan-1-ol < butan-2-ol < propan-1-ol < pentan-1-ol"],0,
 "More carbon atoms mean stronger van der Waals forces and a higher boiling point. For the same number of carbons, branching reduces the surface area, so butan-2-ol boils below butan-1-ol.\nKey idea: First count the carbon atoms, then look at branching.",["Branching lowers the boiling point."])
W(PH,'medium',1,"2026:56/2;2024:56/5;2023:56/5",
 ["Propane, ethanol, dimethyl ether, propanal: propane < dimethyl ether < propanal < ethanol. (2024)","CH3OCH3, CH3CH2CH3, CH3CH2OH, CH3CHO: CH3CH2CH3 < CH3OCH3 < CH3CHO < CH3CH2OH. (2026)"],
 "Arrange in increasing order of boiling point, with the reason: ethoxyethane, butanal, butan-1-ol, n-butane.",
 "n-Butane < ethoxyethane < butanal < butan-1-ol\nn-Butane has only weak van der Waals forces. Ethoxyethane is slightly polar. Butanal has stronger dipole–dipole forces. Butan-1-ol has hydrogen bonding, the strongest of these.",
 ["n-butane < ethoxyethane < butanal < butan-1-ol/n-butane < ethoxyethane < butanal","butan-1-ol has hydrogen bonding/hydrogen bonding/hydrogen bond","n-butane has only van der Waals forces/van der Waals/london/dispersion","dipole–dipole/dipole/polar"],"For similar molecular masses: hydrocarbon < ether < aldehyde < alcohol.")
W(PH,'easy',1,"2026:56/7 C",[],
 "Why are alcohols more soluble in water than hydrocarbons of comparable molecular mass?",
 "The O–H group of an alcohol forms hydrogen bonds with water molecules. Hydrocarbons cannot form hydrogen bonds with water.",
 ["hydrogen bonds with water/hydrogen bond"],"Solubility falls as the alkyl group gets bigger, because the alkyl part is hydrophobic.")
W(PH,'easy',1,"2026:VI C",[],
 "Why do ethers have boiling points close to those of alkanes of comparable molecular mass?",
 "The C–O bonds of ethers are only weakly polar, and ether molecules cannot form hydrogen bonds with each other. So the intermolecular forces are weak, as in alkanes.",
 ["weak intermolecular forces/intermolecular forces are weak/weakly polar","hydrogen bonds/hydrogen bond"],"Ethers can still form hydrogen bonds with water, so ethoxyethane and butan-1-ol are almost equally miscible with water.")
W(PH,'medium',2,"2025:56/5,56/7,56/S C;2023:56/2,VI",
 ["Name a method to separate o-nitrophenol and p-nitrophenol, and explain the principle. Steam distillation: only the ortho isomer is steam volatile. (2025)","Assertion–Reason: the two isomers can be separated by steam distillation, because o-nitrophenol is steam volatile due to intermolecular hydrogen bonding. A is true, R is false: it is intramolecular. (2025)"],
 "Why is o-nitrophenol steam volatile while p-nitrophenol is not?",
 "o-Nitrophenol has intramolecular hydrogen bonding (within one molecule), so its molecules stay separate and it vaporises easily.\np-Nitrophenol has intermolecular hydrogen bonding (between molecules), so its molecules are associated and it is less volatile.",
 ["intramolecular hydrogen bonding in ortho/intramolecular","intermolecular hydrogen bonding in para/intermolecular"],"Intra = inside one molecule. Inter = between molecules.")
# ---------- acidity
W(AC,'medium',2,"2026:VI;2025:56/6,56/S C;2024:56/4;2023:56/1,56/5",
 ["Why is phenol more acidic than cyclohexanol? The same reason. (2023)","Assertion–Reason: phenols are stronger acids than alcohols; alkoxide ion is more stable than phenoxide ion. A is true, R is false. (2024)","Assertion–Reason: phenol is more acidic than ethanol; phenoxide ion is more stable than ethoxide ion. Both true, and R explains A. (2025)","Assertion–Reason: phenol is less acidic than alcohol; phenoxide ion is more stable than alkoxide ion. A is false, R is true. (2025)"],
 "Why is phenol a stronger acid than an alcohol?",
 "Phenol loses H^+ to give phenoxide ion. Its negative charge is spread over the benzene ring by resonance, so the ion is stable.\nIn an alkoxide ion the charge stays on oxygen, and the alkyl group (+I effect) pushes electrons towards it, so the ion is less stable. Hence phenol loses H^+ more easily.",
 ["phenoxide ion","resonance","alkoxide ion less stable/alkoxide"],"Always compare the stability of the ions formed after losing H^+.")
M(AC,'easy',"2025:56/1,56/2",
 ["Arrange phenol, ethanol and water in increasing order of acid strength: ethanol < water < phenol. (2025)"],
 "What is the correct order of acid strength of C6H5OH, H2O and an alcohol, ROH?",
 ["C6H5OH > ROH > H2O","ROH > C6H5OH > H2O","H2O > C6H5OH > ROH","C6H5OH > H2O > ROH"],3,
 "Phenoxide ion is stabilised by resonance, so phenol is the strongest acid. The +I effect of R makes RO^- less stable than OH^-, so an alcohol is a weaker acid than water.\nKey idea: The more stable the ion left after losing H^+, the stronger the acid.",["Alcohols are weaker acids than water."])
W(AC,'medium',2,"2026:56/5,VI;2024:56/4,VI C;2023:56/1,56/4",
 ["Why is p-nitrophenol more acidic than p-methylphenol? NO2 withdraws electrons; CH3 releases them. (2023)","Assertion–Reason: p-nitrophenol is more acidic than phenol, because the electron withdrawing nitro group stabilises the phenoxide ion. Both true, and R explains A. (2026)","Assertion–Reason: p-nitrophenol is less acidic than phenol. A is false: it is more acidic. (2026, 2024)","Assertion–Reason: o-nitrophenol is a weaker acid than p-nitrophenol, because intramolecular hydrogen bonding makes the para isomer stronger. A is true, R is false: this hydrogen bonding is in the ortho isomer. (2024)"],
 "Why is p-nitrophenol a stronger acid than phenol?",
 "The nitro group withdraws electrons (–I and –R effects). It spreads out the negative charge of the p-nitrophenoxide ion and makes this ion more stable than phenoxide ion, so p-nitrophenol loses H^+ more easily.",
 ["electron withdrawing/withdraws electrons/electron-withdrawing/-R/-I","stabilises phenoxide ion/more stable/stable"],"The effect is strong at ortho and para positions, where NO2 can share the charge by resonance.")
W(AC,'medium',1,"2026:56/4;2025:56/S C;2024:56/5;2023:VI C",
 ["Assertion–Reason: p-methoxyphenol is a stronger acid than p-nitrophenol; OCH3 releases electrons, NO2 withdraws them. A is false, R is true. (2025, 2024)","Assertion–Reason: p-methoxyphenol is a stronger acid than m-methoxyphenol; OCH3 has a +R effect at ortho and para positions. A is false, R is true: +R makes the para isomer weaker. (2024)"],
 "Why is o-nitrophenol more acidic than o-methoxyphenol?",
 "NO2 is an electron withdrawing group: it spreads out the negative charge and stabilises the phenoxide ion, so acidity increases.\nOCH3 is an electron releasing group: it increases the negative charge and makes the phenoxide ion less stable, so acidity decreases.",
 ["NO2 electron withdrawing/electron withdrawing/withdraws electrons/electron-withdrawing/-R/-I","OCH3 electron releasing/electron releasing/electron donating","phenoxide ion"],"Withdrawing groups raise acidity; releasing groups lower it.")
W(AC,'easy',1,"2026:56/3;2025:56/1",
 ["Assertion–Reason: phenol is less acidic than 4-methylphenol; an electron releasing group makes phenol less acidic. A is false, R is true. (2026)"],
 "Which is the stronger acid, phenol or cresol (methylphenol)? Give the reason.",
 "Phenol. The CH3 group in cresol releases electrons (+I effect). This increases the negative charge on the phenoxide ion and makes it less stable, so cresol is the weaker acid.",
 ["phenol","electron releasing / +I/releases electrons/+I","less stable/destabilises/destabilised/unstable"],"Cresols are the three methylphenols: ortho, meta and para.")
W(AC,'medium',1,"2026:56/7 C;2025:56/5;2024:56/3",
 ["Decreasing order for phenol, 4-nitrophenol and 2,4,6-trinitrophenol: 2,4,6-trinitrophenol > 4-nitrophenol > phenol. (2026)","MCQ: lowest pKa among p-cresol, p-nitrophenol, m-nitrophenol and 2,4,6-trinitrophenol: 2,4,6-trinitrophenol. (2024)"],
 "Arrange in increasing order of acid strength, with the reason: 3,5-dinitrophenol, 4-methylphenol, phenol, 2,4,6-trinitrophenol.",
 "4-Methylphenol < phenol < 3,5-dinitrophenol < 2,4,6-trinitrophenol\nCH3 releases electrons and lowers acidity. NO2 withdraws electrons and raises acidity; more NO2 groups, and NO2 at ortho and para positions, raise it further.",
 ["4-methylphenol < phenol < 3,5-dinitrophenol < 2,4,6-trinitrophenol/4-methylphenol < phenol < 3,5-dinitrophenol","CH3 releases electrons/releases electrons/electron releasing/electron donating/lowers acidity","NO2 withdraws electrons/withdraws electrons/electron withdrawing/raises acidity/electron-withdrawing/-R/-I"],"A stronger acid has a lower pKa value.")
M(AC,'medium',"2024:56/2,VI;2023:56/C C",
 ["The same idea: phenol is less acidic than o-nitrophenol. (2024)","MCQ: most acidic among benzyl alcohol, phenol, cyclohexanol and p-chlorophenol: p-chlorophenol. (2024)"],
 "Which compound is a stronger acid than phenol?",
 ["Ethanol","o-Nitrophenol","o-Methylphenol","o-Methoxyphenol"],1,
 "NO2 withdraws electrons and stabilises the phenoxide ion. CH3 and OCH3 release electrons, and ethanol has no resonance in its ion, so these three are weaker acids than phenol.\nKey idea: Look for an electron withdrawing group on the ring.",["Simple alcohols such as ethanol are weaker acids than phenol."])
M(AC,'easy',"2025:56/7;2024:56/3",
 ["MCQ: phenol gives sodium phenoxide with aqueous NaOH. What does this show? Phenol is acidic. (2025)","Assertion–Reason: phenol gives sodium phenoxide with aqueous NaOH; this supports its acidic nature. Both true, and R explains A. (2024)"],
 "Alcohols react with sodium: 2R–OH + 2Na → 2RONa + H2. What does this reaction show about alcohols?",
 ["They are basic","They are neutral","They are acidic","They are amphoteric"],2,
 "The O–H bond breaks, and the H is replaced by the metal with release of H2 gas. Giving up H in this way is acidic behaviour.\nKey idea: Ask which bond breaks and what happens to its H.",["Phenol also reacts with NaOH; alcohols are too weak for that."])
W(AC,'medium',2,"2026:56/4",
 ["Assertion–Reason: alcohols act as Bronsted acids and bases, because oxygen has lone pairs and the O–H bond is polar. Both true, and R explains A. (2026)","Assertion–Reason: alcohols act as Bronsted acids and bases; alcohols react as nucleophiles and electrophiles. Both true, but R does not explain A. (2026)"],
 "Alcohols can act as Bronsted acids and also as Bronsted bases. Explain.",
 "Acid: the O–H bond is polar, so an alcohol can donate a proton to a strong base, e.g. to NaH.\nBase: the oxygen has unshared electron pairs (lone pairs), so an alcohol can accept a proton: R–OH + H^+ → R–OH2^+",
 ["polar O–H bond/polar","donate a proton/donate","lone pairs / unshared electron pairs/lone pair/unshared","accept a proton/accept"],"Protonation of the OH group is the first step of dehydration.")
W(AC,'easy',1,"2025:56/4",
 ["6R3C–OH + 2Al: 2(R3C–O)3Al + 3H2. (2025)"],
 "Complete the equation: 6(CH3)3C–OH + 2Al →",
 "6(CH3)3C–OH + 2Al → 2[(CH3)3C–O]3Al + 3H2\nThe product is aluminium tert-butoxide.",
 ["aluminium tert-butoxide/[(CH3)3C–O]3Al","3H2/H2"],"Alcohols react with active metals such as Na, K and Al, because the O–H hydrogen is acidic.")
M(AC,'medium',"2024:56/5",[],
 "Which of these ions is the strongest base?",
 ["OH^-","RO^- (alkoxide ion)","C6H5O^- (phenoxide ion)","m-Nitrophenoxide ion"],1,
 "The weakest acid leaves the strongest base. Acid strength: m-nitrophenol > phenol > water > alcohol (ROH). So RO^- is the strongest base. The +I effect of R increases the negative charge on its oxygen.\nKey idea: Add H^+ to each ion and compare the acids you get.",["Phenoxide ions are weak bases, because resonance spreads out their charge."])
# ---------- reactions of alcohols
M(RA,'easy',"2026:56/7 C;2025:56/7;2023:56/1",
 ["Order of reactivity of alcohols towards Lucas reagent: 3° > 2° > 1°. (2026)"],
 "R–OH + HCl → R–Cl + H2O (anhydrous ZnCl2). What is the order of reactivity of the alcohols?",
 ["1° > 2° > 3°","1° > 3° > 2°","3° > 1° > 2°","3° > 2° > 1°"],3,
 "The C–O bond breaks and a carbocation is formed. A tertiary carbocation is the most stable, so tertiary alcohols react fastest.\nKey idea: Compare the stability of the carbocations.",["Primary alcohols do not react with Lucas reagent at room temperature."])
W(RA,'easy',2,"2026:56/4,56/5;2025:56/2,56/6,56/S C;2023:VI",
 ["MCQ: which test distinguishes 1°, 2° and 3° alcohols? Lucas test. (2026)","MCQ: which alcohol gives cloudiness at once with Lucas reagent? 2-Methylpropan-2-ol. (2026, 2025)","Butan-1-ol and 2-methylpropan-2-ol with HCl and anhydrous ZnCl2: 2-methylpropan-2-ol gives turbidity at once, butan-1-ol does not react. (2025)","Test for butan-1-ol and butan-2-ol: only butan-2-ol gives yellow iodoform with I2 and NaOH. Lucas test also works. (2025)"],
 "How will you distinguish primary, secondary and tertiary alcohols with Lucas reagent?",
 "Lucas reagent is conc. HCl + anhydrous ZnCl2. It forms an insoluble alkyl chloride, seen as turbidity.\nTertiary: turbidity at once.\nSecondary: turbidity after about 5 minutes.\nPrimary: no turbidity at room temperature (only on heating).",
 ["conc. HCl + anhydrous ZnCl2/ZnCl2","tertiary at once/at once/immediately","secondary after 5 minutes/5 minutes","primary no turbidity at room temperature/no turbidity/no reaction"],"The order of speed is the order of carbocation stability.")
W(RA,'medium',2,"2026:56/3,56/4;2025:56/4,56/5,56/6;2024:56/1;2023:56/1,56/3,56/4",
 ["MCQ: the first step when alcohols are heated with conc. H2SO4 is protonation of the alcohol. (2025)","MCQ: intermediate formed in the slowest step of dehydration: carbocation. (2026)"],
 "Write the mechanism of the dehydration of ethanol to ethene: CH3CH2OH → CH2=CH2 + H2O (H^+, 443 K).",
 "Step 1: Protonated alcohol forms (fast).\nCH3CH2–OH + H^+ ⇌ CH3CH2–OH2^+\nStep 2: Water leaves and a carbocation forms (slow, rate determining step).\nCH3CH2–OH2^+ ⇌ CH3CH2^+ + H2O\nStep 3: A proton is lost and ethene forms.\nCH3CH2^+ ⇌ CH2=CH2 + H^+",
 ["protonated alcohol/protonation/protonated","carbocation","loss of proton/proton is lost/deprotonation/loses a proton/removal of proton/loss of H^+"],"The H^+ used in step 1 comes back in step 3, so the acid is a catalyst.")
M(RA,'easy',"2026:56/3;2025:VI;2024:56/1",
 ["MCQ: order for (CH3)3C–OH, (CH3)2CH–OH and CH3CH2–OH with conc. H2SO4: (CH3)3C–OH > (CH3)2CH–OH > CH3CH2–OH. (2024)","MCQ: most easily dehydrated among 2-methylpropan-2-ol, ethanol, 2-methylbutan-2-ol and propan-1-ol: 2-methylbutan-2-ol; it is tertiary and gives a more substituted alkene. (2025)"],
 "In what order do 1°, 2° and 3° alcohols undergo dehydration?",
 ["3° > 2° > 1°","2° > 1° > 3°","1° > 2° > 3°","1° > 3° > 2°"],0,
 "The slow step forms a carbocation. The 3° carbocation is the most stable, so tertiary alcohols lose water most easily.\nKey idea: Think about the intermediate of the slow step.",["The order is the same as with Lucas reagent."])
W(RA,'easy',2,"2026:VI C;2024:56/2",
 ["MCQ: ethanol with conc. H2SO4 at 413 K gives C2H5–O–C2H5. (2024)"],
 "Write the products when ethanol is heated with conc. H2SO4 at:\n(a) 413 K\n(b) 443 K",
 "(a) Ethoxyethane (diethyl ether): 2C2H5OH → C2H5–O–C2H5 + H2O\n(b) Ethene: C2H5OH → CH2=CH2 + H2O",
 ["ethoxyethane / diethyl ether/ethoxyethane/diethyl ether","ethene/CH2=CH2"],"Lower temperature → ether by substitution. Higher temperature → alkene by elimination.")
W(RA,'easy',2,"2026:56/3,56/7 C,VI C;2025:56/5;2024:56/4;2023:56/1,VI C;2022:56/6 C",
 ["MCQ: CH3CH2OH to CH3CHO: PCC. (2025)","How do you convert ethanol to ethanal? Use PCC, or CrO3, or Cu at 573 K. (2023)","Reagent for allyl alcohol to propenal, or any unsaturated primary alcohol to an aldehyde: PCC. It does not attack the C=C bond. (2026, 2022)"],
 "Name the reagent used to oxidise a primary alcohol to:\n(a) an aldehyde\n(b) a carboxylic acid",
 "(a) PCC (pyridinium chlorochromate), or CrO3 in anhydrous medium\n(b) Acidified KMnO4 (or acidified K2Cr2O7)",
 ["PCC / CrO3/PCC/CrO3","acidified KMnO4/KMnO4/K2Cr2O7"],"A mild oxidising agent stops at the aldehyde; a strong one goes on to the acid.")
M(RA,'medium',"2024:56/4;2023:VI C",
 ["Name the reagent for the dehydration of propan-2-ol to propene. 85% H3PO4 at 440 K. (2023)"],
 "Match each reaction with its reagent.\nList-I\nA. Primary alcohol → aldehyde\nB. Butan-2-one → butan-2-ol\nC. Phenol → 2,4,6-tribromophenol\nD. Propan-2-ol → propene\nList-II\nI. NaBH4\nII. 85% H3PO4 at 440 K\nIII. PCC\nIV. Bromine water",
 ["A–I, B–III, C–IV, D–II","A–III, B–I, C–IV, D–II","A–III, B–II, C–IV, D–I","A–IV, B–I, C–III, D–II"],1,
 "PCC is a mild oxidising agent. NaBH4 reduces a ketone to a secondary alcohol. Bromine water gives the tribromo product. Hot phosphoric acid removes water.\nKey idea: Decide first if each change is oxidation, reduction, substitution or dehydration.")
W(RA,'easy',1,"2026:56/1,VI,VI C;2025:56/2,56/7;2024:56/1,VI;2023:56/C C;2022:VI",
 ["MCQ: a secondary alcohol with CrO3 gives a ketone. (2025)","MCQ: propan-2-ol with CrO3 gives propanone. (2026)","MCQ: which alcohol gives a ketone with CrO3? CH3CH2CH(OH)CH3. (2024)","Name a reagent that oxidises secondary alcohols to ketones. CrO3. (2026)","How do you convert propan-2-ol to propanone? Oxidise with CrO3. (2024, 2022)"],
 "What is formed when cyclohexanol is treated with CrO3? What type of alcohol gives this kind of product?",
 "Cyclohexanone is formed: C6H11OH + [O] → C6H10O + H2O\nSecondary alcohols are oxidised to ketones by CrO3 (chromic anhydride).",
 ["cyclohexanone/C6H10O","secondary / 2°/secondary"],"A ketone is not oxidised further by CrO3.")
W(RA,'easy',1,"2026:56/3,56/4;2023:56/5",
 ["MCQ: which alcohol is not oxidised: butanol, butan-2-ol, 2-methylbutan-2-ol or 3-methylbutan-2-ol? 2-Methylbutan-2-ol. (2023)"],
 "Why are tertiary alcohols resistant to oxidation?",
 "The carbon carrying the OH group has no hydrogen atom (no α-hydrogen). Oxidation of an alcohol needs loss of this H, so here C–C bonds would have to break, which is difficult.",
 ["no α-hydrogen/no hydrogen atom/no H"],"Only strong oxidising agents such as KMnO4 at high temperature break the C–C bonds, giving acids with fewer carbons.")
W(RA,'medium',3,"2026:56/4;2024:56/1,56/S C;2023:56/1,56/2",
 ["MCQ: what does a tertiary alcohol give with Cu at 573 K? An alkene. (2026, 2024)","Propan-2-ol with Cu at 573 K: propanone. (2024)","What does ethanol give with Cu at 273 K? No reaction at 273 K; at 573 K it gives ethanal. (2023)"],
 "What happens when the vapours of these alcohols are passed over copper at 573 K?\n(a) ethanol\n(b) propan-2-ol\n(c) 2-methylpropan-2-ol",
 "(a) Ethanal: CH3CH2OH → CH3CHO + H2\n(b) Propanone: CH3CH(OH)CH3 → CH3COCH3 + H2\n(c) 2-Methylpropene: (CH3)3C–OH → (CH3)2C=CH2 + H2O",
 ["ethanal/CH3CHO/acetaldehyde","propanone/CH3COCH3/acetone","2-methylpropene/(CH3)2C=CH2/isobutene/isobutylene"],"1° and 2° alcohols lose hydrogen. A 3° alcohol cannot, so it loses water.")
W(RA,'medium',3,"2023:56/1;2022:56/6 C",
 ["Alcohol A, C3H8O, is oxidised to B. B gives a negative Tollens' test, forms C with hydrazine, and gives a yellow precipitate D with NaOH and I2. A = propan-2-ol, B = propanone, C = propanone hydrazone, (CH3)2C=N–NH2, D = CHI3. (2022)"],
 "Compound A, C3H8O, gives B with copper at 573 K. B does not reduce Fehling's solution, but gives a yellow precipitate C with I2 and NaOH. Write the structures of A, B and C.",
 "B is not an aldehyde but gives the iodoform test, so it is a methyl ketone.\nA = CH3CH(OH)CH3, propan-2-ol\nB = CH3COCH3, propanone\nC = CHI3, iodoform",
 ["A = propan-2-ol/propan-2-ol/CH3CH(OH)CH3/2-propanol/isopropanol/isopropyl alcohol","B = propanone/propanone/CH3COCH3/acetone","C = CHI3/CHI3/iodoform"],"Propan-1-ol would give propanal, which reduces Fehling's solution.")
M(RA,'medium',"2024:56/2",[],
 "Strong oxidising agents convert compound X, C3H8O, into Y, C3H6O2. What is X?",
 ["CH3CH2–O–CH3","CH3CH2CH2OH","CH3CH(OH)CH3","None of these"],1,
 "Y is propanoic acid, CH3CH2COOH. Only the primary alcohol propan-1-ol gives an acid with the same number of carbon atoms.\nKey idea: C3H6O2 fits a carboxylic acid. Which class of alcohol gives it?",["Propan-2-ol gives a ketone, C3H6O."])
W(RA,'hard',5,"2026:56/2;2025:56/2",
 ["A, C2H6O, gives H2 and B with sodium. With I2 and NaOH, A gives C. With H2SO4 at 413 K, A gives D, C4H10O; D gives E with excess HI. A = ethanol, B = C2H5ONa, C = CHI3, D = C2H5–O–C2H5, E = C2H5I. (2026)"],
 "Compound A, C2H6O, is oxidised by CrO3 to B. B gives a yellow precipitate C on warming with I2 and NaOH. A with conc. H2SO4 at 413 K gives D, which gives E with excess HI. Identify A to E and write the equations.",
 "A = ethanol, B = ethanal, C = iodoform (CHI3), D = ethoxyethane, E = iodoethane\nCH3CH2OH + [O] → CH3CHO + H2O (CrO3)\nCH3CHO + 3I2 + 4NaOH → CHI3 + HCOONa + 3NaI + 3H2O\n2CH3CH2OH → C2H5–O–C2H5 + H2O (H2SO4, 413 K)\nC2H5–O–C2H5 + 2HI → 2C2H5I + H2O",
 ["A = ethanol/ethanol/ethyl alcohol","B = ethanal/ethanal/acetaldehyde","C = iodoform/iodoform/CHI3","D = ethoxyethane/ethoxyethane/C2H5–O–C2H5/diethyl ether","E = iodoethane/iodoethane/C2H5I/ethyl iodide"],"413 K gives the ether; 443 K would give ethene.")
W(RA,'hard',4,"2025:56/S C",[],
 "Compound P, C8H10O, gives Q on oxidation. Q is also formed from benzene and CH3COCl with anhydrous AlCl3. With I2 and NaOH, Q gives R and a yellow compound S. Identify P, Q, R and S.",
 "Benzene + CH3COCl (Friedel–Crafts acylation) gives acetophenone, so:\nQ = C6H5COCH3, acetophenone\nP = C6H5–CH(OH)–CH3, 1-phenylethanol\nR = C6H5COONa, sodium benzoate\nS = CHI3, iodoform",
 ["P = 1-phenylethanol/1-phenylethanol/C6H5–CH(OH)–CH3/1-phenylethan-1-ol/CH3CH(OH)C6H5","Q = acetophenone/acetophenone/C6H5COCH3/phenylethanone/1-phenylethanone","R = sodium benzoate/sodium benzoate/C6H5COONa","S = iodoform/iodoform/CHI3"],"Start from the clue you know best (Friedel–Crafts) and work backwards.")
W(RA,'hard',3,"2024:56/1",[],
 "Compound A, C6H12O2, gives two compounds B and C with LiAlH4. B with PCC gives D. D with dilute NaOH and then heat gives E. E on catalytic hydrogenation gives C. D is oxidised to F, a monobasic acid (one COOH group) of molar mass 60. Identify A to F.",
 "F has molar mass 60, so it is ethanoic acid. Then D is ethanal and B is ethanol.\nB = CH3CH2OH\nD = CH3CHO\nE = CH3CH=CHCHO, but-2-enal (aldol condensation of D)\nC = CH3CH2CH2CH2OH, butan-1-ol\nF = CH3COOH\nA = CH3COOCH2CH2CH2CH3, butyl ethanoate (ethyl butanoate, CH3CH2CH2COOC2H5, also fits)",
 ["B = ethanol/ethanol/ethyl alcohol","C = butan-1-ol/butan-1-ol/1-butanol/n-butyl alcohol","D = ethanal/ethanal/acetaldehyde","E = but-2-enal/but-2-enal/crotonaldehyde/CH3CH=CHCHO","F = ethanoic acid/ethanoic acid/CH3COOH/acetic acid","A = butyl ethanoate/butyl ethanoate/ethyl butanoate/butyl acetate"],"LiAlH4 splits an ester into two alcohols: one from the acid part, one from the alcohol part.")
W(RA,'hard',5,"2025:56/1",[],
 "Compound A, C8H16O2, is hydrolysed by dilute H2SO4 to a carboxylic acid B and an alcohol C. C is oxidised by chromic acid to B. C on dehydration gives but-1-ene. Identify A, B and C and write the equations.",
 "C gives but-1-ene and is oxidised to an acid, so it is butan-1-ol. B has the same carbon chain.\nA = CH3CH2CH2COOCH2CH2CH2CH3, butyl butanoate\nB = CH3CH2CH2COOH, butanoic acid\nC = CH3CH2CH2CH2OH, butan-1-ol\nC3H7COOC4H9 + H2O → C3H7COOH + C4H9OH (dil. H2SO4)\nCH3CH2CH2CH2OH + 2[O] → CH3CH2CH2COOH + H2O\nCH3CH2CH2CH2OH → CH3CH2CH=CH2 + H2O (conc. H2SO4, heat)",
 ["A = butyl butanoate/butyl butanoate/C3H7COOC4H9/butyl butyrate","B = butanoic acid/butanoic acid/butyric acid","C = butan-1-ol/butan-1-ol/1-butanol/n-butyl alcohol"],"C oxidises to B, so both halves of the ester have the same number of carbons: 4 + 4 = 8.")
W(RA,'hard',5,"2023:56/C C",[],
 "Compound A, C2H6O, gives B with PCC. B with dilute alkali gives C, a β-hydroxy aldehyde. B with KMnO4 gives D. Identify A, B, C and D and write the equations.",
 "A = ethanol, B = ethanal, C = 3-hydroxybutanal, D = ethanoic acid\nCH3CH2OH + [O] → CH3CHO + H2O (PCC)\n2CH3CHO → CH3CH(OH)CH2CHO (dil. NaOH)\nCH3CHO + [O] → CH3COOH (KMnO4)",
 ["A = ethanol/ethanol/ethyl alcohol","B = ethanal/ethanal/acetaldehyde","C = 3-hydroxybutanal/3-hydroxybutanal/CH3CH(OH)CH2CHO/aldol","D = ethanoic acid/ethanoic acid/acetic acid"],"The printed question calls the KMnO4 product C again by mistake; it is a new compound, D.")
W(RA,'medium',2,"2025:56/2,56/7;2024:56/4;2023:VI",
 ["Ethanol to 3-hydroxybutanal: PCC gives ethanal, then dilute NaOH (aldol reaction). (2025, 2024)"],
 "How will you convert ethanol into propan-2-ol?",
 "Step 1: Oxidise ethanol to ethanal with PCC.\nCH3CH2OH + [O] → CH3CHO + H2O\nStep 2: Add CH3MgBr, then hydrolyse.\nCH3CHO + CH3MgBr → (CH3)2CH–OMgBr\n(CH3)2CH–OMgBr + H2O (H^+) → CH3CH(OH)CH3 + Mg(OH)Br",
 ["PCC/Cu/CrO3","CH3CHO/ethanal/acetaldehyde","CH3MgBr/methylmagnesium bromide"],"One carbon has to be added: make the aldehyde first, then use a Grignard reagent.")
M(RA,'medium',"2026:56/4,56/7 C;2025:56/1,56/6;2024:56/3",
 ["p-HO–C6H4–CH2OH + HCl, heat: p-HO–C6H4–CH2Cl. (2025)","p-HO–C6H4–CH2CH2OH + HBr: p-HO–C6H4–CH2CH2Br. (2026)","2-(Hydroxymethyl)phenol + SOCl2: 2-(chloromethyl)phenol. (2026)"],
 "What is the major product when 4-(hydroxymethyl)phenol, p-HO–C6H4–CH2OH, is treated with SOCl2?",
 ["p-Cl–C6H4–CH2Cl","p-Cl–C6H4–CH2OH","p-HO–C6H4–CH2Cl","2-Chloro-4-(hydroxymethyl)phenol"],2,
 "Only the alcoholic OH is replaced by Cl. In the phenolic OH, the C–O bond has partial double bond character due to resonance and does not break.\nKey idea: One OH is on the ring and one is on CH2. Which C–O bond is easier to break?",["SOCl2 does not add Cl to the ring."])
W(RA,'medium',1,"2025:56/6",[],
 "Show with steps how an alcohol, R–OH, acts as a nucleophile when it reacts with CH3^+.",
 "The lone pair on oxygen attacks the carbocation:\nR–OH + CH3^+ → R–O^+(H)–CH3\nThen a proton is lost and an ether forms:\nR–O^+(H)–CH3 → R–O–CH3 + H^+",
 ["lone pair on oxygen/lone pair","R–O–CH3","proton is lost/H^+"],"As a nucleophile, the O–H bond of the alcohol breaks. As an electrophile, its C–O bond breaks.")
# ---------- reactions of phenols
W(RP,'medium',1,"2026:56/3;2025:56/6",
 ["Why can aryl halides not be made by treating phenol with conc. halogen acids or phosphorus halides? The same reason: the C–O bond of phenol is hard to break. (2026)"],
 "Why do phenols not undergo reactions in which the C–OH bond breaks?",
 "The lone pair of oxygen is in resonance with the ring, so the C–O bond has partial double bond character. Also, the carbon is sp2 hybridised, which makes the bond shorter and stronger. So it is difficult to break.",
 ["resonance","partial double bond","sp2/shorter/stronger"],"Reactions of phenols break the O–H bond or replace H on the ring.")
W(RP,'medium',1,"2025:56/1",[],
 "Why is phenol not protonated easily?",
 "The lone pair on the oxygen of phenol is in resonance with the benzene ring. It is delocalised, so it is not easily available to accept a proton.",
 ["resonance/delocalised","lone pair not available/not easily available"],"In alcohols the lone pairs stay on oxygen, so protonation is easy.")
W(RP,'medium',2,"2026:56/1,VI;2024:56/4;2023:56/C C",
 ["Assertion–Reason: OH in phenol directs the incoming group to the meta position; OH activates the ring. A is false, R is true. (2026)","Assertion–Reason: OH in phenol directs to ortho and para positions; OH deactivates the ring. A is true, R is false. (2026)","Assertion–Reason: bromination of phenol needs no Lewis acid, because OH strongly activates the ring. Both true, and R explains A. (2024)","Assertion–Reason: phenol gives 2,4,6-trinitrophenol with conc. HNO3 and conc. H2SO4; OH is meta directing. A is true, R is false. (2023)"],
 "Why does phenol undergo electrophilic substitution easily? At which positions does the new group enter, and why?",
 "The OH group gives its lone pair to the ring by resonance (+R effect). This increases the electron density of the ring, so the ring is activated.\nThe electron density rises most at the ortho and para positions, so the new group enters there.",
 ["resonance/+R","activates ring/activated/electron density","ortho and para"],"OH is a strong activating group, so substitution of phenol needs no Lewis acid with bromine.")
W(RP,'easy',1,"2026:56/2;2025:56/6,56/7;2024:56/1,56/3,56/4,56/5,VI C;2023:56/1,56/3",
 ["MCQ: product of phenol with aqueous bromine: 2,4,6-tribromophenol. (2025, 2024)","Name the reagent for phenol → 2,4,6-tribromophenol. Bromine water. (2026, 2024)"],
 "What happens when phenol is treated with bromine water? Write the equation.",
 "A white precipitate of 2,4,6-tribromophenol is formed.\nC6H5OH + 3Br2 (aq) → C6H2Br3OH + 3HBr",
 ["2,4,6-tribromophenol/C6H2Br3OH","white precipitate/precipitate/3HBr"],"In water phenol ionises to phenoxide, which activates the ring even more, so three Br atoms enter.")
W(RP,'easy',1,"2026:56/1;2025:56/1,56/7;2024:56/5,56/S C",
 ["MCQ: phenol + Br2 in CS2 at low temperature gives a mixture of o- and p-bromophenol. (2026, 2025)"],
 "What is formed when phenol reacts with Br2 in CS2 at low temperature?",
 "A mixture of o-bromophenol (2-bromophenol) and p-bromophenol (4-bromophenol) is formed. The para isomer is the major product.\nC6H5OH + Br2 → BrC6H4OH + HBr",
 ["o-bromophenol/2-bromophenol/ortho-bromophenol","p-bromophenol/4-bromophenol/para-bromophenol"],"CS2 has low polarity, so phenol does not ionise and only one Br enters.")
W(RP,'easy',1,"2026:56/7 C;2025:56/1,56/2,56/6,56/7;2024:56/2,56/S C;2023:56/1,56/3,56/4,56/C C,VI C",
 ["MCQ: which compound is picric acid? 2,4,6-Trinitrophenol. (2023)","MCQ: phenol + conc. HNO3 gives picric acid. (2026, 2025)","Phenol with conc. HNO3 and conc. H2SO4: the same product. (2024)"],
 "How do you convert phenol into picric acid? Write the equation and the IUPAC name of picric acid.",
 "Treat phenol with concentrated HNO3 (with conc. H2SO4):\nC6H5OH + 3HNO3 → C6H2(NO2)3OH + 3H2O\nPicric acid is 2,4,6-trinitrophenol.",
 ["conc. HNO3/HNO3","2,4,6-trinitrophenol"],"Three electron withdrawing NO2 groups make picric acid a strong acid.")
M(RP,'easy',"2026:56/1",[],
 "What does phenol give with dilute HNO3 at low temperature?",
 ["A mixture of o- and p-nitrophenol","Only o-nitrophenol","2,4,6-Trinitrophenol","Only m-nitrophenol"],0,
 "Dilute nitric acid puts in only one NO2 group. OH directs it to the ortho and para positions, so two isomers form.\nKey idea: Dilute acid means one substitution. Which positions does OH choose?",["Concentrated HNO3 gives the trinitro product."])
W(RP,'hard',1,"2026:56/4",[],
 "Write the structure (or name) of the major product of the dinitration of 3-methylphenol. Explain the positions.",
 "5-Methyl-2,4-dinitrophenol: the ring has OH at C-1, NO2 at C-2 and C-4, and CH3 at C-5.\nOH is the stronger activating group, so NO2 enters ortho and para to OH. The ortho position between OH and CH3 is crowded, so the other ortho position is used.",
 ["5-methyl-2,4-dinitrophenol/3-methyl-4,6-dinitrophenol","ortho and para to OH/ortho and para"],"Counting from the CH3 at C-3, the NO2 groups are at C-4 and C-6 of 3-methylphenol.")
W(RP,'medium',2,"2026:56/1,VI;2025:56/1,VI C;2024:56/2,56/3,56/4,56/S C,VI,VI C;2023:56/1,56/2,56/4,VI",
 ["Name the main product of the Reimer–Tiemann reaction. Salicylaldehyde. (2026)","Write its IUPAC name: 2-hydroxybenzaldehyde. (2025)","How do you convert phenol into salicylaldehyde (2-hydroxybenzaldehyde)? By this reaction. (2024, 2023)"],
 "Write the equations of the Reimer–Tiemann reaction and name the product.",
 "Phenol is heated with chloroform and aqueous NaOH, and the mixture is then acidified. A –CHO group enters at the ortho position.\nC6H5OH + CHCl3 + 4NaOH → o-NaO–C6H4–CHO + 3NaCl + 3H2O\no-NaO–C6H4–CHO + H^+ → o-HO–C6H4–CHO + Na^+\nProduct: salicylaldehyde (2-hydroxybenzaldehyde).",
 ["CHCl3/chloroform","NaOH","salicylaldehyde/2-hydroxybenzaldehyde/o-hydroxybenzaldehyde"],"CHCl3 → CHO (aldehyde). CO2 → COOH (Kolbe's reaction).")
W(RP,'medium',2,"2026:56/1,56/3,VI;2025:56/2;2024:56/1,56/3,56/S C,VI C;2023:56/2,56/3",
 ["MCQ: phenol to salicylic acid: Kolbe's reaction. (2025)","MCQ: sodium phenoxide + CO2 under pressure, then acid: salicylic acid. (2023)","Name the main product of Kolbe's reaction. Salicylic acid. (2026)","Phenol with (i) aqueous NaOH, (ii) CO2 and H^+: 2-hydroxybenzoic acid. (2024)"],
 "Write the equations of Kolbe's reaction and name the product.",
 "Phenol is changed to sodium phenoxide, which reacts with CO2 and is then acidified.\nC6H5OH + NaOH → C6H5ONa + H2O\nC6H5ONa + CO2 → o-HO–C6H4–COONa\no-HO–C6H4–COONa + H^+ → o-HO–C6H4–COOH + Na^+\nProduct: salicylic acid (2-hydroxybenzoic acid).",
 ["C6H5ONa/sodium phenoxide/phenoxide","CO2","salicylic acid/2-hydroxybenzoic acid/o-hydroxybenzoic acid"],"Phenoxide is used because it is more reactive than phenol, and CO2 is a weak electrophile.")
W(RP,'easy',1,"2026:56/1,56/3,VI;2024:56/2;2023:56/2,56/3",
 ["MCQ: aspirin is obtained by the acetylation of salicylic acid (2-hydroxybenzoic acid). (2026, 2024, 2023)","Name the process by which aspirin is made from salicylic acid. Acetylation. (2026)"],
 "How is aspirin made from salicylic acid? Write the equation and name the process.",
 "By acetylation with acetic anhydride in the presence of an acid:\no-HO–C6H4–COOH + (CH3CO)2O → o-CH3COO–C6H4–COOH + CH3COOH\nAspirin is acetylsalicylic acid (2-acetoxybenzoic acid).",
 ["acetylation","(CH3CO)2O/acetic anhydride","o-CH3COO–C6H4–COOH/acetylsalicylic acid/2-acetoxybenzoic acid"],"Only the phenolic OH is acetylated; the COOH group stays free.")
W(RP,'easy',1,"2025:56/5,VI;2024:VI;2023:56/C C,VI",
 ["How do you convert phenol to benzene? Heat it with zinc dust. (2024, 2023)"],
 "What happens when phenol is heated with zinc dust? Write the equation.",
 "Phenol is reduced to benzene.\nC6H5OH + Zn → C6H6 + ZnO (heat)",
 ["benzene/C6H6","ZnO"],"Zinc takes away the oxygen.")
W(RP,'easy',1,"2023:56/2",[],
 "What is formed when phenol is oxidised with Na2Cr2O7 and H2SO4?",
 "Benzoquinone (p-benzoquinone, a conjugated diketone) is formed:\nC6H5OH + 2[O] → O=C6H4=O + H2O",
 ["benzoquinone/quinone"],"In air, phenol is slowly oxidised to dark coloured mixtures that contain quinones.")
W(RP,'easy',1,"2026:VI;2025:56/S C;2024:56/4;2023:56/5,VI;2022:56/5",
 ["Phenol and benzoic acid: benzoic acid gives brisk effervescence of CO2 with NaHCO3; phenol does not. Or use neutral FeCl3. (2026, 2024, 2023, 2022)","Phenol and benzaldehyde: benzaldehyde gives a silver mirror with Tollens' reagent; phenol does not. (2025)"],
 "Give one chemical test to distinguish phenol from cyclohexanol.",
 "Add neutral FeCl3 solution. Phenol gives a violet colour; cyclohexanol does not.\n(Or add bromine water: phenol gives a white precipitate; cyclohexanol does not.)",
 ["FeCl3 / bromine water/FeCl3/bromine water","violet / white precipitate/violet/white precipitate"],"Always write what both compounds do in the test.")
# ---------- ethers
W(ET,'easy',2,"2026:VI C;2025:56/5,VI C;2024:56/1,56/4,VI C;2023:56/2,VI,56/C C",
 ["MCQ: the reaction of an alkyl halide with sodium alkoxide to form an ether is called Williamson synthesis. (2024)","Equation for ethyl bromide + C2H5ONa: C2H5Br + C2H5ONa → C2H5–O–C2H5 + NaBr. (2023)"],
 "Explain Williamson synthesis with an equation.",
 "An alkyl halide reacts with a sodium alkoxide (or sodium phenoxide) to give an ether.\nR–X + R'–ONa → R–O–R' + NaX\nExample: CH3Br + C2H5ONa → CH3–O–C2H5 + NaBr",
 ["alkyl halide","sodium alkoxide/alkoxide","ether"],"It can make symmetrical and unsymmetrical ethers. Use a primary alkyl halide.")
M(ET,'easy',"2026:56/4;2025:56/6;2024:56/S C",
 ["MCQ: Williamson synthesis is an example of a nucleophilic substitution reaction. (2026)","MCQ: preparing dimethyl ether by Williamson synthesis is an SN2 reaction. (2024)"],
 "By which type of reaction does Williamson synthesis give an unsymmetrical ether?",
 ["SN1 reaction","Electrophilic addition","Elimination","SN2 reaction"],3,
 "The alkoxide ion, a strong nucleophile, attacks the primary alkyl halide from the back in one step and pushes out the halide ion.\nKey idea: One step or two? Which species attacks?",["With a tertiary halide elimination takes over."])
W(ET,'easy',1,"2025:VI C;2023:56/1",[],
 "How do you convert phenol into anisole?",
 "Phenol is first changed to sodium phenoxide, which is treated with methyl bromide (Williamson synthesis).\nC6H5OH + NaOH → C6H5ONa + H2O\nC6H5ONa + CH3Br → C6H5–O–CH3 + NaBr",
 ["C6H5ONa/sodium phenoxide/phenoxide","CH3Br / CH3X/CH3Br/CH3I/CH3Cl/methyl bromide"],"Bromobenzene + CH3ONa does not work, because aryl halides resist nucleophilic substitution.")
W(ET,'medium',3,"2026:56/5;2025:56/2,56/4,56/S C;2023:56/1,56/4",
 ["Why does (CH3)3C–Br with CH3ONa (or C2H5ONa) give an alkene and not an ether? The alkoxide is a strong base and the halide is tertiary, so elimination takes place: 2-methylpropene. (2025, 2023)","Can tert-butyl methyl ether be made from CH3ONa and (CH3)3C–Br? No. Use CH3Br and (CH3)3C–ONa. (2025)","Can tert-butyl propyl ether be made from sodium propoxide and (CH3)3C–Cl? No. Use 1-chloropropane and (CH3)3C–ONa. (2025)","Name the alkyl halide and the sodium alkoxide for tert-butyl ethyl ether. Ethyl halide and sodium tert-butoxide. (2026)","Sodium tert-butoxide + CH3Cl: (CH3)3C–O–CH3 + NaCl. (2025)"],
 "Can tert-butyl ethyl ether be made from sodium ethoxide and tert-butyl chloride? Explain, and suggest the correct reactants.",
 "No. Sodium ethoxide is a strong nucleophile and also a strong base. With a tertiary halide, elimination takes place and 2-methylpropene is formed, not the ether.\nCorrect reactants: chloroethane and sodium tert-butoxide.\nC2H5Cl + (CH3)3C–ONa → (CH3)3C–O–C2H5 + NaCl",
 ["strong base/strongly basic","elimination/alkene","chloroethane/C2H5Cl/ethyl chloride/ethyl bromide/bromoethane/C2H5Br/ethyl halide","sodium tert-butoxide/(CH3)3C–ONa"],"Rule: the halide must be primary; the bulky group goes in the alkoxide.")
W(ET,'medium',2,"2023:56/4",[],
 "Which pair is suitable for making 1-methoxy-4-nitrobenzene, and why?\n(a) sodium p-nitrophenoxide + CH3Br\n(b) p-nitrobromobenzene + CH3ONa",
 "Pair (a).\np-O2N–C6H4–ONa + CH3Br → p-O2N–C6H4–OCH3 + NaBr\nIn (a) the halide is a simple methyl halide, so SN2 attack is easy. In (b) the C–Br bond on the ring has partial double bond character due to resonance, so nucleophilic substitution is difficult.",
 ["pair (a)/(a)","partial double bond","SN2/substitution"],"For an aryl ether, take the ring as the phenoxide and the alkyl group as the halide.")
W(ET,'hard',2,"2023:56/1",[],
 "A + SOCl2 → B. B gives C with sodium in dry ether, and gives 2-methoxypropane with NaOCH3. Identify A, B and C.",
 "2-Methoxypropane is (CH3)2CH–OCH3, so B must have the isopropyl group.\nA = CH3CH(OH)CH3, propan-2-ol\nB = CH3CH(Cl)CH3, 2-chloropropane\nC = (CH3)2CH–CH(CH3)2, 2,3-dimethylbutane (Wurtz reaction)",
 ["A = propan-2-ol/propan-2-ol/2-propanol/isopropanol/isopropyl alcohol","B = 2-chloropropane/2-chloropropane/isopropyl chloride","C = 2,3-dimethylbutane/2,3-dimethylbutane"],"Work back from the ether: remove OCH3 and put Cl in its place to get B.")
W(ET,'medium',2,"2025:56/5;2023:56/2,56/5",[],
 "Write the mechanism of the formation of ethoxyethane from ethanol with conc. H2SO4 at 413 K.",
 "Step 1: Protonation of ethanol.\nCH3CH2–OH + H^+ → CH3CH2–OH2^+\nStep 2: A second ethanol molecule attacks the protonated one and water leaves (SN2).\nCH3CH2–OH + CH3CH2–OH2^+ → CH3CH2–O^+(H)–CH2CH3 + H2O\nStep 3: Loss of a proton.\nCH3CH2–O^+(H)–CH2CH3 → CH3CH2–O–CH2CH3 + H^+",
 ["protonation/protonated","second ethanol molecule attacks/attacks","loss of a proton/deprotonation/loss of proton/proton is lost/loses a proton/removal of proton/loss of H^+"],"This is a good method only for primary alcohols; 2° and 3° alcohols give alkenes.")
W(ET,'medium',2,"2026:56/5;2025:56/5,56/7,56/S C,VI;2024:56/2,56/3,56/S C;2023:56/3,56/4,56/5,56/C C",
 ["Why does anisole with HI give phenol and CH3I, and not iodobenzene and methanol? The O–C6H5 bond is stronger than the O–CH3 bond. (2026)","Anisole + HBr: phenol + CH3Br. (2025, 2023)","How can phenol be prepared from anisole? Heat it with HI or HBr. (2023)","MCQ: phenyl ethyl ether + HI: phenol and ethyl iodide. (2025)"],
 "What are the products when anisole is heated with HI? Explain why these products form.",
 "Phenol and methyl iodide:\nC6H5–O–CH3 + HI → C6H5OH + CH3I\nThe bond between O and the ring has partial double bond character due to resonance, so it is strong. The weaker O–CH3 bond breaks, and I^- attacks the CH3 group.",
 ["phenol/C6H5OH","methyl iodide/CH3I/iodomethane","partial double bond / resonance/partial double bond"],"Phenol does not react further with HI to give iodobenzene.")
M(ET,'medium',"2026:56/7 C",[],
 "What are the products when benzyl phenyl ether, C6H5–CH2–O–C6H5, reacts with HI?",
 ["C6H5CH2OH and C6H5I","C6H5CH2I and C6H5OCH3","C6H5CH2I and C6H5OH","C6H5CH3 and C6H5OH"],2,
 "The O–C6H5 bond is strong because of resonance, so the CH2–O bond breaks. I^- goes to the benzyl carbon and phenol is left.\nKey idea: Which of the two C–O bonds has partial double bond character?",["Iodobenzene is not formed: the bond between the ring and O does not break."])
W(ET,'medium',2,"2026:56/1,56/3,56/4;2025:56/5,VI;2024:56/2",
 ["MCQ: (CH3)3C–O–C2H5 + HI: (CH3)3C–I and C2H5OH. (2026)","Complete: (CH3)3C–O–CH3 + HI → (CH3)3C–I + CH3OH. (2025, 2024)","Assertion–Reason: (CH3)3C–O–CH3 gives (CH3)3C–I and CH3OH with HI, because the reaction is SN1. Both true, and R explains A. (2026, 2025)"],
 "Write the products when tert-butyl methyl ether, (CH3)3C–O–CH3, reacts with HI. Give the reason.",
 "(CH3)3C–O–CH3 + HI → (CH3)3C–I + CH3OH\nThe products are tert-butyl iodide and methanol. The reaction is SN1: the protonated ether loses methanol and forms the stable tertiary carbocation, (CH3)3C^+, which takes up I^-.",
 ["(CH3)3C–I/tert-butyl iodide/2-iodo-2-methylpropane","CH3OH/methanol/methyl alcohol","tertiary carbocation / SN1/carbocation/SN1"],"If one alkyl group is tertiary, the iodide forms from the tertiary group, not from the smaller one.")
W(ET,'medium',2,"2025:VI C;2024:56/2,56/3;2023:56/C C",
 ["Dimethyl ether + HI: CH3I + CH3OH. (2023)","1-Propoxypropane + HI: CH3CH2CH2OH + CH3CH2CH2I. (2023)","Assertion–Reason: methoxyethane + HI gives ethanol and iodomethane; the mechanism is SN1. A is true, R is false: it is SN2. (2025)"],
 "Write the products when 2-methoxypropane, (CH3)2CH–O–CH3, is treated with HI. Explain.",
 "(CH3)2CH–O–CH3 + HI → (CH3)2CH–OH + CH3I\nThe products are propan-2-ol and methyl iodide. The alkyl groups are primary or secondary, so the reaction is SN2: I^- attacks the smaller, less crowded CH3 group.",
 ["(CH3)2CH–OH/propan-2-ol/2-propanol/isopropanol/isopropyl alcohol","CH3I/methyl iodide/iodomethane","SN2 / smaller group/SN2/smaller"],"The smaller group becomes the iodide when no tertiary group is present.")
M(ET,'easy',"2024:56/3;2023:56/4",
 ["MCQ: CH3–O–CH3 with excess HI gives 2CH3I. (2024)"],
 "What does diethyl ether give when it is heated with excess HI?",
 ["Ethyl iodide only","Ethanol only","Methyl iodide","Iodoform"],0,
 "C2H5–O–C2H5 + HI → C2H5I + C2H5OH. With excess HI, the ethanol formed also changes to C2H5I.\nKey idea: The first step gives an alcohol. What does more HI do to it?",["With only one mole of HI, ethanol is also a product."])
W(ET,'easy',1,"2026:56/5;2025:56/5;2023:56/C C",[],
 "What is formed when anisole is treated with a mixture of conc. HNO3 and conc. H2SO4?",
 "A mixture of 2-nitroanisole (o-nitroanisole, minor) and 4-nitroanisole (p-nitroanisole, major):\nC6H5OCH3 + HNO3 → O2N–C6H4–OCH3 + H2O",
 ["2-nitroanisole/o-nitroanisole/ortho-nitroanisole","4-nitroanisole/p-nitroanisole/para-nitroanisole"],"OCH3 activates the ring and is ortho, para directing. The para isomer is less crowded.")
W(ET,'easy',1,"2023:56/C C",[],
 "What is formed when anisole reacts with bromine in ethanoic acid?",
 "p-Bromoanisole (major, about 90%) and o-bromoanisole (minor):\nC6H5OCH3 + Br2 → Br–C6H4–OCH3 + HBr",
 ["p-bromoanisole/4-bromoanisole/para-bromoanisole","o-bromoanisole/2-bromoanisole/ortho-bromoanisole"],"No FeBr3 is needed, because OCH3 activates the ring strongly.")
W(ET,'easy',1,"2026:56/5;2024:56/4,VI;2023:56/2",
 ["Write the equation for the Friedel–Crafts alkylation of anisole. (2024)"],
 "What happens when anisole is treated with CH3Cl in the presence of anhydrous AlCl3 (in CS2)?",
 "Friedel–Crafts alkylation takes place. A CH3 group enters at the ortho and para positions:\nC6H5OCH3 + CH3Cl → CH3–C6H4–OCH3 + HCl\nProducts: 4-methoxytoluene (major) and 2-methoxytoluene (minor).",
 ["4-methoxytoluene/p-methoxytoluene/4-methylanisole/p-methylanisole","2-methoxytoluene/o-methoxytoluene/2-methylanisole/o-methylanisole"],"Methoxytoluene is the same as methylanisole.")
W(ET,'easy',1,"2026:56/1;2024:56/2,56/S C;2023:56/1,VI",
 ["How do you convert anisole to 2-methoxyacetophenone? CH3COCl and anhydrous AlCl3; it is the ortho product. (2024, 2023)"],
 "What happens when anisole is treated with CH3COCl in the presence of anhydrous AlCl3?",
 "Friedel–Crafts acylation takes place. A COCH3 group enters at the ortho and para positions:\nC6H5OCH3 + CH3COCl → CH3CO–C6H4–OCH3 + HCl\nProducts: 4-methoxyacetophenone (major) and 2-methoxyacetophenone (minor).",
 ["4-methoxyacetophenone/p-methoxyacetophenone","2-methoxyacetophenone/o-methoxyacetophenone"],"Alkylation adds R; acylation adds RCO.")
P=S.build()
