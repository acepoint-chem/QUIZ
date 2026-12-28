# CBSE 12 Biomolecules: PYQs from the official CBSE papers 2023-2026 (main, compartment, visually impaired). The 2022 papers (Term 2) had no Biomolecules.
from pqlib import Chap
CL,GR,CY,DP,AA,PR,VT,NA=T=['Classification of Carbohydrates','Glucose: Reactions and Open Chain Structure','Cyclic Structure and Anomers','Disaccharides and Polysaccharides','Amino Acids','Proteins: Structure and Denaturation','Vitamins, Enzymes and Hormones','Nucleic Acids']
S=Chap('c12-10',T); W,M=S.W,S.M
# ---------- carbohydrates: classes
W(CL,'easy',2,"2026:56/2,56/4;2024:56/2,56/3,56/4;2023:56/C C",
 ["Define reducing sugar. (2026, 2024, 2023 Compartment)","What structural feature marks a reducing sugar? A free aldehydic or ketonic group. (2024)","Assertion–Reason: all monosaccharides are reducing sugars; they reduce Fehling's and Tollens' reagents. Both true, and R explains A. (2023 Compartment)","Assertion–Reason: fructose is a reducing sugar; it does not reduce Fehling's solution and Tollens' reagent. A is true, R is false. (2024)"],
 "(a) What are reducing sugars?\n(b) What must be present in the structure of a sugar for it to be reducing?",
 "(a) Carbohydrates that reduce Fehling's solution and Tollens' reagent are called reducing sugars.\n(b) A free aldehydic or ketonic group, that is, one that is not used up in the glycosidic linkage.",
 ["Fehling's solution/Fehling/Tollens","free aldehydic or ketonic group/free aldehydic/aldehydic"],"All monosaccharides are reducing, whether they are aldoses (glucose) or ketoses (fructose).")
W(CL,'medium',2,"2026:56/1,56/4,VI C;2023:56/1,VI C",
 ["MCQ: which sugar is non-reducing: glucose, sucrose, lactose or maltose? Sucrose. (2026, 2023)","Assertion–Reason: sucrose is non-reducing; it has a free aldehydic group. A is true, R is false. (2026 Compartment)","Assertion–Reason: sucrose is non-reducing; it has a glycosidic linkage. Both true, but R does not explain A: lactose also has this linkage and is reducing. (2023 Compartment)","Name the sugar in sugarcane. Is it reducing? Sucrose; no. (2026)"],
 "Name the sugar present in sugarcane. Is it a reducing sugar? Give the reason.",
 "Sucrose. It is a non-reducing sugar.\nReason: the reducing groups of glucose (C-1) and fructose (C-2) are both used in forming the glycosidic linkage, so there is no free aldehydic or ketonic group.",
 ["Sucrose","non-reducing/non reducing/not a reducing/not reducing","both used in the glycosidic linkage/glycosidic linkage/no free aldehydic"],"Maltose and lactose have one free reducing end, so they are reducing sugars.")
W(CL,'easy',1,"2025:56/S C;2024:56/4",[],
 "What are monosaccharides?",
 "Carbohydrates that cannot be hydrolysed further to give a simpler unit of polyhydroxy aldehyde or ketone. Examples: glucose and fructose.",
 ["cannot be hydrolysed/not hydrolysed/cannot be broken","simpler unit/simpler/smaller"],"About 20 monosaccharides are known to occur in nature.")
W(CL,'easy',1,"2026:56/2;2025:56/2,VI;2023:VI",
 ["MCQ: how many monosaccharide units do oligosaccharides give on hydrolysis? Two to ten; the paper's options were 3 to 9, 4 to 10, more than 10 and 3 to 10. (2023)"],
 "What are oligosaccharides? Give one example.",
 "Carbohydrates that give two to ten monosaccharide units on hydrolysis are called oligosaccharides. Example: sucrose (or maltose, lactose).",
 ["two to ten/2 to 10/2-10/2 10","sucrose/maltose/lactose"],"In 2023 none of the options said 'two to ten', so CBSE accepted 3 to 9, 4 to 10 and 3 to 10.")
W(CL,'easy',2,"2026:VI;2025:56/1;2024:56/2,56/4,56/5",
 ["Define disaccharides. (2024)","Which is a disaccharide: glucose, lactose, amylose or fructose? Lactose. (2025)","Sort fructose, sucrose, lactose and galactose. Mono: fructose, galactose. Di: sucrose, lactose. (2024)"],
 "What are disaccharides? Sort these sugars into monosaccharides and disaccharides: fructose, lactose, glucose, maltose, galactose, sucrose.",
 "Disaccharides give two monosaccharide molecules on hydrolysis.\nMonosaccharides: fructose, glucose, galactose.\nDisaccharides: lactose, maltose, sucrose.",
 ["two monosaccharide molecules/two monosaccharide","fructose, glucose, galactose","lactose, maltose, sucrose"],"Learn the three common disaccharides; most other simple sugars in the syllabus are monosaccharides.")
W(CL,'easy',1,"2026:56/2,56/5,VI,VI C;2025:VI;2024:56/1",
 ["MCQ: identify the polysaccharide among fructose, maltose, glucose and cellulose. Cellulose. (2026)","MCQ: maltose, glucose, cellulose or sucrose? Cellulose. (2025)","Pick the polysaccharide: sucrose, glucose, starch, fructose. Starch. (2024)"],
 "What are polysaccharides? Which of these is a polysaccharide: sucrose, glucose, cellulose, fructose?",
 "Carbohydrates that give a large number of monosaccharide units on hydrolysis are called polysaccharides. Cellulose is the polysaccharide.",
 ["large number of monosaccharide units/large number/many monosaccharide","Cellulose"],"Starch, cellulose and glycogen are the three to remember. They are not sweet, so they are called non-sugars.")
W(CL,'easy',2,"2025:56/S C",[],
 "Write any two functions of carbohydrates in living things.",
 "Any two:\n(1) They give energy; glucose is an instant source of energy.\n(2) They store energy: starch in plants and glycogen in animals.\n(3) Structure: cellulose forms the cell wall of plants.",
 ["energy","store/storage/cell wall"],"Honey is given for instant energy because its sugars are already monosaccharides.")
W(GR,'easy',1,"2026:56/4,56/5;2023:56/C C",
 ["Assertion–Reason: D-(+)-glucose is dextrorotatory; (+) shows dextrorotation and D shows the configuration. Both true, and R explains A. (2026)","Assertion–Reason: D-(+)-glucose is dextrorotatory; the symbol D shows that it is dextrorotatory. A is true, R is false. (2023 Compartment)"],
 "In the name D-(+)-glucose, what do 'D' and '(+)' stand for?",
 "'D' stands for the configuration of the molecule. '(+)' stands for its dextrorotatory nature.",
 ["configuration","dextrorotatory"],"D and L say nothing about the direction of rotation: D-fructose is laevorotatory, D-(–)-fructose.")
# ---------- glucose reactions
W(GR,'medium',2,"2026:56/1,56/3,VI C;2025:56/5,56/S C;2024:56/1,56/3,56/4,VI,56/S C;2023:56/1,56/2,56/3",
 ["MCQ: what does glucose give with HI? n-Hexane. (2025 Compartment, 2023)","How do you show that all six carbon atoms of glucose are in a straight chain? Prolonged heating with HI gives n-hexane. (2026, 2025, 2023)","Write the reaction of glucose with HI. (2026, 2024, 2023)"],
 "What happens when D-glucose is heated for a long time with HI? Write the equation. What does this tell about the structure of glucose?",
 "n-Hexane is formed.\nCHO–(CHOH)4–CH2OH + HI (heat) → CH3–CH2–CH2–CH2–CH2–CH3\nIt shows that all the six carbon atoms of glucose are linked in a straight chain.",
 ["n-Hexane/hexane","straight chain/unbranched/one chain/single chain"],"HI removes every oxygen atom, so only the carbon skeleton is left to look at.")
W(GR,'medium',2,"2026:56/2,56/7 C;2025:56/1,56/7;2024:56/1,56/3,56/S C,VI C;2023:56/3,56/5",
 ["Write the reaction of glucose with HCN. (2026, 2025, 2024, 2023)","Which group is confirmed by this reaction? The carbonyl group. (2023)"],
 "Write the reaction of glucose with hydrogen cyanide. The presence of which group is confirmed by it?",
 "CHO–(CHOH)4–CH2OH + HCN → CH(OH)(CN)–(CHOH)4–CH2OH\nGlucose cyanohydrin is formed. It confirms the presence of a carbonyl group (>C=O).",
 ["cyanohydrin","carbonyl"],"HCN adds across the C=O of C-1, so the product has seven carbon atoms.")
W(GR,'medium',2,"2026:56/2,56/3,56/4,56/7 C,VI C;2025:56/1,56/2;2024:56/1,56/3;2023:56/5,56/C C",
 ["What happens when glucose reacts with hydroxylamine? Write the equation. (2026, 2025, 2024, 2023)","How do you explain the presence of a carbonyl group in glucose? It gives an oxime with NH2OH, or a cyanohydrin with HCN. (2026)"],
 "How can you show with hydroxylamine that glucose has a carbonyl group? Write the equation.",
 "Glucose reacts with hydroxylamine to form an oxime, which confirms the carbonyl group (>C=O).\nCHO–(CHOH)4–CH2OH + NH2OH → CH(=N–OH)–(CHOH)4–CH2OH + H2O",
 ["oxime","carbonyl"],"This test does not tell an aldehyde from a ketone. Bromine water does that.")
W(GR,'medium',2,"2026:56/1,56/2,56/3,56/5;2025:56/1,56/5,56/6,56/7,56/S C;2024:56/1,56/2,56/3,56/4,56/S C,VI C;2023:56/3,56/C C",
 ["MCQ: what does glucose give with Br2 water? Gluconic acid. (2025 Compartment)","How do you confirm that the carbonyl group of glucose is an aldehyde? (2026, 2025)","Which functional group is detected by Br2 water? The aldehyde group. (2024)","Assertion–Reason: Br2 water oxidises glucose to gluconic acid; the open chain has no carbonyl group. A is true, R is false. (2026)","Assertion–Reason: Br2 water oxidises glucose to a six-carbon acid; glucose has a ketonic group. A is true, R is false. (2023 Compartment)"],
 "What happens when glucose reacts with bromine water? Write the equation. What does it prove about glucose?",
 "Glucose is oxidised to gluconic acid, a carboxylic acid with six carbon atoms.\nCHO–(CHOH)4–CH2OH + Br2 water → COOH–(CHOH)4–CH2OH\nBromine water is a mild oxidising agent, so this shows that the carbonyl group of glucose is an aldehydic group.",
 ["gluconic acid","aldehydic/aldehyde"],"The six carbon atoms stay together: a ketone would not give an acid with the same number of carbon atoms.",)
W(GR,'medium',2,"2026:56/1,56/2,56/3,56/7 C;2025:56/S C;2024:56/1,56/3,56/4,56/S C;2023:56/1,56/3",
 ["MCQ: what does glucose give with nitric acid? Saccharic acid. (2025 Compartment)","How do you explain the presence of a primary alcoholic group in glucose? (2026)","Write the product of glucose with conc. HNO3. (2026, 2024, 2023)"],
 "What is formed when glucose reacts with concentrated nitric acid? Write the equation. Which group in glucose is shown by this reaction?",
 "Saccharic acid, a dicarboxylic acid, is formed.\nCHO–(CHOH)4–CH2OH + HNO3 → COOH–(CHOH)4–COOH\nGluconic acid also gives saccharic acid with HNO3. This shows that glucose has a primary alcoholic group (–CH2OH).",
 ["saccharic acid/glucaric acid","primary alcoholic/primary alcohol/CH2OH"],"Br2 water changes only one end (–CHO); HNO3 changes both ends of the chain.")
W(GR,'medium',2,"2026:56/1,56/2,56/3,56/4,56/5;2025:56/1,56/6,56/7;2024:56/1,56/3;2023:56/5",
 ["Write the reaction of glucose with (CH3CO)2O. (2026, 2025, 2024)","Which group is confirmed by acetic anhydride? The –OH groups, five in number. (2023)"],
 "How will you confirm that glucose has five –OH groups attached to different carbon atoms? Write the equation.",
 "Glucose reacts with acetic anhydride to form glucose pentaacetate, so it has five –OH groups. The pentaacetate is stable, so the five –OH groups must be on different carbon atoms.\nCHO–(CHOH)4–CH2OH + 5(CH3CO)2O → CHO–(CHOCOCH3)4–CH2OCOCH3 + 5CH3COOH",
 ["acetic anhydride/(CH3CO)2O","pentaacetate","stable/different carbon"],"Two –OH groups on one carbon atom would lose water and make the molecule unstable.")
W(CY,'medium',1,"2026:56/1,56/5;2025:VI;2024:VI;2023:56/2,56/5",
 ["How will you prove that the cyclic structure of glucose has no free –CHO group? Its pentaacetate does not react with hydroxylamine. (2026)","Assertion–Reason: glucose pentaacetate does not react with NH2OH; this shows a free –CHO group. A is true, R is false. (2026)","Assertion–Reason: the same A; this shows the absence of a free –CHO group. Both true, and R explains A. (2026)"],
 "Glucose pentaacetate does not react with hydroxylamine. What does this indicate?",
 "It indicates the absence of a free –CHO group in glucose pentaacetate. So glucose must exist in a cyclic form, in which the –CHO group is used up.",
 ["absence of a free -CHO group/absence of free/no free/not free/does not have a free/not have free/without free"],"Glucose itself does form an oxime with NH₂OH. Only the pentaacetate does not.")
M(GR,'medium',"2025:56/1;2024:VI C;2023:56/5",
 ["Which statement about glucose is not true: it is an aldohexose; it gives n-hexane with HI; it exists in furanose form; it does not give Schiff's test? 'It exists in furanose form': its ring is a pyranose. (2025)"],
 "Which statement about glucose is not true?",
 ["It gives the 2,4-DNP test","It is an aldohexose","It is present in pyranose form","It gives n-hexane on heating with HI"],0,
 "Glucose exists mostly in the cyclic hemiacetal form, so it does not give the 2,4-DNP test or Schiff's test.\nKey idea: Some usual aldehyde tests fail with glucose.",["Glucose does reduce Tollens' and Fehling's reagents, so do not say that all aldehyde tests fail."])
M(CY,'medium',"2026:56/2",[],
 "Which fact about glucose cannot be explained by its open chain structure?",
 ["It gives n-hexane on long heating with HI","It gives an oxime with hydroxylamine","It gives gluconic acid with bromine water","It exists in two crystalline forms, α and β"],3,
 "The α and β forms differ in the position of –OH at C-1. This is possible only in a ring, where C-1 is a chiral carbon atom.\nKey idea: Three of these reactions were used to build the open chain structure.")
W(CY,'medium',2,"2026:56/1,56/7 C;2025:56/5,56/6;2024:56/2,56/4;2023:56/2,VI",
 ["MCQ: α-D-glucose and β-D-glucose differ in what? The configuration at C-1. (2025)","Name the isomers of glucose whose ring forms differ only in the configuration of –OH at C-1. Anomers: α-D-glucose and β-D-glucose. (2024)"],
 "What are anomers? Explain with glucose as the example.",
 "Anomers are cyclic isomers of a sugar that differ only in the configuration of the –OH group at the anomeric carbon: C-1 in aldoses, C-2 in ketoses.\nExample: α-D-glucose and β-D-glucose differ only at C-1.",
 ["configuration","C-1/anomeric carbon","α-D-glucose and β-D-glucose/D-glucose"],"α and β forms are not mirror images of each other, so they are not enantiomers.")
M(CY,'easy',"2026:56/1,VI;2025:56/4;2023:56/3",
 ["Which is the anomeric carbon in the ring structure of glucose? C-1. (2023)","In the ring drawing of a glucose molecule with numbered carbon atoms, which number is the anomeric carbon? 1, the carbon atom joined to both the ring oxygen and an –OH group. (2025)"],
 "Which is the anomeric carbon in the ring structure of fructose?",
 ["C-1","C-2","C-3","C-5"],1,
 "The anomeric carbon is the carbon atom that was the carbonyl carbon in the open chain. In fructose, a ketose, this is C-2.\nKey idea: Find the C=O carbon of the open chain form.",["In glucose, an aldose, the anomeric carbon is C-1. Read the name of the sugar carefully."])
M(CY,'medium',"2025:56/6;2024:56/1",
 ["Which groups of glucose form the cyclic hemiacetal? The aldehyde group and the –OH group at C-5. (2024)","The furanose ring of fructose is formed between which carbon atoms? C-2 and C-5. (2025)"],
 "The pyranose ring of glucose is formed by a reaction between groups on which two carbon atoms?",
 ["C-1 and C-2","C-1 and C-3","C-1 and C-5","C-1 and C-4"],2,
 "The –OH group at C-5 adds to the –CHO group at C-1. This gives a six-membered ring of five carbon atoms and one oxygen atom.\nKey idea: A pyranose ring has six members, and one of them is oxygen.")
W(CY,'hard',1,"2026:56/4;2025:56/5;2023:56/4",
 ["Draw the ring structure of α-D-(+)-glucose. Same ring, –OH at C-1 below the plane. (2026)","Draw the ring structure of β-D-glucopyranose. –OH at C-1 above the plane. (2025)","MCQ: pick α-D-glucose from four drawings: the pyranose ring with –CH2OH on C-5 above the ring and –OH on C-1 below it. (2023)"],
 "Draw the six-membered ring (Haworth) structures of α-D-glucose and β-D-glucose in your notebook. Then answer in words for α-D-glucose: which atoms make the ring, and is the –OH on C-1 on the same side of the ring as the –CH2OH group or on the opposite side?",
 "Ring: five carbon atoms (C-1 to C-5) and one oxygen atom between C-5 and C-1.\n–CH2OH on C-5: above the ring.\n–OH on C-2: below; on C-3: above; on C-4: below.\n–OH on C-1 in α-D-glucose: below the ring, on the side opposite to –CH2OH. This is the only place where β-D-glucose differs: its –OH on C-1 is above the ring.\nA hydrogen atom takes the other position on each carbon.",
 ["one oxygen atom/oxygen/five carbon","opposite to -CH2OH/opposite/other side/different side"],"α = –OH at C-1 on the side opposite to –CH₂OH; β = on the same side.")
# ---------- di and polysaccharides
W(DP,'easy',1,"2026:56/1,VI,VI C;2025:56/2;2024:56/4,VI;2023:56/2,56/C C",
 ["Name the linkage that joins monosaccharide units in polysaccharides. Glycosidic linkage. (2026, 2023 Compartment)"],
 "What is a glycosidic linkage?",
 "The oxide linkage (–O–) that joins two monosaccharide units through an oxygen atom. It is formed by the loss of a water molecule.",
 ["oxide linkage/oxygen atom/oxygen","two monosaccharide/monosaccharide"],"Look for the C–O–C bridge between two sugar rings.")
W(DP,'easy',1,"2026:56/1;2025:56/7,VI;2023:56/3,56/4,VI",[],
 "What is the difference between a peptide linkage and a glycosidic linkage?",
 "Peptide linkage: an amide linkage (–CO–NH–) that joins two amino acids.\nGlycosidic linkage: an oxide linkage (–O–) that joins two monosaccharide units.",
 ["amide/-CO-NH-/CO-NH/CONH/CO NH","amino acids","oxide/oxygen/-O-","monosaccharide"],"For full marks, name the group and say what it joins.")
W(DP,'easy',2,"2026:56/4,56/5;2025:56/1;2024:56/1;2023:56/1,56/4,VI,56/C C",
 ["MCQ: maltose is made up of which units? Glucose and glucose. (2024)","MCQ: which gives glucose and fructose? Sucrose. (2023)","MCQ: which gives glucose and galactose? Lactose. (2023)"],
 "Write the hydrolysis products of:\n(a) sucrose\n(b) lactose\n(c) maltose",
 "(a) Sucrose → D-(+)-glucose + D-(–)-fructose\n(b) Lactose → D-glucose + D-galactose\n(c) Maltose → D-glucose + D-glucose (two molecules of glucose)",
 ["fructose","galactose","two molecules of glucose/D-glucose + D-glucose/glucose + glucose/two glucose/2 glucose/glucose and glucose/only glucose"],"Glucose is present in all three. Only the second unit changes.")
M(DP,'easy',"2026:56/3;2023:56/3,56/4",
 ["Options maltose, sucrose, lactose, galactose: maltose. (2026, 2023)"],
 "Which carbohydrate gives only glucose on hydrolysis?",
 ["Sucrose","Lactose","Fructose","Starch"],3,
 "Starch is a polymer of α-glucose, so it gives only glucose. Sucrose also gives fructose, and lactose also gives galactose. Fructose is a monosaccharide and is not hydrolysed.\nKey idea: Think of what each carbohydrate is built from.",["Maltose, cellulose and glycogen also give only glucose."])
W(DP,'medium',2,"2026:56/1,56/2,56/7 C;2025:56/2,56/5;2024:56/2;2023:56/5,56/C C",
 ["Define invert sugar. (2026, 2025, 2024)","MCQ: what is the hydrolysis of sucrose called? Inversion. (2023)","Sucrose is dextrorotatory but the mixture after hydrolysis is laevorotatory. Why? (2023 Compartment)"],
 "What is invert sugar? Why does the sign of rotation change when sucrose is hydrolysed?",
 "The mixture of glucose and fructose formed by hydrolysis of sucrose is called invert sugar.\nSucrose is dextrorotatory. It gives dextrorotatory glucose (+52.5°) and laevorotatory fructose (–92.4°). The laevorotation of fructose is larger, so the mixture is laevorotatory: the sign changes from (+) to (–).",
 ["glucose and fructose","laevorotation of fructose is larger/laevorotation of fructose/laevorotatory","changes from (+) to (-)/sign changes/dextrorotatory"],"The 2025 paper called sucrose itself invert sugar. Strictly, the product mixture is the invert sugar.")
W(DP,'medium',2,"2025:56/7;2024:56/S C",
 ["Assertion–Reason: maltose is reducing because one of its two glucose units can open to give a free –CHO group in solution. Both true, and R explains A. (2025)","Assertion–Reason: maltose is reducing; C-1 of one glucose is linked to C-4 of the other. Both true, but R does not explain A. (2024 Compartment)","Assertion–Reason: maltose is a non-reducing sugar; same R. A is false, R is true. (2024 Compartment)"],
 "How are the two glucose units joined in maltose? Why is maltose a reducing sugar?",
 "C-1 of one α-D-glucose unit is linked to C-4 of the other glucose unit.\nC-1 of the second glucose unit is not used in the linkage. This ring can open in solution to give a free aldehydic group, so maltose is reducing.",
 ["C-1 of one / linked to C-4/C-4","free aldehydic group/free aldehyde/free"],"In sucrose both reducing carbon atoms are locked in the linkage. In maltose only one is.")
W(DP,'easy',1,"2026:56/3;2025:56/S C;2023:56/1,56/3",
 ["MCQ: which carbohydrate gives only β-glucose on hydrolysis? Cellulose. (2026)"],
 "What is the basic structural difference between starch and cellulose?",
 "Starch is a polymer of α-D-glucose units. Cellulose is a straight chain polymer of β-D-glucose units.",
 ["Starch is a polymer of α/starch","α-D-glucose/α-glucose/alpha/D glucose","β-D-glucose/β-glucose/beta/D glucose"],"We cannot digest cellulose, although it is also made only of glucose.")
W(DP,'medium',2,"2026:56/2,VI,56/7 C;2025:56/7,56/S C;2023:56/1,56/C C",
 ["Which part of starch is an unbranched polymer of α-D-(+)-glucose? Give one feature. Amylose; it is water soluble. (2026 Compartment)","Which part of starch is a branched polymer? Give one feature. Amylopectin; it is insoluble in water. (2026 Compartment)","MCQ: which linkage joins the glucose units in amylose? C-1 to C-4, α linkage. (2023)"],
 "Write two differences between amylose and amylopectin.",
 "Any two:\n(1) Amylose is a long unbranched chain; amylopectin is a branched chain.\n(2) Amylose has C-1 to C-4 glycosidic linkages only; amylopectin has C-1 to C-4 linkages and C-1 to C-6 linkages at the branches.\n(3) Amylose is soluble in water; amylopectin is insoluble.\n(4) Amylose is 15–20% of starch; amylopectin is 80–85%.",
 ["unbranched/linear/C-1 to C-4","branched/C-1 to C-6","soluble/15-20%/linkages"],"Both are polymers of α-D-glucose. The 2023 paper printed 'amylase', which is an enzyme; amylose was meant.")
W(DP,'easy',2,"2026:56/2,56/7 C,VI C;2024:56/2;2023:56/3",
 ["How are carbohydrates stored in the animal body? Name one organ. As glycogen, in the liver. (2023)","How are carbohydrates used as food storage molecules in plants and animals? Starch in plants, glycogen in animals. (2026 Compartment)","How is glycogen different from starch? Glycogen is stored in animals and starch in plants. (2026 Compartment)"],
 "Which polysaccharide is called animal starch? Why is it called so? Name one organ in which it is stored.",
 "Glycogen. It is the storage carbohydrate of the animal body, and its structure is similar to amylopectin, a part of starch.\nIt is present in the liver (also in muscles and brain).",
 ["Glycogen","similar to amylopectin/amylopectin/stored in animal/animal body","liver/muscles/brain"],"Glycogen is more highly branched than amylopectin. When the body needs glucose, enzymes break glycogen down.")
# ---------- amino acids
W(AA,'easy',2,"2026:56/1,56/2,56/5,VI,VI C;2025:56/1,56/2,56/4,56/7,VI C;2024:56/2,56/3,56/4,VI C;2023:56/4,VI",
 ["Define essential amino acids. (2026, 2025, 2024, 2023)","Define non-essential amino acids. (2026, 2024)"],
 "What is the difference between essential and non-essential amino acids?",
 "Essential amino acids cannot be synthesised in the body and must be obtained through diet, e.g. valine, leucine.\nNon-essential amino acids can be synthesised in the body, e.g. glycine, alanine.",
 ["cannot be synthesised in the body/cannot be synthesised/not synthesised/cannot be made/not made/not produced/cannot be produced","through diet/diet/food","can be synthesised/can be made/made in the body/produced in the body/synthesised in the body"],"'Non-essential' does not mean useless. It only means that food need not supply it.")
W(AA,'medium',2,"2026:VI,VI C;2025:56/1,56/2,56/4,56/6,VI;2024:56/3,VI,VI C;2023:56/1,56/5,56/C C",
 ["What is the zwitter ionic form of an amino acid? A dipolar ion with both a positive and a negative charge. (2024)","Why do amino acids behave like salts? They exist as zwitter ions. (2024, 2023)"],
 "What is a zwitter ion? Why do amino acids show amphoteric behaviour?",
 "In water, the –COOH group of an amino acid loses a proton and the –NH2 group accepts it. The dipolar ion formed, ^+H3N–CHR–COO^-, is the zwitter ion; it has both a positive and a negative charge but is neutral as a whole.\nIn this form an amino acid reacts with acids (–COO^- accepts H^+) and with bases (–NH3^+ gives H^+), so it is amphoteric.",
 ["dipolar ion/dipolar","positive and a negative charge/positive and negative","reacts with acids and with bases/acids and bases"],"The zwitter ion also explains why amino acids are crystalline solids that dissolve in water.")
W(AA,'easy',1,"2026:56/1;2025:VI;2024:VI C",
 ["Define acidic amino acids. They have more –COOH groups than –NH2 groups. (2025)"],
 "What is the difference between acidic and basic amino acids?",
 "Acidic amino acids have more carboxyl (–COOH) groups than amino (–NH2) groups.\nBasic amino acids have more amino groups than carboxyl groups.",
 ["more carboxyl/more -COOH/more COOH/more acidic groups","more amino/more -NH2/more NH2/more basic groups"],"Equal numbers make the amino acid neutral. Aspartic acid is acidic and lysine is basic.")
M(AA,'easy',"2026:56/7 C",[],
 "Which two functional groups are present in amino acids?",
 ["–COOH and –NH2","–NH2 and –OH","–OH and –COOH","–NH2 and –SO3H"],0,
 "An amino acid has an amino group and a carboxyl group, as its name says.\nKey idea: Split the name into its two words.")
W(AA,'medium',1,"2025:56/1",
 ["Assertion–Reason: all natural α-amino acids except glycine are optically active; most of them have L-configuration. Both true, but R does not explain A. (2025)"],
 "Which naturally occurring α-amino acid is not optically active? Why? Which configuration do most natural amino acids have?",
 "Glycine (NH2–CH2–COOH). Its α-carbon carries two hydrogen atoms, so it is not a chiral carbon. In all the others the α-carbon is asymmetric.\nMost natural amino acids have L-configuration.",
 ["Glycine","not a chiral/not chiral/achiral/no chiral/two hydrogen/2 hydrogen/not asymmetric/no asymmetric","L-configuration"],"Optical activity comes from the chiral α-carbon, not from the L-configuration.")
W(AA,'medium',1,"2025:56/1",[],
 "Why are the melting points of α-amino acids higher than those of the corresponding carboxylic acids?",
 "Amino acids exist as zwitter ions (dipolar ions). The electrostatic attraction between these ions is strong, as in salts, so more heat is needed to melt them. Carboxylic acids are held only by weaker hydrogen bonds.",
 ["zwitter ions/zwitter/zwitterions/zwitterion/dipolar","electrostatic attraction/electrostatic/strong"],"Salt-like behaviour also makes amino acids soluble in water.")
# ---------- proteins
W(PR,'easy',1,"2026:56/2,VI,56/7 C;2025:56/5,56/6,VI C;2024:56/1,56/2,56/3,56/4,VI C;2023:56/1,56/2,56/5",
 ["MCQ or one word: which bond joins the α-amino acids in proteins? Peptide bond. (2026, 2025, 2024, 2023)","How is this linkage represented? –CO–NH–. (2026 Compartment)","Assertion–Reason: proteins are α-amino acids joined by peptide bonds; a tetrapeptide has 4 amino acids and 4 peptide bonds. A is true, R is false: it has 3 peptide bonds. (2023)"],
 "What is a peptide linkage?",
 "The amide linkage (–CO–NH–) formed when the –COOH group of one amino acid combines with the –NH2 group of another amino acid, with loss of a water molecule.",
 ["-CO-NH-/CO-NH/CONH/CO NH/amide","amino acid"],"A chain of n amino acids has n – 1 peptide bonds.")
M(PR,'easy',"2026:56/3;2024:56/1;2023:56/2",
 ["What do all proteins give on hydrolysis? α-Amino acids. (2024)","Name the building units of proteins and of nucleic acids. α-Amino acids and nucleotides. (2026)"],
 "Proteins are polymers of which units?",
 ["Nucleotides","α-Amino acids","Monosaccharides","Amines"],1,
 "α-Amino acids join through peptide bonds to form proteins, and complete hydrolysis of proteins gives them back.\nKey idea: The monomer has two groups that can react with each other.")
W(PR,'medium',2,"2026:56/1,56/2,56/3,56/7 C;2025:56/5,56/6,56/7,VI,VI C;2024:56/3",
 ["Give one example each. Fibrous: keratin or myosin. Globular: insulin or albumin. (2025, 2024)","Which bonds hold the polypeptide chains together in fibrous proteins? Hydrogen and disulphide bonds. (2026 Compartment)"],
 "Write two differences between fibrous and globular proteins. Give one example of each.",
 "Fibrous proteins: the polypeptide chains run parallel and are held together by hydrogen and disulphide bonds, giving a fibre-like structure. They are generally insoluble in water. Example: keratin (or myosin).\nGlobular proteins: the polypeptide chains coil around to give a spherical shape. They are usually soluble in water. Example: insulin (or albumin).",
 ["run parallel/parallel","spherical/coil","insoluble in water/insoluble","keratin/myosin","insulin/albumin"],"Fibrous proteins build (hair, wool, silk, muscles); globular proteins mostly do jobs in solution.")
W(PR,'easy',1,"2026:56/4,56/5;2025:56/S C;2024:56/1,56/4,56/5",
 ["MCQ: what is the specific sequence of amino acids in a protein called? Primary structure. (2026, 2024)","Give one difference between the primary and secondary structure. (2025 Compartment)"],
 "What is the primary structure of a protein? How is it different from the secondary structure?",
 "Primary structure: the specific sequence in which amino acids are linked with each other in the polypeptide chain.\nSecondary structure: the shape in which a long polypeptide chain can exist, such as α-helix or β-pleated sheet.",
 ["specific sequence/sequence","shape/helix/folding/coiling"],"A change of just one amino acid in the sequence makes a different protein.")
W(PR,'easy',1,"2026:56/4;2025:56/6,56/7;2023:56/4,56/5",
 ["MCQ: α-helix refers to which structure of proteins? Secondary structure. (2025)","MCQ: β-pleated sheet refers to which structure of proteins? Secondary structure. (2023)"],
 "Name the two common types of secondary structure of proteins.",
 "α-Helix and β-pleated sheet structures.",
 ["α-Helix/helix","β-pleated sheet/pleated"],"Both arise from folding of the chain by hydrogen bonds between >C=O and –NH– groups of the peptide bonds.")
W(PR,'medium',2,"2026:56/7 C;2025:56/S C;2023:56/1",
 ["Write one difference between α-helix and β-pleated sheet. (2025 Compartment, 2023)","Explain the β-pleated sheet structure of proteins. (2026 Compartment)"],
 "Explain the β-pleated sheet structure of proteins. How is it different from the α-helix?",
 "β-Pleated sheet: the peptide chains are stretched out to nearly maximum extension, laid side by side, and held together by intermolecular hydrogen bonds.\nα-Helix: one polypeptide chain is twisted into a right-handed screw and is held by intramolecular hydrogen bonds.",
 ["stretched out/side by side","intermolecular hydrogen bonds/intermolecular","intramolecular hydrogen bonds/intramolecular"],"Within one chain = intra (helix); between chains = inter (sheet).")
M(PR,'easy',"2025:VI C;2023:56/1,56/2,56/3,VI",
 ["MCQ: α-helix is a structural feature of sucrose, starch, polypeptides or nucleotides? Polypeptides. (2023)"],
 "Which force keeps the α-helix structure of a protein stable?",
 ["Peptide bonds","van der Waals forces","Hydrogen bonds","Disulphide bonds"],2,
 "The –NH– group of each amino acid is hydrogen bonded to the >C=O group of an amino acid in the next turn of the helix.\nKey idea: Look for a weak attraction between –NH– and >C=O groups.",["Peptide bonds join the amino acids in the chain. They do not hold the coil in shape."])
W(PR,'easy',1,"2023:56/4",[],
 "Name any two forces that stabilise the secondary and tertiary structures of proteins.",
 "Any two: hydrogen bonds, disulphide linkages, van der Waals forces, electrostatic forces of attraction.",
 ["hydrogen bonds/hydrogen/H-bonds/disulphide/van der Waals/electrostatic","disulphide linkages/disulphide/disulfide/van der Waals/electrostatic"],"The peptide bond is not in this list: it holds the primary structure.")
W(PR,'medium',2,"2026:56/2,56/7 C;2025:56/2,56/5,56/6,VI C;2024:56/2,56/4;2023:56/1,56/2,56/4",
 ["MCQ: which are examples of denaturation: coagulation of egg white, curdling of milk, clotting of blood? The first two. (2025)","Define denatured protein with an example. (2026 Compartment, 2025)"],
 "What is meant by denaturation of a protein? Give one example.",
 "When a native protein is subjected to a physical change such as change in temperature, or a chemical change such as change in pH, its hydrogen bonds are disturbed. The globules unfold, the helix uncoils and the protein loses its biological activity. This is denaturation.\nExample: coagulation of egg white on boiling (or curdling of milk).",
 ["temperature/heat/heating/pH","loses its biological activity/biological activity/loses its function/biologically inactive","egg white/egg/curdling/curd"],"Milk curdles because bacteria form lactic acid, which changes the pH.")
W(PR,'medium',1,"2026:56/2,56/4;2025:VI;2023:56/1,56/4,VI",
 ["Which structures of a protein lose their biological activity on denaturation? Secondary and tertiary. (2023)"],
 "What is the effect of denaturation on the structure of a protein?",
 "The secondary and tertiary structures are destroyed, but the primary structure remains intact.",
 ["secondary and tertiary","primary structure remains intact/primary"],"The peptide bonds are not broken, so the sequence of amino acids stays the same.")
W(PR,'easy',1,"2025:56/1,56/2",
 ["Define native protein. (2025)"],
 "What is a native protein? How is it different from a denatured protein?",
 "Native protein: a protein found in a biological system with a unique three-dimensional structure and biological activity.\nIn a denatured protein the three-dimensional structure is destroyed and the biological activity is lost.",
 ["three-dimensional structure/three dimensional/3-dimensional/3 dimensional/3D/3-D","biological activity"],"The two still have the same primary structure.")
# ---------- vitamins, enzymes, hormones
W(VT,'easy',2,"2025:56/1,56/2,56/7;2024:56/2,56/5,VI;2023:56/2,56/5",
 ["Why must water soluble vitamins be taken regularly in diet? They are excreted in urine and cannot be stored. (2024, 2023)","Assertion–Reason: vitamin C cannot be stored; it is water soluble and is excreted in urine. Both true, and R explains A. (2025, 2024)","Assertion–Reason: vitamin C cannot be stored; it is fat soluble and is excreted in urine. A is true, R is false. (2024, 2023)"],
 "Why can vitamin C not be stored in our body? Name the disease caused by its deficiency.",
 "Vitamin C is water soluble. It is readily excreted in urine, so it cannot be stored and must be supplied regularly in the diet.\nIts deficiency causes scurvy.",
 ["water soluble/water-soluble/soluble in water/dissolves in water","excreted in urine/urine/excreted","scurvy"],"Vitamin B₁₂ is the exception: it is water soluble but can be stored.")
W(VT,'medium',1,"2025:56/2,56/7",
 ["Assertion–Reason: vitamin D cannot be stored in our body; it is fat soluble and is not excreted in urine. A is false, R is true. (2025)","Assertion–Reason: vitamin K can be stored in our body; it is water soluble. A is true, R is false. (2025)"],
 "Can vitamins D and K be stored in our body? Give the reason.",
 "Yes. Vitamins D and K are fat soluble, so they are not excreted in urine. They are stored in the liver and adipose (fat storing) tissues.",
 ["Yes/can be stored/stored","fat soluble/fat-soluble/soluble in fat/dissolve in fat"],"Because they are stored, taking too much of these vitamins can be harmful.")
W(VT,'easy',1,"2026:56/3,56/4,56/5;2024:56/1;2023:56/3",
 ["MCQ: which is water soluble: vitamin K, A, B or D? Vitamin B. (2026)","MCQ: which is water soluble: vitamin A, D, E or C? Vitamin C. (2023)"],
 "Name two fat soluble vitamins and two water soluble vitamins.",
 "Fat soluble: vitamins A, D, E and K (any two).\nWater soluble: vitamins B and C.",
 ["A, D, E and K/vitamin A/vitamin D/vitamin E/vitamin K","B and C/vitamin B/vitamin C"],"Memory aid: 'KEDA' dissolves in fat; the rest (B group and C) dissolve in water.")
M(VT,'easy',"2026:56/7 C;2025:56/2,56/7;2024:56/3,56/5;2023:56/4",
 ["Name the disease caused by deficiency of vitamin C. Scurvy. (2026 Compartment, 2024)","Options vitamin B1, vitamin B2, ascorbic acid, glutamic acid: ascorbic acid, which is vitamin C. (2025)"],
 "Scurvy (bleeding gums) is caused by the deficiency of which vitamin?",
 ["Vitamin A","Vitamin D","Vitamin B6","Vitamin C"],3,
 "Vitamin C is found in citrus fruits, amla and green leafy vegetables. Its lack causes bleeding gums.\nKey idea: Think of citrus fruits.")
M(VT,'easy',"2024:56/4",[],
 "Which acid is vitamin C?",
 ["Saccharic acid","Ascorbic acid","Gluconic acid","Benzoic acid"],1,
 "Vitamin C is ascorbic acid. Saccharic and gluconic acids are oxidation products of glucose.\nKey idea: The name means 'against scurvy'.")
M(VT,'easy',"2026:56/7 C;2025:56/5,VI C;2023:56/4,56/C C",
 ["Name the disease caused by deficiency of vitamin B12. Pernicious anaemia. (2026 Compartment)","Name the vitamin whose deficiency causes pernicious anaemia. Vitamin B12. (2025, 2023 Compartment)"],
 "Pernicious anaemia is caused by the deficiency of which vitamin?",
 ["Vitamin B1","Vitamin B2","Vitamin B12","Vitamin B6"],2,
 "Vitamin B12 is needed to make red blood cells with enough haemoglobin. It is found in meat, fish, egg and curd.\nKey idea: This vitamin contains a metal ion.")
W(VT,'easy',1,"2026:VI;2023:VI C",
 ["MCQ: vitamin B12 is a complex of which ion: Fe^2+, Mg^2+, Co^3+ or Cu^2+? Co^3+. (2026)","MCQ: what is vitamin B12 also called? Cyanocobalamine. (2023 Compartment)"],
 "Vitamin B12 is a coordination compound. Which metal ion does it contain? What is its other name?",
 "It contains the cobalt ion, Co^3+. Its other name is cyanocobalamine.",
 ["Co^3+/cobalt","cyanocobalamine/cyanocobalamin"],"The name tells the story: cyano + cobalt + amine.")
W(VT,'easy',1,"2024:56/5",[],
 "What is the other name of vitamin B6?",
 "Pyridoxine.",
 ["Pyridoxine"],"B₁ is thiamine, B₂ is riboflavin, B₁₂ is cyanocobalamine. Lack of B₆ causes convulsions.")
M(VT,'easy',"2025:56/S C;2023:56/4,VI,56/C C",
 ["Name the disease caused by lack of vitamin D. Rickets in children, osteomalacia in adults. (2025 Compartment)","Which vitamin deficiency causes bone deformities in children? Vitamin D. (2023 Compartment)"],
 "Rickets, a bone deformity in children, is caused by the deficiency of which vitamin?",
 ["Vitamin D","Vitamin A","Vitamin B1","Vitamin C"],0,
 "Lack of vitamin D gives rickets in children and osteomalacia (soft bones) in adults.\nKey idea: Our skin makes this vitamin in sunlight.")
M(VT,'easy',"2025:56/1,56/5;2024:56/3,56/5;2023:56/3",
 ["Name the vitamin responsible for coagulation of blood. Vitamin K. (2025)","Name the vitamin whose deficiency increases blood clotting time. Vitamin K. (2024)"],
 "Which vitamin plays an important role in the clotting of blood?",
 ["Vitamin A","Vitamin K","Vitamin E","Vitamin D"],1,
 "Deficiency of vitamin K increases the time blood takes to clot. Green leafy vegetables are a source.\nKey idea: 'Koagulation' gives the letter.")
M(VT,'easy',"2026:56/7 C;2025:56/7;2023:56/3",
 ["Name the disease caused by deficiency of vitamin B1. Beri-beri. (2026 Compartment)","The deficiency of vitamin B causes rickets, muscular weakness, scurvy or beri-beri? Beri-beri. (2023)"],
 "Which disease is caused by the deficiency of vitamin B1?",
 ["Cheilosis (cracks at the corners of the mouth)","Convulsions","Beri-beri","Muscular weakness"],2,
 "Vitamin B1 (thiamine) deficiency gives beri-beri, with loss of appetite and retarded growth.\nKey idea: Each vitamin of the B group has its own disease.",["Cheilosis is due to B₂, convulsions to B₆ and muscular weakness to vitamin E."])
W(VT,'easy',2,"2026:56/5;2024:56/3,56/5",
 ["Name the disease caused by deficiency of vitamin A. Xerophthalmia or night blindness. (2026)","MCQ: night blindness is caused by the deficiency of which vitamin? Vitamin A. (2024)"],
 "The deficiency of which vitamin causes xerophthalmia and night blindness? Give two sources of this vitamin.",
 "Vitamin A. Sources: fish liver oil and carrots (also butter and milk).",
 ["Vitamin A","fish liver oil/carrots/butter/milk"],"Xerophthalmia is the hardening of the cornea of the eye.")
M(VT,'easy',"2026:56/1",[],
 "The deficiency of which vitamin makes red blood cells more fragile and causes muscular weakness?",
 ["Vitamin D","Vitamin K","Vitamin A","Vitamin E"],3,
 "Vitamin E deficiency increases the fragility of red blood cells and causes muscular weakness. Vegetable oils like sunflower oil are a source.\nKey idea: This fat soluble vitamin comes from vegetable oils.")
W(VT,'easy',1,"2024:VI",[],
 "What are enzymes?",
 "Enzymes are biocatalysts: they increase the rate of biochemical reactions in living systems. Almost all enzymes are globular proteins.",
 ["biocatalysts/biological catalysts/catalysts","rate/speed"],"Each enzyme is very specific: maltase works only on maltose.")
W(VT,'easy',1,"2025:56/S C",[],
 "Name the hormone that keeps the glucose level of blood within a narrow limit.",
 "Insulin. It is released when the blood glucose level rises quickly, and it brings the level down.",
 ["Insulin"],"Glucagon does the opposite: it raises the blood glucose level. The two work together.")
# ---------- nucleic acids
W(NA,'easy',1,"2026:56/3,56/4;2024:VI,56/S C;2023:56/2,VI C",
 ["MCQ: nucleic acids are polymers of which units? Nucleotides. (2026, 2024)"],
 "What are nucleic acids? Name their building units.",
 "Nucleic acids are long chain polymers of nucleotides, found in the nucleus of the cell and responsible for heredity. The two types are DNA and RNA.\nBuilding units: nucleotides.",
 ["nucleotides"],"Do not write 'nucleosides': the phosphate group is needed to join the units.")
W(NA,'easy',1,"2026:56/1,56/2,VI;2025:56/1,56/2,56/4,VI C;2024:56/1,56/2,56/3,56/S C;2023:56/2,56/3,VI C",
 ["Define nucleotide. (2026, 2025, 2024)","MCQ: what is a nucleotide composed of? Nitrogenous base, pentose sugar and phosphoric acid. (2024)"],
 "What is the difference between a nucleoside and a nucleotide?",
 "Nucleoside = nitrogenous base + pentose sugar.\nNucleotide = nitrogenous base + pentose sugar + phosphate group. The phosphate is linked to the 5′-position of the sugar.",
 ["base + pentose sugar/base + sugar/base","phosphate/phosphoric"],"Nucleotide has a 't', like phosphaTe.")
W(NA,'medium',2,"2026:56/3,56/7 C;2025:56/4,56/5,56/7;2024:56/4,56/S C;2023:56/2,VI C",
 ["Write one structural difference. (2026, 2024)","Give one similarity and one difference. Similarity: both are nucleic acids (polymers of nucleotides). (2024 Compartment)"],
 "Write two structural differences between DNA and RNA.",
 "Any two:\n(1) DNA is a double-stranded helix; RNA is single-stranded.\n(2) The sugar in DNA is 2-deoxyribose; in RNA it is ribose.\n(3) DNA has the base thymine; RNA has uracil in its place.",
 ["double-stranded/double","single-stranded/single","deoxyribose/thymine","ribose/uracil"],"If the question says 'structural', do not write functions such as heredity or protein synthesis.")
M(NA,'easy',"2026:56/2;2025:56/4;2024:56/2,56/4;2023:VI C",
 ["Name the base found in RNA but not in DNA. Uracil. (2025, 2023 Compartment)","Thymine and uracil: which is in DNA and which is in RNA? Thymine in DNA, uracil in RNA. (2024)","Assertion–Reason: uracil is present in DNA; DNA undergoes self-replication. A is false, R is true. (2024)","Assertion–Reason: uracil is present in RNA; RNA undergoes self-replication. A is true, R is false. (2024)"],
 "Which base is present in DNA but not in RNA?",
 ["Thymine","Adenine","Guanine","Cytosine"],0,
 "DNA has A, G, C and T. RNA has A, G, C and U.\nKey idea: Three bases are common to both; only the fourth one changes.",["Uracil is the opposite case: it is in RNA but not in DNA."])
W(NA,'easy',1,"2026:56/7 C;2023:56/C C",
 ["Name any two bases present in DNA. Any two of A, G, C, T. (2026 Compartment)"],
 "Name any two bases that are common to both DNA and RNA.",
 "Any two of adenine, guanine and cytosine.",
 ["adenine/guanine","guanine/cytosine"],"Adenine and guanine are purines; cytosine, thymine and uracil are pyrimidines.")
W(NA,'medium',1,"2026:56/2,56/3,56/4;2025:56/4,56/7;2024:56/1,56/S C;2023:56/2",
 ["What products are formed when DNA is hydrolysed? 2-Deoxyribose, phosphoric acid and nitrogenous bases. (2025)","A nucleotide of DNA containing adenine: 2-deoxyribose, phosphoric acid and adenine. (2024 Compartment)","MCQ: two components of DNA are β-D-2-deoxyribose and a heterocyclic base. What is the third? Phosphoric acid. (2024)"],
 "What products are formed when a nucleotide from DNA containing thymine is hydrolysed?",
 "2-Deoxyribose (the pentose sugar), phosphoric acid and thymine (the base).",
 ["2-deoxyribose/deoxyribose","phosphoric acid/phosphoric","thymine"],"For RNA the sugar would be ribose, and thymine would not be present.")
W(NA,'medium',2,"2026:56/1;2025:56/7;2024:56/1,56/4,VI,56/S C;2023:56/2,56/5,VI C",
 ["What type of bonds hold the DNA double helix together? Hydrogen bonds. (2024)","Assertion–Reason: the two strands of DNA are complementary because hydrogen bonds form between specific pairs of bases. Both true, and R explains A. (2026)"],
 "Which bonds hold the two strands of DNA together? Why are the two strands complementary but not identical?",
 "Hydrogen bonds between the bases hold the two strands together.\nThese bonds form only between specific pairs of bases: adenine with thymine, and cytosine with guanine. So the order of bases in one strand fixes the order in the other.",
 ["Hydrogen bonds/hydrogen/H-bonds/H bonds","specific pairs/specific/fixed pairs/only with","adenine with thymine/adenine/A with T/A-T/A=T","cytosine with guanine/guanine/C with G/G with C/G-C/G≡C"],"A and T are joined by two hydrogen bonds; G and C by three.")
W(NA,'easy',1,"2026:56/1;2025:56/2,56/4;2024:56/S C",
 ["MCQ: nucleotides are joined together by which linkage? Phosphodiester linkage. (2025)","Give the difference between a peptide linkage and a phosphodiester linkage. Peptide: –CO–NH–, joins two amino acids. Phosphodiester: joins two nucleotides. (2026)"],
 "Which linkage joins two nucleotides?",
 "Phosphodiester linkage. It is formed between the 5′ and 3′ carbon atoms of the pentose sugars of two nucleotides.",
 ["Phosphodiester"],"Three linkages to keep apart: glycosidic (sugars), peptide (amino acids), phosphodiester (nucleotides).")
W(NA,'medium',1,"2023:56/5",
 ["Assertion–Reason: the backbone of DNA and RNA is a chain of heterocyclic base, pentose sugar and phosphate; nucleotides and nucleosides differ mainly in the phosphate group. CBSE key: both true, but R does not explain A. (2023)"],
 "Which two units, repeated again and again, make the backbone of a nucleic acid strand? Where are the bases attached?",
 "Pentose sugar and phosphate units, one after the other, make the backbone. A nitrogenous base is attached to each sugar unit.",
 ["sugar and phosphate/sugar","phosphate","attached to each sugar/attached to sugar/sugar"],"The 2023 paper counted the base as part of the backbone and the CBSE key accepted it. In the NCERT chain diagram the bases hang from the sugar–phosphate chain.")
W(NA,'easy',2,"2025:56/4;2024:56/S C;2023:VI C",
 ["Write two functions of DNA. (2024 Compartment)","Write one important function of nucleic acids. (2023 Compartment)"],
 "Mention two important functions of nucleic acids.",
 "(1) DNA stores genetic information and passes characters from one generation to the next (heredity).\n(2) Nucleic acids carry out protein synthesis in the cell: RNA molecules make the proteins, but the message for them is present in DNA.",
 ["genetic information/heredity/hereditary/genetic/characters","protein synthesis/protein"],"DNA can copy itself (self-duplication) during cell division, so both daughter cells get the same DNA.")
W(NA,'easy',1,"2026:56/7 C;2024:56/S C",[],
 "Name the three types of RNA molecules.",
 "Messenger RNA (m-RNA), ribosomal RNA (r-RNA) and transfer RNA (t-RNA).",
 ["messenger/m-RNA/mRNA","ribosomal/r-RNA/rRNA","transfer/t-RNA/tRNA"],"All three work together in protein synthesis.")
P=S.build()
