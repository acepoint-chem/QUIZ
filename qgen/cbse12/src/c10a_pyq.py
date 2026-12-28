# CBSE 10 Chemical Reactions and Equations: PYQs from the official CBSE Science papers 2023-2026 (main, compartment, visually impaired). The 2022 papers (Term 2) had nothing from this chapter.
from pqlib import Chap
EQ,TY,CR=T=['1.1 Chemical equations','1.2 Types of chemical reactions','1.3 Corrosion and rancidity']
S=Chap('c10-1',T); W,M=S.W,S.M
# ---------- 1.1 equations
W(EQ,'easy',2,"2026:31/2;2025:31/4;2024:31/2;2023:VI",
 ["Name and state the law that makes us balance an equation. Law of conservation of mass: mass is neither created nor destroyed in a chemical reaction. (2025)","Why should chemical equations be balanced? Because the total mass of reactants and products must be equal. (2026)"],
 "What is a balanced chemical equation? Why must a chemical equation be balanced?",
 "A balanced equation has the same number of atoms of each element on the reactant side and on the product side.\nIt must be balanced to follow the law of conservation of mass: atoms are neither created nor destroyed in a chemical reaction.",
 ["same number of atoms/equal number of atoms/number of atoms","conservation of mass"],"Balance by changing only the numbers in front of formulas, never the small numbers inside them.")
M(EQ,'medium',"2025:31/2,31/5;2024:31/5,VI C;2023:31/2",
 ["Balance Pb(NO3)2 → PbO + NO2 + O2 on heating. 2Pb(NO3)2 → 2PbO + 4NO2 + O2. (2025)","x Zn(NO3)2 → y ZnO + z NO2 + O2: x, y, z = 2, 2, 4. (2024)","x Pb(NO3)2 → 2PbO + y NO2 + O2: x = 2, y = 4. (2023)"],
 "When lead nitrate is heated, a Pb(NO3)2 → b PbO + c NO2 + d O2. What are a, b, c and d in the balanced equation?",
 ["1, 1, 2, 1","2, 2, 1, 4","2, 4, 2, 1","2, 2, 4, 1"],3,
 "2Pb(NO3)2 → 2PbO + 4NO2 + O2. Each side has 2 Pb, 4 N and 12 O.\nKey idea: Fix Pb and N first, and count O at the end.",["1, 1, 2, 1 gives 6 O on the left but 7 O on the right."])
M(EQ,'medium',"2023:31/1",[],
 "MnO2 + x HCl → MnCl2 + y H2O + z Cl2. Which values of x, y and z balance this equation?",
 ["6, 2, 2","4, 2, 1","4, 1, 2","2, 2, 1"],1,
 "MnO2 + 4HCl → MnCl2 + 2H2O + Cl2. Two O atoms make 2H2O, which needs 4 H, so 4HCl.\nKey idea: Start with oxygen: MnO2 has two O atoms and they all go into water.",["HCl gives Cl to two products: MnCl2 and Cl2."])
M(EQ,'medium',"2024:31/3;2023:31/6",
 ["2NaOH + x Al2O3 → y NaAlO2 + H2O: x = 1, y = 2. (2023)"],
 "a Al2O3 + b HCl → c AlCl3 + d H2O. Which values of a, b, c and d balance this equation?",
 ["1, 6, 2, 3","1, 6, 3, 2","2, 6, 2, 3","2, 6, 3, 2"],0,
 "Al2O3 + 6HCl → 2AlCl3 + 3H2O. Each side has 2 Al, 3 O, 6 H and 6 Cl.\nKey idea: The two Al atoms decide c, and the three O atoms decide d.")
M(EQ,'medium',"2026:31/8 C;2025:31/3;2024:31/1;2023:VI C",
 ["Write the balanced equation for aluminium reacting with steam. 2Al + 3H2O → Al2O3 + 3H2. (2026 Compartment, 2024)","3Fe + x H2O → Fe3O4 + y H2: x = 4, y = 4. (2023 Compartment)"],
 "p Al + q H2O → r Al2O3 + s H2. Which values of p, q, r and s balance this equation?",
 ["3, 2, 2, 1","2, 3, 3, 1","2, 3, 1, 3","3, 1, 2, 2"],2,
 "2Al + 3H2O → Al2O3 + 3H2. Each side has 2 Al, 6 H and 3 O.\nKey idea: All the oxygen of the metal oxide comes from water, so count O first.")
M(EQ,'medium',"2026:31/8 C;2024:VI",
 ["Write the equation for heating manganese dioxide with aluminium powder. 3MnO2 + 4Al → 3Mn + 2Al2O3. (2026 Compartment)"],
 "p MnO2 + q Al → r Mn + s Al2O3. Which values of p, q, r and s balance this equation?",
 ["3, 2, 3, 4","4, 3, 4, 2","4, 2, 4, 3","3, 4, 3, 2"],3,
 "3MnO2 + 4Al → 3Mn + 2Al2O3. Each side has 3 Mn, 6 O and 4 Al.\nKey idea: MnO2 has 2 O and Al2O3 has 3 O, so make 6 O on each side.")
M(EQ,'medium',"2026:31/3",[],
 "x KI + H2O2 → I2 + y KOH. Which values of x and y balance this equation?",
 ["1, 2","2, 1","2, 2","1, 1"],2,
 "2KI + H2O2 → I2 + 2KOH. Each side has 2 K, 2 I, 2 H and 2 O.\nKey idea: One I2 molecule needs two iodine atoms. Then count K.")
W(EQ,'medium',3,"2026:31/1;2025:31/2,31/4",
 ["Balance Pb(NO3)2 + KI → PbI2 + KNO3. Pb(NO3)2 + 2KI → PbI2 + 2KNO3. (2026)","Balance the photosynthesis equation CO2 + H2O → C6H12O6 + O2 + H2O. 6CO2 + 12H2O → C6H12O6 + 6O2 + 6H2O. (2025)"],
 "Balance these equations:\n(a) Zn + H3PO4 → Zn3(PO4)2 + H2\n(b) Pb(NO3)2 + KI → PbI2 + KNO3\n(c) CO2 + H2O → C6H12O6 + O2 + H2O (sunlight, chlorophyll)",
 "(a) 3Zn + 2H3PO4 → Zn3(PO4)2 + 3H2\n(b) Pb(NO3)2 + 2KI → PbI2 + 2KNO3\n(c) 6CO2 + 12H2O → C6H12O6 + 6O2 + 6H2O",
 ["3Zn + 2H3PO4","2KI","6CO2 + 12H2O"],"Treat PO4 and NO3 as one group while counting. It saves time.")
W(EQ,'medium',3,"2025:31/1;2024:31/1",
 ["Barium chloride reacts with aluminium sulphate to form aluminium chloride and barium sulphate. Give the equation and the type of reaction. 3BaCl2 + Al2(SO4)3 → 3BaSO4 + 2AlCl3; double displacement, because the ions are exchanged (BaSO4 is the precipitate). (2024)"],
 "Write balanced chemical equations:\n(a) Nitric acid and calcium hydroxide form calcium nitrate and water.\n(b) Sodium chloride and silver nitrate form silver chloride and sodium nitrate.\n(c) Barium chloride and aluminium sulphate form barium sulphate and aluminium chloride.",
 "(a) 2HNO3 + Ca(OH)2 → Ca(NO3)2 + 2H2O\n(b) NaCl + AgNO3 → AgCl + NaNO3\n(c) 3BaCl2 + Al2(SO4)3 → 3BaSO4 + 2AlCl3",
 ["2HNO3","AgCl + NaNO3","3BaCl2"],"Write every formula correctly first. Only then start balancing.")
W(EQ,'medium',3,"2025:31/S C;2024:31/2",
 ["Silver bromide in sunlight gives silver and bromine. 2AgBr → 2Ag + Br2. (2024)"],
 "Write balanced chemical equations:\n(a) Aluminium reacts with copper chloride to form aluminium chloride and copper.\n(b) Zinc reacts with sodium hydroxide to give sodium zincate and hydrogen.\n(c) Hydrogen sulphide burns in air to give water and sulphur dioxide.",
 "(a) 2Al + 3CuCl2 → 2AlCl3 + 3Cu\n(b) Zn + 2NaOH → Na2ZnO2 + H2\n(c) 2H2S + 3O2 → 2H2O + 2SO2",
 ["2Al + 3CuCl2","Na2ZnO2","2H2S + 3O2"],"Hydrogen, oxygen, chlorine and bromine are written as H2, O2, Cl2 and Br2.")
M(EQ,'easy',"2023:31/6",[],
 "Zn(s) + H2SO4 → ZnSO4(X) + H2(Y). Which state symbols should replace X and Y?",
 ["X = s, Y = l","X = aq, Y = s","X = aq, Y = g","X = g, Y = aq"],2,
 "Zinc sulphate stays dissolved in water (aq) and hydrogen comes out as a gas (g).\nKey idea: Think of what you see in the test tube: a clear solution and bubbles.")
W(EQ,'medium',3,"2025:VI C;2024:31/1,31/2,31/4,31/S C;2023:31/6",
 ["Describe one activity each to show a change in colour and a change in temperature. Lead nitrate + potassium iodide solutions: colourless to yellow. Quicklime + water: the beaker becomes hot. (2024)","Give an example of a reaction in which a gas is evolved. Zn + H2SO4 → ZnSO4 + H2. (2024, 2023)"],
 "What is a chemical reaction? Write one balanced equation each for a reaction that shows (a) a change in colour, (b) a change in temperature, (c) formation of a precipitate. Mention the change in each case.",
 "In a chemical reaction the reactants change into new substances with different properties.\n(a) Fe + CuSO4 → FeSO4 + Cu. The solution changes from blue to pale green.\n(b) CaO + H2O → Ca(OH)2 + heat. The temperature rises.\n(c) Pb(NO3)2 + 2KI → PbI2 + 2KNO3. A yellow precipitate of lead iodide forms.",
 ["new substances","blue to pale green/blue to green/colour","temperature rises/temperature","yellow precipitate/precipitate"],"Any other correct example is accepted, but always write the change seen, not only the equation.")
W(EQ,'easy',2,"2025:31/1,VI",
 ["Zinc granules are added to dilute H2SO4. List two changes and write the equation. A gas is evolved and the temperature rises; Zn + H2SO4 → ZnSO4 + H2. (2025)"],
 "Dilute sulphuric acid is added to zinc granules in a conical flask. Give two observations that show a chemical change has taken place. Write the equation.",
 "(1) Bubbles of a gas (hydrogen) are evolved around the zinc granules.\n(2) The temperature rises: the flask becomes warm.\nZn + H2SO4 → ZnSO4 + H2",
 ["bubbles/gas","temperature rises/temperature/warm","ZnSO4 + H2"],"Touch the flask from outside to feel the heat. The gas burns with a pop sound.")
M(EQ,'easy',"2025:31/4",[],
 "In which case does no chemical reaction take place?",
 ["Glaciers melt","Milk is kept at room temperature in summer","Grapes ferment","An iron nail is left in moist air"],0,
 "Melting is a physical change: ice and water are the same substance. Souring, fermentation and rusting form new substances.\nKey idea: Ask whether a new substance is formed.")
# ---------- 1.2 combination
W(TY,'easy',2,"2025:31/6,VI C;2024:31/3;2023:31/4",
 ["MCQ: a metal ribbon X burns in oxygen with a dazzling white flame and forms a white ash Y. X = Mg, Y = MgO, combination reaction. (2023)","MCQ: which statement about burning magnesium in air is not true? 'It is an endothermic reaction.' (2025)"],
 "Magnesium ribbon is burnt in air and a white ash is formed. Write the balanced equation, name the ash, and state the type of reaction with a reason.",
 "2Mg + O2 → 2MgO\nThe white ash is magnesium oxide.\nIt is a combination reaction, because two reactants combine to form a single product.",
 ["2Mg + O2","magnesium oxide","combination","single product/one product"],"The reaction also gives out heat and light, so it is exothermic.")
W(TY,'easy',2,"2025:31/4,31/5",
 ["MCQ: the main observations are: it burns with a dazzling white flame, and a white powder is formed. Its solution does not turn blue litmus red. (2025)"],
 "Magnesium ribbon is burnt in air. Give two safety measures that should be followed and two observations.",
 "Safety measures:\n(1) Hold the ribbon with a pair of tongs.\n(2) Keep it away from the eyes, or wear safety glasses.\nObservations:\n(1) It burns with a dazzling white flame.\n(2) A white powder (ash) is formed.",
 ["tongs","away from the eyes/eyes/glasses","dazzling white flame/white flame","white powder/white ash/powder"],"Clean the ribbon with sandpaper first to remove the layer of oxide.")
W(TY,'medium',3,"2026:31/1,31/5,31/7 C,31/8 C;2025:VI C;2024:31/1,31/2,VI;2023:31/4,31/5,31/C C",
 ["MCQ: the balanced equation for quicklime and water is CaO + H2O → Ca(OH)2 + heat. (2023)","Assertion–Reason: quicklime + water is an exothermic reaction; a large amount of heat is released. Both true, and R explains A. (2026, 2023)","MCQ: solid calcium oxide + water is exothermic, and the pH of the solution is more than 7. (2025 Compartment, 2024)","Which reaction in a list containing CaO + H2O is a combination reaction? CaO + H2O; it is exothermic. (2024)","Water is added to quicklime. Write the balanced equation. (2026)"],
 "Quicklime is added to water in a beaker, and the beaker becomes hot.\n(a) Write the balanced equation.\n(b) Name two types of reaction to which this change belongs. Give a reason for each.",
 "(a) CaO + H2O → Ca(OH)2 + heat\n(b) Combination reaction: two reactants (CaO and H2O) form a single product, slaked lime.\nExothermic reaction: a large amount of heat is released, so the beaker becomes hot.",
 ["Ca(OH)2","combination","single product/one product","exothermic"],"Slaked lime is a base, so the solution has a pH above 7.")
M(TY,'easy',"2025:31/S C;2024:31/2",
 [],
 "Which process involves a combination reaction?",
 ["Black and white photography","Burning of coal","Burning of methane","Digestion of food"],1,
 "C + O2 → CO2: two substances form a single product. Burning methane gives two products, CO2 and H2O.\nKey idea: Count the products. A combination reaction has only one.",["Burning is not always a combination reaction."])
M(TY,'easy',"2026:31/2;2024:31/S C",
 ["Out of CuO + H2, ZnO + C, Na + O2 and CH4 + O2, only Na + O2 is a combination reaction. (2024 Compartment)"],
 "Which of these are combination reactions?\n(i) 2KClO3 → 2KCl + 3O2\n(ii) MgO + H2O → Mg(OH)2\n(iii) 4Al + 3O2 → 2Al2O3\n(iv) Zn + FeSO4 → ZnSO4 + Fe",
 ["(i) and (iii)","(iii) and (iv)","(ii) and (iv)","(ii) and (iii)"],3,
 "In (ii) and (iii) two substances form one product. (i) is decomposition and (iv) is displacement.\nKey idea: Look for equations with a single product.")
M(TY,'medium',"2024:31/3",[],
 "Three of these reactions are of the same type. Which one is different?",
 ["NaCl + AgNO3 → AgCl + NaNO3","KNO3 + H2SO4 → KHSO4 + HNO3","CaO + H2O → Ca(OH)2","ZnCl2 + H2S → ZnS + 2HCl"],2,
 "CaO + H2O → Ca(OH)2 is a combination reaction. The other three are double displacement reactions.\nKey idea: Check whether the two reactants exchange ions or simply join.")
W(TY,'medium',3,"2023:VI C",[],
 "Identify the type of reaction shown by each general equation, and give one example of each:\n(i) AB + C2B → A(BC)2\n(ii) ABO3 → AO + BO2",
 "(i) Combination reaction: two reactants form one product.\nExample: CaO + H2O → Ca(OH)2\n(ii) Decomposition reaction: one reactant breaks into two products.\nExample: CaCO3 → CaO + CO2 (on heating)",
 ["combination","decomposition","Ca(OH)2","CaCO3"],"In (i) put A = Ca, B = O and C = H, and you get the slaked lime reaction.")
W(TY,'medium',2,"2025:VI;2023:31/2",
 ["Write the balanced equation for nitrogen combining with hydrogen to form ammonia. N2 + 3H2 → 2NH3. (2025)"],
 "Write balanced equations and name the type of reaction:\n(a) Nitrogen reacts with hydrogen to form ammonia.\n(b) Sodium reacts with water to form sodium hydroxide and hydrogen.",
 "(a) N2 + 3H2 → 2NH3. Combination reaction.\n(b) 2Na + 2H2O → 2NaOH + H2. Displacement reaction.",
 ["N2 + 3H2","combination","2NaOH + H2","displacement"],"In (b) sodium displaces hydrogen from water.")
# ---------- decomposition
W(TY,'medium',3,"2026:31/1;2025:31/2,31/3;2024:31/1,31/2,31/4;2023:VI",
 ["Give one example each of electrolytic decomposition and decomposition by sunlight. 2H2O → 2H2 + O2; 2AgCl → 2Ag + Cl2. (2026)","List the sources of energy for decomposition and illustrate one. Heat, light, electricity. (2025)","Why are electrolysis of water and blackening of silver bromide decomposition reactions? In both, a single compound breaks into simpler substances. Energy: electricity and light. (2024)","Give an example of photolytic decomposition. 2AgBr → 2Ag + Br2 in sunlight. (2023)"],
 "Define a decomposition reaction. Write one equation each for a decomposition reaction in which the energy comes from (i) heat, (ii) light, (iii) electricity.",
 "A decomposition reaction is one in which a single reactant breaks down into two or more simpler products.\n(i) Heat: CaCO3 → CaO + CO2\n(ii) Light: 2AgCl → 2Ag + Cl2\n(iii) Electricity: 2H2O → 2H2 + O2",
 ["single reactant/single compound/one reactant","simpler products/simpler","CaCO3/2FeSO4/2Pb(NO3)2","2AgCl/2AgBr","2H2O"],"Write heat, sunlight or electric current on the arrow: it earns the condition mark.")
W(TY,'medium',3,"2025:31/2;2024:31/4",
 ["Show with equations that the reactions forming calcium oxide and calcium hydroxide are of opposite types. CaCO3 → CaO + CO2 is decomposition; CaO + H2O → Ca(OH)2 is combination. (2024)"],
 "Why are decomposition reactions called the opposite of combination reactions? Give one equation for each type and name the reactants and products.",
 "In a combination reaction two or more reactants form a single product. In a decomposition reaction a single reactant breaks into two or more products. So they are opposite.\nCombination: C + O2 → CO2 (carbon + oxygen → carbon dioxide)\nDecomposition: CaCO3 → CaO + CO2 on heating (calcium carbonate → calcium oxide + carbon dioxide)",
 ["single product/one product","single reactant/one reactant","CO2","CaCO3"],"Combination reactions mostly give out energy, while decomposition reactions mostly need it.")
M(TY,'easy',"2025:31/6,31/S C;2024:31/1,31/5",
 ["Which decomposition uses light: that of FeSO4, H2O, AgBr or CaCO3? AgBr. (2024)","Out of CaCO3, H2O, AgBr and FeSO4, which are decomposed by heat? CaCO3 and FeSO4. (2025 Compartment)","Out of AgCl, CaCO3, H2O and KClO3, which show thermal decomposition? CaCO3 and KClO3. (2025)"],
 "Which one is not a thermal decomposition reaction?",
 ["2FeSO4 → Fe2O3 + SO2 + SO3","CaCO3 → CaO + CO2","2AgCl → 2Ag + Cl2","2Pb(NO3)2 → 2PbO + 4NO2 + O2"],2,
 "Silver chloride is decomposed by sunlight, not by heat. The other three need heating.\nKey idea: Silver salts are sensitive to one special form of energy.")
M(TY,'easy',"2026:31/2",[],
 "Which of these are decomposition reactions?\n(i) 2KClO3 → 2KCl + 3O2\n(ii) MgO + H2O → Mg(OH)2\n(iii) 2H2O → 2H2 + O2\n(iv) Zn + CuSO4 → ZnSO4 + Cu",
 ["(i) and (iii)","(i) and (ii)","(iii) and (iv)","(ii) and (iv)"],0,
 "In (i) and (iii) a single compound breaks into simpler substances. (ii) is combination and (iv) is displacement.\nKey idea: Look for equations with only one reactant.")
W(TY,'medium',3,"2026:31/1,31/4,31/5,31/7 C,31/8 C,VI C;2025:31/1,VI;2024:31/1,31/3,31/4,31/S C,VI;2023:31/1,31/2,VI",
 ["MCQ: the gases evolved on heating lead nitrate are NO2 and O2. (2026)","MCQ: the products are PbO, NO2 and O2. (2024)","MCQ: what do we see? Brown fumes of NO2 gas. (2026)","MCQ: the brown fumes come from thermal decomposition of lead nitrate, which produces nitrogen dioxide. (2023)","Name the residue and test its nature. Lead oxide; its solution in water turns red litmus blue, so it is basic. (2024)","Define this type of reaction: a single reactant breaks down into simpler products. (2026 Compartment, 2024)"],
 "Lead nitrate powder is heated strongly in a boiling tube.\n(a) What is observed? Name the coloured gas.\n(b) Write the balanced equation.\n(c) Name the type of reaction and the residue left.",
 "(a) Brown fumes are given out. The gas is nitrogen dioxide, NO2.\n(b) 2Pb(NO3)2 → 2PbO + 4NO2 + O2 (heat)\n(c) Thermal decomposition reaction. The residue is lead oxide, PbO, which is yellow.",
 ["brown fumes/brown","nitrogen dioxide/NO2","2PbO + 4NO2 + O2","decomposition","lead oxide/PbO"],"Oxygen also forms, but it has no colour. The brown colour is only due to NO2.")
W(TY,'medium',2,"2023:31/6",[],
 "A metal nitrate A gives a metal oxide, a brown gas B and a colourless gas that helps burning when it is heated. A solution of A gives a yellow precipitate with potassium iodide.\n(a) Identify A and B.\n(b) Name the types of both reactions.",
 "(a) A is lead nitrate, Pb(NO3)2. B is nitrogen dioxide, NO2.\n(b) Heating A: thermal decomposition reaction.\nA + potassium iodide: double displacement (precipitation) reaction.",
 ["lead nitrate/Pb(NO3)2","nitrogen dioxide/NO2","decomposition","double displacement/precipitation"],"The colourless gas is oxygen, and the yellow precipitate is lead iodide.")
W(TY,'medium',3,"2026:31/1,31/3,31/4,31/5;2025:31/3,VI;2024:31/2,31/3,VI;2023:VI",
 ["Is heating ferrous sulphate exothermic or endothermic? Endothermic: heat is absorbed. (2026)","Name the gases produced. Sulphur dioxide and sulphur trioxide. (2023)","Complete FeSO4 → Fe2O3 + … + …. 2FeSO4 → Fe2O3 + SO2 + SO3. (2024)","Write two observations on heating green ferrous sulphate crystals. The green colour changes, and gases with the smell of burning sulphur come out. (2026)"],
 "Green crystals of ferrous sulphate are heated in a dry boiling tube.\n(a) What do you observe?\n(b) Write the balanced equation and name the type of reaction.\n(c) Is it exothermic or endothermic?",
 "(a) The green crystals first turn white as they lose water, and then brown. Gases with the smell of burning sulphur come out.\n(b) FeSO4·7H2O → FeSO4 + 7H2O\n2FeSO4 → Fe2O3 + SO2 + SO3 (heat)\nIt is a thermal decomposition reaction.\n(c) Endothermic, because heat is absorbed.",
 ["brown","smell of burning sulphur/burning sulphur/smell","Fe2O3 + SO2 + SO3","decomposition","endothermic"],"The brown solid is ferric oxide. Never smell the gases directly: waft them towards your nose.")
M(TY,'easy',"2026:31/2,31/7 C",
 ["MCQ: what smell do you get on heating ferrous sulphate crystals? The smell of burning sulphur. (2026 Compartment)"],
 "What is observed when ferrous sulphate crystals are heated in a test tube?",
 ["A colourless gas without any smell comes out","A brown gas comes out","The green colour fades but no gas comes out","The green colour fades and a gas with the smell of burning sulphur comes out"],3,
 "The crystals decompose to Fe2O3, SO2 and SO3. The oxides of sulphur smell like burning sulphur.\nKey idea: Think of the element in the sulphate that can form gaseous oxides.",["Brown fumes are seen with lead nitrate, not with ferrous sulphate."])
W(TY,'medium',3,"2025:31/S C;2024:31/5",
 ["Write the formula of the crystals of copper sulphate and sodium carbonate. CuSO4·5H2O and Na2CO3·10H2O. (2025 Compartment, 2024)"],
 "Ferrous sulphate crystals are heated in a dry boiling tube, and tiny water droplets appear in the tube.\n(a) Where does the water come from?\n(b) What colour change is seen?\n(c) How many water molecules are present per formula unit of the crystal?",
 "(a) It is the water of crystallisation of the ferrous sulphate crystals. It is lost as steam and condenses on the cooler part of the tube.\n(b) Green → white → brown.\n(c) Seven: the crystal is FeSO4·7H2O.",
 ["water of crystallisation","white","brown","seven/7/FeSO4·7H2O"],"The crystals look dry because this water is a part of the solid crystal.")
W(TY,'medium',2,"2025:31/5",[],
 "A green crystalline substance X first loses water and changes colour on heating. On further heating it gives out gases with a characteristic smell and leaves a solid compound Y.\n(a) Identify X and Y.\n(b) What colour change is seen when X is heated?",
 "(a) X is ferrous sulphate, FeSO4·7H2O. Y is ferric oxide (iron(III) oxide), Fe2O3.\n(b) Green → white → brown.",
 ["ferrous sulphate/FeSO4","ferric oxide/Fe2O3/iron oxide","green","brown"],"The gases are SO2 and SO3, which smell of burning sulphur.")
M(TY,'easy',"2026:31/4,31/5,31/7 C;2024:31/3",
 ["What happens when limestone (calcium carbonate) is heated strongly? CaCO3 → CaO + CO2: it decomposes to quicklime and carbon dioxide. (2026)","MCQ: which compound forms when limestone is heated and CO2 is released? CaO. (2026 Compartment)"],
 "Calcium carbonate is heated and gives a solid X and carbon dioxide. What is X?",
 ["Gypsum","Limestone","Plaster of Paris","Quicklime"],3,
 "CaCO3 → CaO + CO2. Calcium oxide is called quicklime or lime, and it is used to make cement.\nKey idea: Take CO2 away from CaCO3 and see what is left.",["Limestone is the starting material, CaCO3."])
W(TY,'easy',2,"2026:31/1,31/4,31/5,31/8 C,VI;2025:31/5;2024:31/3;2023:31/2,31/4,31/6",
 ["Assertion–Reason: silver chloride turns grey in sunlight because it decomposes into silver and chlorine. Both true, and R explains A. (2025)","What happens to silver bromide in sunlight? 2AgBr → 2Ag + Br2; it turns grey. (2026)","Write the condition and type for 2AgCl → 2Ag + Cl2. Sunlight; photolytic decomposition. (2024)"],
 "White silver chloride is kept in a china dish in sunlight. What change is seen and why? Write the equation and name the type of reaction.",
 "The white silver chloride turns grey, because sunlight decomposes it and grey silver metal is formed.\n2AgCl → 2Ag + Cl2 (sunlight)\nIt is a decomposition reaction brought about by light (photolytic decomposition).",
 ["grey/gray","silver","2Ag + Cl2","decomposition/photolytic"],"Silver bromide is pale yellow and behaves in the same way.")
W(TY,'easy',2,"2025:31/4;2023:31/2",
 ["State one use of the decomposition of silver chloride by light, and name another chemical used for the same purpose. Black and white photography; silver bromide. (2023)"],
 "Name the compound used in black and white photography. Is the reaction that occurs exothermic or endothermic? Give a reason.",
 "Silver bromide, AgBr (or silver chloride, AgCl).\nThe reaction is endothermic, because light energy is absorbed to break the compound into silver and bromine.",
 ["silver bromide/silver chloride","endothermic","absorbed/absorbs/needed"],"2AgBr → 2Ag + Br2. The tiny silver particles make the dark parts of the picture.")
W(TY,'easy',1,"2026:31/3,31/4",[],
 "Why is silver chloride stored in dark coloured bottles?",
 "Silver chloride decomposes into silver and chlorine in light. A dark bottle keeps light away and prevents this decomposition.",
 ["decomposes/decomposition/breaks/broken","light/sunlight","silver and chlorine/silver/Ag"],"2AgCl → 2Ag + Cl2 in light.")
W(TY,'medium',3,"2025:VI;2024:31/2,31/5,VI C;2023:31/4,VI",
 ["State two observations on electrolysis of acidulated water in tubes filled with water. Bubbles form at both electrodes, and twice as much gas collects at the cathode as at the anode. (2024)","Write the relation between the volumes at the anode and the cathode. Volume at anode : volume at cathode = 1 : 2. (2023)","How are the gases tested? Hydrogen burns with a pop sound; oxygen relights a glowing splinter. (2024 Compartment)"],
 "In the electrolysis of acidulated water (water with a few drops of dilute acid),\n(a) name the gases collected at the cathode and the anode.\n(b) why is the volume of one gas double that of the other?\n(c) how will you test one of the gases?",
 "(a) Cathode: hydrogen. Anode: oxygen.\n(b) 2H2O → 2H2 + O2. A water molecule has two hydrogen atoms and one oxygen atom, so the volume of hydrogen formed is twice that of oxygen.\n(c) Hydrogen burns with a pop sound when a burning splinter is brought near it. (Oxygen relights a glowing splinter.)",
 ["hydrogen","oxygen","2H2 + O2/two hydrogen/twice","pop/glowing splinter"],"Memory aid: H2 has the bigger number, so the hydrogen tube has more gas.")
M(TY,'easy',"2026:31/4,31/5;2023:31/2,VI",
 ["V(oxygen) ÷ V(hydrogen) in the electrolysis of water is 1/2. (2023)","Write the molar ratio hydrogen : oxygen. 2 : 1. (2023)"],
 "What is the volume ratio of hydrogen to oxygen set free in the electrolysis of water?",
 ["1 : 2","2 : 1","1 : 1","4 : 1"],1,
 "2H2O → 2H2 + O2, so two volumes of hydrogen form for every volume of oxygen.\nKey idea: Volumes of gases follow the numbers in front of H2 and O2 in the balanced equation.",["1 : 8 is the ratio by mass, not by volume."])
M(TY,'medium',"2025:31/1,31/2;2024:31/1,31/2,31/5;2023:31/C C",
 ["Mass at cathode ÷ mass at anode = 1/8. (2023 Compartment)","Mass ratio of the gas at the anode to the gas at the cathode: 8 : 1. (2024)"],
 "What is the mass ratio of hydrogen to oxygen set free in the electrolysis of water?",
 ["8 : 1","2 : 1","1 : 8","1 : 16"],2,
 "2H2O → 2H2 + O2: 2 × 2 = 4 g of hydrogen forms with 32 g of oxygen, so 4 : 32 = 1 : 8.\nKey idea: Change the volume ratio to mass using the molecular masses 2 and 32.",["2 : 1 is the volume ratio.","8 : 1 is oxygen to hydrogen. Read the order asked."])
W(TY,'easy',1,"2025:VI;2023:31/4",
 ["What would happen if dilute acid is not added to the water? Electrolysis will not take place, because pure water does not conduct electricity. (2025)"],
 "Why are a few drops of dilute acid added to water before its electrolysis?",
 "Pure water does not conduct electricity. The acid gives ions, which make the water a good conductor, so electrolysis can take place.",
 ["conduct/conductor/conductivity","ions"],"The acid is not used up. Only water is decomposed.")
M(TY,'medium',"2025:31/6",[],
 "Water is electrolysed with one test tube over each electrode. Tube P is over electrode R and tube Q is over electrode S. Tube Q collects twice as much gas as tube P. Which matches are correct?\n(i) P – oxygen, R – anode\n(ii) P – hydrogen, R – cathode\n(iii) Q – hydrogen, S – cathode\n(iv) Q – oxygen, S – anode",
 ["(i) and (iii)","(i) and (ii)","(iii) and (iv)","(ii) and (iv)"],0,
 "The tube with double the volume has hydrogen, and hydrogen forms at the cathode. So Q is hydrogen (S is the cathode) and P is oxygen (R is the anode).\nKey idea: Use the volumes to name the gases first, then the electrodes.")
M(TY,'easy',"2026:VI",[],
 "Electrolysis of water is an example of",
 ["thermal decomposition","electrolytic decomposition","photochemical decomposition","double displacement"],1,
 "Electric current breaks water into hydrogen and oxygen.\nKey idea: The name of the reaction tells you the source of energy.")
W(TY,'medium',2,"2025:31/1;2024:31/5;2023:VI",
 ["Why is electrolysis of water a decomposition reaction, and is it exothermic or endothermic? A single compound, water, breaks into hydrogen and oxygen; endothermic, because electrical energy is absorbed. (2024)","Assertion–Reason: decomposition reactions are generally endothermic; decomposition of organic matter into compost is exothermic. Both true, but R does not explain A. (2025)"],
 "Why are decomposition reactions generally endothermic? Explain with the electrolysis of water.",
 "Energy (heat, light or electricity) must be absorbed to break the reactant into simpler substances, so these reactions are endothermic.\nIn electrolysis, water absorbs electrical energy and breaks up: 2H2O → 2H2 + O2",
 ["absorbed/absorb/absorbs","break/breaks","electrical energy/electricity","2H2 + O2"],"'Generally' matters: turning vegetable matter into compost gives out heat.")
# ---------- exo / endo
M(TY,'medium',"2026:VI;2024:31/2,VI C;2023:31/1,31/2",
 ["MCQ: which reaction is not exothermic? Decomposition of calcium carbonate into calcium oxide and carbon dioxide. (2026)","MCQ: which process is endothermic: digestion, formation of slaked lime, making compost, or decomposition of silver bromide? Decomposition of silver bromide. (2024 Compartment)","MCQ: which process is endothermic: formation of slaked lime, making compost, digestion, or dissolving ammonium chloride in water? Dissolving ammonium chloride in water. (2023)"],
 "Which of these is an endothermic reaction?",
 ["Burning of coal","Change of vegetable matter into compost","Decomposition of calcium carbonate into quicklime and carbon dioxide","Respiration"],2,
 "Calcium carbonate must be heated all the time to decompose, so it absorbs heat. The other three release heat.\nKey idea: Burning, respiration and composting all give out energy.",["Composting is a decomposition, but it is exothermic."])
M(TY,'easy',"2026:31/7 C;2025:31/S C",
 ["Out of making compost, diluting an acid, evaporation of water and sublimation of camphor, which are exothermic? Making compost and diluting an acid. (2026 Compartment)"],
 "Which of these processes are exothermic?\n(i) Dilution of an acid\n(ii) Burning of natural gas\n(iii) Evaporation of water\n(iv) Electrolysis of water",
 ["(ii) and (iii)","(iii) and (iv)","(i) and (iv)","(i) and (ii)"],3,
 "Diluting an acid and burning natural gas both release heat. Evaporation and electrolysis need energy.\nKey idea: Ask whether the surroundings become hotter or whether energy has to be supplied.")
W(TY,'medium',2,"2025:31/1,31/2,31/S C,VI C",
 ["MCQ: in which decomposition is energy released: water, silver chloride, vegetable matter or lead nitrate? Vegetable matter into compost. (2025 Compartment)","Assertion–Reason: decomposition of vegetable matter into compost is exothermic; decomposition reactions need energy to break the reactants. Both true, but R does not explain A. (2025 Compartment)"],
 "Why is the decomposition of vegetable matter into compost called an exothermic reaction, although most decomposition reactions are endothermic?",
 "Microorganisms break down vegetable matter into simpler substances, and heat is released in this process. A reaction that releases heat is exothermic.\nMost other decompositions, such as heating calcium carbonate, need energy to be supplied.",
 ["heat is released/released/releases/given out/gives out/produces heat/energy","microorganisms/bacteria/simpler substances/simpler/exothermic"],"That is why the inside of a compost heap feels warm.")
W(TY,'easy',2,"2026:31/1,31/7 C,31/8 C;2025:31/1,31/2,31/6",
 ["MCQ: the correct equation showing that burning natural gas is exothermic is CH4 + 2O2 → CO2 + 2H2O + energy. (2025)","Assertion–Reason: burning of natural gas is endothermic; methane reacts with oxygen to give CO2 and H2O. A is false, R is true. (2026 Compartment)"],
 "Write the balanced equation for the burning of natural gas in air. Is this reaction exothermic or endothermic? Why?",
 "CH4 + 2O2 → CO2 + 2H2O + heat\nIt is exothermic, because heat is released along with the products.",
 ["CH4 + 2O2","CO2 + 2H2O","exothermic","heat is released/released"],"Natural gas is mainly methane, CH4.")
W(TY,'easy',3,"2026:31/3,31/4;2025:31/6",
 ["MCQ: C6H12O6 + 6O2 → 6CO2 + 6H2O is an example of an exothermic reaction. (2026)","Write the balanced equation for glucose reacting with oxygen in our cells to give energy. (2025)"],
 "Why is respiration called an exothermic reaction? Write the balanced equation.",
 "During respiration, glucose combines with oxygen in the cells of our body and energy is released. So it is exothermic.\nC6H12O6 + 6O2 → 6CO2 + 6H2O + energy",
 ["glucose","energy is released/released/energy","6CO2 + 6H2O"],"The glucose comes from the digestion of food such as rice, potatoes and bread.")
W(TY,'medium',2,"2026:31/3;2025:31/4",
 ["Assertion–Reason: all exothermic reactions give out heat and light; combination reactions may or may not be exothermic. A is false (many give out only heat), R is true. (2025)"],
 "Define an exothermic reaction and give one example. Do all exothermic reactions give out both heat and light?",
 "A reaction in which heat is released along with the products is an exothermic reaction.\nExample: CaO + H2O → Ca(OH)2 + heat\nNo. All of them release heat, but only some also give light, such as burning magnesium.",
 ["heat is released/released/given out/gives out","Ca(OH)2/MgO/CO2/6CO2/respiration/burning","no/not all/only some/some"],"Slaking of lime and respiration release heat without light.")
# ---------- displacement
W(TY,'easy',3,"2026:31/1,VI C;2025:31/6,VI;2024:31/2,31/5,31/S C,VI;2023:VI C",
 ["MCQ: after about an hour the solution is pale green. (2025)","MCQ: the colour of the solution changes from blue to pale green. (2025)","MCQ: the iron nail gets a brown deposit. (2024)","MCQ: which reaction takes place when an iron nail is kept in copper sulphate solution? Displacement reaction. (2026 Compartment)","Name two other metals that can be used in place of iron. Zinc and aluminium (also magnesium, lead). (2024)","Give an equation for a colour change when a metal is kept in the salt solution of another metal. Fe + CuSO4 → FeSO4 + Cu. (2024 Compartment, 2023 Compartment)"],
 "An iron nail is kept in copper sulphate solution for some time.\n(a) What two changes are seen?\n(b) Write the equation.\n(c) Name and define the type of reaction.",
 "(a) The blue solution becomes pale green, and a brown coating of copper is formed on the nail.\n(b) Fe + CuSO4 → FeSO4 + Cu\n(c) Displacement reaction: a more reactive element displaces a less reactive element from its compound.",
 ["pale green/green","brown","FeSO4 + Cu","displacement","more reactive"],"Iron is above copper in the reactivity series.")
W(TY,'medium',2,"2023:31/6,VI,VI C",[],
 "A zinc plate is dipped in ferrous sulphate solution, and the pale green colour of the solution disappears. Explain, and write the equation.",
 "Zinc is more reactive than iron, so it displaces iron from ferrous sulphate solution. Colourless zinc sulphate is formed, so the green colour disappears.\nZn + FeSO4 → ZnSO4 + Fe",
 ["more reactive","displaces/displace","colourless","ZnSO4 + Fe"],"The pale green colour is due to Fe^2+ ions. They are used up in the reaction.")
M(TY,'easy',"2026:31/3;2024:31/4",
 ["Zn + 2CH3COOH → (CH3COO)2Zn + H2 is a displacement reaction. (2024)"],
 "Which one is an example of a displacement reaction?",
 ["Burning of natural gas","Reaction of a reactive metal with a dilute acid","Electrolysis of water","Reaction of quicklime with water"],1,
 "A reactive metal displaces hydrogen from the acid, for example Zn + H2SO4 → ZnSO4 + H2.\nKey idea: Look for one element taking the place of another in a compound.")
W(TY,'medium',2,"2026:31/5,31/8 C;2023:31/1",
 ["What happens when zinc is added to copper(II) chloride solution? Zn + CuCl2 → ZnCl2 + Cu. (2026)","Assertion–Reason: copper sulphate solution becomes colourless when lead is added; lead is more reactive and displaces copper. Both true, and R explains A. (2023)"],
 "Lead metal is added to copper(II) chloride solution. What happens and why? Write the equation.",
 "Lead is more reactive than copper, so it displaces copper. The blue-green colour of the solution fades and copper metal is deposited.\nPb + CuCl2 → PbCl2 + Cu",
 ["more reactive","displaces/displace/displacement","PbCl2 + Cu"],"The same reasoning works for zinc: Zn + CuCl2 → ZnCl2 + Cu.")
W(TY,'medium',2,"2025:31/2;2023:31/2",
 ["A copper wire dipped in silver nitrate solution gets a shining deposit of silver. Write the balanced equation and the type of reaction. (2023)"],
 "Silver is recovered from silver nitrate solution by using copper metal. Name the type of reaction and write the balanced equation.",
 "Displacement reaction: copper is more reactive than silver and displaces it.\nCu + 2AgNO3 → Cu(NO3)2 + 2Ag",
 ["displacement","more reactive","Cu + 2AgNO3","2Ag"],"The solution turns blue because copper nitrate is formed.")
W(TY,'medium',3,"2025:31/3;2024:31/2",[],
 "How is a displacement reaction different from a double displacement reaction? Give one balanced equation for each.",
 "Displacement: a more reactive element takes the place of a less reactive element in a compound.\nZn + CuSO4 → ZnSO4 + Cu\nDouble displacement: two compounds react and exchange their ions.\nNa2SO4 + BaCl2 → BaSO4 + 2NaCl",
 ["more reactive","exchange","ZnSO4 + Cu/FeSO4 + Cu","BaSO4 + 2NaCl/AgCl"],"Quick check: element + compound → displacement; compound + compound → double displacement.")
M(TY,'easy',"2026:31/8 C;2023:31/6",
 ["Write the equation for magnesium reacting with dilute hydrochloric acid. Mg + 2HCl → MgCl2 + H2. (2026 Compartment)"],
 "I. Mg + 2HCl → MgCl2 + H2\nII. NaOH + HCl → NaCl + H2O\nWhich statement about these reactions is correct?",
 ["I is displacement and II is decomposition","I is displacement and II is double displacement","Both are displacement reactions","Both are double displacement reactions"],1,
 "In I, magnesium displaces hydrogen. In II, the two compounds exchange ions.\nKey idea: See whether an element or a compound is reacting with the acid.")
# ---------- double displacement
W(TY,'medium',3,"2026:31/2;2023:31/5",
 ["Define a double displacement reaction. (2026)"],
 "Define a double displacement reaction. Write one equation each for a double displacement reaction that is also (i) a neutralisation reaction, (ii) a precipitation reaction. Give reasons.",
 "A double displacement reaction is one in which two compounds exchange their ions to form new compounds.\n(i) NaOH + HCl → NaCl + H2O. An acid and a base react to form salt and water, so it is also neutralisation.\n(ii) Na2SO4 + BaCl2 → BaSO4 + 2NaCl. Insoluble BaSO4 separates out, so it is also precipitation.",
 ["exchange","NaCl + H2O","salt and water","BaSO4 + 2NaCl/AgCl/PbI2","insoluble/precipitate"],"In both reactions the positive ions simply change partners.")
M(TY,'easy',"2024:31/4",[],
 "A reaction in which the reactants exchange ions is called",
 ["an endothermic reaction","an exothermic reaction","a displacement reaction","a double displacement reaction"],3,
 "In a double displacement reaction the two compounds exchange ions, for example Na2SO4 + BaCl2.\nKey idea: Two sets of ions change places, not just one element.")
W(TY,'easy',3,"2026:VI C;2025:31/5,VI;2024:31/3,31/5,31/S C,VI;2023:31/C C",
 ["Write the ions present in the precipitate. Ba^2+ and SO4^2-. (2024)","Name the two types of reaction to which it belongs. Double displacement and precipitation. (2025)","MCQ: barium chloride + sodium sulphate solutions give an insoluble substance. It is a double displacement reaction. (2024 Compartment)","Why is this precipitation reaction also called double displacement? Because the two compounds exchange ions. (2024)","Assertion–Reason: in this reaction sodium chloride is precipitated. A is false: BaSO4 is the precipitate and NaCl stays dissolved. (2023 Compartment)"],
 "Sodium sulphate solution is added to barium chloride solution.\n(a) What is observed? Write the balanced equation.\n(b) Name two types of reaction to which it belongs.\n(c) Which ions are present in the precipitate?",
 "(a) A white precipitate of barium sulphate is formed.\nNa2SO4(aq) + BaCl2(aq) → BaSO4(s) + 2NaCl(aq)\n(b) Double displacement reaction (ions are exchanged) and precipitation reaction (an insoluble solid is formed).\n(c) Ba^2+ and SO4^2-",
 ["white precipitate/white","2NaCl","double displacement","precipitation","SO4^2-/barium and sulphate"],"Write (s) after BaSO4 to show that it is the precipitate.")
W(TY,'easy',3,"2026:31/1,31/4,31/5,31/8 C,VI;2024:31/4;2023:31/2,31/4",
 ["MCQ: the correct equation is 2KI + Pb(NO3)2 → PbI2 + 2KNO3. (2023)","What type of reaction occurs between lead nitrate and potassium iodide solutions? Double displacement (precipitation) reaction. (2026)","Is it a double displacement reaction? Yes, because the ions are exchanged. The precipitate has Pb^2+ and I^- ions. (2024)"],
 "Potassium iodide solution is mixed with lead nitrate solution. What is observed? Write the balanced equation, name the precipitate and state the type of reaction with a reason.",
 "A yellow precipitate of lead iodide is formed.\nPb(NO3)2 + 2KI → PbI2 + 2KNO3\nIt is a double displacement (precipitation) reaction, because the two compounds exchange ions.",
 ["yellow","lead iodide","PbI2 + 2KNO3","double displacement/precipitation","exchange"],"Both starting solutions are colourless, so the yellow colour is easy to notice.")
W(TY,'medium',2,"2025:31/4;2024:31/2,VI C;2023:VI C",
 ["Justify: 'No precipitation reaction can occur without exchange of ions between the two reactants.' In Na2SO4 + BaCl2, the ions are exchanged and insoluble BaSO4 separates. (2024)","MCQ: pick the precipitation reaction. Na2SO4 + BaCl2 → BaSO4 + 2NaCl. (2024 Compartment)"],
 "What is a precipitation reaction? Show with a balanced equation that ions are exchanged in it.",
 "A reaction in which an insoluble solid (precipitate) is formed is a precipitation reaction.\nNa2SO4(aq) + BaCl2(aq) → BaSO4(s) + 2NaCl(aq)\nBa^2+ ions join SO4^2- ions, and Na^+ ions join Cl^- ions. The ions are exchanged and insoluble BaSO4 separates out.",
 ["insoluble","precipitate","BaSO4","exchanged/exchange"],"A precipitate appears only when one of the new pairs of ions is insoluble in water.")
M(TY,'medium',"2026:31/1",[],
 "(i) AgNO3 + NaCl → NaNO3 + AgCl\n(ii) K2SO4 + BaCl2 → BaSO4 + 2KCl\nWhich option describes both reactions correctly?",
 ["(i) is double displacement and (ii) is displacement","Both are double displacement and precipitation reactions","Both are displacement and precipitation reactions","(i) is displacement and (ii) is double displacement"],1,
 "In both, two compounds exchange ions, and an insoluble solid (AgCl or BaSO4) forms.\nKey idea: Check two things: are ions exchanged, and is there an insoluble product?")
W(TY,'medium',2,"2024:VI",[],
 "Write the word equation for Na2SO4 + BaCl2 → BaSO4 + 2NaCl. Is it a redox reaction? Give a reason.",
 "Sodium sulphate + barium chloride → barium sulphate + sodium chloride\nIt is not a redox reaction. The ions are only exchanged: no substance gains or loses oxygen or hydrogen.",
 ["barium sulphate + sodium chloride/barium sulphate","not a redox reaction/not","exchanged/exchange/gains or loses oxygen"],"Double displacement reactions are not redox reactions.")
# ---------- redox
W(TY,'easy',2,"2026:31/5,31/8 C,VI C;2025:31/4;2024:31/S C",
 ["MCQ: in CuO + H2 → Cu + H2O, H2 is oxidised and CuO is reduced. (2024 Compartment)","Write the equation with physical states and the type of reaction. CuO(s) + H2(g) → Cu(s) + H2O(g); redox reaction. (2024 Compartment)","Define oxidation and name the substance oxidised here. Gain of oxygen or loss of hydrogen; hydrogen. (2025)"],
 "Hydrogen gas is passed over heated copper(II) oxide.\n(a) Write the balanced equation.\n(b) Which substance is oxidised and which is reduced? Give reasons. What is such a reaction called?",
 "(a) CuO + H2 → Cu + H2O (heat)\n(b) Hydrogen is oxidised, because it gains oxygen. Copper oxide is reduced, because it loses oxygen.\nIt is a redox reaction.",
 ["Cu + H2O","hydrogen is oxidised/H2 is oxidised","copper oxide is reduced/CuO is reduced","gains oxygen/gain of oxygen","loses oxygen/loss of oxygen","redox"],"The black solid turns brown as copper is formed.")
W(TY,'medium',2,"2026:31/8 C;2024:31/1;2023:31/6,31/C C",
 ["MCQ: the reaction is redox because MnO2 is reduced and HCl is oxidised. (2024)","Which statements are correct: MnO2 is reduced, HCl is oxidised, MnO2 is an oxidising agent, MnO2 is a reducing agent? The first three. (2026 Compartment)","Assertion–Reason: MnO2 + 4HCl → MnCl2 + 2H2O + Cl2 is a redox reaction; HCl is oxidised to Cl2 and MnO2 is reduced to MnCl2. Both true, and R explains A. (2023 Compartment)"],
 "MnO2 + 4HCl → MnCl2 + 2H2O + Cl2. Is this a redox reaction? Justify. Name the oxidising agent.",
 "Yes, it is a redox reaction.\nMnO2 loses oxygen to form MnCl2, so it is reduced.\nHCl loses hydrogen to form Cl2, so it is oxidised.\nBoth happen together. MnO2 is the oxidising agent.",
 ["yes/redox","MnO2 loses oxygen/loses oxygen/MnO2 is reduced","HCl loses hydrogen/loses hydrogen/HCl is oxidised","MnO2 is the oxidising agent/oxidising agent"],"The substance that is reduced is always the oxidising agent.")
W(TY,'easy',1,"2026:31/1;2023:31/5",
 ["Assertion–Reason: ZnO undergoes reduction in ZnO + C → Zn + CO; carbon is a reducing agent that reduces ZnO to Zn. Both true, and R explains A. (2023)"],
 "ZnO + C → Zn + CO. Name the substance oxidised and the substance reduced. Give the reason.",
 "Carbon is oxidised, because it gains oxygen to form CO.\nZinc oxide is reduced, because it loses oxygen to form Zn.",
 ["carbon is oxidised/C is oxidised","zinc oxide is reduced/ZnO is reduced","gains oxygen/gain of oxygen/CO is formed/forms CO","loses oxygen/loss of oxygen/Zn is formed/forms Zn"],"Carbon is therefore the reducing agent.")
W(TY,'medium',1,"2026:31/2,31/4",
 ["Name the substance oxidised and the substance reduced in this reaction. Na is oxidised and O2 is reduced. (2026)"],
 "4Na + O2 → 2Na2O. Name the oxidising agent and the reducing agent, with a reason.",
 "Sodium gains oxygen, so it is oxidised. Sodium is the reducing agent.\nOxygen is reduced, so oxygen is the oxidising agent.",
 ["sodium is the reducing agent/Na is the reducing agent/reducing agent Na/reducing agent sodium","oxygen is the oxidising agent/O2 is the oxidising agent/oxidising agent O2/oxidising agent oxygen","gains oxygen/gain of oxygen/sodium is oxidised/Na is oxidised/loses electrons"],"The agent does to the other substance what its name says.")
M(TY,'medium',"2024:31/2",[],
 "2H2S + SO2 → 2H2O + 3S. Which statement about this reaction is correct?",
 ["H2S is the oxidising agent and SO2 is the reducing agent","H2S is reduced to sulphur","SO2 is oxidised to sulphur","SO2 is the oxidising agent and H2S is the reducing agent"],3,
 "H2S loses hydrogen, so it is oxidised and acts as the reducing agent. SO2 loses oxygen, so it is reduced and acts as the oxidising agent.\nKey idea: Follow the hydrogen of H2S and the oxygen of SO2.",["The substance that is oxidised is the reducing agent, not the oxidising agent."])
W(TY,'medium',3,"2023:31/1",[],
 "(a) Define a redox reaction in terms of gain or loss of oxygen.\n(b) Name the reducing agent in each reaction:\n(i) 4NH3 + 5O2 → 4NO + 6H2O\n(ii) H2O + F2 → HF + HOF\n(iii) Fe2O3 + 3CO → 2Fe + 3CO2\n(iv) 2H2 + O2 → 2H2O",
 "(a) A reaction in which one substance gains oxygen (is oxidised) while another loses oxygen (is reduced) is a redox reaction.\n(b) (i) NH3\n(ii) H2O\n(iii) CO\n(iv) H2",
 ["gains oxygen","loses oxygen","NH3","H2O","CO","H2"],"The reducing agent is the substance that is itself oxidised: it gains oxygen or loses hydrogen.")
W(TY,'hard',3,"2023:31/2",[],
 "(a) Define oxidation.\n(b) Balance each equation and name the oxidising agent:\n(i) Pb3O4 + HCl → PbCl2 + Cl2 + H2O\n(ii) MnO2 + Al → Mn + Al2O3",
 "(a) Oxidation is the gain of oxygen or the loss of hydrogen by a substance.\n(b) (i) Pb3O4 + 8HCl → 3PbCl2 + Cl2 + 4H2O. Oxidising agent: Pb3O4\n(ii) 3MnO2 + 4Al → 3Mn + 2Al2O3. Oxidising agent: MnO2",
 ["gain of oxygen/loss of hydrogen","8HCl","4Al","Pb3O4","MnO2"],"In both equations the oxidising agent is the oxide that gives away its oxygen.")
M(TY,'medium',"2023:31/5",[],
 "2Na(s) + 2H2O(l) → 2NaOH(aq) + H2(g). Which substance is the reducing agent?",
 ["H2O","Na","NaOH","H2"],1,
 "Sodium displaces hydrogen from water and joins with oxygen (in NaOH). So sodium is oxidised, and it is the reducing agent.\nKey idea: The reducing agent must be a reactant, so look only at the left side.",["Products such as H2 and NaOH cannot be the reducing agent of the same reaction."])
M(TY,'medium',"2024:31/5",[],
 "Which one is a redox reaction but not a combination reaction?",
 ["Fe2O3 + 3CO → 2Fe + 3CO2","C + O2 → CO2","2H2 + O2 → 2H2O","2Mg + O2 → 2MgO"],0,
 "Fe2O3 loses oxygen and CO gains it, so it is redox. It has two products, so it is not combination.\nKey idea: All four are redox reactions. Now count the products.")
M(TY,'medium',"2023:VI",[],
 "4NH3 + 5O2 → 4NO + 6H2O. This reaction is an example of",
 ["displacement as well as redox","double displacement as well as redox","displacement as well as combination","combination as well as double displacement"],0,
 "Oxygen displaces hydrogen from ammonia. Nitrogen of NH3 gains oxygen while O2 is reduced, so it is also redox.\nKey idea: One reactant is an element, so it cannot be double displacement. Two products form, so it cannot be combination.")
M(TY,'easy',"2023:31/C C",[],
 "Which of these substances are commonly used as oxidising agents?\n(i) Acidified K2Cr2O7\n(ii) Alkaline KMnO4\n(iii) Oxygen\n(iv) Hydrogen",
 ["(i) and (ii) only","(ii) and (iii) only","(i), (ii) and (iii)","(i), (ii) and (iv)"],2,
 "Acidified K2Cr2O7, alkaline KMnO4 and oxygen all add oxygen to other substances. Hydrogen is a reducing agent.\nKey idea: An oxidising agent gives oxygen to another substance or removes hydrogen from it.")
W(TY,'easy',3,"2026:31/2,31/4,VI;2025:31/3,31/5;2024:31/5;2023:31/1,31/2,31/6",
 ["What happens when copper is heated in air? Give the equation. It gets a black layer of copper(II) oxide: 2Cu + O2 → 2CuO. (2023)","Why does brown copper powder turn black on heating? It forms black copper(II) oxide with oxygen of the air. (2026)","Copper powder is heated in a china dish. Name the product and its colour. Copper oxide, black. (2024)","How can the black substance be changed back? Heat it in hydrogen gas. (2025, 2023)","A reddish brown metal used in electric wires turns black on heating, and hydrogen brings the colour back. Name the metal and the black substance, and give the equations. Copper; copper oxide. (2023)"],
 "Copper powder is heated in a china dish.\n(a) What change is seen? Name the substance formed and the type of reaction.\n(b) How can this change be reversed? Write both equations.",
 "(a) The reddish brown powder becomes black, because copper(II) oxide is formed. It is an oxidation reaction.\n2Cu + O2 → 2CuO (heat)\n(b) Pass hydrogen gas over the hot black copper oxide. The brown colour of copper comes back.\nCuO + H2 → Cu + H2O",
 ["black","copper oxide/copper(II) oxide/CuO","oxidation","hydrogen","2Cu + O2","Cu + H2O"],"First copper is oxidised, then copper oxide is reduced.")
# ---------- 1.3
W(CR,'easy',1,"2026:31/2,31/3,31/8 C,VI C",
 ["Define corrosion with an example. The slow eating up of a metal by moist air, acids and so on, e.g. rusting of iron. (2026 Compartment)"],
 "What is corrosion? Give one example.",
 "Corrosion is the slow eating up of a metal when it is attacked by substances around it, such as moisture, air and acids.\nExample: rusting of iron.",
 ["metal","moisture/air/acids","rusting of iron/rusting/black coating on silver/green coating on copper"],"Other examples: the black coating on silver and the green coating on copper.")
W(CR,'medium',2,"2025:31/3",[],
 "Copper heated in air becomes black, while copper articles kept in open air slowly get a green coat. How do these two changes differ? Name the green substance.",
 "On heating, copper is oxidised quickly to black copper(II) oxide: 2Cu + O2 → 2CuO.\nIn open air copper corrodes slowly at room temperature. It reacts with moist carbon dioxide and gets a green coat of basic copper carbonate, CuCO3·Cu(OH)2.",
 ["oxidised/oxidation","copper oxide/copper(II) oxide/CuO","corrodes/corrosion","basic copper carbonate/copper carbonate/CuCO3"],"Heating needs only oxygen. The green coat needs moisture and carbon dioxide too.")
W(CR,'easy',1,"2026:31/2,31/3,VI,VI C",
 ["What happens when food containing fats and oils is left for a long time? The fats and oils are oxidised; the food becomes rancid and its smell and taste change. (2026)","Assertion–Reason: food containing fat or oil becomes rancid when kept in air for long; oils and fats undergo slow oxidation in air. Both true, and R explains A. (2026 Compartment)"],
 "What is rancidity?",
 "When fats and oils in food are oxidised by air, they become rancid. The smell and taste of the food change. This is called rancidity.",
 ["fats and oils/fats","oxidised/oxidation","smell and taste/smell/taste"],"Antioxidants, airtight containers and a refrigerator slow it down.")
W(CR,'easy',1,"2026:31/3,31/4",
 ["Why are bags of food items containing oil and fat flushed with nitrogen gas? To prevent oxidation of the fats. (2026)"],
 "Why do manufacturers fill packets of potato chips with nitrogen gas?",
 "Nitrogen is an unreactive gas and keeps oxygen away. This prevents the oil in the chips from getting oxidised, so they do not become rancid.",
 ["oxidised/oxidation/oxidising/oxygen","rancid/rancidity"],"The key words for the mark are oxidation and rancid, not just 'fresh'.")
P=S.build()
