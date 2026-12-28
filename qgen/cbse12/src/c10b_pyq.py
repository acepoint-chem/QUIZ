# CBSE 10 Acids, Bases and Salts: PYQs from the official CBSE papers 2023-2026 (main, compartment, visually impaired). The 2022 papers (Term 2) had none.
from pqlib import Chap
CH,CM,PH,SA=T=['2.1 Chemical properties of acids and bases','2.2 What acids and bases have in common','2.3 pH and its importance','2.4 Salts']
S=Chap('c10-2',T); W,M=S.W,S.M
# ---------- 2.1
W(CH,'medium',3,"2025:31/5,31/6;2024:31/4;2023:31/5,31/6",
 ["Some metals react with acids to give a salt and hydrogen. Show it with an example and test the gas. Zn + H2SO4 → ZnSO4 + H2; it burns with a pop sound. (2024)","MCQ: a metal X gives the same gas G with sodium hydroxide and with dilute sulphuric acid. X is zinc and G is hydrogen. (2025)","Write equations for aluminium with dilute H2SO4 and with NaOH. 2Al + 3H2SO4 → Al2(SO4)3 + 3H2; 2Al + 2NaOH + 2H2O → 2NaAlO2 + 3H2. (2023)"],
 "Zinc gives the same gas with dilute hydrochloric acid and with sodium hydroxide solution.\n(a) Name the gas. How will you test it?\n(b) Write an equation for each reaction and name the zinc compound formed.",
 "(a) The gas is hydrogen. Bring a burning candle or matchstick near it: it burns with a pop sound.\n(b) With acid: Zn + 2HCl → ZnCl2 + H2. The compound is zinc chloride.\nWith base: Zn + 2NaOH → Na2ZnO2 + H2. The compound is sodium zincate.",
 ["hydrogen","pop sound/pop","zinc chloride/ZnCl2","sodium zincate/Na2ZnO2/zincate"],"All metals do not react with bases. Zinc and aluminium are the usual examples.")
M(CH,'easy',"2026:31/3;2025:31/2;2024:31/1;2023:31/2",
 ["Write the balanced equation for zinc + sodium hydroxide. Zn + 2NaOH → Na2ZnO2 + H2. (2024)"],
 "Granulated zinc is warmed with sodium hydroxide solution. Which compound of zinc is formed?",
 ["ZnO","Zn(OH)2","Na2ZnO2","NaZnO2"],2,
 "Zn + 2NaOH → Na2ZnO2 + H2. The salt is sodium zincate, and hydrogen gas is given out.\nKey idea: The salt must balance with 2 Na and 1 Zn.",["Zinc oxide is not formed. Hydrogen is the gas in this reaction."])
W(CH,'medium',3,"2025:31/S C;2024:31/S C;2023:31/1,VI",
 ["MCQ: the gas from sodium carbonate and dilute HCl is passed into calcium hydroxide solution. It turns milky because calcium carbonate forms, then clear because soluble calcium hydrogen carbonate forms. (2023)","White marble pieces are dropped in dilute HCl and the gas is passed through lime water. Name the gas and give the changes. Carbon dioxide; milky first, clear with excess gas. (2023)","How is the gas from sodium carbonate + dilute HCl tested in the laboratory? Pass it through lime water, which turns milky. (2025)"],
 "Dilute hydrochloric acid is added to sodium carbonate and the gas formed is passed through lime water.\n(a) Name the gas and write the equation for its formation.\n(b) What is seen in the lime water at first, and when excess gas is passed? Give equations.",
 "(a) The gas is carbon dioxide.\nNa2CO3 + 2HCl → 2NaCl + H2O + CO2\n(b) At first the lime water turns milky because insoluble calcium carbonate is formed.\nCa(OH)2 + CO2 → CaCO3 + H2O\nWith excess gas the milkiness disappears because calcium hydrogen carbonate is formed, which is soluble in water.\nCaCO3 + H2O + CO2 → Ca(HCO3)2",
 ["carbon dioxide/CO2","milky","calcium carbonate/CaCO3","calcium hydrogen carbonate/Ca(HCO3)2","soluble"],"Milky = CaCO3. Clear again = Ca(HCO3)2.")
M(CH,'easy',"2026:31/2,31/8 C;2024:VI;2023:31/4,VI C",
 ["MCQ: a metal carbonate and a solution X give a salt, water and a gas Y. X is hydrochloric acid and Y is carbon dioxide. (2026)","MCQ: which solution gives a gas with crushed egg shells that turns lime water milky: KCl, HCl, NaCl or NH4Cl? HCl. (2026)","MCQ: sodium bicarbonate + dilute HCl gives which gas? Carbon dioxide, which turns lime water milky. (2023)","MCQ: hydrochloric acid does not give carbon dioxide with which of these: limestone, lime water, baking soda, marble? Lime water, because it is calcium hydroxide. (2023)"],
 "Egg shells are treated with a solution S. A colourless gas G comes out and turns lime water milky. What are S and G?",
 ["S = NaCl, G = CO2","S = HCl, G = CO2","S = H2SO4, G = SO2","S = HCl, G = H2"],1,
 "Egg shells contain calcium carbonate. An acid reacts with it: CaCO3 + 2HCl → CaCl2 + H2O + CO2.\nKey idea: Carbonate + acid → salt + water + a gas.",["Sodium chloride is a neutral salt and does not react with egg shells."])
W(CH,'medium',3,"2023:31/6",[],
 "A substance X is used as a building material and does not dissolve in water. With dilute hydrochloric acid it gives a gas that turns lime water milky.\n(a) Write the chemical name and formula of X.\n(b) Write the equations for both reactions.",
 "(a) X is calcium carbonate, CaCO3 (marble or limestone).\n(b) CaCO3 + 2HCl → CaCl2 + H2O + CO2\nCa(OH)2 + CO2 → CaCO3 + H2O",
 ["calcium carbonate","CaCO3","CaCl2","Ca(OH)2 + CO2/Ca(OH)2"],"The white solid in milky lime water is the same compound as X.")
W(CH,'medium',3,"2026:31/3;2025:31/S C;2024:31/4;2023:31/4,31/5",
 ["MCQ: the solution changes colour when dilute HCl is added to copper oxide. Which compound gives the colour? Copper(II) chloride, which is blue-green. (2026)"],
 "Dilute hydrochloric acid is added slowly to a small amount of copper oxide, with stirring.\n(a) Name the compound formed and give the colour of the solution.\n(b) Write the balanced equation.\n(c) What does this show about the nature of copper oxide?",
 "(a) Copper(II) chloride is formed. The solution is blue-green.\n(b) CuO + 2HCl → CuCl2 + H2O\n(c) Copper oxide reacts with an acid to give salt and water, like a base does. So copper oxide is basic.",
 ["copper(II) chloride/copper chloride/CuCl2","blue-green/blue green/green","CuO + 2HCl/2HCl","basic"],"Metallic oxide + acid → salt + water. So metal oxides are called basic oxides.")
M(CH,'medium',"2025:31/1",[],
 "Three reactions are done:\n(i) dilute hydrochloric acid + sodium hydroxide\n(ii) magnesium oxide + dilute hydrochloric acid\n(iii) carbon dioxide + sodium hydroxide\nWhat is common to all three?",
 ["Hydrogen gas is formed","An acidic salt is formed","A neutral salt is formed","A salt and water are formed"],3,
 "(i) gives NaCl + H2O, (ii) gives MgCl2 + H2O, (iii) gives Na2CO3 + H2O.\nKey idea: Acid + base, basic oxide + acid, and acidic oxide + base all follow one pattern.",["Na2CO3 in (iii) is a basic salt, so 'neutral salts' is not true for all."])
W(CH,'easy',3,"2025:31/6",[],
 "Write one balanced equation each for the reaction of an acid with (a) a metal, (b) a base and (c) a metal carbonate.",
 "(a) Zn + 2HCl → ZnCl2 + H2\n(b) 2NaOH + H2SO4 → Na2SO4 + 2H2O\n(c) Na2CO3 + 2HCl → 2NaCl + H2O + CO2",
 ["ZnCl2 + H2/ZnSO4 + H2/ZnCl2/MgCl2 + H2","Na2SO4 + 2H2O/NaCl + H2O/2H2O","H2O + CO2/CO2"],"Any other correct balanced equations also get full marks.")
W(CH,'easy',2,"2026:VI C;2024:VI C",
 ["Define neutralisation and give one example. (2026)"],
 "What is a neutralisation reaction? Write one equation and name the salt formed.",
 "The reaction between an acid and a base to give a salt and water is called neutralisation.\nHCl + NaOH → NaCl + H2O\nThe salt is sodium chloride.",
 ["acid and a base/acid and base","salt and water","HCl + NaOH/NaOH","sodium chloride/NaCl"],"In this reaction H^+ from the acid joins OH^- from the base to form water.")
M(CH,'easy',"2026:31/7 C;2024:31/3,VI C",
 ["MCQ: turmeric is an example of which type of indicator? Natural indicator. (2026)","MCQ: phenolphthalein is an example of which type of indicator? Synthetic indicator. (2026)"],
 "Which pair has only natural indicators?",
 ["Litmus and turmeric","Litmus and methyl orange","Phenolphthalein and methyl orange","Turmeric and phenolphthalein"],0,
 "Litmus comes from lichens and turmeric comes from a plant. Methyl orange and phenolphthalein are synthetic indicators.\nKey idea: Ask which ones come from plants or other living things.")
W(CH,'easy',2,"2026:31/1,31/5,VI,31/7 C,31/8 C;2023:31/5",
 ["MCQ: which indicator can a visually impaired student use: turmeric, vanilla essence, methyl orange or litmus? Vanilla essence. (2026)","MCQ: which indicator can a visually challenged student use to find an acid: blue litmus, clove oil, red cabbage extract or methyl orange? Clove oil. (2026)","MCQ: choose a pair of olfactory indicators. Clove oil and vanilla essence. (2023)"],
 "What is an olfactory indicator? Give two examples. Why is it useful for a visually impaired student?",
 "A substance whose smell changes in acidic or basic medium is called an olfactory indicator.\nExamples: vanilla essence and clove oil (onion also).\nA visually impaired student cannot see a colour change but can smell the change.",
 ["smell/odour","vanilla/clove/onion","colour/cannot see/can smell"],"Olfactory means 'related to the sense of smell'.")
M(CH,'medium',"2026:31/4;2024:31/5;2023:31/C C",
 ["MCQ: a solution turns blue litmus red. Which one, added in excess, reverses the change: lemon juice, magnesium hydroxide, vinegar or calcium sulphate? Magnesium hydroxide. (2023)","MCQ: solution A turns phenolphthalein pink. The pink colour goes when B is added and comes back when more A is added. How does the mixture change? Basic → acidic → basic. (2024)"],
 "A solution turns red litmus blue. Which of these, added in excess, will reverse the change?",
 ["Slaked lime","Baking soda","Hydrochloric acid","Sodium hydroxide"],2,
 "The solution is basic. Excess acid first neutralises the base and then makes the mixture acidic, so the litmus turns red again.\nKey idea: To reverse a base, add the opposite kind of substance.",["Baking soda and slaked lime are themselves basic."])
W(CH,'easy',2,"2026:31/8 C;2023:31/C C",
 ["MCQ-type: which of these turn phenolphthalein pink: CH3COOH, Ca(OH)2, HCl, NaOH? Ca(OH)2 and NaOH, because both are bases. (2023)"],
 "Solution X has pH 3.0 and solution Y has pH 9.5. Which one turns blue litmus red? Which one turns colourless phenolphthalein pink? Give the reason.",
 "X turns blue litmus red because its pH is less than 7, so it is acidic.\nY turns phenolphthalein pink because its pH is more than 7, so it is basic.",
 ["X turns blue litmus red/X","Y turns phenolphthalein pink/Y","acidic","basic"],"Phenolphthalein stays colourless in acids.")
M(CH,'easy',"2026:31/7 C",[],
 "Which statement about acids is correct?",
 ["They are bitter and turn red litmus blue","They are sour and turn red litmus blue","They are bitter and turn blue litmus red","They are sour and turn blue litmus red"],3,
 "Acids are sour and turn blue litmus red. Bases are bitter and turn red litmus blue.\nKey idea: Think of the taste of lemon juice.")
W(CH,'easy',2,"2023:31/1",[],
 "A knife is used to cut a fruit and is dipped at once into water that has a few drops of blue litmus solution. The solution turns red. What does this tell about the fruit? Why?",
 "The fruit is acidic. Its juice on the knife has an acid, and acids turn blue litmus red.",
 ["acidic/acid","blue litmus red/litmus"],"Lemon, orange and tomato all behave like this.")
M(CH,'medium',"2024:31/S C",[],
 "A few drops of turmeric solution are added to a colourless liquid and it turns red. What can the liquid be?",
 ["Lemon juice","Ammonium hydroxide","Hydrochloric acid","Distilled water"],1,
 "Turmeric is yellow and turns red in a base. Ammonium hydroxide is the only base here.\nKey idea: Turmeric stays yellow in acids and in water.",["This is why a curry stain on a white cloth turns reddish-brown when soap is rubbed on it."])
M(CH,'medium',"2023:31/6",[],
 "A solution changes yellow turmeric to reddish-brown. What colour will the same solution give with universal indicator?",
 ["Red","Green","Orange","Blue"],3,
 "Turmeric turns reddish-brown only in a base. Universal indicator gives blue in a basic solution.\nKey idea: First find if the solution is acidic, neutral or basic.",["Red and orange show an acid. Green shows a neutral solution.","A very strong base can even give violet."])
W(CH,'medium',1,"2026:31/7 C",[],
 "Why should curd and other sour foods not be kept in copper vessels?",
 "Curd and sour foods contain acids. The acids react with the metal of the vessel and form harmful compounds, which spoil the food.",
 ["acids/acid","react with the metal/react/reacts","harmful/toxic/poisonous/poison"],"The same reason holds for brass vessels.")
W(CH,'medium',2,"2023:31/2",[],
 "Why is lemon juice good for cleaning a tarnished copper vessel?",
 "A tarnished copper vessel has a layer of copper oxide or basic copper carbonate on it. This layer is basic.\nLemon juice contains an acid. The acid neutralises this layer and forms a salt that is washed away with water, so the vessel shines again.",
 ["basic","acid","neutralises/reacts/react/dissolves","washed away/removed/soluble"],"The marking scheme calls the layer basic copper oxide. NCERT names the green coat on copper basic copper carbonate. Both react with the acid.")
# ---------- 2.2
W(CM,'medium',2,"2026:31/3,VI,31/7 C;2025:31/3;2024:31/4;2023:31/4",
 ["Why do acids not show acidic behaviour without water? H^+ ions separate from the acid only in water. (2026)","Concentrated H2SO4 is added to 1 g of solid sodium chloride. Name the gas and give its action on dry and wet blue litmus paper. HCl gas; dry litmus does not change, wet litmus turns red, so the gas is acidic only with water. (2024)"],
 "Dry HCl gas does not change the colour of dry blue litmus paper, but dilute hydrochloric acid turns it red. Why?",
 "Acidic behaviour is due to H^+ (H3O^+) ions.\nDry HCl gas has no water, so it does not form ions and the dry litmus does not change.\nIn water, HCl forms ions: HCl + H2O → H3O^+ + Cl^-. These ions turn blue litmus red.",
 ["H^+ ions/H3O^+/hydrogen ions/hydronium/ions","no water/absence of water/water","does not form ions/not ionise/ions"],"If the litmus paper is moist, even HCl gas turns it red.")
M(CM,'medium',"2026:31/3,31/5,31/8 C;2024:31/4,31/S C;2023:31/2,31/C C",
 ["Glucose, alcohol, HCl and H2SO4 solutions are tested one by one. Which make the bulb glow? HCl and H2SO4. (2024, 2023)","Fructose, ethanol, HCl and NaOH: which make the bulb glow? HCl and NaOH. (2026)","Glucose solution, alcohol solution and dilute HCl with iron nails: which makes the bulb glow? Only dilute HCl. (2026)","MCQ: which solution does not conduct electricity: HCl, NaOH, H2SO4 or glucose? Glucose. (2026)","MCQ: glucose, dry HCl gas, alcohol, dilute H2SO4: which let electricity pass? Only dilute H2SO4; dry HCl has no ions. (2023)"],
 "Solutions of sugar, common salt, lemon juice and alcohol are put one by one in a beaker joined to a battery and a bulb. In which cases does the bulb glow?",
 ["Common salt and lemon juice","Sugar and alcohol","Common salt only","Lemon juice and alcohol"],0,
 "Common salt and the acid in lemon juice give ions in water, and ions carry the current. Sugar and alcohol do not form ions.\nKey idea: Only a solution with ions conducts electricity.",["Alcohol and sugar contain hydrogen, but they do not give H^+ ions."])
W(CM,'medium',3,"2025:31/3;2024:31/S C",
 ["Why does the bulb glow for common salt and lemon juice but not for sugar and alcohol? The first two give ions in water; the others do not. (2024)"],
 "Describe an activity to show that alcohol and glucose contain hydrogen but are not acids. Give the reason.",
 "(1) Fix two nails on a cork and place it in a 100 mL beaker. Connect the nails to a 6 V battery through a bulb and a switch.\n(2) Pour dilute hydrochloric acid in the beaker and switch on: the bulb glows.\n(3) Repeat with glucose solution and then with alcohol solution: the bulb does not glow.\nReason: the acid gives H^+ ions in water and ions carry the current. Glucose and alcohol do not give H^+ ions, so they are not acids.",
 ["bulb glows/glows","does not glow","H^+ ions/ions","nails/electrodes/rods"],"Draw the beaker, cork with two nails, battery, bulb and switch in your notebook.")
W(CM,'medium',2,"2026:31/7 C;2025:31/S C;2023:31/4",
 ["Why is acidified water a good conductor of electricity? The acid gives H^+ (H3O^+) ions, which carry the current. (2023)"],
 "Why does distilled water not conduct electricity, while rainwater does?",
 "Distilled water is pure and has no dissolved salts or acids, so it has almost no ions to carry the current.\nRainwater has dissolved carbon dioxide and other gases, which form acids and give ions. These ions carry the current.",
 ["no ions/ions","dissolved/carbon dioxide/acids/salts"],"The same idea explains why acidified water conducts well.")
W(CM,'medium',2,"2026:31/3,31/4,31/5,VI,31/7 C;2025:31/4,31/S C;2023:31/4,31/5,31/6,VI",
 ["MCQ: how do you protect yourself from the heat when diluting an acid? Add the acid to water with constant stirring. (2026)","Assertion–Reason: add acid slowly to water, not water to acid; dissolving an acid in water is endothermic. A is true, R is false: it is exothermic. (2026)","Assertion–Reason: concentrated nitric acid is diluted by adding water to the acid; it is easily soluble in water. A is false, R is true. (2025)","Assertion–Reason: one should add water to acid while diluting; dissolving an acid in water is highly exothermic. A is false, R is true. (2023)"],
 "How should a concentrated acid be diluted safely? Why should water never be added to the acid?",
 "Add the acid slowly to water, stirring all the time.\nDissolving an acid in water is highly exothermic. If water is added to concentrated acid, the large amount of heat can make the mixture splash out and cause burns. The glass container may also break.",
 ["acid slowly to water/acid to water","stirring/stir","exothermic/heat","splash/burns/break"],"Remember: acid into water, never water into acid.")
M(CM,'easy',"2023:31/5",[],
 "Which pair gives hydronium ions when mixed?",
 ["Sodium hydroxide and water","Ethanol and water","Calcium chloride and water","Hydrogen chloride gas and water"],3,
 "HCl + H2O → H3O^+ + Cl^-. H^+ ions cannot exist alone, so they join water molecules.\nKey idea: Hydronium ions come from an acid in water.")
W(CM,'easy',2,"2025:31/3;2023:31/4",
 ["Write an equation to show the ions formed when potassium hydroxide dissolves in water. KOH → K^+ + OH^-. (2023)"],
 "Which ion do acids give in water? Which ion do bases give in water? Write one equation for each.",
 "Acids give hydrogen ions, H^+ (as hydronium ions, H3O^+).\nHCl + H2O → H3O^+ + Cl^-\nBases give hydroxide ions, OH^-.\nKOH → K^+ + OH^- (in water)",
 ["H^+/H3O^+/hydronium","OH^-/hydroxide"],"Neutralisation is just H^+ + OH^- → H2O.")
W(CM,'easy',2,"2025:31/3;2023:31/4",
 ["What are alkalis? Give one example. Bases that dissolve in water, e.g. NaOH. (2025)"],
 "What is an alkali? Why is sodium hydroxide called an alkali, while ferric hydroxide is not?",
 "A base that dissolves in water is called an alkali.\nSodium hydroxide is a base that is soluble in water, so it is an alkali. Ferric hydroxide is also a base, but it is not soluble in water.",
 ["soluble in water/dissolves in water","not soluble/insoluble"],"All alkalis are bases, but all bases are not alkalis.")
W(CM,'easy',2,"2023:31/6",[],
 "What property is common to acids and bases in water? Explain with an example.",
 "Both acids and bases give ions in water, so their solutions conduct electricity.\nExample: dilute hydrochloric acid gives H^+ and Cl^- ions, and sodium hydroxide solution gives Na^+ and OH^- ions. A bulb glows with both solutions.",
 ["ions","conduct electricity/conduct"],"Acids give H^+ ions; bases give OH^- ions.")
W(CM,'medium',1,"2026:31/8 C;2025:31/4",
 ["MCQ: which substance is kept in the guard tube when dry HCl gas is made in humid weather? Calcium chloride. (2025)"],
 "Dry hydrogen chloride gas is prepared on a humid day. Why is the gas passed through a guard tube with calcium chloride?",
 "Calcium chloride absorbs moisture from the gas, so dry HCl gas is obtained.",
 ["absorbs moisture/moisture/water"],"Calcium oxide and calcium hydroxide are not used because they are basic and react with HCl.")
M(CM,'easy',"2023:31/C C",[],
 "Which of these compounds is not a base?",
 ["Zinc oxide","Sodium sulphate","Calcium hydroxide","Sodium hydroxide"],1,
 "Sodium sulphate is a neutral salt. The two hydroxides are bases, and zinc oxide reacts with acids like a base.\nKey idea: Look for the compound that is a salt.",["Zinc oxide is amphoteric, so it also acts as a base."])
M(CM,'easy',"2025:31/2",[],
 "A warning sign shows a liquid falling on a hand and on a surface and eating them away. The container holding which hydroxide must carry this sign?",
 ["Magnesium hydroxide","Aluminium hydroxide","Sodium hydroxide","Calcium hydroxide"],2,
 "The sign means 'corrosive'. Sodium hydroxide is a strong base and is highly corrosive.\nKey idea: Choose the strongest base.",["Magnesium hydroxide is mild. It is used as an antacid."])
# ---------- 2.3
W(PH,'medium',2,"2026:31/4;2025:31/S C;2024:31/1",
 ["What are strong acids and weak acids? (2026)","From nitric, hydrochloric, acetic, sulphuric and formic acid, pick the weak acids. Acetic acid and formic acid. (2026)","How is a strong acid different from a weak base in terms of ions? A strong acid gives more H^+ ions in water; a weak base gives fewer OH^- ions. (2024)"],
 "Hydrochloric acid and acetic acid solutions have the same concentration, but they do not give the same amount of hydrogen ions. Why?",
 "Hydrochloric acid is a strong acid. It gives more H^+ ions in water.\nAcetic acid is a weak acid. It gives fewer H^+ ions, even at the same concentration.",
 ["strong acid/strong","weak acid/weak","more H^+ ions/more/completely/fully","fewer H^+ ions/fewer/less/partially/partly"],"Strong or weak depends on the H^+ ions formed, not on how concentrated the acid is.")
M(PH,'medium',"2026:31/5",[],
 "Zinc granules react with dilute sulphuric acid and hydrogen is collected. Acetic acid of the same concentration is used instead. What is seen in the same time?",
 ["The same amount of hydrogen comes out","Less hydrogen comes out","No hydrogen comes out","Oxygen comes out instead of hydrogen"],1,
 "Acetic acid is a weak acid. It gives fewer H^+ ions, so the reaction is slower and less hydrogen is formed in the same time.\nKey idea: Compare the number of H^+ ions in the two acids.",["A weak acid still reacts with zinc, so the gas does not stop completely."])
M(PH,'medium',"2023:31/2",[],
 "Which order shows increasing acidic strength?",
 ["Sodium chloride < acetic acid < hydrochloric acid","Sodium chloride < hydrochloric acid < acetic acid","Acetic acid < sodium chloride < hydrochloric acid","Hydrochloric acid < sodium chloride < acetic acid"],0,
 "Sodium chloride is a neutral salt, acetic acid is a weak acid and hydrochloric acid is a strong acid.\nKey idea: Place the neutral substance first.")
W(PH,'easy',2,"2025:31/S C;2024:31/2,31/S C;2023:31/5",
 ["What is meant by the pH of a solution? (2024)","Define the pH scale. (2024)","How are hydrogen ion concentration and pH related? The higher the H^+ concentration, the lower the pH. (2025)"],
 "What is the pH scale? Write two features of it.",
 "The pH scale is used to measure the hydrogen ion concentration in a solution.\n(1) It runs from 0 (very acidic) to 14 (very alkaline). A neutral solution has pH 7; below 7 is acidic and above 7 is basic.\n(2) The higher the hydrogen ion concentration, the lower the pH.",
 ["hydrogen ion concentration/hydrogen ion/H^+","0","14","lower the pH/lower"],"'p' in pH stands for 'potenz', a German word that means power.")
W(PH,'medium',3,"2026:31/4,VI C;2025:31/1,31/2;2024:31/3",
 ["Solutions A, B and C have pH 3, 5 and 7. Which has the most H^+ ions? A. (2026)","Solutions A, B, C and D have pH 5, 1, 9 and 13. Which is strongly alkaline and which is strongly acidic? D and B. (2026)","A has pH 6 and B has pH 10. Which has more H^+ ions? A. (2026)","MCQ: on a pH scale A is at 5, B at 7, C at 13 and D at 3. They are a weak acid, neutral, a strong base and a strong acid. (2025)","P is a strong acid and Q is a strong base. Where do they lie on the pH scale? P near 0–4 and Q near 12–14. (2025)"],
 "Five solutions A, B, C, D and E have pH 4, 1, 13, 7 and 10.\n(a) Which one is strongly acidic, strongly alkaline, weakly acidic, neutral and weakly alkaline?\n(b) Arrange them in increasing order of H^+ ion concentration. Give the reason.",
 "(a) Strongly acidic: B (pH 1)\nStrongly alkaline: C (pH 13)\nWeakly acidic: A (pH 4)\nNeutral: D (pH 7)\nWeakly alkaline: E (pH 10)\n(b) C < E < D < A < B\nReason: the lower the pH, the higher the H^+ ion concentration.",
 ["strongly acidic: B/B (pH 1)","strongly alkaline: C/C (pH 13)","neutral: D/D (pH 7)","C < E < D < A < B","lower the pH/lower pH/low pH/higher the pH/higher pH"],"The order of H^+ concentration is opposite to the order of pH.")
W(PH,'medium',3,"2025:31/6,31/S C;2024:VI;2023:31/5",
 ["pH paper turns light green in A, blue in B, green in C and red in D. Which solution has the most H^+ ions and which has the most OH^- ions? D and B; e.g. D is HCl and B is NaOH. Mixed in equal proportions they give pH 7. (2025)"],
 "Solution X gives a red colour and solution Y gives a blue colour with universal indicator.\n(a) Which one has the higher hydrogen ion concentration? Why?\n(b) X and Y are mixed in proper amounts and the mixture turns the indicator green. What is the nature of the salt formed? Why?",
 "(a) X. A red colour shows a strong acid with a low pH, so X has more H^+ ions. Blue shows that Y is basic.\n(b) The salt is neutral. Green colour shows pH 7. The acid X and the base Y have neutralised each other completely.",
 ["X","low pH/acid/acidic","neutral","pH 7/green"],"A neutral salt is formed here from a strong acid and a strong base.")
W(PH,'easy',2,"2026:31/4,31/5,VI C;2023:31/2,31/5",
 ["Which type of indicator tells how strong an acid or a base is? Universal indicator. (2026)","List two ways of finding the pH of a solution. pH paper and universal indicator solution. (2023)","How is a universal indicator better than litmus? Litmus only tells acid or base; a universal indicator also tells how strong it is. (2023)"],
 "What is a universal indicator? How does it tell the pH of a solution? Why is it better than litmus?",
 "A universal indicator is a mixture of several indicators.\nIt shows different colours at different concentrations of hydrogen ions. The colour is matched with a colour chart to read the pH.\nLitmus only tells if a solution is acidic or basic. A universal indicator also tells how strong the acid or base is.",
 ["mixture of several indicators/mixture","different colours","strong/strength"],"pH paper is paper soaked in universal indicator.")
W(PH,'medium',2,"2025:31/2",[],
 "The pH of a solution falls from 4 to 2.\n(a) What happens to its hydronium ion concentration?\n(b) How does the colour of the pH paper change?",
 "(a) The hydronium ion concentration increases, because a lower pH means more H3O^+ ions.\n(b) The colour changes from orange to red.",
 ["increases","red"],"A fall in pH always means a rise in H^+ ions.")
W(PH,'easy',1,"2025:31/2",[],
 "A solution has pH 7. Name one compound that you would add to (a) increase its pH and (b) decrease its pH.",
 "(a) A base such as sodium hydroxide, NaOH.\n(b) An acid such as hydrochloric acid, HCl.",
 ["sodium hydroxide/NaOH/base","hydrochloric acid/HCl/acid"],"Bases raise the pH and acids lower it.")
W(PH,'medium',2,"2026:31/2;2025:31/2;2024:31/4,31/5;2023:31/1,31/2,VI",
 ["MCQ: what is the pH of gastric juice? Less than 7. (2026)","MCQ: name the acid made in the stomach and a base that neutralises the excess. HCl and Mg(OH)2. (2024)","What is the remedy for too much acid in the stomach? Take an antacid. (2023)","Name one antacid and say how it gives relief. Milk of magnesia; it neutralises the excess acid. (2023)","Give two examples to show that pH is important in daily life. The stomach needs acid for digestion; tooth decay starts below pH 5.5. (2023)","Name a mild base other than baking soda used as an antacid and give its formula. Magnesium hydroxide, Mg(OH)2. (2024)"],
 "A person has pain and irritation in the stomach due to indigestion.\n(a) What can the pH of the stomach fluid be?\n(b) What are the medicines for this called and how do they work?\n(c) Give the chemical name of milk of magnesia.",
 "(a) The pH is low, about 1 to 3, because too much hydrochloric acid is made.\n(b) They are called antacids. They are mild bases and neutralise the excess acid.\n(c) Magnesium hydroxide, Mg(OH)2.",
 ["1 to 3/low/less than 7/below 7","antacids/antacid","neutralise","magnesium hydroxide/Mg(OH)2"],"Sodium hydrogen carbonate (baking soda) is also used as an antacid.")
W(PH,'medium',3,"2026:31/1;2025:31/1;2024:31/2,31/5;2023:31/1,31/5,31/6",
 ["MCQ: at which pH does tooth enamel start corroding: 7, 5, 10 or 14? 5, because it is below 5.5. (2025)","MCQ: at which pH does tooth decay begin: 5.1, 5.8, 6.5 or 8.0? 5.1. (2024)","MCQ: which salt is present in tooth enamel? Calcium phosphate. (2024)","Why does the pH of the mouth sometimes fall below 5.5? Bacteria break down the sugar and food left in the mouth and make acids. (2023)"],
 "(a) What is tooth enamel made of?\n(b) At what pH does it start to corrode? Why does tooth decay happen?\n(c) How can it be prevented?",
 "(a) Calcium hydroxyapatite, a crystalline form of calcium phosphate.\n(b) It corrodes when the pH of the mouth is below 5.5. Bacteria in the mouth break down sugar and food particles left after eating and produce acids, which attack the enamel.\n(c) Clean the mouth after eating and use a toothpaste. Toothpastes are generally basic and neutralise the excess acid.",
 ["calcium hydroxyapatite/calcium phosphate","5.5","bacteria","acids/acid","toothpaste/basic/brush/clean"],"Enamel is the hardest substance in the body and does not dissolve in water, but acid can corrode it.")
M(PH,'easy',"2025:31/2",[],
 "In which pH range does the human body work?",
 ["6.1 to 6.8","6.5 to 7.3","7.5 to 8.1","7.0 to 7.8"],3,
 "The body works in the narrow pH range of 7.0 to 7.8.\nKey idea: Blood is very slightly basic, so the range starts at neutral.",["The stomach is an exception: its juice is strongly acidic."])
W(PH,'medium',2,"2026:31/2,31/4;2024:31/1,31/S C",
 ["MCQ: when is rainwater called acid rain? When its pH is below 5.6. (2026)","Rainwater from city A has pH 6.1 and from city B has pH 5.3. Which is more acidic, and what happens to a pond that gets the water of city B? City B, because lower pH means more acidic; the pond's pH falls and aquatic life finds it hard to survive. (2024)"],
 "When is rainwater called acid rain? How does it harm the animals living in a river?",
 "Rainwater is called acid rain when its pH is less than 5.6.\nWhen acid rain flows into a river, it lowers the pH of the river water. Aquatic animals can live only in a narrow pH range, so their survival becomes difficult.",
 ["less than 5.6/below 5.6/5.6","lowers the pH/lowers/decreases/falls","survival/survive/die/live"],"Normal rain is also slightly acidic because of dissolved CO2.")
W(PH,'medium',2,"2026:31/1,31/8 C;2025:31/S C;2023:31/1,31/C C",
 ["Why is baking soda rubbed on a bee sting? It is a mild base and neutralises the acid. (2026, 2025, 2023)","Name the acid in an ant sting, give its formula and a way to get relief. Methanoic acid, HCOOH; rub a mild base such as baking soda. (2026)","Give one remedy for a honey-bee or nettle sting. Rub a mild base like baking soda; for nettle, rub a dock leaf. (2023)"],
 "Why do we feel pain and irritation when a honey-bee stings? How does rubbing baking soda give relief?",
 "A bee sting leaves an acid (methanoic acid) in the skin, which causes pain and irritation.\nBaking soda is a mild base. It neutralises the acid and gives relief.",
 ["acid/methanoic acid","mild base/base/basic","neutralises"],"Dock leaves, which often grow near nettles, give relief from a nettle sting.")
W(PH,'easy',3,"2026:31/1,31/2,31/5,VI,31/8 C,VI C;2025:31/6,VI C;2024:31/2,31/S C;2023:31/2,31/4,31/C C",
 ["MCQ: which acid is present in tamarind? Tartaric acid. (2026, 2025, 2024)","MCQ: which acid is present in tomato? Oxalic acid. (2026, 2023)","MCQ: which acid is present in nettle sting? Methanoic acid. (2026, 2024)","MCQ: natural sources of oxalic, lactic and methanoic acid: tomato, curd and ant sting. (2026)","MCQ: which pairs are correct: tamarind – tartaric, tomato – acetic, ant sting – oxalic, nettle sting – methanoic? The first and the last. (2023)"],
 "Name the acid present in each: (a) tamarind (b) tomato (c) curd or sour milk (d) ant sting and nettle sting.",
 "(a) Tartaric acid\n(b) Oxalic acid\n(c) Lactic acid\n(d) Methanoic acid",
 ["tartaric acid","oxalic acid","lactic acid","methanoic acid"],"Two more from the NCERT table: vinegar has acetic acid, and orange and lemon have citric acid.")
W(PH,'medium',2,"2023:31/1,31/5",
 ["MCQ: which substance is added to fresh milk (pH 6) to delay curdling? Baking soda. (2023)"],
 "Fresh milk has a pH of 6.\n(a) Does its pH increase or decrease when it changes into curd? Why?\n(b) Why does a milkman add a little baking soda to fresh milk?",
 "(a) The pH decreases, because lactic acid is formed when milk turns into curd. Curd is more acidic than milk.\n(b) Baking soda is a mild base. It makes the milk slightly alkaline and neutralises the acid as it forms, so the milk takes longer to turn into curd.",
 ["decreases/falls/becomes lower","lactic acid/more acidic/acid","base/alkaline/basic","longer/delay/slow/more time"],"Such milk also takes a longer time to set as curd.")
W(PH,'easy',1,"2025:31/S C",[],
 "Why do farmers treat the soil of their fields with quicklime?",
 "The soil has become too acidic. Quicklime (calcium oxide) is a base and neutralises the excess acid in the soil.",
 ["acidic/acid","base/basic","neutralises"],"Slaked lime and chalk are used for the same purpose.")
M(PH,'medium',"2023:31/1",[],
 "Which row is fully correct?",
 ["Lemon juice – orange – pH 3 – basic","Pure water – yellow – pH 7 – neutral","Milk of magnesia – blue – pH 10 – basic","Gastric juice – red – pH 6 – acidic"],2,
 "The order in each row is solution, colour of pH paper, pH, nature. Milk of magnesia is a base with pH about 10. Lemon juice is acidic, pure water gives green, and gastric juice has a pH near 1.\nKey idea: Check every column, not only the last one.")
W(PH,'easy',2,"2023:31/2",[],
 "Group A: lemon juice, vinegar, colourless aerated drink\nGroup B: tomato juice, coffee, ginger juice\nGroup C: sodium hydroxide, sodium chloride, lime water\nWhich groups have solutions with pH less than 7? Which group has solutions with pH greater than 7?",
 "Less than 7: groups A and B, because their solutions are acidic.\nGreater than 7: group C, because sodium hydroxide and lime water are basic.",
 ["groups A and B/A and B","group C/C"],"Sodium chloride in group C is an exception: it is neutral with pH 7.")
W(PH,'medium',3,"2025:31/2",[],
 "The ash of burnt substance A is dissolved in water to get solution X. The fumes of burnt substance B are passed through water to get solution Y. pH paper turns light blue in X and orange in Y.\n(a) Write the nature and the pH range of X and Y.\n(b) Which one is a metal, A or B? Give the reason.",
 "(a) X is basic, because light blue shows a pH above 7, about 9 to 11.\nY is acidic, because orange shows a pH below 7, about 4 to 6.\n(b) A is the metal, because metals form basic oxides. B is a non-metal, because non-metals form acidic oxides.",
 ["X is basic/basic","9 to 11/above 7/9","Y is acidic/acidic","4 to 6/below 7/4","A is the metal/A is a metal/basic oxide/basic oxides"],"Example: magnesium gives a basic ash and sulphur gives acidic fumes. Different charts give slightly different numbers for orange.")
W(PH,'easy',1,"2024:31/1",[],
 "The pH of tomato juice is 4.6. How will it taste? Give the reason.",
 "It will taste slightly sour. A pH below 7 shows that it is acidic, and acids are sour.",
 ["sour","acidic/acid"],"The acid in tomato is oxalic acid.")
W(PH,'medium',3,"2023:VI C",[],
 "Three test tubes have colourless solutions of sulphuric acid, sodium hydroxide and sodium sulphate.\n(a) How will you identify them with pH paper?\n(b) Which two give a neutral salt solution when mixed in proper amounts? Write the equation.",
 "(a) Put a drop of each on pH paper.\nSulphuric acid turns it red (pH near 0–1).\nSodium hydroxide turns it dark blue or violet (pH near 14).\nSodium sulphate turns it green (pH 7).\n(b) Sulphuric acid and sodium hydroxide.\n2NaOH + H2SO4 → Na2SO4 + 2H2O",
 ["red","blue/violet","green","2NaOH + H2SO4/2NaOH"],"Sodium sulphate is a neutral salt, so its solution does not affect litmus.")
M(PH,'hard',"2023:31/6",[],
 "Solutions A, B, C and D have pH 2, 7, 8 and 12. Which will give hydrogen gas with zinc?",
 ["A only","B and C","D only","A and D"],3,
 "A is a strong acid and D is a strong base. Zinc gives hydrogen with both: with an acid it forms a zinc salt, with a strong base it forms a zincate.\nKey idea: Zinc reacts with acids and also with strong bases.",["Do not stop at the acid. Zinc also reacts with sodium hydroxide."])
# ---------- 2.4
W(SA,'hard',3,"2024:VI C;2023:31/4",
 ["The same question with NH4Y as ammonium sulphate and ZCO3 as calcium carbonate: pH of NaCl is 7; the ammonium salt solution is acidic, so the indicator turns orange-red; blue litmus does not change. (2024)"],
 "Answer with reasons:\n(a) What is the pH of sodium chloride solution?\n(b) What colour does universal indicator give in ammonium nitrate solution?\n(c) What happens to blue litmus solution when potassium carbonate is added?",
 "(a) pH 7. Sodium chloride is a salt of a strong acid (HCl) and a strong base (NaOH), so it is neutral.\n(b) Orange to red. Ammonium nitrate is a salt of a strong acid (HNO3) and a weak base (NH4OH), so its solution is acidic.\n(c) No change; it stays blue. Potassium carbonate is a salt of a weak acid (H2CO3) and a strong base (KOH), so it is basic.",
 ["pH 7/7","neutral","acidic","no change/stays blue","basic"],"The stronger parent decides: strong acid → acidic salt, strong base → basic salt.")
M(SA,'medium',"2024:31/4;2023:31/6,VI",
 ["MCQ: ammonium chloride solution turns universal indicator paper pink. It is an acidic salt of a strong acid and a weak base with pH less than 7. (2023)","MCQ: which salt solution has pH less than 7: sodium chloride, potassium sulphate, sodium carbonate or ammonium chloride? Ammonium chloride. (2023)"],
 "A salt solution turns blue litmus red. The salt can be formed from which pair?",
 ["HNO3 and NaOH","H2SO4 and KOH","HCl and NH4OH","CH3COOH and NaOH"],2,
 "HCl is a strong acid and NH4OH is a weak base, so NH4Cl is an acidic salt with pH less than 7.\nKey idea: Find the pair with a strong acid and a weak base.",["CH3COOH and NaOH give a basic salt."])
M(SA,'medium',"2026:31/5,VI,31/8 C;2024:VI;2023:31/2,VI C",
 ["MCQ: a salt solution has pH 9. It is formed from a weak acid and a strong base. (2024)","MCQ: which salt solution has pH more than 7: NH4Cl, NaCl, Na2CO3 or NaNO3? Na2CO3. (2023)","MCQ: choose the correct match of salt, acid, base and nature. Sodium carbonate, H2CO3, NaOH, basic. (2023)","Define a basic salt with an example. A salt of a weak acid and a strong base, with pH more than 7, e.g. Na2CO3. (2026)","Assertion–Reason: sodium acetate is a basic salt because it is a salt of a weak acid and a strong base. Both true, and R explains A. (2026)"],
 "Which row gives the correct nature of the salt?",
 ["NaCl from HCl and NaOH – basic","CH3COONa from CH3COOH and NaOH – basic","Na2CO3 from H2CO3 and NaOH – neutral","Na2SO4 from H2SO4 and NaOH – acidic"],1,
 "Acetic acid is weak and sodium hydroxide is strong, so sodium acetate is basic. NaCl and Na2SO4 are neutral, and Na2CO3 is basic.\nKey idea: Compare the strength of the parent acid and the parent base.")
W(SA,'easy',2,"2025:31/4,31/6,VI,VI C;2024:31/2,31/5;2023:31/4",
 ["MCQ: what is the pH of sodium chloride in distilled water? 7. (2024)","MCQ: what is the nature of potassium nitrate solution? Neutral. (2025)","Assertion–Reason: sodium sulphate is a neutral salt because it is formed by a strong acid and a strong base. Both true, and R explains A. (2025)","Assertion–Reason: NaCl and KCl are neutral salts; their pH is 7. Both true, and R explains A. (2025)","Name the salt from KOH and H2SO4 and give the pH of its solution. Potassium sulphate, pH 7. (2024)","Name the salt from H2SO4 and NaOH and give its pH. Sodium sulphate, pH 7. (2023)"],
 "Name the acid and the base from which common salt is formed. Is common salt acidic, basic or neutral? Give the reason and its pH.",
 "Acid: hydrochloric acid, HCl. Base: sodium hydroxide, NaOH.\nCommon salt is neutral, because it is a salt of a strong acid and a strong base. Its solution has pH 7.",
 ["hydrochloric acid/HCl","sodium hydroxide/NaOH","neutral","strong acid and a strong base/strong acid","7"],"Strong acid + strong base always gives a neutral salt.")
W(SA,'medium',3,"2024:31/3,31/S C",
 ["Give the parent acid and base of (i) sodium chloride and (ii) ammonium sulphate, and the nature of each salt. (i) HCl and NaOH, neutral; (ii) H2SO4 and NH4OH, acidic. (2024)"],
 "Write the name and formula of (a) an acidic salt and (b) a basic salt. Name the parent acid and parent base of each.",
 "(a) Acidic salt: ammonium chloride, NH4Cl. Parent acid: hydrochloric acid, HCl. Parent base: ammonium hydroxide, NH4OH.\n(b) Basic salt: sodium carbonate, Na2CO3. Parent acid: carbonic acid, H2CO3. Parent base: sodium hydroxide, NaOH.",
 ["ammonium chloride/NH4Cl","hydrochloric acid/HCl","sodium carbonate/Na2CO3","carbonic acid/H2CO3","sodium hydroxide/NaOH"],"Ammonium sulphate and sodium acetate are also correct examples.")
M(SA,'medium',"2025:31/6",[],
 "A is potassium nitrate, B is ammonium chloride and C is sodium carbonate, all in water. What is the increasing order of pH?",
 ["B < A < C","A < B < C","B < C < A","C < A < B"],0,
 "B is an acidic salt (pH below 7), A is neutral (pH 7) and C is a basic salt (pH above 7).\nKey idea: Find the nature of each salt first, then arrange.",["Increasing pH means decreasing acidity."])
M(SA,'medium',"2023:31/6",[],
 "Phenolphthalein turns pink in salt solution X and does not change in salt solution Y. What can X and Y be?",
 ["X = Na2SO4, Y = NaHCO3","X = NH4Cl, Y = Na2SO4","X = NaNO3, Y = Na2SO4","X = Na2CO3, Y = NH4Cl"],3,
 "Phenolphthalein turns pink only in a basic solution. Na2CO3 is a basic salt and NH4Cl is an acidic salt.\nKey idea: X must be a basic salt.")
W(SA,'easy',2,"2025:31/3;2024:31/2",
 ["MCQ: which group is a family of salts: NaCl, Na2SO4, CaSO4; or K2SO4, Na2SO4, CaSO4; or NaNO3, CaCO3, Na2CO3; or MgSO4, CuSO4, MgCl2? K2SO4, Na2SO4, CaSO4, because all are sulphates. (2025)"],
 "What is meant by a family of salts? Show that sodium chloride and washing soda belong to the same family. Name the cation and the anion in calcium sulphate.",
 "Salts that have the same positive ion or the same negative ion belong to one family.\nSodium chloride (NaCl) and washing soda (Na2CO3·10H2O) both have the sodium ion, Na^+, so both belong to the family of sodium salts.\nCalcium sulphate: cation Ca^2+, anion SO4^2-.",
 ["same positive ion or the same negative ion/same","sodium ion/Na^+/sodium salts","Ca^2+/Ca2+","SO4^2-"],"NaCl and KCl belong to the family of chloride salts.")
W(SA,'medium',3,"2026:31/1,31/2,31/3,31/4,31/8 C;2025:31/1,31/3,31/4,VI,31/S C,VI C;2024:31/3,31/5,VI,31/S C;2023:31/4,VI",
 ["MCQ: what is formed when electric current is passed through brine? NaOH. (2026)","Electricity is passed through a solution of common salt. Gas Y burns with a pop sound, gas X disinfects water and Z is also formed. What does a solution of Z do to red litmus? Y is H2, X is Cl2 and Z is NaOH, which turns red litmus blue. (2026)","What happens when electric current is passed through brine? Name the products and the place where each is formed. (2025)","Caustic soda is made by electrolysis of a solution of X. Gas Y forms at the cathode and gas Z at the anode. Z gives B with dry slaked lime. Name X, Y, Z and B. Sodium chloride, hydrogen, chlorine and bleaching powder. (2023)","MCQ: carbon dioxide is a product of respiration. Which gas is a product of the chlor-alkali process? Chlorine (hydrogen is the other gas). (2023)"],
 "What is the chlor-alkali process? Write the equation. Name the products and where each one is formed.",
 "When electricity is passed through an aqueous solution of sodium chloride (brine), it decomposes to form sodium hydroxide. This is the chlor-alkali process.\n2NaCl + 2H2O → 2NaOH + Cl2 + H2\nChlorine gas is formed at the anode.\nHydrogen gas is formed at the cathode.\nSodium hydroxide solution is formed near the cathode.",
 ["electricity/electric current","2NaOH + Cl2 + H2/2NaOH","chlorine gas is formed at the anode/chlorine anode","hydrogen gas is formed at the cathode/hydrogen cathode","sodium hydroxide"],"The name comes from the products: chlor for chlorine, alkali for sodium hydroxide.")
W(SA,'easy',3,"2025:31/1,31/5,VI;2024:31/5,VI,31/S C",
 ["MCQ: the chlorine from the electrolysis of brine is used to make what? Disinfectants. (2025)","List two uses of any one product of the electrolysis of brine. (2025)","List two uses each of the two gases formed. (2024)"],
 "Write two uses of each product of the chlor-alkali process.",
 "Chlorine: water treatment, making PVC, disinfectants and bleaching powder.\nHydrogen: fuel, margarine, making ammonia for fertilisers.\nSodium hydroxide: making soaps and detergents, paper making, degreasing metals.",
 ["water treatment/PVC/disinfectants/bleaching powder/swimming pools","fuel/margarine/ammonia/fertilisers","soaps/paper/detergents/degreasing"],"Hydrogen and chlorine together are also used to make hydrochloric acid.")
W(SA,'medium',3,"2026:31/1,31/2,31/4,VI,31/7 C;2025:31/3,31/S C;2024:31/3,31/S C;2023:31/4,31/C C",
 ["MCQ: how is bleaching powder prepared? By the reaction of chlorine with slaked lime. (2024)","The gas from the anode in the electrolysis of brine is passed over dry slaked lime. Name the gas and the compound, and give the equation. Chlorine; bleaching powder. (2026, 2025, 2024, 2023)","Write one use of bleaching powder other than disinfecting water. Bleaching cotton and linen in the textile industry. (2026)","X bleaches washed clothes in a laundry and makes drinking water free from germs. Name it, write its formula and its preparation. Bleaching powder, CaOCl2; chlorine is passed over dry slaked lime. (2025)"],
 "Write the formula of bleaching powder. How is it prepared? Give the equation and three uses.",
 "Formula: CaOCl2\nIt is prepared by the action of chlorine gas on dry slaked lime.\nCa(OH)2 + Cl2 → CaOCl2 + H2O\nUses:\n(1) Bleaching cotton and linen in the textile industry and wood pulp in paper factories.\n(2) Oxidising agent in many chemical industries.\n(3) Making drinking water free from germs.",
 ["CaOCl2","chlorine","slaked lime/Ca(OH)2","bleaching cotton/textile/wood pulp","oxidising agent/oxidising","drinking water/germs"],"Do not mix it up with baking soda or washing soda: bleaching powder is a calcium compound.")
W(SA,'medium',3,"2026:31/1,31/2,31/3,31/4,31/5,31/8 C;2025:31/3,31/S C;2024:31/5,31/S C",
 ["MCQ: NaCl + NH3 + H2O + CO2 → A + NH4Cl. What is A? Sodium hydrogen carbonate. (2024)","MCQ: which compound forms when carbon dioxide is passed through ammoniacal brine? NaHCO3. (2026)","What happens when CO2 is passed through ammoniacal sodium chloride solution? Sodium hydrogen carbonate and ammonium chloride are formed. (2026)"],
 "Name the sodium compound added for faster cooking and write its formula. How is it prepared from common salt? Give the equation.",
 "Baking soda, i.e. sodium hydrogen carbonate, NaHCO3.\nIt is made from sodium chloride: carbon dioxide and ammonia are passed into brine.\nNaCl + H2O + CO2 + NH3 → NH4Cl + NaHCO3",
 ["sodium hydrogen carbonate/baking soda","NaHCO3","ammonia/NH3","NH4Cl + NaHCO3/NH4Cl"],"Ammonium chloride is the other product. Do not leave it out of the equation.")
W(SA,'medium',3,"2026:31/2,31/5;2025:31/3,31/5,31/6;2024:31/5,31/S C;2023:31/1",
 ["MCQ: baking powder is a mixture of what? Sodium hydrogen carbonate and tartaric acid. (2026)","MCQ: baking soda and tartaric acid are heated or mixed in water. Which product makes bread and cakes soft and spongy? Carbon dioxide. (2025)","The acid X in tamarind mixed with Y gives Z, which makes cakes spongy. Y is made from common salt. Name X, Y and Z. Tartaric acid, baking soda (NaHCO3) and baking powder. (2024)","Why is baking powder better than baking soda for cakes? Its tartaric acid neutralises the sodium carbonate formed on heating, so the cake is not bitter. (2025)"],
 "(a) How is baking powder different from baking soda?\n(b) How does baking powder make a cake soft and spongy? Give the equation.\n(c) Why is it better than baking soda alone for a cake?",
 "(a) Baking soda is only sodium hydrogen carbonate, NaHCO3. Baking powder is a mixture of baking soda and a mild edible acid such as tartaric acid.\n(b) When it is heated or mixed in water, carbon dioxide is given out. The gas makes the cake rise and become soft and spongy.\nNaHCO3 + H^+ → CO2 + H2O + sodium salt of acid\n(c) The tartaric acid neutralises the sodium carbonate formed on heating baking soda, so the cake does not taste bitter.",
 ["mild edible acid/tartaric acid","carbon dioxide/CO2","soft and spongy/spongy/rise","bitter/sodium carbonate"],"Sodium carbonate is basic, so it is bitter.")
W(SA,'easy',2,"2025:31/1;2023:31/1",
 ["A is a mild, non-corrosive basic salt used for faster cooking. On strong heating it gives B, which removes permanent hardness of water. Identify A and B. A is NaHCO3 and B is sodium carbonate, Na2CO3. (2025)"],
 "Write the balanced equation for the reaction when sodium hydrogen carbonate is heated during cooking. Name the gas given out.",
 "2NaHCO3 → Na2CO3 + H2O + CO2 (on heating)\nThe gas is carbon dioxide.",
 ["2NaHCO3","Na2CO3 + H2O + CO2/Na2CO3","carbon dioxide/CO2"],"Write the coefficient 2 in front of NaHCO3, or the equation is not balanced.")
W(SA,'easy',3,"2026:31/4,31/5,31/7 C,VI C;2025:31/6,31/S C",
 ["MCQ: which chemical is used in soda-acid fire extinguishers? Sodium hydrogen carbonate. (2026)","MCQ: which compound is used both as an antacid and in a fire extinguisher? Sodium hydrogen carbonate. (2026)","X is used in baking and gives with dilute HCl a gas Y used in one type of fire extinguisher. Name them and give the equation. X is NaHCO3 and Y is CO2; NaHCO3 + HCl → NaCl + H2O + CO2. (2026)","Why is baking soda an ingredient of antacids? It is alkaline and neutralises excess acid in the stomach. (2026, 2025)"],
 "Which property of baking soda makes it useful (a) as an antacid, (b) in baking powder and (c) in soda-acid fire extinguishers?",
 "(a) It is a mild, non-corrosive basic salt, so it neutralises the excess acid in the stomach.\n(b) It reacts with a mild edible acid and gives carbon dioxide, which makes the dough rise.\n(c) It reacts with the acid in the extinguisher and gives carbon dioxide, which puts out the fire.",
 ["basic/base/alkaline","neutralises","carbon dioxide/CO2"],"The equation NaHCO3 + HCl → NaCl + H2O + CO2 fits all these uses.")
W(SA,'medium',3,"2026:31/4;2025:31/5;2024:31/S C;2023:31/5",
 ["Compound A is used in soda-acid fire extinguishers and gives B on heating. B removes permanent hardness of water. A is NaHCO3 and B is sodium carbonate, Na2CO3. (2026)","A compound made from baking soda is used in glass, soap and paper industries. Identify it and say if it is acidic, basic or neutral. Washing soda; basic, as it is a salt of a weak acid and a strong base. (2024)","A basic salt X is made by heating baking soda and then crystallising. Identify X and give two industrial uses. Washing soda; glass and paper industries. (2023)"],
 "Write the formula of washing soda. How is it obtained from baking soda? Give two uses.",
 "Formula: Na2CO3·10H2O\nBaking soda is heated to get sodium carbonate, which is then recrystallised from water.\n2NaHCO3 → Na2CO3 + H2O + CO2 (on heating)\nNa2CO3 + 10H2O → Na2CO3·10H2O\nUses: in glass, soap and paper industries; for removing permanent hardness of water.",
 ["Na2CO3·10H2O/Na2CO3 10H2O","2NaHCO3","recrystallised/crystallised/crystallisation","glass/soap/paper","hardness of water/hardness/cleaning"],"Also used to make borax and as a cleaning agent at home.")
W(SA,'hard',5,"2026:31/4;2025:31/4;2024:31/5;2023:31/1",
 ["X is used in glass, soap and paper industries and gives a salt, water and carbon dioxide with ethanoic acid. Identify X, show how it is made from brine and give its number of water molecules. Na2CO3·10H2O; ten. (2023)","Write the balanced equations for the preparation of sodium carbonate. (2026)"],
 "How is washing soda prepared from sodium chloride? Give the equations. Write four uses of washing soda.",
 "(1) Carbon dioxide and ammonia are passed into brine:\nNaCl + H2O + CO2 + NH3 → NH4Cl + NaHCO3\n(2) Sodium hydrogen carbonate is heated:\n2NaHCO3 → Na2CO3 + H2O + CO2\n(3) Sodium carbonate is recrystallised from water:\nNa2CO3 + 10H2O → Na2CO3·10H2O\nUses: (i) glass, soap and paper industries (ii) making sodium compounds such as borax (iii) cleaning agent at home (iv) removing permanent hardness of water.",
 ["NH4Cl + NaHCO3/NaHCO3","2NaHCO3","10H2O","glass/soap/paper","borax","cleaning","hardness"],"Common salt → baking soda → sodium carbonate → washing soda.")
M(SA,'easy',"2025:31/6;2024:31/3,VI C;2023:31/1,VI",
 ["MCQ: which formula is washing soda? Na2CO3·10H2O. (2025, 2023)"],
 "Which compound is used in the glass, soap and paper industries?",
 ["NaHCO3","CaOCl2","Na2CO3·10H2O","NaCl"],2,
 "Washing soda, Na2CO3·10H2O, is used in the glass, soap and paper industries.\nKey idea: It is sodium carbonate with ten water molecules.",["NaHCO3 is baking soda, not washing soda."])
W(SA,'easy',1,"2026:31/2,31/7 C;2023:31/4",
 ["MCQ: which compound removes permanent hardness of water: bleaching powder, washing soda, baking soda or caustic soda? Washing soda. (2026)"],
 "Name the sodium compound used to remove permanent hardness of water. Write its formula.",
 "Washing soda (sodium carbonate decahydrate), Na2CO3·10H2O.",
 ["washing soda/sodium carbonate","Na2CO3·10H2O/Na2CO3"],"Baking soda (NaHCO3) is not used for this.")
W(SA,'medium',1,"2025:31/S C",[],
 "Crystals of washing soda change to a white powder when they are left open in air. Why?",
 "The crystals lose their water of crystallisation to the air, so they become a white powder.",
 ["lose/loses/lost/removed","water of crystallisation"],"Na2CO3·10H2O slowly becomes Na2CO3·H2O in dry air.")
W(SA,'easy',3,"2026:31/1,31/3,31/4,31/5,31/7 C;2024:31/1,31/4,31/5,VI C;2023:31/1,31/6",
 ["X is made from gypsum and becomes hard when mixed with water. Identify X and write its formula. Plaster of Paris, CaSO4·½H2O. (2024, 2023)","At what temperature is gypsum heated to get Plaster of Paris? 373 K. (2026)","Give the common name and the chemical name of CaSO4·½H2O and the equation for its reaction with water. Plaster of Paris, calcium sulphate hemihydrate; CaSO4·½H2O + 1½H2O → CaSO4·2H2O. (2024)"],
 "Write the chemical name and formula of Plaster of Paris. How is it prepared? Give the equation and two uses.",
 "Calcium sulphate hemihydrate, CaSO4·½H2O.\nIt is prepared by heating gypsum at 373 K.\nCaSO4·2H2O → CaSO4·½H2O + 1½H2O\nUses: (1) doctors use it as plaster to support fractured bones (2) making toys, decorative materials and smooth surfaces.",
 ["calcium sulphate hemihydrate/hemihydrate","CaSO4·½H2O/CaSO4","gypsum","373","fractured bones/bones","toys/decoration/decorative/smooth"],"The half water molecule means that two CaSO4 units share one molecule of water.")
W(SA,'medium',2,"2025:31/S C;2024:VI;2023:31/5",[],
 "A compound X loses water at 373 K and becomes Y. Doctors use Y to support fractured bones.\n(a) Identify X and Y.\n(b) How can X be obtained again from Y?",
 "(a) X is gypsum, CaSO4·2H2O. Y is Plaster of Paris, CaSO4·½H2O.\n(b) Mix Y with water. It sets into a hard solid mass of gypsum.\nCaSO4·½H2O + 1½H2O → CaSO4·2H2O",
 ["gypsum","Plaster of Paris","mix with water/water"],"This change is why a wet plaster becomes hard on the limb.")
W(SA,'easy',1,"2025:31/S C;2024:VI C",
 ["Why should Plaster of Paris be kept in a moisture-proof container? It takes up moisture and sets into hard gypsum. (2025, 2024)"],
 "What happens if Plaster of Paris is stored in a container that is not moisture-proof? Give the reason.",
 "It absorbs moisture from the air and changes into gypsum, a hard solid mass. Then it cannot be used as plaster.",
 ["moisture/water","gypsum","hard"],"CaSO4·½H2O + 1½H2O → CaSO4·2H2O")
M(SA,'easy',"2024:31/S C",[],
 "What is the chemical formula of gypsum?",
 ["CaSO4·2H2O","CaSO4·½H2O","CaSO4·H2O","CaSO4·5H2O"],0,
 "Gypsum is calcium sulphate dihydrate, with two water molecules in one formula unit.\nKey idea: Gypsum has four times as much water as Plaster of Paris.",["CaSO4·½H2O is Plaster of Paris."])
W(SA,'easy',2,"2026:31/5,VI,31/7 C;2025:31/1,31/S C;2024:31/5;2023:31/1,31/C C",
 ["Give the name and formula of a blue compound with water of crystallisation. Copper sulphate pentahydrate, CuSO4·5H2O. (2023)","How many water molecules are present in washing soda? Ten. (2023)","Write the formula of the crystals of copper sulphate and of sodium carbonate. CuSO4·5H2O and Na2CO3·10H2O. (2025, 2024)"],
 "Define water of crystallisation. Give two examples of salts that have it.",
 "The fixed number of water molecules present in one formula unit of a salt is called water of crystallisation.\nExamples: copper sulphate, CuSO4·5H2O; washing soda, Na2CO3·10H2O; gypsum, CaSO4·2H2O.",
 ["fixed number of water molecules/fixed number/number of water molecules","one formula unit/formula unit","CuSO4·5H2O/Na2CO3·10H2O/CaSO4·2H2O/copper sulphate/washing soda/gypsum"],"The crystals look dry, but the water is a part of the crystal.")
W(SA,'easy',2,"2026:31/3,VI;2023:31/1,31/5",
 ["Write the equation for heating blue copper sulphate crystals. CuSO4·5H2O → CuSO4 + 5H2O. (2023)"],
 "Why do blue crystals of copper sulphate turn white on heating? Write the equation.",
 "On heating, the crystals lose their water of crystallisation. The salt without water is white.\nCuSO4·5H2O (blue) → CuSO4 (white) + 5H2O",
 ["lose/loses/lost/removed","water of crystallisation","CuSO4·5H2O/5H2O"],"Add a few drops of water and the blue colour comes back.")
M(SA,'medium',"2025:31/1,VI C;2024:31/1,31/S C",
 ["MCQ: which salt has seven molecules of water of crystallisation? FeSO4. (2025)","MCQ: which has the fewest water molecules: washing soda, gypsum, ferrous sulphate or copper sulphate? Gypsum, with 2. (2024)"],
 "Which salt has the maximum number of water molecules in one formula unit of its crystals?",
 ["FeSO4","Na2CO3","CuSO4","CaSO4"],1,
 "The crystals are Na2CO3·10H2O, FeSO4·7H2O, CuSO4·5H2O and CaSO4·2H2O (gypsum).\nKey idea: Recall the numbers 10, 7, 5 and 2.")
M(SA,'medium',"2026:31/8 C;2025:31/5,31/6",
 ["MCQ: which of these do not have water of crystallisation: bleaching powder, baking soda, gypsum, washing soda? Bleaching powder and baking soda. (2026)","MCQ: what is common to crystals of washing soda, copper sulphate, gypsum and ferrous sulphate? All have a fixed number of water molecules in one formula unit. (2025)"],
 "In which two of these is water of crystallisation present?\n(i) Bleaching powder (ii) Plaster of Paris (iii) Washing soda (iv) Baking soda",
 ["(i) and (iii)","(ii) and (iv)","(i) and (iv)","(ii) and (iii)"],3,
 "Plaster of Paris is CaSO4·½H2O and washing soda is Na2CO3·10H2O. Bleaching powder (CaOCl2) and baking soda (NaHCO3) have no water of crystallisation.\nKey idea: Write the four formulae and look for ·H2O.",["The H in NaHCO3 is not water."])
W(CH,'easy',1,"2023:31/C C",[],
 "Name a gas whose solution in water is basic. Write the name and formula of the solution.",
 "Ammonia gas, NH3. Its solution in water is ammonium hydroxide, NH4OH.",
 ["ammonia/NH3","ammonium hydroxide/NH4OH"],"Most gases of this kind in Class 10, such as CO2, SO2 and HCl, give acidic solutions.")
P=S.build()
