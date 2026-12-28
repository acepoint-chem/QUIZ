# CBSE 12 Amines: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired).
from pqlib import Chap
CP,PR,BA,RX,DT,ES,DZ,CV=T=['Classification, Naming and Physical Properties','Preparation of Amines','Basic Strength of Amines','Chemical Reactions of Amines','Distinguishing Tests','Electrophilic Substitution of Aniline','Diazonium Salts','Conversions and Identify the Compound']
S=Chap('c12-9',T); W,M=S.W,S.M
# ---- classification, naming, physical properties
M(CP,'easy',"2026:56/2;2024:56/4;2022:56/6 C",
 ["Classify 2-(N,N-dimethylamino)naphthalene and 2-naphthylamine: the first, with –N(CH3)2, is tertiary; the second, with –NH2, is primary. (2026)","Pick the secondary amine: CH3NHCH(CH3)2. (2024) CH3CH2NHCH2CH3. (2022 Compartment)","Pick the primary amine: C2H5NH2. (2024) (C2H5)2CHNH2. (2022 Compartment)","Pick the tertiary amine: CH3–N(CH3)–C2H5. (2022 Compartment)"],
 "Which of these is a tertiary amine?",
 ["(C2H5)2CHNH2","CH3NHCH2CH3","(CH3)3N","(CH3)2CHNH2"],2,
 "In (CH3)3N the nitrogen is joined to three carbon atoms, so it is tertiary. (C2H5)2CHNH2 and (CH3)2CHNH2 have –NH2, so they are primary. CH3NHCH2CH3 has –NH–, so it is secondary.\nKey idea: Count the carbon atoms joined to nitrogen, not the branches of the carbon chain.",["(C2H5)2CHNH2 looks branched, but only one carbon is joined to N."])
M(CP,'easy',"2025:56/5;2023:56/1;2022:56/4",
 ["IUPAC name of CH3–N(C6H5)–CH2CH3: N-ethyl-N-methylaniline (N-ethyl-N-methylbenzenamine). (2023)","IUPAC name of (CH3CH2)2NCH3: N-ethyl-N-methylethanamine. (2022)"],
 "What is the IUPAC name of CH3–CH2–N(CH3)–CH2–CH2–CH3?",
 ["N-Ethyl-N-methylpropan-1-amine","N,N-Dimethylpropan-1-amine","N,N-Diethylpropan-1-amine","N-Methylpentan-2-amine"],0,
 "The longest chain on nitrogen has 3 carbons, so the parent is propan-1-amine. The other two groups on nitrogen, ethyl and methyl, get the prefix N.\nKey idea: The longest carbon chain on nitrogen gives the parent name.")
W(CP,'easy',1,"2026:56/2,VI;2025:56/6;2024:56/4;2023:VI,56/C C;2022:56/5",
 ["Assertion–Reason: propylamine boils higher than trimethylamine; propylamine has intermolecular hydrogen bonding, trimethylamine does not. Both true, and R explains A. (2026)","Assertion–Reason: (CH3)3N boils higher than CH3CH2CH2NH2; hydrogen bonding is more extensive in CH3CH2CH2NH2. A is false, R is true. (2025)","Assertion–Reason: (C2H5)2NH boils lower than n-C4H9NH2, because hydrogen bonding is more extensive in n-C4H9NH2. Both true, and R explains A. If R says it is more extensive in (C2H5)2NH, R is false. (2025)"],
 "Why do primary amines have higher boiling points than tertiary amines of similar molar mass?",
 "A primary amine has two H atoms on nitrogen, so its molecules are held together by intermolecular hydrogen bonds. A tertiary amine has no H atom on nitrogen, so it cannot form these hydrogen bonds. More heat is needed to separate the molecules of a primary amine.",
 ["hydrogen bonds/hydrogen bonding/H-bonding","no H atom on nitrogen/no H/no hydrogen/absent in tertiary/lack hydrogen/absence of hydrogen"],"For isomeric amines the order of boiling points is primary > secondary > tertiary.")
W(CP,'medium',1,"2025:56/1,56/4;2024:56/3;2023:56/2",
 ["Assertion–Reason: butan-1-ol boils higher than butan-1-amine, because butan-1-ol is more polar and forms stronger hydrogen bonds. Both true, and R explains A. (2024)","Arrange C2H5OH, C2H5NH2 and (C2H5)3N. The marking scheme gives (C2H5)3N < C2H5NH2 < C2H5OH, from hydrogen bonding. (2023)"],
 "Arrange in increasing order of boiling point: (CH3)2NH, C2H5NH2, C2H5OH. Give the reason.",
 "(CH3)2NH < C2H5NH2 < C2H5OH\nC2H5OH has the strongest hydrogen bonds because the O–H bond is more polar than the N–H bond.\nC2H5NH2 has two H atoms on nitrogen and (CH3)2NH has only one, so C2H5NH2 is more strongly hydrogen bonded.",
 ["(CH3)2NH < C2H5NH2 < C2H5OH","more polar/stronger hydrogen bonds/strongest hydrogen bonds/hydrogen bonds"],"Compare only molecules of similar mass this way. Real triethylamine is much heavier: it boils at about 362 K, above C2H5OH (351 K), so the 2023 marking scheme order does not match the measured values.")
M(CP,'medium',"2025:56/S C",[],
 "Which of these isomeric amines has the highest boiling point?",
 ["2,2-Dimethylpropanamine","3-Methylbutanamine","2-Methylbutanamine","Pentanamine"],3,
 "All four are primary amines with the same formula, so hydrogen bonding is similar. Pentanamine has a straight chain with the largest surface area, so its van der Waals forces are the strongest.\nKey idea: When hydrogen bonding is the same, compare the branching.",["Branching lowers the boiling point."])
W(CP,'easy',1,"2025:VI;2024:VI C;2023:56/C C;2022:56/4",
 ["Why are lower aliphatic amines soluble in water? They form hydrogen bonds with water molecules. (2023 Compartment)","Why does the solubility of amines decrease with increase in molar mass? The hydrophobic alkyl part becomes larger, so hydrogen bonding with water is less effective. (2023 Compartment)"],
 "Ethylamine is soluble in water but aniline is almost insoluble. Give the reason.",
 "Ethylamine forms hydrogen bonds with water molecules and its alkyl group is small, so it dissolves.\nIn aniline the large hydrophobic benzene ring reduces hydrogen bonding with water, so aniline does not dissolve.",
 ["hydrogen bonds with water/hydrogen bonds/hydrogen bonding","large hydrophobic benzene ring/benzene ring/hydrophobic/hydrocarbon part"],"Aniline does dissolve in dilute HCl, because it forms an ionic salt.")
W(CP,'medium',1,"2025:56/4,VI C;2022:56/1,VI C",[],
 "Arrange in increasing order of solubility in water: (C2H5)2NH, C2H5NH2, C6H5NH2. Give the reason.",
 "C6H5NH2 < (C2H5)2NH < C2H5NH2\nC2H5NH2 has two N–H bonds and a small alkyl group, so it forms the most hydrogen bonds with water. (C2H5)2NH has one N–H bond and a larger hydrocarbon part. Aniline has a large hydrophobic ring, so it is the least soluble.",
 ["C6H5NH2 < (C2H5)2NH < C2H5NH2","hydrogen bonds/hydrogen bonding/hydrophobic"],"More N–H bonds and a smaller hydrocarbon part mean more solubility.")
W(CP,'easy',1,"2026:56/2;2023:56/C C",
 ["Why are amines less soluble in water than alcohols? The N–H bond is less polar than the O–H bond. (2023 Compartment)"],
 "Which is more soluble in water: butan-1-amine or butan-1-ol? Why?",
 "Butan-1-ol. Oxygen is more electronegative than nitrogen, so the O–H bond is more polar than the N–H bond. The alcohol therefore forms stronger hydrogen bonds with water.",
 ["butan-1-ol/butanol/1-butanol","more electronegative/more polar/polar","stronger hydrogen bonds/hydrogen bonds"],"The same reason explains why alcohols boil higher than amines of similar mass.")
# ---- preparation
W(PR,'medium',1,"2024:56/1;2023:56/1,56/2,56/3;2022:56/1,56/4,VI",[],
 "Write the reactions of the Gabriel phthalimide synthesis with a suitable example.",
 "(1) Phthalimide + KOH (ethanolic) → potassium phthalimide + H2O\n(2) Potassium phthalimide + C2H5Br → N-ethylphthalimide + KBr\n(3) N-Ethylphthalimide + 2NaOH (aq) → C2H5NH2 + sodium phthalate\nThe product is a pure primary aliphatic amine.",
 ["potassium phthalimide","N-ethylphthalimide/N-alkylphthalimide/alkyl phthalimide","C2H5NH2/ethanamine/ethylamine/primary aliphatic amine/primary amine/CH3CH2NH2","sodium phthalate"],"Remember the three steps: KOH, then R–X, then aqueous NaOH.")
W(PR,'medium',1,"2026:56/2,56/3,56/7 C;2025:56/1,56/2,56/S C;2024:VI C;2022:56/6 C",
 ["Assertion–Reason: aromatic primary amines cannot be prepared by Gabriel synthesis, because aryl halides do not undergo nucleophilic substitution with the anion formed by phthalimide. Both true, and R explains A. (2025)","Assertion–Reason: aromatic primary amines can be prepared by Gabriel synthesis; aryl halides do not undergo nucleophilic substitution with the phthalimide anion. A is false, R is true. (2026)","Assertion–Reason: aromatic primary amines cannot be prepared by Gabriel synthesis; the synthesis is used for primary aliphatic amines. Both true, but R does not explain A. If A says they can easily be prepared, A is false. (2026)"],
 "Why can aniline and other aromatic primary amines not be prepared by the Gabriel phthalimide synthesis?",
 "The synthesis needs a halide that undergoes nucleophilic substitution with the anion formed by phthalimide. Aryl halides do not undergo this nucleophilic substitution, so no N-arylphthalimide forms and no aromatic amine is obtained.",
 ["aryl halides","nucleophilic substitution"],"The C–X bond of an aryl halide has partial double bond character, so it is hard to break.")
M(PR,'easy',"2025:VI,VI C;2024:56/2;2023:VI",
 ["Assertion–Reason: aliphatic primary amines can be prepared by Gabriel synthesis, because alkyl halides undergo nucleophilic substitution with the phthalimide anion. Both true, and R explains A. If A says aromatic primary amines, A is false. (2024)"],
 "Which class of amines is prepared by the Gabriel phthalimide synthesis?",
 ["Primary aromatic amines","Primary aliphatic amines","Secondary amines","Tertiary amines"],1,
 "The phthalimide anion attacks an alkyl halide once, and hydrolysis then sets free a pure primary aliphatic amine.\nKey idea: Ask which halides the phthalimide anion can attack, and how many alkyl groups join nitrogen.",["Aryl halides do not react with the phthalimide anion."])
W(PR,'medium',1,"2026:VI,56/7 C,VI C;2025:VI,VI C;2024:VI;2023:56/1,VI,VI C;2022:56/1,56/4,VI",
 ["MCQ: what does CH3CONH2 give with Br2 and alkali? CH3NH2, methanamine. (2026, 2023)","What happens when ethanamide is heated with Br2 and aqueous NaOH or KOH? Methanamine forms. (2026 Compartment, 2025, 2023)","Complete: C6H5CONH2 + NaOBr gives aniline, C6H5NH2. (2026 Compartment)","Convert ethanamide to methanamine: Br2 + NaOH. (2022)"],
 "Explain the Hoffmann bromamide degradation reaction with an equation.",
 "When an amide is heated with bromine and aqueous or ethanolic NaOH, it gives a primary amine with one carbon atom less than the amide.\nCH3CONH2 + Br2 + 4NaOH → CH3NH2 + Na2CO3 + 2NaBr + 2H2O",
 ["amide","primary amine/CH3NH2/methylamine/methanamine","one carbon atom less/one carbon less/one carbon fewer/loses one carbon","Br2 + 4NaOH/Br2/bromine"],"The lost carbon is the C=O carbon: it leaves as carbonate.")
M(PR,'easy',"2026:56/5;2025:56/4;2024:VI C;2023:56/5,56/C C",
 ["Name the reaction that converts amides into amines with one carbon less: Hoffmann bromamide degradation. (2024 Compartment, 2023)","Which substances are used in the reaction: RCONH2, NaOH, Br2, CHCl3? RCONH2, NaOH and Br2, not CHCl3. (2026)","Which of ArNO2, ArNH2, ArCONH2, ArCH2NH2 gives this reaction? ArCONH2. (2025)"],
 "Which compound undergoes the Hoffmann bromamide degradation reaction?",
 ["C6H5NO2","CH3–C≡N","CH3CH2NH2","CH3CH2CONH2"],3,
 "The reaction needs an amide with a –CONH2 group. CH3CH2CONH2 with Br2 and NaOH gives CH3CH2NH2.\nKey idea: The word 'bromamide' tells you the two starting materials.",["Nitriles and nitro compounds give amines by reduction, not by this reaction."])
W(PR,'hard',3,"2025:56/S C",
 ["The same question with methanamine: the product is C6H5CONHCH3, N-methylbenzamide, and it does not undergo the reaction. (2025 Compartment)"],
 "Ethanamine reacts with benzoyl chloride to form a product X. Write the structure and IUPAC name of X. Can X undergo the Hoffmann bromamide degradation reaction? Give the reason.",
 "C2H5NH2 + C6H5COCl → C6H5CONHC2H5 + HCl\nX is C6H5–CO–NH–C2H5, N-ethylbenzamide.\nNo, X does not undergo the Hoffmann bromamide reaction. X is an N-substituted amide. The reaction needs an unsubstituted amide with a –CONH2 group.",
 ["C6H5CONHC2H5/C6H5–CO–NH–C2H5/C6H5CONHCH2CH3/C6H5-CO-NH-C2H5","N-ethylbenzamide","No/does not/cannot","N-substituted amide/substituted amide"],"Two H atoms on the amide nitrogen are needed: one is replaced by Br and the other is removed by the base.")
W(PR,'easy',1,"2026:VI C;2025:56/2;2024:56/2,VI;2023:56/1,56/2,VI C;2022:56/3",
 ["Explain ammonolysis: an alkyl halide is heated with ethanolic ammonia in a sealed tube and –NH2 replaces the halogen. (2024)","Assertion–Reason: ammonolysis is not suitable for pure primary amines; it yields mainly secondary amines (or mainly tertiary amines). A is true, R is false: a mixture forms. (2023)","Assertion–Reason: ammonolysis uses an alkyl halide and ethanolic ammonia; it mainly produces secondary amines. A is true, R is false. (2024)","Assertion–Reason: ammonolysis uses an alkyl halide and ethanolic ammonia; it is not a good method for pure primary amines. Both true, but R does not explain A. (2026 Compartment)"],
 "Why is ammonolysis of alkyl halides not a good method to prepare pure primary amines?",
 "The primary amine formed is itself a nucleophile and reacts further with the alkyl halide. The product is a mixture of primary, secondary and tertiary amines and a quaternary ammonium salt, which is hard to separate.",
 ["mixture","primary, secondary and tertiary amines/secondary and tertiary","quaternary ammonium salt/quaternary"],"RNH2 → R₂NH → R₃N → R₄N^+X^-: each product can react again.")
M(PR,'medium',"2026:VI;2025:56/7;2023:56/3",
 ["Ammonia with a large excess of ethyl chloride gives mainly tetraethylammonium chloride. (2026)","Alkyl iodide with a large excess of ammonia gives mainly the primary amine. (2025)","Ammonia treated with excess alkyl iodide; the options were primary, secondary, tertiary amine or a mixture of amines. The answer is a mixture of amines, because alkylation goes on step by step. (2025)"],
 "Ammonia reacts with a large excess of methyl chloride. What is the main product?",
 ["Methylamine","Dimethylamine","Tetramethylammonium chloride","Trimethylamine"],2,
 "With a large excess of CH3Cl, alkylation continues until all H atoms on nitrogen are replaced and the quaternary salt (CH3)4N^+Cl^- forms.\nKey idea: Ask which reactant is left over after the first step.",["A large excess of NH3 gives mainly the primary amine."])
W(PR,'medium',1,"2025:56/S C",[],
 "Why can aniline not be prepared by the ammonolysis of chlorobenzene under normal conditions?",
 "In chlorobenzene the lone pair of Cl is in resonance with the ring, so the C–Cl bond has partial double bond character. It is not broken easily by NH3, so nucleophilic substitution does not take place.",
 ["partial double bond character/partial double bond","not broken easily/nucleophilic substitution"],"Make aniline by reducing nitrobenzene instead.")
M(PR,'medium',"2023:56/5",[],
 "Which reagent is not a good choice for reducing nitrobenzene to aniline?",
 ["LiAlH4","H2/Ni","Fe and HCl","Sn and HCl"],0,
 "LiAlH4 reduces aromatic nitro compounds to azo compounds, not to aniline. The other three give aniline.\nKey idea: One of these is the usual choice for nitriles and amides, not for nitro compounds.",["Metal + acid or H2 with a catalyst is used for nitro compounds."])
M(PR,'easy',"2026:56/2,56/7 C,VI C;2024:56/5,VI;2023:56/4;2022:56/4",
 ["Convert nitrobenzene to aniline: Sn + HCl or Fe + HCl. (2024, 2022)","Nitrobenzene with Fe and HCl gives aniline. (2026 Compartment)","Complete: p-nitrotoluene + Fe/HCl gives p-toluidine, p-CH3–C6H4–NH2. (2026)","MCQ: nitrobenzene heated with Sn and conc. HCl. The marking scheme gives aniline, C6H5NH2. (2023)","MCQ: which reaction prepares aniline? Nitrobenzene + H2 with finely divided Ni. C6H5Cl + ethanolic NH3 does not work; benzamide or benzonitrile + LiAlH4 gives benzylamine. (2026 Compartment)"],
 "Which class of compound is formed when an aromatic nitro compound is reduced with Sn and HCl?",
 ["Aromatic amide","Aromatic primary amine","Aromatic oxime","Aromatic hydrocarbon"],1,
 "The –NO2 group is reduced to –NH2: C6H5NO2 + 6[H] → C6H5NH2 + 2H2O.\nKey idea: Follow what happens to the –NO2 group on reduction.",["In acid the amine is present as its salt. Alkali sets the amine free."])
W(PR,'medium',1,"2024:VI C;2023:56/C C",
 ["MCQ: which is the better choice for reducing nitrobenzene to aniline: H2/Ni, LiAlH4, Fe and HCl, or Sn and HCl? Fe and HCl. (2024 Compartment)"],
 "Why is reduction with iron scrap and hydrochloric acid preferred for preparing amines from nitro compounds?",
 "The FeCl2 formed is hydrolysed and releases HCl during the reaction. So only a small amount of HCl is needed to start the reaction.",
 ["FeCl2","releases HCl/hydrolysed/hydrolyzed/regenerates HCl/HCl is regenerated","small amount of HCl/small amount"],"Iron scrap is also cheap.")
M(PR,'easy',"2026:56/2;2025:56/7,VI;2023:56/3,56/4;2022:56/4",
 ["Convert ethanenitrile to ethanamine: LiAlH4, then water. (2025, 2022)","Convert propanenitrile to 1-aminopropane: LiAlH4 or H2/Ni. (2025)","Convert butanenitrile to 1-aminobutane: LiAlH4 or H2/Ni. (2023)","MCQ: ethanenitrile with sodium and alcohol gives 1-aminoethane. (2023)"],
 "What is formed when ethanenitrile is reduced with lithium aluminium hydride?",
 ["Methylamine","Ethanal","Propylamine","Ethylamine"],3,
 "CH3C≡N + 4[H] → CH3CH2NH2. The nitrile carbon stays in the product, so there are two carbon atoms.\nKey idea: Reduction of a nitrile does not change the number of carbon atoms.")
M(PR,'easy',"2026:56/2;2025:56/1",
 ["Complete: CH3CONH2 with LiAlH4, then H2O, gives CH3CH2NH2. (2026)"],
 "Which reagent is best for converting propanamide into propanamine?",
 ["Excess H2","Br2 in aqueous NaOH","LiAlH4 in ether","I2 in the presence of red phosphorus"],2,
 "LiAlH4 reduces –CONH2 to –CH2NH2, so the number of carbon atoms stays 3.\nKey idea: Count the carbon atoms in the amide and in the amine.",["Br2 with NaOH gives ethanamine, with one carbon less."])
W(PR,'medium',2,"2026:56/7 C;2025:56/1;2024:56/2;2023:56/5;2022:56/6 C",
 ["MCQ: how is butanenitrile prepared? Heat propyl chloride with KCN: the –CN carbon adds one carbon to the chain. (2024)","Iodomethane to ethanamine: KCN, then LiAlH4. (2026 Compartment)","CH3Br with KCN gives A, and A with LiAlH4 gives B: A = CH3CN, B = CH3CH2NH2. (2022 Compartment)","CH3CH2Cl with NaCN gives A, and A with H2/Ni gives B: A = CH3CH2CN, B = CH3CH2CH2NH2. (2025)"],
 "How will you convert bromoethane to propanamine?",
 "CH3CH2Br + KCN (ethanolic) → CH3CH2CN + KBr\nCH3CH2CN + 4[H] → CH3CH2CH2NH2 (LiAlH4 or H2/Ni)",
 ["KCN/NaCN","CH3CH2CN/propanenitrile/C2H5CN/ethyl cyanide/propionitrile","LiAlH4/H2/Ni/Na + C2H5OH"],"R–X → R–CN → R–CH2NH2 adds one carbon atom. This is called ascent of the amine series.")
# ---- basic strength
M(PR,'medium',"2026:56/4",[],
 "When an amide reacts with NaOBr (Br2 + NaOH), in what form is the carbonyl carbon lost?",
 ["HCO3^-","CO2","CO3^2-","CO"],2,
 "The reaction takes place in strong alkali, so the C=O carbon leaves as the carbonate ion:\nRCONH2 + Br2 + 4NaOH → RNH2 + Na2CO3 + 2NaBr + 2H2O.\nKey idea: Look at the sodium salts formed in the Hoffmann equation.",["No gas is given off: CO2 cannot stay free in strong alkali."])
W(PR,'medium',1,"2026:56/4;2025:56/6,56/7",
 ["Write the product when phthalamide, C6H4(CONH2)2, is strongly heated: phthalimide, C6H4(CO)2NH, with loss of NH3. (2025)","Write the final product when phthalic acid is treated with NH3 and then strongly heated: phthalimide. (2025)"],
 "What happens when phthalic acid is treated with ammonia and then heated strongly? Write the equations.",
 "Phthalimide is formed in the end.\n(1) C6H4(COOH)2 + 2NH3 → C6H4(COONH4)2 (ammonium phthalate)\n(2) On heating: C6H4(COONH4)2 → C6H4(CONH2)2 (phthalamide) + 2H2O\n(3) On strong heating: C6H4(CONH2)2 → C6H4(CO)2NH (phthalimide) + NH3",
 ["ammonium phthalate/C6H4(COONH4)2","phthalamide/C6H4(CONH2)2","phthalimide/C6H4(CO)2NH"],"The two –COOH groups are on neighbouring carbon atoms, so a five-membered ring can close. Phthalimide is the starting material of the Gabriel synthesis.")
W(BA,'easy',1,"2026:56/7 C;2025:56/2,56/7,VI C;2024:56/1,56/2,56/4,VI C;2023:VI;2022:56/5,56/6 C",
 ["Which is the stronger base, aniline or methylamine, and why? Methylamine. (2023)","Why is aniline a weaker base than alkylamines? (2022 Compartment)","Assertion–Reason: aniline is a stronger base than ammonia; the lone pair of aniline is less available due to resonance. A is false, R is true. (2024)","Assertion–Reason: aniline is a weaker base than cyclohexylamine; aniline is resonance stabilised. Both statements are true. (2024)"],
 "Why is the pK_b of aniline higher than that of methylamine?",
 "A higher pK_b means a weaker base.\nIn aniline the lone pair on nitrogen is in resonance with the benzene ring, so it is less available for protonation.\nIn methylamine the +I effect of the –CH3 group increases the electron density on nitrogen, so the lone pair is easily available.",
 ["resonance/delocalised/delocalized","less available/not available/not easily available","+I effect/+I/electron density on nitrogen"],"For the cyclohexylamine pair, the 2024 marking scheme says R does not explain A. Resonance is the NCERT reason why aniline is weak, so R does explain A.")
W(BA,'medium',1,"2026:56/4;2025:56/2,56/7;2024:56/3,VI,VI C;2022:56/5",
 ["Decreasing order of CH3NH2, (CH3)2NH, (CH3)3N in water: (CH3)2NH > CH3NH2 > (CH3)3N. (2026)","With NH3 included: NH3 < (CH3)3N < CH3NH2 < (CH3)2NH. (2025)","With C6H5NH2 included: C6H5NH2 < (CH3)3N < CH3NH2 < (CH3)2NH. (2024)","Which is the strongest base in water, or has the lowest pK_b, among methylamine, dimethylamine, trimethylamine or ammonia, and aniline? Dimethylamine. (2024, 2024 Compartment)"],
 "Arrange in increasing order of basic strength in aqueous solution: CH3NH2, (CH3)3N, (CH3)2NH. Which effects decide this order?",
 "(CH3)3N < CH3NH2 < (CH3)2NH\nThree effects act together: the +I effect of the –CH3 groups, solvation of the ammonium ion by hydrogen bonding with water, and steric hindrance.\nThe secondary amine has the best combination. The tertiary amine is weakest because its ion is poorly solvated and its nitrogen is crowded.",
 ["(CH3)3N < CH3NH2 < (CH3)2NH","+I effect/+I/inductive effect/electron releasing/electron donating","solvation/solvated/hydration/hydrogen bonding","steric hindrance/steric/crowded"],"Methyl amines in water: secondary > primary > tertiary (2, 1, 3).")
W(BA,'medium',1,"2026:56/1;2025:VI;2023:56/2,56/5",
 ["Why is CH3NH2 a stronger base than (CH3)3N in water? The same three effects. (2026)"],
 "In aqueous solution (CH3)2NH is a stronger base than (CH3)3N. Give the reason.",
 "Basic strength in water depends on the inductive effect, solvation of the ammonium ion by hydrogen bonding, and steric hindrance together.\n(CH3)3N has the largest +I effect, but its ion (CH3)3NH^+ has only one H atom, so it is poorly solvated. Its three methyl groups also hinder the approach of the proton.\nSo (CH3)2NH is the stronger base.",
 ["inductive effect/+I effect","solvation/solvated/hydrogen bonding","steric hindrance/hinder"],"In the gas phase only the +I effect works, so there (CH3)3N is stronger.")
M(BA,'medium',"2026:56/3,56/4;2025:56/6;2023:56/1,56/4,56/C C;2022:56/1,56/6 C",
 ["Assertion–Reason: (C2H5)2NH is more basic than (C2H5)3N in water; (C2H5)2NH has more steric hindrance and +I effect than (C2H5)3N. A is true, R is false: (C2H5)3N has more of both. (2023)","Strongest base in water among (C2H5)2NH, (C2H5)3N, C2H5NH2, C6H5NH2: (C2H5)2NH. (2025)","Increasing order of pK_b in water: (C2H5)2NH < (C2H5)3N < C2H5NH2. (2023)","Increasing order of basic strength: C2H5NH2 < (C2H5)3N < (C2H5)2NH. (2022 Compartment)"],
 "What is the decreasing order of basic strength of the ethyl amines in aqueous solution?",
 ["(C2H5)3N > C2H5NH2 > (C2H5)2NH","(C2H5)2NH > (C2H5)3N > C2H5NH2","(C2H5)2NH > C2H5NH2 > (C2H5)3N","C2H5NH2 > (C2H5)2NH > (C2H5)3N"],1,
 "For ethyl amines the +I effect, solvation and steric hindrance together give secondary > tertiary > primary (pK_b 3.00, 3.25, 3.29).\nKey idea: The ethyl order is not the same as the methyl order.",["Methyl: 2 > 1 > 3. Ethyl: 2 > 3 > 1."])
M(BA,'medium',"2026:56/7 C;2024:56/4,56/S C;2023:56/C C",
 ["Decreasing order of the three ethyl amines in the gas phase: (C2H5)3N > (C2H5)2NH > C2H5NH2. The 2023 marking scheme printed another option by mistake. (2023 Compartment)","Decreasing order of NH3, (C2H5)2NH, (C2H5)3N, C2H5NH2 in the gas phase: (C2H5)3N > (C2H5)2NH > C2H5NH2 > NH3. (2026 Compartment)","Increasing order for ethyl amines in the gas phase: C2H5NH2 < (C2H5)2NH < (C2H5)3N. (2024)"],
 "What is the increasing order of basic strength of ammonia and the methyl amines in the gaseous phase?",
 ["NH3 < CH3NH2 < (CH3)3N < (CH3)2NH","NH3 < (CH3)2NH < (CH3)3N < CH3NH2","(CH3)3N < (CH3)2NH < CH3NH2 < NH3","NH3 < CH3NH2 < (CH3)2NH < (CH3)3N"],3,
 "In the gas phase there is no water, so there is no solvation effect. The +I effect decides: more alkyl groups give a stronger base.\nKey idea: Ask which effect disappears when there is no solvent.")
W(BA,'medium',1,"2025:56/5;2022:56/1,56/2",
 ["Decreasing order of pK_b of C2H5NH2, C6H5NH2, NH3: C6H5NH2 > NH3 > C2H5NH2. (2022)","Increasing order of pK_b of C6H5NH2, NH3, C2H5NH2, (CH3)3N: C2H5NH2 < (CH3)3N < NH3 < C6H5NH2 in water. No phase was given, so the gas phase order (CH3)3N < C2H5NH2 < NH3 < C6H5NH2 was also accepted. (2022)"],
 "Arrange in increasing order of pK_b in aqueous solution: C6H5NH2, (CH3)2NH, NH3, CH3NH2, (CH3)3N. How is pK_b related to basic strength?",
 "(CH3)2NH < CH3NH2 < (CH3)3N < NH3 < C6H5NH2\nThe strongest base has the lowest pK_b. Alkylamines are stronger bases than NH3, and aniline is weaker than NH3.",
 ["(CH3)2NH < CH3NH2 < (CH3)3N < NH3 < C6H5NH2","strongest base has the lowest pKb/lowest/stronger base lower pKb/stronger base smaller pKb/strongest base smallest pKb/weaker base higher pKb/inversely"],"First write the order of basic strength, then reverse it.")
M(BA,'easy',"2026:VI C;2023:56/1",
 ["Least basic among CH3NH2, C6H5NH2, (CH3)3N, (CH3)2NH: C6H5NH2. (2026 Compartment)"],
 "Which of these is the least basic?",
 ["C6H5NH2","NH3","(CH3)2NH","(CH3)3N"],0,
 "The lone pair of aniline is spread over the benzene ring by resonance, so aniline is weaker than ammonia. Alkylamines are stronger than ammonia.\nKey idea: Look for the amine whose lone pair is in resonance.")
W(BA,'medium',2,"2025:56/1,56/2,VI C;2024:56/1,56/2;2023:56/C C;2022:VI C",
 ["Decreasing order of pK_b of aniline, p-nitroaniline, p-methylaniline: p-nitroaniline > aniline > p-methylaniline. (2025)","MCQ: decreasing basic strength of the same three: p-toluidine > aniline > p-nitroaniline. (2023 Compartment)","Increasing basic strength: p-nitroaniline < aniline < CH3NH2. (2022 Compartment)","How does an electron releasing group affect the basic strength of an aromatic amine? It increases it. (2023 Compartment)","Assertion–Reason: p-nitroaniline is a weaker base than p-toluidine because –NO2 is electron withdrawing. Both true, and R explains A. If R says –NO2 is electron donating, R is false. (2024)"],
 "Arrange in increasing order of basic strength and give the reason: aniline, p-nitroaniline, p-toluidine.",
 "p-Nitroaniline < aniline < p-toluidine\nThe –NO2 group is electron withdrawing, so it lowers the electron density on nitrogen and the lone pair is less available.\nThe –CH3 group is electron releasing, so it raises the electron density on nitrogen and the lone pair is more available.",
 ["p-nitroaniline < aniline < p-toluidine/p-nitroaniline < aniline < p-methylaniline/4-nitroaniline < aniline < 4-methylaniline","electron withdrawing","electron releasing/electron donating"],"In one 2025 paper p-nitrotoluene was printed in place of p-toluidine by mistake, and full marks were given.")
M(BA,'medium',"2026:56/3;2023:56/2,56/3",
 ["Lowest pK_b among the same four: benzylamine. (2026)","Highest pK_b among the same four: p-nitroaniline. (2023)"],
 "Which is the strongest base?",
 ["p-O2N–C6H4–NH2","C6H5–NH2","C6H5–CH2–NH2","p-CH3–C6H4–NH2"],2,
 "In C6H5CH2NH2 the –NH2 group is on a CH2 carbon, not on the ring. Its lone pair is not in resonance with the ring, so it is the strongest base.\nKey idea: Check whether –NH2 is joined directly to the ring.",["Benzylamine behaves like an aliphatic amine."])
M(BA,'hard',"2026:56/5;2022:VI C",
 ["Increasing basic strength: C6H5NH2 < C6H5NHCH3 < C6H5CH2NH2. (2022 Compartment)"],
 "What is the increasing order of basic strength of C2H5NH2, (C2H5)2NH, C6H5CH2NH2, NH3 and C6H5NH2?",
 ["NH3 < C6H5NH2 < C6H5CH2NH2 < C2H5NH2 < (C2H5)2NH","C6H5NH2 < NH3 < C6H5CH2NH2 < C2H5NH2 < (C2H5)2NH","C6H5CH2NH2 < (C2H5)2NH < NH3 < C6H5NH2 < C2H5NH2","C2H5NH2 < C6H5NH2 < NH3 < C6H5CH2NH2 < (C2H5)2NH"],1,
 "pK_b values: C6H5NH2 9.38, NH3 4.75, C6H5CH2NH2 4.70, C2H5NH2 3.29, (C2H5)2NH 3.00. A lower pK_b means a stronger base.\nKey idea: Place aniline first, then ammonia, then the amines with sp3 carbon on nitrogen.")
M(BA,'hard',"2026:56/1,56/4;2025:56/4",
 ["Decreasing order of pK_b: C6H5NH2 > C6H5NHCH3 > C2H5NH2. (2026)","Decreasing order of pK_b of C2H5NH2, (C2H5)2NH, C6H5NHCH3, C6H5NH2: C6H5NH2 > C6H5NHCH3 > C2H5NH2 > (C2H5)2NH. (2025)"],
 "Which of these amines has the lowest pK_b?",
 ["C6H5–NH2","C6H5–NHCH3","p-O2N–C6H4–NH2","C6H5–N(CH3)2"],3,
 "All four have nitrogen on the ring. Each –CH3 group on nitrogen releases electrons and makes the amine a little stronger, so C6H5N(CH3)2 is the strongest base with the lowest pK_b (8.92).\nKey idea: Lowest pK_b means strongest base.",["The –NO2 group makes p-nitroaniline the weakest base here."])
W(BA,'medium',1,"2025:56/1,56/4;2024:56/2,56/S C",
 ["Assertion–Reason: acetanilide is less basic than aniline, because acetylation decreases the electron density on nitrogen. Both true, and R explains A. (2025, 2024, 2024 Compartment)","If A says acetanilide is more basic than aniline, A is false and R is true. (2024 Compartment)"],
 "Why are amides less basic than amines?",
 "In an amide the lone pair on nitrogen is in resonance with the C=O group, which withdraws electrons. The electron density on nitrogen decreases, so the lone pair is less available for protonation.",
 ["resonance/delocalised/delocalized","C=O group/carbonyl/withdraws electrons","less available/not available/not easily available"],"Acetanilide is also an amide, so it is a weaker base than aniline.")
W(BA,'hard',1,"2025:56/1",[],
 "Methylamine in water reacts with ferric chloride to give a precipitate of hydrated ferric oxide. Give the reason.",
 "Methylamine is a base stronger than ammonia. In water it gives OH^- ions:\nCH3NH2 + H2O ⇌ CH3NH3^+ + OH^-\nThe OH^- ions react with FeCl3 and precipitate hydrated ferric oxide:\n2Fe^3+ + 6OH^- → Fe2O3·3H2O",
 ["OH^- ions/OH^-","CH3NH3^+/base","Fe2O3·3H2O/hydrated ferric oxide/Fe(OH)3"],"The precipitate is brown.")
# ---- reactions
W(RX,'easy',1,"2026:VI,56/7 C;2025:56/5,56/6;2024:VI;2023:56/1,56/2,56/3,VI,VI C;2022:56/1,56/4,VI,VI C",
 ["Write the equation for ethylamine heated with CHCl3 and ethanolic KOH: C2H5NH2 + CHCl3 + 3KOH → C2H5NC + 3KCl + 3H2O. (2025)","Aniline with CHCl3 and ethanolic KOH, or aniline to phenyl isocyanide: C6H5NC forms. (2025, 2022)"],
 "Explain the carbylamine reaction with an equation.",
 "When an aliphatic or aromatic primary amine is heated with chloroform and ethanolic KOH, it forms an isocyanide (carbylamine), which has a foul smell.\nC6H5NH2 + CHCl3 + 3KOH → C6H5NC + 3KCl + 3H2O",
 ["primary amine","chloroform/CHCl3","isocyanide/carbylamine/C6H5NC/phenyl isocyanide","foul smell/smell/foul-smelling/bad smell/unpleasant smell/odour/odor/offensive"],"Secondary and tertiary amines do not react, so this is a test for primary amines.")
M(RX,'easy',"2026:56/5;2025:56/7;2024:56/3;2023:56/5",
 ["The major product of the carbylamine reaction is an isocyanide. (2026)","Which of C2H5NH2, (C2H5)2NH, (C2H5)3N, C6H5NHCH3 gives the carbylamine reaction? C2H5NH2. (2024)","In C6H5NH2 + CHCl3 + 3KOH → A + 3B + 3C, A is C6H5NC. (2023)"],
 "Which amine does not give a foul smell when heated with chloroform and ethanolic KOH?",
 ["CH3CH2NH2","(CH3CH2)3N","(CH3)2CHCH2NH2","C6H5NH2"],1,
 "Only primary amines give the foul-smelling isocyanide. (CH3CH2)3N is a tertiary amine, so it does not react.\nKey idea: Look for the amine without an –NH2 group.")
W(RX,'medium',1,"2026:56/1,56/3,56/7 C;2025:56/6;2023:VI,VI C;2022:56/4,VI",
 ["Ethanamine + acetyl chloride: C2H5NH2 + CH3COCl → C2H5NHCOCH3 + HCl. (2022)","MCQ: CH3NH2 with (CH3CO)2O gives CH3NHCOCH3. (2026)","CH3NH2 + C6H5COCl → C6H5CONHCH3 + HCl. (2026 Compartment)","Obtain acetanilide from aniline; short note on acetylation of aniline. (2026, 2025, 2023)"],
 "What happens when aniline is treated with acetyl chloride in the presence of pyridine? Write the equation.",
 "Acetanilide is formed. An H atom of the –NH2 group is replaced by the acetyl group, –COCH3.\nC6H5NH2 + CH3COCl → C6H5NHCOCH3 + HCl",
 ["acetanilide/N-phenylethanamide/N-phenylacetamide","C6H5NHCOCH3"],"Acetic anhydride, (CH3CO)2O, gives the same product. Tertiary amines do not react because they have no H on nitrogen.")
W(RX,'easy',1,"2023:56/C C;2022:56/5",[],
 "What is the role of pyridine in the acylation of amines?",
 "Pyridine is a base stronger than the amine. It removes the HCl formed and shifts the equilibrium to the right-hand side.",
 ["removes the HCl/HCl","shifts the equilibrium/equilibrium"],"Without pyridine, HCl would turn some of the amine into its salt, which cannot react.")
W(RX,'easy',1,"2022:56/4",[],
 "Why do amines behave as nucleophiles?",
 "The nitrogen atom of an amine has a lone pair of electrons, which it can donate to an electron-deficient centre.",
 ["lone pair of electrons/lone pair/unshared pair"],"The same lone pair makes amines Lewis bases.")
W(RX,'easy',1,"2022:VI",[],
 "Write the chemical equation for the reaction of aniline with hydrochloric acid.",
 "C6H5NH2 + HCl → C6H5NH3^+Cl^-\nThe product is anilinium chloride.",
 ["C6H5NH3^+Cl^-/C6H5NH3Cl/anilinium chloride"],"NaOH sets the aniline free from this salt.")
M(RX,'medium',"2025:56/6,VI C;2024:VI;2023:56/4,VI",
 ["Methylamine with HNO2 gives mainly methyl alcohol, CH3OH. (2025 Compartment, 2024)","Which amine gives an alcohol with HNO2: C6H5NH2, C2H5NH2, (C2H5)2NH or (C2H5)3N? C2H5NH2. (2025)","Which gas is evolved when methylamine reacts with HNO2? N2. (2025)"],
 "What is mainly formed when ethylamine reacts with nitrous acid?",
 ["Ethyl nitrite","Ethane","Nitroethane","Ethyl alcohol"],3,
 "The aliphatic diazonium salt formed is unstable. It loses N2 gas and gives the alcohol:\nC2H5NH2 + HNO2 → C2H5OH + N2 + H2O.\nKey idea: Think about how stable an alkyldiazonium salt is.",["Aniline gives a diazonium salt with HNO2 at 273–278 K."])
# ---- tests
W(DT,'easy',1,"2026:56/3,56/5,56/7 C;2025:56/6;2024:56/4;2022:56/5",
 ["MCQ: the correct formula of Hinsberg's reagent is C6H5SO2Cl. (2026, 2025)","MCQ: which reagent distinguishes primary, secondary and tertiary amines? C6H5SO2Cl. (2026)"],
 "What is Hinsberg's reagent? Write one use of it.",
 "Hinsberg's reagent is benzenesulphonyl chloride, C6H5SO2Cl.\nUse: to distinguish and separate primary, secondary and tertiary amines.",
 ["benzenesulphonyl chloride/C6H5SO2Cl/benzene sulphonyl chloride/benzenesulfonyl chloride","distinguish/separate/separation"],"Do not mix it up with benzoyl chloride, C6H5COCl.")
W(DT,'medium',3,"2022:56/2,VI C",
 ["How can you distinguish CH3CH2NH2 and (CH3CH2)2NH by the Hinsberg test? The product of CH3CH2NH2 dissolves in alkali; that of (CH3CH2)2NH does not. (2022)"],
 "Describe the Hinsberg method for identifying primary, secondary and tertiary amines.",
 "Shake the amine with benzenesulphonyl chloride, C6H5SO2Cl, and then add alkali.\nPrimary amine: gives C6H5SO2NHR. It has an acidic H on nitrogen, so it is soluble in alkali.\nSecondary amine: gives C6H5SO2NR₂. It has no H on nitrogen, so it is insoluble in alkali.\nTertiary amine: does not react.",
 ["benzenesulphonyl chloride/C6H5SO2Cl/benzene sulphonyl chloride/benzenesulfonyl chloride","soluble in alkali/dissolves in alkali/soluble in NaOH/dissolves in NaOH/soluble in KOH","insoluble in alkali/not soluble/does not dissolve/insoluble in NaOH/insoluble in KOH","does not react/no reaction/do not react/not react/unreactive"],"Today p-toluenesulphonyl chloride is used in place of benzenesulphonyl chloride.")
W(DT,'medium',1,"2024:56/1",[],
 "N,N-Diethylbenzenesulphonamide is insoluble in alkali. Give the reason.",
 "It has no hydrogen atom on nitrogen, so it is not acidic and cannot form a salt with alkali.",
 ["no hydrogen atom on nitrogen/no hydrogen/no H atom/no H/no acidic hydrogen/absence of hydrogen","not acidic/cannot form a salt"],"The product of a primary amine has one H on nitrogen. This H is acidic because –SO2– withdraws electrons.")
M(DT,'medium',"2025:56/7;2024:56/3",
 ["If the product is insoluble in alkali, which is X: (CH3)2NH, (CH3)3N, CH3CH2NH2 or C6H5NH2? (CH3)2NH. (2025)","Which of CH3CONH2, (CH3)3N, (CH3)2NH, CH3CH2NH2 gives an alkali-soluble product? CH3CH2NH2. (2024)","Which of (CH3)3N, (CH3)2NH, CH3CH2NH2, C6H5NH2 gives a product insoluble in alkali? (CH3)2NH. (2024)","Which amine does not react with benzenesulphonyl chloride? (C2H5)3N. (2024)"],
 "An amine X reacts with Hinsberg's reagent and the product is soluble in alkali. What is X?",
 ["CH3NH2","(CH3)2NH","(CH3)3N","C6H5NHCH3"],0,
 "Only a primary amine gives a sulphonamide with an H atom left on nitrogen. This acidic H makes the product soluble in alkali.\nKey idea: Count the H atoms left on nitrogen after one is replaced by –SO2C6H5.",["C6H5NHCH3 has an aromatic ring, but it is a secondary amine."])
W(DT,'hard',1,"2026:56/1;2025:56/5",
 ["An amine C2H7N gives a compound with C6H5SO2Cl that dissolves in NaOH: it is primary, CH3CH2NH2, ethanamine. (2025)"],
 "A compound X, C3H9N, reacts with Hinsberg's reagent to give a product that is insoluble in alkali. Identify X.",
 "The product is insoluble in alkali, so X is a secondary amine. The only secondary amine with the formula C3H9N is CH3CH2NHCH3, N-methylethanamine.",
 ["secondary amine/secondary","CH3CH2NHCH3/N-methylethanamine/C2H5NHCH3/ethylmethylamine/N-methylethylamine"],"The other isomers are two primary amines and (CH3)3N, which does not react.")
W(DT,'easy',1,"2026:56/3;2025:VI,56/S C,VI C;2024:56/5",
 ["MCQ: which reagent distinguishes C2H5NH2 and (C2H5)2NH? CHCl3 + ethanolic KOH. (2026)","Name the reaction that distinguishes aniline from N,N-dimethylaniline, or ethanamine from N-methylethanamine: carbylamine reaction. (2025 Compartment)","Distinguish methylamine and dimethylamine. (2025 Compartment)"],
 "Give a chemical test to distinguish between ethanamine and dimethylamine.",
 "Carbylamine test: heat each amine with chloroform and ethanolic KOH.\nEthanamine is a primary amine and gives a foul-smelling isocyanide:\nC2H5NH2 + CHCl3 + 3KOH → C2H5NC + 3KCl + 3H2O\nDimethylamine is a secondary amine and does not react.",
 ["chloroform/CHCl3","foul-smelling isocyanide/foul smell/isocyanide/foul-smelling/bad smell/unpleasant smell/odour/odor/offensive","does not react/no reaction/do not react/not react/unreactive"],"The Hinsberg test also works for this pair.")
W(DT,'medium',1,"2024:56/1,56/S C",
 ["MCQ: which test distinguishes ethanamine and aniline? Azo dye test. (2024 Compartment)"],
 "Give a chemical test to distinguish between methylamine and aniline.",
 "Azo dye test: treat each amine with NaNO2 + HCl at 273–278 K, then add an alkaline solution of phenol.\nAniline forms benzenediazonium chloride, which gives an orange dye with phenol.\nMethylamine does not give a dye. It gives brisk effervescence of N2 gas.",
 ["NaNO2 + HCl/nitrous acid/HNO2","phenol","orange dye/dye"],"The carbylamine and Hinsberg tests fail here, because both amines are primary.")
# ---- electrophilic substitution
W(ES,'easy',1,"2026:56/3,56/7 C,VI C;2025:56/6;2024:56/3,56/4;2023:56/4,VI C;2022:56/4,VI",
 ["MCQ: aniline with bromine water gives 2,4,6-tribromoaniline. (2024)","Why does aniline react so readily with bromine water to give 2,4,6-tribromoaniline? The –NH2 group strongly activates the ring at the ortho and para positions. (2024)"],
 "What happens when aniline is treated with bromine water at room temperature? Write the equation.",
 "A white precipitate of 2,4,6-tribromoaniline forms.\nC6H5NH2 + 3Br2 → C6H2Br3NH2 + 3HBr",
 ["2,4,6-tribromoaniline","white precipitate/3Br2/C6H2Br3NH2"],"No catalyst is needed because –NH2 is a powerful activating group.")
W(ES,'medium',1,"2025:56/5;2024:56/S C;2023:56/2,56/4,56/C C;2022:56/3,56/4",[],
 "The –NH2 group is ortho and para directing, yet nitration of aniline gives a good amount of m-nitroaniline. Give the reason.",
 "Nitration is done in a strongly acidic medium. Aniline is protonated to the anilinium ion, C6H5NH3^+. The –NH3^+ group is deactivating and meta directing, so m-nitroaniline also forms.",
 ["strongly acidic medium/acidic/protonated","anilinium ion/C6H5NH3+/NH3+","meta directing/meta-directing/m-directing/directs to meta"],"Aniline that is not protonated gives the ortho and para products.")
M(ES,'medium',"2026:56/1;2023:VI C",
 ["What happens when aniline is treated with conc. HNO3? A mixture of p-, m- and o-nitroaniline forms, with tarry oxidation products. (2023 Compartment)"],
 "What does direct nitration of aniline give?",
 ["51% ortho, 47% para, 2% meta","51% meta, 47% ortho, 2% para","51% para, 47% meta, 2% ortho","51% ortho, 47% meta, 2% para"],2,
 "p-Nitroaniline is the main product (51%), but 47% of the meta isomer also forms from the anilinium ion. Only 2% is the ortho isomer.\nKey idea: Two isomers form in nearly equal amounts, one from aniline and one from the anilinium ion.")
W(ES,'easy',1,"2025:VI;2024:56/1,56/2,56/3,56/S C,VI C;2023:56/1,56/2,56/C C;2022:56/2,56/3,56/5,VI C",
 ["Assertion–Reason: aniline does not undergo Friedel–Crafts reaction; Friedel–Crafts reaction is electrophilic substitution. Both true, but R does not explain A. (2024) If R says nucleophilic substitution, R is false. (2024)","Assertion–Reason: aniline undergoes Friedel–Crafts reaction; aniline forms a salt with AlCl3. A is false, R is true. (2024)","Assertion–Reason: –NH2 is ortho and para directing; aniline cannot undergo Friedel–Crafts reaction. Both true, but R does not explain A. (2023)"],
 "Why does aniline not undergo the Friedel–Crafts reaction?",
 "Aniline is a Lewis base. It forms a salt with AlCl3, the Lewis acid used as catalyst. The nitrogen gets a positive charge and strongly deactivates the ring, so no reaction takes place.",
 ["salt with AlCl3/salt","Lewis acid/AlCl3","positive charge/deactivates/deactivating"],"The reason is the salt formation, not the directing nature of –NH2.")
W(ES,'medium',2,"2026:56/4;2025:56/5;2024:56/1;2023:56/3;2022:56/2",
 ["Aniline with (CH3CO)2O gives A; A with Br2/CH3COOH gives B; B with H^+ gives C. A = acetanilide, B = p-bromoacetanilide, C = p-bromoaniline. (2026)"],
 "How will you convert aniline to p-bromoaniline?",
 "(1) Acetylation: C6H5NH2 + (CH3CO)2O → C6H5NHCOCH3 (acetanilide) + CH3COOH, in pyridine\n(2) Bromination: C6H5NHCOCH3 + Br2 → p-Br–C6H4–NHCOCH3 (p-bromoacetanilide) + HBr, in CH3COOH\n(3) Hydrolysis with H^+ or OH^-: p-Br–C6H4–NHCOCH3 + H2O → p-Br–C6H4–NH2 + CH3COOH",
 ["acetanilide/C6H5NHCOCH3/N-phenylethanamide/N-phenylacetamide","Br2","p-bromoacetanilide/p-Br–C6H4–NHCOCH3/4-bromoacetanilide/p-Br-C6H4-NHCOCH3","hydrolysis"],"Direct bromination in water gives the 2,4,6-tribromo product.")
W(ES,'medium',1,"2026:56/1,56/3;2023:56/1,56/4,56/5,56/C C",
 ["How can the activating effect of –NH2 in aniline be controlled? Protect it by acetylation. (2023)","Why is –NH2 acylated before preparing ortho and para compounds of aniline? The lone pair is less available to the ring, so substitution is controlled. (2023 Compartment)","Assertion–Reason: monobromination of aniline is done after protecting –NH2 by acetylation, because acetylation decreases the activating effect. Both true, and R explains A. (2023) If R says it increases the activating effect, R is false. (2026)","Assertion–Reason: acetylation helps to get a monosubstituted product; –NHCOCH3 activates more than –NH2. A is true, R is false. (2023)"],
 "Why is the –NH2 group of aniline acetylated before nitration?",
 "In –NHCOCH3 the lone pair on nitrogen is in resonance with the C=O group, so the activating effect is lower. The reaction can be controlled and the p-nitro derivative is the major product.\nAcetylation also prevents the formation of the anilinium ion, which is meta directing.",
 ["activating effect is lower/activating effect/controlled/reduce","p-nitro derivative/major product/anilinium ion/C6H5NH3+/NH3+"],"The –NHCOCH3 group is removed at the end by hydrolysis.")
W(ES,'medium',2,"2025:56/6",[],
 "How will you obtain p-nitroaniline from aniline? Give chemical equations.",
 "(1) C6H5NH2 + (CH3CO)2O → C6H5NHCOCH3 (acetanilide) + CH3COOH, in pyridine\n(2) C6H5NHCOCH3 + HNO3 → p-O2N–C6H4–NHCOCH3 (p-nitroacetanilide) + H2O, with conc. H2SO4 at 288 K\n(3) p-O2N–C6H4–NHCOCH3 + H2O → p-O2N–C6H4–NH2 + CH3COOH, with H^+ or OH^-",
 ["acetanilide/C6H5NHCOCH3/N-phenylethanamide/N-phenylacetamide","HNO3/nitration","p-nitroacetanilide/p-O2N–C6H4–NHCOCH3/4-nitroacetanilide/p-O2N-C6H4-NHCOCH3","p-O2N–C6H4–NH2/p-nitroaniline/4-nitroaniline/p-O2N-C6H4-NH2"],"Protect, nitrate, then hydrolyse: the same plan as for p-bromoaniline.")
W(ES,'medium',2,"2026:56/3;2025:56/5,56/6,56/7;2023:56/5;2022:VI",
 ["MCQ: anilinium hydrogensulphate heated at 453–473 K gives sulphanilic acid as the major product. (2025)","Draw the zwitter ion of sulphanilic acid: p-^+H3N–C6H4–SO3^-. (2023)","C6H5NO2 with Fe + HCl gives A; A with H2SO4 gives B; B at 453–473 K gives C. A = aniline, B = anilinium hydrogensulphate, C = sulphanilic acid. (2022)"],
 "How will you obtain sulphanilic acid from aniline? Write the structure of its zwitter ion.",
 "C6H5NH2 + H2SO4 → C6H5NH3^+HSO4^- (anilinium hydrogensulphate)\nHeat at 453–473 K: C6H5NH3^+HSO4^- → p-H2N–C6H4–SO3H (sulphanilic acid) + H2O\nZwitter ion: p-H3N^+–C6H4–SO3^-",
 ["anilinium hydrogensulphate/C6H5NH3^+HSO4^-/anilinium hydrogen sulphate/anilinium hydrogen sulfate","453–473 K/453/453-473 K","p-H2N–C6H4–SO3H/sulphanilic acid/p-H2N-C6H4-SO3H","p-H3N^+–C6H4–SO3^-/H3N^+–C6H4–SO3^-/+H3N-C6H4-SO3-/+NH3-C6H4-SO3-/+H3NC6H4SO3-/p-H3N^+-C6H4-SO3^-/H3N^+-C6H4-SO3^-"],"In the zwitter ion the H^+ of –SO3H has moved to the –NH2 group of the same molecule.")
W(ES,'medium',1,"2023:56/C C",[],
 "Why is the –NH2 group of aniline a powerful activator, and why is it ortho and para directing?",
 "The lone pair on nitrogen is in resonance with the ring. This increases the electron density at the ortho and para positions, so electrophiles attack there easily.",
 ["resonance/delocalised/delocalized","electron density","ortho and para positions/ortho and para"],"Pushing the lone pair into the ring by resonance is called the +R effect of the –NH2 group.")
# ---- diazonium salts
W(DZ,'easy',1,"2026:56/4,VI C;2025:56/1;2024:56/2,56/S C;2023:56/C C",
 ["Assertion–Reason: aromatic diazonium salts are more stable than aliphatic ones; aliphatic diazonium salts show resonance. A is true, R is false. (2026, 2024)","Assertion–Reason: aromatic diazonium salts are more stable than aliphatic ones, because aromatic ones undergo resonance. Both true, and R explains A. If A says less stable, A is false. (2026, 2024)","Assertion–Reason: at 273–278 K arenediazonium salts are more stable than alkyldiazonium salts, because the arenediazonium ion shows resonance. Both true, and R explains A. (2026 Compartment)","Assertion–Reason: benzenediazonium salt is stable and easily stored; it decomposes easily. A is false, R is true. (2023 Compartment)"],
 "Why are diazonium salts of aromatic amines more stable than those of aliphatic amines?",
 "In an arenediazonium ion the positive charge is spread over the benzene ring by resonance. An alkyldiazonium ion has no such resonance, so it decomposes at once and gives N2 gas.",
 ["resonance/delocalised/delocalized","benzene ring/ring"],"Even benzenediazonium chloride is stable only in cold solution, so it is used immediately after it is made.")
W(DZ,'medium',2,"2026:VI,56/7 C;2025:56/6,56/7",
 ["Explain diazotisation: a primary aromatic amine reacts with NaNO2 + HCl at 273–278 K to give a diazonium salt. (2026)","C6H5NO2 with Fe + HCl gives A; A with HNO2 at 273 K gives B: A = C6H5NH2, B = C6H5N2^+Cl^-. (2025)"],
 "How will you convert nitrobenzene to benzenediazonium chloride? Name the second step.",
 "(1) C6H5NO2 + 6[H] → C6H5NH2 + 2H2O (Sn + HCl or Fe + HCl)\n(2) C6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O at 273–278 K\nThe second step is diazotisation.",
 ["Sn + HCl/Fe + HCl/H2/Pd","C6H5NH2/aniline","NaNO2 + 2HCl/NaNO2","273–278 K/273 K/0–5/273-278 K/0-5","diazotisation"],"Nitrous acid is made in the flask from NaNO2 and HCl because it is unstable.")
W(DZ,'easy',1,"2026:56/3,VI C;2025:56/5,56/6,VI,VI C;2024:56/5,56/S C;2023:56/3",
 ["MCQ: hydrolysis of benzenediazonium chloride gives phenol. (2025, 2023)","What happens when benzenediazonium chloride is treated with water or warm water? Phenol forms and N2 is evolved. (2026 Compartment, 2024 Compartment)"],
 "How will you convert aniline to phenol?",
 "C6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O at 273–278 K\nWarm the solution to 283 K: C6H5N2^+Cl^- + H2O → C6H5OH + N2 + HCl",
 ["NaNO2 + 2HCl/NaNO2","C6H5N2^+Cl^-/benzenediazonium chloride/C6H5N2Cl/benzene diazonium chloride/diazonium salt","H2O/water/warm","C6H5OH/phenol"],"This is why the diazonium salt solution must be kept ice cold.")
M(DZ,'easy',"2026:56/3,56/4;2025:56/4,56/5,56/6;2023:56/5,VI",
 ["Benzenediazonium chloride with ethanol gives benzene. (2023)","Aniline with NaNO2/HCl at 0–5 °C gives X; X with C2H5OH gives Y: Y is benzene. (2025)","Convert aniline to benzene: diazotise, then treat with ethanol or H3PO2 + H2O. (2025)","C6H5N2^+Cl^- + C2H5OH → C6H6 + N2 + CH3CHO + HCl. (2026, 2023)"],
 "Which reagent converts benzenediazonium chloride to benzene?",
 ["H2O","CuCN","Cu/HCl","CH3CH2OH"],3,
 "Ethanol reduces the diazonium salt to benzene and is itself oxidised to ethanal.\nKey idea: Replacing –N2^+Cl^- by H is a reduction, so look for a mild reducing agent.",["H3PO2 + H2O also gives benzene.","Water gives phenol."])
W(DZ,'easy',1,"2026:56/3;2025:56/6;2023:56/5",
 ["Illustrate the Sandmeyer reaction with an equation: C6H5N2^+Cl^- → C6H5Cl + N2, with Cu2Cl2 + HCl. (2023)","Obtain chlorobenzene from aniline: diazotise first, then add Cu2Cl2/HCl. (2025)"],
 "How will you obtain chlorobenzene from benzenediazonium chloride?",
 "C6H5N2^+Cl^- → C6H5Cl + N2, with Cu2Cl2 + HCl (Sandmeyer reaction).\nCopper powder + HCl can also be used (Gattermann reaction).",
 ["Cu2Cl2/CuCl/copper powder","HCl","C6H5Cl"],"The yield in the Sandmeyer reaction is better than in the Gattermann reaction.")
W(DZ,'medium',1,"2026:56/1,56/3;2025:56/6,VI",
 ["MCQ: which reagent converts benzenediazonium chloride to benzonitrile: Cu/HCl, CH3CN, CuCN or AgCN? CuCN. (2025)","Obtain benzonitrile from benzenediazonium chloride: CuCN/KCN. (2026, 2025)"],
 "How can you convert aniline to benzonitrile?",
 "C6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O at 273–278 K\nC6H5N2^+Cl^- → C6H5CN + N2, with CuCN/KCN",
 ["NaNO2 + 2HCl/NaNO2","C6H5N2^+Cl^-/benzenediazonium chloride/C6H5N2Cl/benzene diazonium chloride/diazonium salt","CuCN"],"Benzonitrile cannot be made from chlorobenzene and KCN, so this route is useful.")
M(DZ,'easy',"2024:56/5",
 ["Name the reaction ArN2^+X^- → ArBr + N2 with HBr and Cu powder: Gattermann reaction. (2024)"],
 "What is the name of the reaction ArN2^+X^- → ArCN + N2, carried out with CuCN/KCN?",
 ["Sandmeyer reaction","Gabriel phthalimide synthesis","Carbylamine reaction","Hoffmann bromamide degradation"],0,
 "In the Sandmeyer reaction the diazonium group is replaced by –Cl, –Br or –CN with a copper(I) salt.\nKey idea: Look at whether copper is used as a salt or as the metal powder.",["Copper powder with HCl or HBr is the Gattermann reaction."])
W(DZ,'easy',1,"2026:56/3;2024:56/5",[],
 "What is formed when benzenediazonium chloride is treated with potassium iodide? Write the equation.",
 "Iodobenzene is formed.\nC6H5N2^+Cl^- + KI → C6H5I + KCl + N2",
 ["iodobenzene/C6H5I","KI/N2"],"No copper salt is needed here, unlike for –Cl, –Br and –CN.")
W(DZ,'medium',1,"2024:56/1;2023:56/4",[],
 "Benzenediazonium chloride is treated with HBF4 and the product is heated with NaNO2 in the presence of copper. Name the final product and write the steps.",
 "The final product is nitrobenzene.\nC6H5N2^+Cl^- + HBF4 → C6H5N2^+BF4^- + HCl\nC6H5N2^+BF4^- + NaNO2 → C6H5NO2 + N2 + NaBF4 (Cu, heat)",
 ["nitrobenzene/C6H5NO2/nitro benzene","C6H5N2^+BF4^-/fluoroborate"],"If the fluoroborate is only heated, without NaNO2, it gives fluorobenzene.")
M(DZ,'medium',"2026:56/1,56/4,56/5;2023:56/2",
 ["What is the reaction of benzenediazonium chloride with phenol to form a dye called? Coupling reaction. (2023)","Complete: C6H5N2^+Cl^- + C6H5OH in OH^- gives p-HO–C6H4–N=N–C6H5. (2026)"],
 "What does benzenediazonium chloride give with phenol in a weakly basic medium?",
 ["Azobenzene","p-Hydroxyazobenzene","Benzene","Chlorobenzene"],1,
 "The diazonium ion attacks the para position of phenol and forms C6H5–N=N–C6H4–OH(p), an orange dye. This is a coupling reaction and nitrogen is not lost.\nKey idea: In coupling, both nitrogen atoms stay as –N=N–.")
W(DZ,'medium',1,"2026:56/3,56/5;2025:56/1",
 ["C6H5NH2 with NaNO2/HCl at 0–5 °C gives A; A with C6H5NH2/H^+ gives B: A = C6H5N2^+Cl^-, B = p-aminoazobenzene. (2025)","Complete: C6H5N2^+Cl^- + C6H5NH2 → p-aminoazobenzene. (2026)"],
 "How will you obtain p-aminoazobenzene from benzenediazonium chloride? Write the equation.",
 "Treat it with aniline in a mildly acidic medium (coupling reaction):\nC6H5N2^+Cl^- + C6H5NH2 → C6H5–N=N–C6H4–NH2 (para) + HCl\nThe product is a yellow dye.",
 ["aniline/C6H5NH2","C6H5–N=N–C6H4–NH2/C6H5-N=N-C6H4-NH2","acidic/H+"],"Phenol couples in weak base, aniline in weak acid.")
# ---- conversions
W(CV,'medium',2,"2024:56/3;2023:56/3;2022:56/1",
 ["The same sequence starting from CH3CH2Br. (2023)"],
 "Write the structures of A, B and C:\nCH3CH2Cl + KCN → A\nA + LiAlH4 → B\nB + HNO2 (0 °C) → C",
 "A = CH3CH2CN (propanenitrile)\nB = CH3CH2CH2NH2 (propan-1-amine)\nC = CH3CH2CH2OH (propan-1-ol)",
 ["CH3CH2CN/propanenitrile/C2H5CN/ethyl cyanide/propionitrile","CH3CH2CH2NH2/propan-1-amine/propylamine/propanamine/1-aminopropane/C3H7NH2","CH3CH2CH2OH/propan-1-ol/propanol/1-propanol/propyl alcohol/C3H7OH"],"C is the alcohol because alkyldiazonium salts break down at once, even at 0 °C.")
W(CV,'medium',2,"2022:56/1,VI",
 ["The same A and B, but B is treated with C6H5SO2Cl: C = C6H5SO2NHCH2CH3, N-ethylbenzenesulphonamide. (2022)"],
 "Write the structures of A, B and C:\nCH3COOH + NH3 (heat) → A\nA + LiAlH4, then H2O → B\nB + HNO2 (0 °C) → C",
 "A = CH3CONH2 (ethanamide)\nB = CH3CH2NH2 (ethanamine)\nC = CH3CH2OH (ethanol)",
 ["CH3CONH2/ethanamide/acetamide","CH3CH2NH2/ethanamine/C2H5NH2/ethylamine","CH3CH2OH/ethanol/ethyl alcohol/C2H5OH"],"With Br2/NaOH in place of LiAlH4, B would be CH3NH2.")
W(CV,'medium',2,"2024:56/2",[],
 "Write the structures of A, B and C:\nCH3CH2Br + KCN → A\nA + OH^- (partial hydrolysis) → B\nB + NaOH + Br2 → C",
 "A = CH3CH2CN (propanenitrile)\nB = CH3CH2CONH2 (propanamide)\nC = CH3CH2NH2 (ethanamine)",
 ["CH3CH2CN/propanenitrile/C2H5CN/ethyl cyanide/propionitrile","CH3CH2CONH2/propanamide/C2H5CONH2/propionamide","CH3CH2NH2/ethanamine/C2H5NH2/ethylamine"],"KCN adds one carbon and the Hoffmann step removes one, so C again has two carbon atoms.")
W(CV,'medium',2,"2025:56/6;2024:56/1;2023:56/3,56/4;2022:56/2,56/5",
 ["Obtain aniline from ammonium benzoate: heat to get benzamide, then Br2 + NaOH. (2025)","Benzoic acid with NH3 and heat gives A; A with Br2 + NaOH gives B; B with NaNO2 + HCl at 0 °C gives C: benzamide, aniline, benzenediazonium chloride. (2024 up to B, 2023)","A, C7H6O2, gives B with aqueous ammonia and heat; B with Br2 and KOH gives C, C6H7N: A = benzoic acid, B = benzamide, C = aniline. (2023, 2022)"],
 "How will you convert benzoic acid to aniline?",
 "(1) C6H5COOH + NH3 → C6H5COO^-NH4^+ → C6H5CONH2 + H2O (heat)\n(2) C6H5CONH2 + Br2 + 4NaOH → C6H5NH2 + Na2CO3 + 2NaBr + 2H2O",
 ["NH3/ammonia","C6H5CONH2/benzamide","Br2 + 4NaOH/Br2/NaOBr"],"Acid → amide → amine with one carbon less: the Hoffmann reaction is the key step.")
W(CV,'medium',2,"2025:56/7;2023:56/3;2022:56/6 C",
 ["CH3COOH with NH3 and heat gives A; A with NaOH + Br2 gives B: A = CH3CONH2, B = CH3NH2. (2022 Compartment)"],
 "How will you convert ethanoic acid to methanamine?",
 "(1) CH3COOH + NH3 → CH3COO^-NH4^+ → CH3CONH2 + H2O (heat)\n(2) CH3CONH2 + Br2 + 4NaOH → CH3NH2 + Na2CO3 + 2NaBr + 2H2O",
 ["NH3/ammonia","CH3CONH2/ethanamide/acetamide","Br2 + 4NaOH/Br2/NaOBr"],"One carbon less is needed, so use Hoffmann bromamide, not LiAlH4.")
W(CV,'medium',2,"2024:56/2,56/3;2023:56/2",
 ["The same A and B, but B is treated with phenol: C = p-hydroxyazobenzene. (2024)"],
 "Write the structures of A, B and C:\nC6H5NO2 + Fe + HCl → A\nA + NaNO2 + HCl (273 K) → B\nB + C2H5OH → C",
 "A = C6H5NH2 (aniline)\nB = C6H5N2^+Cl^- (benzenediazonium chloride)\nC = C6H6 (benzene)",
 ["C6H5NH2/aniline","C6H5N2^+Cl^-/benzenediazonium chloride/C6H5N2Cl/benzene diazonium chloride/diazonium salt","C6H6/benzene"],"Read the last reagent carefully: C2H5OH gives benzene, but C6H5OH gives an azo dye.")
W(CV,'hard',2,"2026:56/4;2023:56/2",
 ["C6H5N2^+Cl^- with CuCN gives A; A with OH^- (partial hydrolysis) gives B; B with NaOBr gives C: C6H5CN, C6H5CONH2, C6H5NH2. (2026)"],
 "Write the structures of A, B and C:\nC6H5N2^+Cl^- + CuCN → A\nA + H2O/H^+ → B\nB + NH3 (heat) → C",
 "A = C6H5CN (benzonitrile)\nB = C6H5COOH (benzoic acid)\nC = C6H5CONH2 (benzamide)",
 ["C6H5CN/benzonitrile/phenyl cyanide/cyanobenzene","C6H5COOH/benzoic acid","C6H5CONH2/benzamide"],"Partial hydrolysis of a nitrile stops at the amide. Complete hydrolysis gives the acid.")
W(CV,'hard',5,"2024:56/4",[],
 "An amide A, C7H7ON, undergoes the Hoffmann bromamide reaction to give an amine B. B with nitrous acid at 273–278 K gives C, and with chloroform and ethanolic KOH gives D. C with ethanol gives E. Identify A to E and write the equations.",
 "A = C6H5CONH2 (benzamide), B = C6H5NH2 (aniline), C = C6H5N2^+Cl^- (benzenediazonium chloride), D = C6H5NC (phenyl isocyanide), E = C6H6 (benzene)\n(1) C6H5CONH2 + Br2 + 4NaOH → C6H5NH2 + Na2CO3 + 2NaBr + 2H2O\n(2) C6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O\n(3) C6H5NH2 + CHCl3 + 3KOH → C6H5NC + 3KCl + 3H2O\n(4) C6H5N2^+Cl^- + C2H5OH → C6H6 + N2 + CH3CHO + HCl",
 ["benzamide/C6H5CONH2","aniline/C6H5NH2","benzenediazonium chloride/C6H5N2^+Cl^-/benzene diazonium chloride/C6H5N2Cl/diazonium salt","phenyl isocyanide/C6H5NC/phenylisocyanide/phenyl carbylamine","benzene/C6H6"],"C7H7ON minus the C6H5 ring leaves CONH2, so A must be benzamide.")
W(CV,'hard',2,"2022:56/3",[],
 "An organic compound A, C3H7NO, gives B on heating with Br2 and KOH. B gives a foul-smelling compound C with CHCl3 and alcoholic KOH. B also reacts with C6H5SO2Cl to give D, which is soluble in alkali. Write the structures of A, B, C and D.",
 "A = CH3CH2CONH2 (propanamide)\nB = CH3CH2NH2 (ethanamine)\nC = CH3CH2NC (ethyl isocyanide)\nD = C6H5SO2NHCH2CH3 (N-ethylbenzenesulphonamide)",
 ["CH3CH2CONH2/propanamide/C2H5CONH2/propionamide","CH3CH2NH2/ethanamine/C2H5NH2/ethylamine","CH3CH2NC/ethyl isocyanide/C2H5NC/ethyl carbylamine","C6H5SO2NHCH2CH3/N-ethylbenzenesulphonamide"],"C and D both show that B is a primary amine. The Hoffmann reaction removes one carbon, so A has three carbon atoms and B has two.")
W(CV,'medium',3,"2022:56/5",[],
 "A compound A on reduction with iron scrap and HCl gives B, C6H7N. B with CHCl3 and alcoholic KOH gives C, which has a very bad smell. Identify A, B and C and write the reactions.",
 "A = C6H5NO2 (nitrobenzene), B = C6H5NH2 (aniline), C = C6H5NC (phenyl isocyanide)\nC6H5NO2 + 6[H] → C6H5NH2 + 2H2O (Fe + HCl)\nC6H5NH2 + CHCl3 + 3KOH → C6H5NC + 3KCl + 3H2O",
 ["nitrobenzene/C6H5NO2/nitro benzene","aniline/C6H5NH2","phenyl isocyanide/C6H5NC/phenylisocyanide/phenyl carbylamine"],"The bad smell shows that B is a primary amine.")
W(CV,'hard',3,"2022:56/5",[],
 "A primary amine A, C2H7N, reacts with C2H5I to give a secondary amine B. B reacts with C6H5SO2Cl to give a solid C, which is insoluble in alkali. Identify A, B and C and write the reactions.",
 "A = C2H5NH2 (ethanamine), B = (C2H5)2NH (N-ethylethanamine), C = C6H5SO2N(C2H5)2 (N,N-diethylbenzenesulphonamide)\nC2H5NH2 + C2H5I → (C2H5)2NH + HI\n(C2H5)2NH + C6H5SO2Cl → C6H5SO2N(C2H5)2 + HCl",
 ["C2H5NH2/ethanamine/CH3CH2NH2/ethylamine","(C2H5)2NH/N-ethylethanamine/diethylamine/diethyl amine","C6H5SO2N(C2H5)2/N,N-diethylbenzenesulphonamide"],"C has no H atom on nitrogen, so it does not dissolve in alkali.")
W(CV,'medium',1,"2026:56/1;2022:56/2,56/6 C,VI C",
 ["CH3CONH2 with NaOBr gives A; A with C6H5COCl and base gives B: A = CH3NH2, B = C6H5CONHCH3. (2026)","CH3CH2CONH2 with Br2 and alcoholic KOH gives A; A with CH3COCl and pyridine gives B: A = CH3CH2NH2, B = CH3CH2NHCOCH3. (2022)","C6H5NO2 with Sn/HCl gives A; A with (CH3CO)2O and pyridine gives B: A = C6H5NH2, B = C6H5NHCOCH3. (2022 Compartment)"],
 "Write the structures of A and B:\nC6H5CONH2 + Br2 + KOH (aq) → A\nA + (CH3CO)2O (pyridine) → B",
 "A = C6H5NH2 (aniline)\nB = C6H5NHCOCH3 (acetanilide)",
 ["C6H5NH2/aniline","C6H5NHCOCH3/acetanilide/N-phenylethanamide/N-phenylacetamide"],"The first step makes the amine and the second step acylates it.")
W(CV,'hard',2,"2026:56/4;2023:56/1;2022:56/2",
 ["C6H5NO2 with Sn + HCl gives A; A with Br2 water gives B: A = aniline, B = 2,4,6-tribromoaniline. (2023, 2022)"],
 "Write the structures of A, B and C:\nC6H5NH2 + Br2 (water) → A\nA + NaNO2 + HCl (0–5 °C) → B\nB + H3PO2 + H2O → C",
 "A = 2,4,6-tribromoaniline\nB = 2,4,6-tribromobenzenediazonium chloride\nC = 1,3,5-tribromobenzene",
 ["2,4,6-tribromoaniline","2,4,6-tribromobenzenediazonium chloride/diazonium chloride","1,3,5-tribromobenzene"],"This route puts Br atoms meta to each other, which direct bromination of benzene cannot do.")
W(CV,'hard',2,"2026:56/4",[],
 "Write the structures of A, B and C:\n2-Bromo-4-nitrotoluene + Fe + HCl → A\nA + NaNO2 + HCl (273–278 K) → B\nB + H3PO2 + H2O → C",
 "A = 3-bromo-4-methylaniline (–NO2 is reduced to –NH2)\nB = 3-bromo-4-methylbenzenediazonium chloride\nC = 2-bromotoluene, o-Br–C6H4–CH3",
 ["3-bromo-4-methylaniline","3-bromo-4-methylbenzenediazonium chloride/diazonium chloride","2-bromotoluene/o-bromotoluene/2-bromomethylbenzene"],"H3PO2 replaces the diazonium group by H. The –Br and –CH3 groups stay as they are.")
W(CV,'medium',2,"2026:56/4",[],
 "Write the structures of A, B and C:\np-O2N–C6H4–CH3 + Fe + HCl → A\nA + NaNO2 + HCl (0–5 °C) → B\nB + H2O → C",
 "A = p-CH3–C6H4–NH2 (p-toluidine)\nB = p-CH3–C6H4–N2^+Cl^- (p-toluenediazonium chloride)\nC = p-CH3–C6H4–OH (p-cresol)",
 ["p-CH3–C6H4–NH2/p-toluidine/p-methylaniline/4-methylaniline/p-CH3-C6H4-NH2","p-CH3–C6H4–N2^+Cl^-/p-toluenediazonium chloride/p-CH3-C6H4-N2^+Cl^-","p-CH3–C6H4–OH/p-cresol/4-methylphenol/p-CH3-C6H4-OH"],"–NO2 → –NH2 → –N2^+Cl^- → –OH. The –CH3 group does not change.")
W(CV,'medium',2,"2026:56/4,56/5",
 ["Convert nitromethane to methyl isocyanide: CH3NO2 with Sn/HCl gives CH3NH2; then CHCl3 + alcoholic KOH gives CH3NC. (2026)"],
 "Write the structures of A, B and C:\nCH3Cl + KCN → A\nA + LiAlH4 → B\nB + CHCl3 + alc. KOH (heat) → C",
 "A = CH3CN (ethanenitrile)\nB = CH3CH2NH2 (ethanamine)\nC = CH3CH2NC (ethyl isocyanide)",
 ["CH3CN/ethanenitrile/acetonitrile/methyl cyanide","CH3CH2NH2/ethanamine/C2H5NH2/ethylamine","CH3CH2NC/ethyl isocyanide/C2H5NC/ethyl carbylamine"],"Write isocyanides as –NC, not –CN.")
W(CV,'medium',1,"2026:56/5",[],
 "How will you convert chlorobenzene to p-chloroaniline?",
 "(1) Nitration with conc. HNO3 + conc. H2SO4: C6H5Cl → p-Cl–C6H4–NO2 (major product)\n(2) Reduction with Sn + HCl: p-Cl–C6H4–NO2 → p-Cl–C6H4–NH2",
 ["HNO3/nitration","p-Cl–C6H4–NO2/p-nitrochlorobenzene/p-Cl-C6H4-NO2","Sn + HCl/Fe + HCl/reduction"],"Cl is ortho and para directing, so nitrate first and reduce later.")
W(CV,'medium',2,"2025:56/5",[],
 "Aniline is obtained from A with H2/Pd in ethanol, and from B with Br2/NaOH. Identify A and B.",
 "A = C6H5NO2 (nitrobenzene): H2/Pd reduces –NO2 to –NH2.\nB = C6H5CONH2 (benzamide): Br2/NaOH removes the C=O carbon (Hoffmann bromamide degradation).",
 ["C6H5NO2/nitrobenzene/nitro benzene","C6H5CONH2/benzamide"],"H2/Pd keeps the number of carbon atoms; Br2/NaOH lowers it by one.")
P=S.build()
