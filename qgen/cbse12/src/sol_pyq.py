# CBSE 12 Solutions: PYQs from the official CBSE papers 2023-2026 (main, compartment, visually impaired). The 2022 papers (Term 2) had no Solutions.
from pqlib import Chap
CO,HE,RA,ID,CP,OS,VH=T=['Concentration of Solutions',"Solubility and Henry's Law","Raoult's Law and Vapour Pressure",'Ideal and Non-ideal Solutions, Azeotropes','Boiling Point and Freezing Point','Osmosis and Osmotic Pressure',"van't Hoff Factor"]
S=Chap('c12-1',T); W,M=S.W,S.M
W(ID,'easy',2,"2026:56/5,56/7 C,VI;2025:56/4,VI;2024:56/1,56/3,56/4;2023:56/1,56/2,VI C",
 ["Define an ideal solution. (2025, 2024)","Write two characteristics of an ideal solution. (2026, 2025)","Assertion–Reason: ΔmixH is zero for an ideal solution because A–B forces are stronger than A–A and B–B. A is true, R is false: the forces are nearly equal. (2023)","Assertion–Reason: ΔmixH and ΔmixV are zero for non-ideal solutions. A is false. (2024)","Assertion–Reason: the volume of an ideal solution equals the sum of the volumes of its components, because solute–solvent forces are weaker than the others. A is true (ΔmixV = 0), R is false: the forces are nearly equal. (2026)"],
 "Write two differences between ideal and non-ideal solutions.",
 "Any two:\n(1) An ideal solution obeys Raoult's law at all concentrations; a non-ideal solution does not.\n(2) Ideal: ΔmixH = 0. Non-ideal: ΔmixH is not zero.\n(3) Ideal: ΔmixV = 0. Non-ideal: ΔmixV is not zero.\n(4) Ideal: A–B forces are nearly equal to A–A and B–B forces. Non-ideal: A–B forces are stronger or weaker.",
 ["obeys Raoult's law","ΔmixH = 0/mixH/enthalpy of mixing/heat","ΔmixV = 0/mixV/volume of mixing/volume"],"Benzene + toluene and n-hexane + n-heptane are nearly ideal.")
W(ID,'medium',2,"2026:56/1,VI C;2025:56/1,56/7,VI C;2024:56/S C;2023:56/4",
 ["Why can pure ethanol not be obtained by fractional distillation of an ethanol–water mixture? It forms an azeotrope at about 95% ethanol by volume. (2024)","Assertion–Reason: components of an azeotrope cannot be separated by fractional distillation because liquid and vapour have the same composition. Both true, and R explains A. (2026)","Assertion–Reason: components of azeotropes are easily separated by fractional distillation; liquid and vapour have the same composition. A is false, R is true. (2026)","Assertion–Reason: azeotropes cannot be separated by fractional distillation; large positive deviation gives a minimum boiling azeotrope. Both true, but R does not explain A. (2026)"],
 "(a) What is an azeotrope? What type of azeotrope is formed by negative deviation from Raoult's law? Give an example.\n(b) Why can an azeotrope not be separated by fractional distillation?",
 "(a) An azeotrope is a binary mixture that has the same composition in the liquid and vapour phases and boils at a constant temperature. Large negative deviation gives a maximum boiling azeotrope, e.g. 68% nitric acid + 32% water by mass.\n(b) The vapour has the same composition as the liquid, so distilling it does not change the composition.",
 ["same composition in liquid and vapour","constant temperature","maximum boiling"],"Positive deviation → minimum boiling azeotrope (ethanol + water).")
W(OS,'easy',2,"2026:56/2,VI;2025:56/6,VI C;2024:56/1;2023:56/1,56/3",
 ["MCQ: which colligative property is used to find the molar mass of proteins or polymers? Osmotic pressure. (2026, 2025, 2023)","Define colligative property. Which one is preferred for the molar mass of macromolecules? (2024)","Why is osmotic pressure better than other colligative properties for this? (2026)"],
 "Why is osmotic pressure preferred over other colligative properties for finding the molar mass of proteins and polymers?",
 "Any two:\n(1) It is measured at room temperature, and proteins are not stable at high temperature.\n(2) Its value is large enough to measure even for very dilute solutions, while ΔT_b and ΔT_f are too small.\n(3) It uses molarity instead of molality.",
 ["room temperature","large even in dilute solution/large/measurable"],"Macromolecules dissolve poorly, so their solutions are always dilute.")
W(HE,'easy',2,"2026:VI C;2025:56/6,56/7,VI;2024:56/4;2023:56/1,56/2,56/3",
 ["MCQ: the solubility of a gas in a liquid decreases when which quantity increases? Temperature. (2025, 2023)","Assertion–Reason: aquatic species are more comfortable in cold water because the solubility of oxygen falls with temperature. Both true, and R explains A. (2025)"],
 "Why are aquatic species more comfortable in cold water than in warm water?",
 "Dissolving a gas in water gives out heat, so the solubility of a gas decreases as temperature rises. Cold water therefore holds more dissolved oxygen than warm water.",
 ["solubility decreases with temperature/solubility","more oxygen in cold water/more dissolved oxygen/oxygen"],"In K_H terms: K_H of oxygen increases with temperature, so its solubility falls.")
W(CP,'medium',3,"2026:56/5,56/7 C;2024:56/4",
 ["Freezing point of 2 g Na2SO4 (M = 142) in 50 g water: ΔT_f = 1.57 K, so –1.57 °C. (2026 Compartment)","Mass of CaCl2 (M = 111) that lowers the freezing point of 500 g water by 2 K: about 19.9 g. (2024)"],
 "Calculate the freezing point of a solution of 10.5 g of MgBr2 in 250 g of water, assuming complete dissociation.\n(Molar mass of MgBr2 = 184 g mol^-1, K_f for water = 1.86 K kg mol^-1)",
 "MgBr2 → Mg^2+ + 2Br^-, so i = 3\nMolality = (10.5/184) ÷ 0.250 = 0.228 mol kg^-1\nΔT_f = i K_f m = 3 × 1.86 × 0.228 = 1.27 K\nFreezing point = 0 – 1.27 = –1.27 °C (271.88 K)",
 ["i = 3","ΔT_f = i K_f m/ΔT = i Kf m/3 × 1.86/1.27","-1.27/271.88/271.73"],"Count the ions first: forgetting i = 3 is the usual mistake.")
W(CP,'medium',3,"2025:56/5,VI;2024:56/S C,VI;2023:56/5,VI C",
 ["6 g MgSO4 in 200 g water: i = 2, ΔT_b = 0.26 K, boiling point 100.26 °C. (2025)","3 g CaCl2 (M = 111) in 260 g water: i = 3, ΔT_b = 0.16 K. (2025)","10 g MgCl2 (M = 95) in 200 g water, K_b = 0.512: i = 3, ΔT_b = 0.81 K. (2023)","2 g MgSO4 in 100 g water: ΔT_b = 0.17 K. (2024 Compartment)"],
 "Calculate the boiling point of a solution of 4 g of MgSO4 in 100 g of water, assuming complete dissociation.\n(Molar mass = 120 g mol^-1, K_b for water = 0.52 K kg mol^-1)",
 "MgSO4 → Mg^2+ + SO4^2-, so i = 2\nMolality = (4/120) ÷ 0.100 = 0.333 mol kg^-1\nΔT_b = i K_b m = 2 × 0.52 × 0.333 = 0.35 K\nBoiling point = 100 + 0.35 = 100.35 °C (373.5 K)",
 ["i = 2","0.35/0.346/0.347","100.35/373.5/373.35/100.346"],"If the question asks only for the elevation, stop at ΔT_b.")
W(VH,'medium',2,"2026:VI C;2025:56/2;2024:56/1;2023:56/1,56/5",
 ["Why is the boiling point of 1 M NaCl higher than that of 1 M glucose? (2023)","Why are equimolar solutions of NaCl and glucose not isotonic? (2024)","Which has the higher osmotic pressure: 1 M KCl or 1 M urea (2025), 1 M KCl or 1 M glucose (2026)? KCl each time."],
 "The elevation of boiling point of 1 M KCl solution is nearly double that of 1 M sugar solution. Give the reason.",
 "KCl is an electrolyte and dissociates into K^+ and Cl^- ions, so i is nearly 2. Sugar does not dissociate, so i = 1. A colligative property depends on the number of particles, and KCl gives nearly twice as many.",
 ["dissociates/dissociation/ions","i = 2/twice/two/double","number of particles/particles"],"The same reason works for osmotic pressure and freezing point.")
W(ID,'medium',3,"2026:56/1;2025:56/6,56/7;2024:56/3,56/5;2023:56/3,56/4,VI C",
 ["MCQ: what does a solution of acetone in ethanol show? Positive deviation. (2025)","What is meant by positive deviation from Raoult's law? Give an example and the type of azeotrope. (2025)","What happens to the boiling point on mixing ethanol and acetone? It decreases. (2026)"],
 "What type of deviation from Raoult's law is shown by a mixture of ethanol and acetone? Give the reason. What type of azeotrope is formed by this deviation?",
 "Positive deviation: the vapour pressure is higher than Raoult's law predicts.\nReason: pure ethanol is hydrogen bonded. Acetone molecules come in between and break some of these hydrogen bonds, so ethanol–acetone forces are weaker than the forces in the pure liquids.\nLarge positive deviation gives a minimum boiling azeotrope.",
 ["positive","weaker / breaks hydrogen bonds/breaks/break","minimum boiling"],"Weaker A–B forces → molecules escape easily → higher vapour pressure.")
W(ID,'medium',3,"2026:56/1,56/5;2025:56/4,56/7;2024:56/1,56/2,56/S C,VI C;2023:VI",
 ["MCQ: which pair forms a maximum boiling azeotrope? Chloroform and acetone. (2024)","Give one example of a liquid pair with negative deviation, with the reason. (2025)","Assertion–Reason: chloroform and acetone show negative deviation because A–A and B–B forces are weaker than A–B forces. Both true, and R explains A. (2024)","MCQ: 10 mL of acetone + 50 mL of chloroform gives less than 60 mL. (2024)","What happens to the boiling point on mixing? It increases. (2026)"],
 "What type of deviation from Raoult's law is shown by a mixture of chloroform and acetone? Give the reason. What type of azeotrope is formed?",
 "Negative deviation: the vapour pressure is lower than Raoult's law predicts.\nReason: a new hydrogen bond forms between the H of CHCl3 and the O of acetone, so chloroform–acetone forces are stronger than the forces in the pure liquids.\nLarge negative deviation gives a maximum boiling azeotrope.",
 ["negative","hydrogen bond/hydrogen bonding","stronger","maximum boiling"],"Stronger A–B forces → fewer molecules escape → lower vapour pressure.")
M(ID,'easy',"2026:56/3;2025:VI;2024:56/2;2023:56/2,56/3",
 ["Boiling point lower than either liquid: positive deviation, e.g. ethanol + water. (2026, 2024, 2023)"],
 "When does an azeotropic mixture of two liquids boil at a higher temperature than either of the liquids?",
 ["When it shows negative deviation from Raoult's law","When it shows positive deviation from Raoult's law","When it forms an ideal solution","When it is saturated"],0,
 "Negative deviation means a lower vapour pressure, so the mixture must be heated more before it boils. Nitric acid + water is an example.\nKey idea: Link vapour pressure to boiling point.",["Boiling point lower than both liquids means positive deviation."])
M(VH,'easy',"2026:VI;2025:56/S C;2024:56/5,VI C;2023:56/4,VI,56/C C",
 ["van't Hoff factors: KCl 2; K2SO4 3; Na2SO4·10H2O 3. (2024)","For a 1 : 1 electrolyte that dissociates, i is greater than 1. (2026)","MCQ: i for a solute that dissociates is always greater than one. (2023)"],
 "CaCl2·6H2O dissociates completely in water. What is its van't Hoff factor, i?",
 ["9","6","4","3"],3,
 "CaCl2·6H2O → Ca^2+ + 2Cl^- + 6H2O. Only the ions count: 1 + 2 = 3. The water of crystallisation joins the solvent.\nKey idea: Count only the solute particles that form in water.",["Water of crystallisation is not counted in i."])
W(OS,'medium',2,"2026:VI C;2025:56/2,56/6,VI,56/S C;2023:56/2,VI C",
 ["Assertion–Reason: osmotic pressure is a colligative property; it is proportional to molality. A is true, R is false: it is proportional to molarity. (2023)","MCQ: osmotic pressure increases when the number of solute molecules increases. (2023)"],
 "Define osmotic pressure. Why is it called a colligative property?",
 "It is the extra pressure that must be applied on the solution side to just stop the flow of solvent through a semipermeable membrane.\nIt depends only on the number of solute particles in the solution (Π = CRT), not on their nature, so it is a colligative property.",
 ["pressure applied / extra pressure/external pressure","stop flow of solvent/stops/stop","number of solute particles/number of particles"],"C is the molarity, so Π also rises with temperature.")
W(CP,'medium',2,"2025:VI C;2024:56/1,56/3,VI;2023:56/2,56/4",
 ["Assertion–Reason: adding NaCl to water lowers its freezing point, because the vapour pressure is lowered. Both true, and R explains A. (2025, 2024, 2023)","Assertion–Reason: elevation in boiling point is a colligative property; lowering of vapour pressure causes the elevation. Both true, but R does not explain A: it is colligative because it depends on the number of particles. (2023)","Assertion–Reason: adding glucose to water raises the boiling point because the vapour pressure is lowered. Both true, and R explains A. (2023)","Assertion–Reason: adding NaCl to water lowers the freezing point; NaCl dissociates in water. Both true, but R does not explain A. (2024)","Assertion–Reason: ethylene glycol lowers the freezing point of water; it is insoluble in water. A is true, R is false. (2024)"],
 "Why does a solution of a non-volatile solute have a higher boiling point than the pure solvent? Why is elevation of boiling point a colligative property?",
 "The solute lowers the vapour pressure, so the solution must be heated to a higher temperature before its vapour pressure equals the outside pressure.\nThe elevation depends on the number of solute particles, not on their nature, so it is a colligative property.",
 ["lower vapour pressure/lowers the vapour pressure/vapour pressure","number of solute particles/number of particles"],"The lower vapour pressure also explains the lower freezing point.")
W(RA,'medium',2,"2026:56/7 C;2025:VI C;2024:56/3,56/S C;2023:56/1",
 ["5 g of solute in 200 g of water, 32 → 31.84 mm Hg: M = 90 g mol^-1. (2024)","5 g of solute in 100 g of water, 32 → 31.84 mm Hg: M = 180 g mol^-1. (2025)","1.2 g of solute in 60 g of benzene (M = 78), 1.25 → 1.237 atm: M = 150 g mol^-1. (2024)"],
 "10 g of a non-volatile solute is dissolved in 200 g of water. The vapour pressure of the solution is 31.84 mm Hg at 308 K. Calculate the molar mass of the solute.\n(Vapour pressure of pure water at 308 K = 32 mm Hg)",
 "For a dilute solution (p° – p)/p° = n_2/n_1 = (w_2 × M_1)/(M_2 × w_1)\n(32 – 31.84)/32 = 0.005\n0.005 = (10 × 18)/(M_2 × 200)\nM_2 = 180/(0.005 × 200) = 180 g mol^-1",
 ["0.005/relative lowering/5 × 10-3","180"],"Relative lowering has no unit, so mm Hg cancels.")
W(OS,'easy',2,"2025:56/2,56/5;2024:56/1",
 ["Red blood cells in more than 0.9% (mass/volume) NaCl solution: they shrink. (2024)"],
 "What happens when red blood cells are placed in 0.5% (mass/volume) NaCl solution? Justify your answer.",
 "They swell and may burst. The fluid inside the cells is isotonic with 0.9% NaCl. A 0.5% solution is hypotonic, so water flows into the cells by osmosis.",
 ["swell/swells/burst","hypotonic / water enters/water flows into the cells"],"More than 0.9% is hypertonic: water leaves and the cells shrink.")
W(RA,'medium',3,"2026:VI;2025:56/4,56/6,VI",
 ["State Raoult's law for a solution containing volatile components. (2026, 2025)","Why is the vapour pressure of glucose solution lower than that of water? Some of the surface is covered by glucose, which is non-volatile. (2025)"],
 "State Raoult's law for a solution of volatile liquids. How is Raoult's law a special case of Henry's law?",
 "In a solution of volatile liquids, the partial vapour pressure of each component is directly proportional to its mole fraction in the solution: p_1 = p_1° x_1.\nHenry's law: p = K_H x. In both laws the partial pressure is proportional to the mole fraction; only the constant is different. When K_H = p_1°, Henry's law becomes Raoult's law.",
 ["partial vapour pressure proportional to mole fraction/mole fraction","p = K_H x/KH x/K_H","K_H = p°/KH = p/K_H"],"Total pressure = p_1° x_1 + p_2° x_2.")
W(HE,'easy',2,"2026:56/5;2025:56/6;2024:56/5,VI C;2023:56/1",
 ["State Henry's law and write any one application. (2024)"],
 "State Henry's law and write its two applications.",
 "At constant temperature, the partial pressure of a gas in the vapour phase is directly proportional to its mole fraction in the solution: p = K_H x.\nApplications (any two):\n(1) Soft drinks and soda water are sealed under high pressure of CO2.\n(2) Scuba tanks have air diluted with helium to avoid bends.\n(3) At high altitudes the low partial pressure of oxygen causes anoxia in climbers.",
 ["partial pressure proportional to mole fraction/partial pressure/solubility","soda water / scuba / anoxia/soft drinks"],"Solubility can be used in place of mole fraction in the statement.")
M(HE,'medium',"2025:56/4,56/S C;2024:56/1",
 ["K_H is greater for gases with lower solubility. (2025)","CO2 is more soluble than O2 in water at the same temperature: O2 has the higher K_H. (2024)","The same data in decreasing order of solubility: HCHO > CH4 > CO2 > Ar. (2025)"],
 "The K_H values at 298 K for Ar, CO2, HCHO and CH4 are 40.3, 1.67, 1.83 × 10^-5 and 0.413 kbar. What is the increasing order of their solubility?",
 ["HCHO < CH4 < CO2 < Ar","HCHO < CO2 < CH4 < Ar","Ar < CO2 < CH4 < HCHO","Ar < CH4 < CO2 < HCHO"],2,
 "At the same pressure x = p/K_H, so a higher K_H means a lower solubility. Ar has the highest K_H and is the least soluble; HCHO has the lowest and is the most soluble.\nKey idea: Solubility and K_H go in opposite directions.",["The order of solubility is the reverse of the order of K_H."])
M(HE,'easy',"2026:VI C;2025:56/5;2023:56/2",
 ["Assertion–Reason: K_H decreases with increase in temperature; the solubility of gases decreases with temperature. A is false, R is true. (2025)"],
 "How does Henry's law constant, K_H, of a gas in water change with temperature?",
 ["It decreases as temperature increases","It increases as temperature increases","It does not change","It first increases, then decreases"],1,
 "Gases become less soluble on heating. Since x = p/K_H, a lower solubility means a higher K_H.\nKey idea: Think about how the solubility of a gas changes on heating.")
W(RA,'medium',3,"2025:56/2;2024:56/4;2023:56/1",
 ["2 g of glucose (M = 180) in 100 g of water, p° = 32.8 mm Hg: about 32.7 mm Hg. (2024)","5% aqueous urea (M = 60), p° = 24 mm Hg: about 23.6 mm Hg. (2025)"],
 "30 g of urea is dissolved in 846 g of water. Calculate the vapour pressure of water for this solution at 298 K.\n(Vapour pressure of pure water = 23.8 mm Hg, molar mass of urea = 60 g mol^-1)",
 "n(urea) = 30/60 = 0.5 mol; n(water) = 846/18 = 47 mol\nx(urea) = 0.5/47.5 = 0.0105\n(p° – p)/p° = 0.0105\np° – p = 0.0105 × 23.8 = 0.25 mm Hg\np = 23.8 – 0.25 = 23.55 mm Hg",
 ["0.5 mol/0.5","0.0105/0.0106/0.01","23.55/23.5"],"The dilute formula n_2/n_1 gives the same answer here.")
M(OS,'easy',"2026:56/2,VI C;2025:56/1",
 ["Raisins swell when kept in water. Name the phenomenon: osmosis. (2026)"],
 "Why does an unripe mango shrivel when it is placed in concentrated salt solution to make pickle?",
 ["It gains water by osmosis","It loses water by reverse osmosis","It gains water by reverse osmosis","It loses water by osmosis"],3,
 "The salt solution is more concentrated than the fluid inside the mango, so water flows out of the mango through its cell membranes.\nKey idea: In osmosis, solvent flows towards the more concentrated solution.")
W(OS,'easy',2,"2026:56/2;2025:56/2,56/5;2024:56/4",
 ["Write one application of reverse osmosis. (2025)","Which phenomenon is used to desalinate sea water? (2026, with the raisins question)"],
 "Define reverse osmosis. Name one semipermeable membrane used for it, and give one use.",
 "When a pressure greater than the osmotic pressure is applied on the solution side, pure solvent flows out of the solution through the semipermeable membrane. This is reverse osmosis.\nMembrane: cellulose acetate.\nUse: desalination of sea water.",
 ["pressure greater than osmotic pressure/pressure larger/more than osmotic pressure/osmotic pressure","cellulose acetate","desalination / sea water"],"In reverse osmosis, solvent moves from solution to pure solvent.")
W(ID,'medium',3,"2025:56/1,56/5,56/7;2023:56/3,56/C C",
 ["10 mL A + 10 mL B gives 20.2 mL: positive deviation; the temperature falls. (2025)","On mixing A and B the temperature rises. Which deviation is it, and why? Negative; heat is released because A–B forces are stronger. (2025)","On mixing X and Y the volume decreases: negative deviation; the temperature rises. (2025)"],
 "20 mL of liquid A is mixed with 20 mL of liquid B. The volume of the solution is less than 40 mL.\n(a) What type of deviation from Raoult's law does the solution show?\n(b) Give the reason.\n(c) Will the temperature rise or fall on mixing?",
 "(a) Negative deviation\n(b) A–B forces are stronger than A–A and B–B forces, so the molecules come closer and the volume decreases.\n(c) It rises, because stronger forces form and heat is released (ΔmixH is negative).",
 ["negative","A–B forces stronger/stronger","rises/temperature rises/increase/increases"],"Volume up → positive deviation and cooling. Volume down → negative deviation and heating.")
W(VH,'medium',2,"2024:56/1,56/4;2023:56/4,56/5,56/C C",
 ["Will the van't Hoff factor be less or more than one when ethanoic acid is dissolved in benzene? Less than one. (2024)","Find i for 2CH3COOH → (CH3COOH)2 with complete association: 0.5. (2023)","MCQ: complete dimerisation gives i = 0.5; complete tetramerisation gives i = 0.25. (2023)","MCQ: for association i is always less than one. (2024)","MCQ: phenol forms a dimer in benzene with i = 0.54. Degree of association: 0.92, from i = 1 – α/2. (2024)"],
 "Why is the van't Hoff factor for ethanoic acid in benzene close to 0.5?",
 "In benzene, two ethanoic acid molecules join through hydrogen bonds and form a dimer: 2CH3COOH → (CH3COOH)2.\nThe number of particles becomes nearly half, so i = 1/2 = 0.5.",
 ["dimer / dimerises/dimer","hydrogen bond/hydrogen bonds","half / 0.5/half"],"Association → i less than 1. Dissociation → i more than 1.")
W(VH,'hard',3,"2026:VI C;2025:56/7,VI;2023:56/3,VI",
 ["5 g of benzoic acid (M = 122) in 35 g of benzene, ΔT_f = 2.94 K, K_f = 4.9: 97.5% association. (2026, 2025, 2023)"],
 "0.3 g of acetic acid (M = 60 g mol^-1) in 30 g of benzene shows a depression in freezing point of 0.45 °C. Calculate the percentage association if it forms a dimer.\n(K_f for benzene = 5.12 K kg mol^-1)",
 "Molality = (0.3/60) ÷ 0.030 = 0.167 mol kg^-1\nExpected ΔT_f = 5.12 × 0.167 = 0.853 K\ni = observed/expected = 0.45/0.853 = 0.527\nFor a dimer i = 1 – α/2\nα/2 = 1 – 0.527 = 0.473, so α = 0.946\nAssociation = 94.6%",
 ["i = 0.527/0.527/0.53","1 – α/2/1 – α","94.6/94.5/94"],"i must be less than 1 for association. If it is more, check your division.")
M(CP,'medium',"2026:56/1;2025:56/5,56/7;2023:56/5",
 ["Which 1.0 M solution shows the largest freezing point depression: NaCl, Na2SO4, C6H12O6 or Al2(SO4)3? Al2(SO4)3, i = 5. (2023)","Highest boiling point among 1% KCl, glucose, urea and CaCl2? CaCl2: 3/111 is just more than 2/74.5 for KCl. (2025)","Highest boiling point among 1.0 M KCl, 1.0 M K2SO4, 2.0 M KCl and 2.0 M K2SO4: 2.0 M K2SO4. (2023)","Highest freezing point among 1.0 M KCl, Na2SO4, glucose and AlCl3: glucose. (2025)","Highest osmotic pressure among 0.1 M KCl, CaCl2, glucose and urea: CaCl2. (2026)"],
 "Which of these aqueous solutions has the lowest freezing point?",
 ["0.1 M glucose","0.1 M CaCl2","0.1 M KCl","0.1 M urea"],1,
 "The molarity is the same, so compare i: glucose 1, urea 1, KCl 2, CaCl2 3. The most particles give the largest depression, so CaCl2 has the lowest freezing point.\nKey idea: Compare the number of particles, i × concentration.",["For equal percentages, compare i ÷ molar mass instead."])
W(CP,'medium',2,"2026:56/1;2024:56/3;2023:56/5",
 ["MCQ: if the molality is doubled, what happens to K_b? It is unchanged. (2023)","MCQ: choose the correct expression for K_f in terms of the enthalpy of fusion. (2026)"],
 "Define molal depression constant, K_f. How is it related to the enthalpy of fusion?",
 "K_f is the depression in freezing point when 1 mol of a non-volatile, non-electrolyte solute is dissolved in 1 kg of solvent.\nK_f = R M_1 T_f²/(1000 × ΔfusH)\nwhere M_1 is the molar mass of the solvent in g mol^-1 and T_f its freezing point. So K_f is inversely proportional to the enthalpy of fusion.",
 ["1 molal/1 mol/one mole/molality is one","inversely proportional / ΔfusH in the denominator/fusH/enthalpy of fusion"],"K_f and K_b depend only on the solvent, not on the concentration.")
W(CP,'medium',3,"2026:56/2,56/3;2024:56/5,VI C",
 ["60 g of glucose (M = 180) in 250 g of water: ΔT_f = 2.48 K, freezing point –2.48 °C. (2026)","Mass of ethylene glycol to add to 1.0 kg of water in a radiator so that it freezes at –2.8 °C: 93.3 g. (2024)"],
 "An antifreeze solution has 31 g of ethylene glycol (M = 62 g mol^-1) in 600 g of water. Calculate its freezing point.\n(K_f for water = 1.86 K kg mol^-1)",
 "n = 31/62 = 0.5 mol\nMolality = 0.5/0.600 = 0.833 mol kg^-1\nΔT_f = K_f m = 1.86 × 0.833 = 1.55 K\nFreezing point = –1.55 °C (271.6 K)",
 ["0.833/0.83","1.55","-1.55/271.6/271.45"],"Ethylene glycol does not dissociate, so i = 1.")
W(CP,'medium',3,"2026:56/2;2024:56/4,56/S C;2023:56/C C",
 ["68.4 g of a compound in 1000 g of water, ΔT_b = 0.104 K, K_b = 0.52: M = 342 g mol^-1. (2023)","1.80 g of solute in 90 g of benzene, boiling point 353.23 → 354.11 K, K_b = 2.53: M = 57.5 g mol^-1. (2024)","18 g of solute in 200 g of water freezes at 272.07 K (water 273.15 K, K_f = 1.86): M = 155 g mol^-1. (2024)","6.3 g of solute in 27 g of chloroform, boiling point 61.04 → 68.04 °C, K_b = 3.63: M = 121 g mol^-1. (2024)","1.5 g of solute in 90 g of benzene, 353.23 → 353.93 K, K_b = 2.52: M = 60 g mol^-1. (2026)","8.0 g of solute in 100 g of diethyl ether, 35.60 → 36.86 °C, K_b = 2.02: M = 128 g mol^-1. (2026)"],
 "1.00 g of a non-electrolyte dissolved in 50 g of benzene lowered the freezing point by 0.40 K. Find the molar mass of the solute.\n(K_f for benzene = 5.12 K kg mol^-1)",
 "M_2 = (K_f × w_2 × 1000)/(ΔT_f × w_1)\n= (5.12 × 1.00 × 1000)/(0.40 × 50)\n= 256 g mol^-1",
 ["M_2 = K_f w_2 1000/ΔT_f w_1/Kf × w2 × 1000/5.12","256"],"w_1 is the mass of solvent in grams; the 1000 changes it to kg.")
W(CP,'medium',3,"2025:56/S C;2024:56/5",
 ["The same question with water boiling at 99.48 °C at 750 mm Hg: ΔT_b = 0.52 K, 171 g of sucrose. (2025)"],
 "Water boils at 99.68 °C at 750 mm Hg. How much sucrose (M = 342 g mol^-1) must be added to 500 g of water so that it boils at 100 °C?\n(K_b for water = 0.52 K kg mol^-1)",
 "ΔT_b = 100 – 99.68 = 0.32 K\nm = ΔT_b/K_b = 0.32/0.52 = 0.615 mol kg^-1\nMoles in 500 g = 0.615 × 0.500 = 0.308 mol\nMass = 0.308 × 342 = 105 g",
 ["0.32","0.615/0.62/0.308","105/105.2"],"Take the difference from the boiling point at that pressure, not from 100 °C at 1 atm.")
W(CP,'easy',2,"2026:56/4;2025:56/5;2023:56/3",[],
 "How does sprinkling salt help to clear snow-covered roads in hilly areas? Name the colligative property involved.",
 "Salt lowers the freezing point of water, so the snow melts even below 0 °C and can be removed easily.\nProperty: depression of freezing point.",
 ["lowers the freezing point","depression of freezing point"],"CaCl₂ works even better than NaCl because it gives three ions.")
W(CP,'easy',2,"2025:56/1,56/7",
 ["Assertion–Reason: cooking time is reduced in a pressure cooker because the boiling point of water inside is raised. Both true, and R explains A. (2025)"],
 "Why is cooking faster in a pressure cooker than in an open pan?",
 "The pressure inside the cooker is higher than atmospheric pressure, so water boils at a higher temperature. Food cooks faster at the higher temperature.",
 ["higher pressure/pressure","water boils at higher temperature/boiling point"],"This is an effect of outside pressure, not a colligative property.")
M(CP,'easy',"2026:56/4;2025:56/6",
 ["Boiling point of 1 molal NaCl, completely dissociated (K_b = 0.52): 101.04 °C. (2026)"],
 "What is the freezing point of a one molal KCl solution, if KCl is completely dissociated? (K_f for water = 1.86 K kg mol^-1)",
 ["–3.72 °C","+3.72 °C","–1.86 °C","+2.72 °C"],0,
 "i = 2 for KCl. ΔT_f = 2 × 1.86 × 1 = 3.72 K, so the freezing point is 0 – 3.72 = –3.72 °C.\nKey idea: Find i before you use ΔT = i K m.",["–1.86 °C is the answer for a non-electrolyte."])
W(ID,'medium',2,"2026:56/1;2025:56/S C",
 ["What change in volume and enthalpy is expected when phenol and aniline are mixed? The volume decreases and ΔmixH is negative. (2025)"],
 "What type of deviation from Raoult's law is shown by a mixture of phenol and aniline? Give the reason. What happens to the boiling point on mixing?",
 "Negative deviation. The hydrogen bond between the phenolic H and the lone pair on N of aniline is stronger than the hydrogen bonds in pure phenol and in pure aniline. The vapour pressure falls, so the boiling point rises.",
 ["negative","hydrogen bond stronger/hydrogen bond","boiling point rises/increases/rises"],"Same type as chloroform + acetone.")
W(RA,'easy',2,"2025:56/5;2023:56/2",[],
 "The vapour pressures of pure liquids X and Y at 25 °C are 120 mm Hg and 160 mm Hg. Equal moles of X and Y form an ideal solution. Calculate its vapour pressure.",
 "Equal moles: x(X) = x(Y) = 0.5\np(total) = 120 × 0.5 + 160 × 0.5 = 60 + 80 = 140 mm Hg",
 ["0.5","140"],"For equal moles the answer is just the average.")
M(RA,'medium',"2026:56/3;2023:56/5",
 ["The same question with pure A = 30 torr and pure B = 45 torr: expected 40 torr, so the solution is ideal. (2026)"],
 "1 mol of A and 2 mol of B form a solution with total vapour pressure 40 torr. The vapour pressures of pure A and pure B are 45 torr and 30 torr. What can you say about the solution?",
 ["It is an ideal solution","It shows negative deviation","It shows positive deviation","It is a maximum boiling azeotrope"],2,
 "Raoult's law gives p = 45 × 1/3 + 30 × 2/3 = 15 + 20 = 35 torr. The observed 40 torr is higher, so the deviation is positive.\nKey idea: Calculate the ideal value first, then compare.",["Observed more than expected → positive. Observed less → negative."])
M(OS,'easy',"2024:56/5;2023:56/3",[],
 "What is the same for two isotonic solutions at a given temperature?",
 ["Density","Osmotic pressure","Refractive index","Volume"],1,
 "Isotonic solutions have the same osmotic pressure, so there is no net flow of solvent between them through a semipermeable membrane.\nKey idea: 'Tonic' refers to osmotic pressure.")
W(OS,'medium',2,"2025:56/1,56/2;2024:56/2,56/3",
 ["15 g of urea (M = 60) per litre is isotonic with a glucose solution. Mass of glucose per litre: 45 g. (2025)","1% solution of a solute isotonic with 6% sucrose (M = 342): M = 57 g mol^-1. (2024)","4% urea (M = 60) isotonic with 5.2% of an unknown: M = 78 g mol^-1. (2024)"],
 "A 6% solution of glucose (M = 180 g mol^-1) is isotonic with a 2.5% solution of an unknown organic substance. Calculate the molar mass of the unknown substance.",
 "Isotonic solutions have equal molar concentrations: C_1 = C_2\n(6 × 1000)/(180 × 100) = (2.5 × 1000)/(M × 100)\n6/180 = 2.5/M\nM = 2.5 × 180/6 = 75 g mol^-1",
 ["C_1 = C_2/C1 = C2/equal/6/180","75"],"Percent here means grams in 100 mL of solution.")
W(OS,'hard',3,"2026:56/5;2023:56/5",
 ["2.32 × 10^-2 g of K2SO4 in 2 L at 25 °C: Π = 4.89 × 10^-3 atm. (2023)"],
 "0.025 g of K2SO4 is dissolved in 2 L of solution at 27 °C. Calculate the osmotic pressure, assuming complete dissociation.\n(R = 0.082 L atm K^-1 mol^-1, M = 174 g mol^-1)",
 "K2SO4 → 2K^+ + SO4^2-, so i = 3\nΠ = i (n/V) RT\n= 3 × 0.025/(174 × 2) × 0.082 × 300\n= 5.3 × 10^-3 atm",
 ["i = 3","5.3 × 10-3/5.30 × 10-3/0.0053"],"T must be in kelvin: 27 °C = 300 K.")
# ---- asked once
W(HE,'medium',2,"2026:56/4;2024:VI;2023:56/1",["MCQ: people living at high altitude have a low concentration of oxygen in blood because of low atmospheric pressure. (2024, 2023)"],
 "Explain with the help of Henry's law: (a) bends, (b) anoxia.",
 "(a) Bends: deep under water the pressure is high, so more N2 dissolves in a diver's blood. When the diver comes up the pressure falls, and N2 comes out as bubbles that block capillaries. This is painful and dangerous.\n(b) Anoxia: at high altitudes the partial pressure of oxygen is low, so less oxygen dissolves in blood. Climbers become weak and cannot think clearly.",
 ["bubbles of nitrogen/bubbles","low partial pressure of oxygen/low oxygen/less oxygen"],"To avoid bends, scuba tanks contain air diluted with helium.")
W(HE,'medium',3,"2025:56/1,56/2",[],
 "Henry's law constant for CO2 in water is 1.67 × 10^8 Pa at 298 K. Calculate the number of moles of CO2 in 500 mL of soda water packed under 2.53 × 10^5 Pa.",
 "x(CO2) = p/K_H = (2.53 × 10^5)/(1.67 × 10^8) = 1.515 × 10^-3\nMoles of water in 500 mL = 500/18 = 27.78 mol\nn(CO2) is very small, so x = n(CO2)/27.78\nn(CO2) = 1.515 × 10^-3 × 27.78 = 0.042 mol",
 ["1.515 × 10-3/1.51/1.52","27.78/27.7/27.8","0.042"],"Mass of CO₂ = 0.042 × 44 = 1.85 g, if it is asked.")
W(HE,'easy',1,"2026:56/5",[],
 "Calculate the mole fraction of CO2 in water at 298 K under 760 mm Hg.\n(K_H for CO2 in water at 298 K = 1.25 × 10^6 mm Hg)",
 "x = p/K_H = 760/(1.25 × 10^6) = 6.08 × 10^-4",
 ["p/K_H/760","6.08 × 10-4/6.08"],"p and K_H must be in the same unit.")
W(RA,'medium',3,"2025:56/S C",[],
 "The vapour pressures of pure liquids A and B at 400 K are 450 and 700 mm Hg. Find the composition of the liquid mixture if the total vapour pressure is 600 mm Hg.",
 "p = p_A° x_A + p_B° (1 – x_A)\n600 = 450 x_A + 700 (1 – x_A)\n250 x_A = 100\nx_A = 0.4 and x_B = 0.6",
 ["600 = 450/450","0.4","0.6"],"Check: 450 × 0.4 + 700 × 0.6 = 180 + 420 = 600.")
W(RA,'medium',2,"2024:56/1",[],
 "The vapour pressures of pure A and B at 25 °C are 75 mm Hg and 25 mm Hg. In a mixture the mole fraction of A is 0.4. Calculate the mole fraction of B in the vapour phase.",
 "p_A = 75 × 0.4 = 30 mm Hg; p_B = 25 × 0.6 = 15 mm Hg\np(total) = 45 mm Hg\ny_B = p_B/p(total) = 15/45 = 0.33",
 ["45","0.33"],"The vapour is richer in the more volatile liquid, A.")
M(RA,'easy',"2024:56/2;2023:56/C C",
 ["The vapour pressure of a glucose solution at 100 °C is 750 mm Hg (water 760 mm Hg). Mole fraction of solute: 10/760 = 0.013. (2023)"],
 "The relative lowering of vapour pressure of an aqueous solution of a non-volatile solute is 0.0225. What is the mole fraction of the solute?",
 ["0.80","0.725","0.15","0.0225"],3,
 "For a non-volatile solute, relative lowering of vapour pressure = mole fraction of solute, so it is 0.0225.\nKey idea: Recall Raoult's law in its relative lowering form.")
W(RA,'hard',2,"2023:56/5",[],
 "A non-volatile solute X (M = 50 g mol^-1) dissolved in 78 g of benzene (M = 78 g mol^-1) reduces its vapour pressure to 90%. Calculate the mass of X.",
 "(p° – 0.9p°)/p° = 0.1 = n_2/(n_1 + n_2)\nn_1 = 78/78 = 1 mol and n_2 = w/50\n0.1 (1 + w/50) = w/50\nw/50 = 0.111\nw = 5.55 g",
 ["0.1","5.55/5.56/5.5"],"The board also accepted 5 g, from the dilute formula n₂/n₁.")
W(RA,'hard',3,"2025:56/6",[],
 "The vapour pressure of pure water at 298 K is 24.8 mm Hg. Calculate the lowering of vapour pressure of an aqueous solution that freezes at –0.3 °C.\n(K_f for water = 1.86 K kg mol^-1)",
 "m = ΔT_f/K_f = 0.3/1.86 = 0.161 mol kg^-1\nx_2 = m × 18/1000 = 0.161 × 0.018 = 2.9 × 10^-3\nLowering = x_2 × p° = 2.9 × 10^-3 × 24.8 = 0.072 mm Hg",
 ["0.161/0.16","2.9 × 10-3/2.88/2.90","0.072/0.07/0.071"],"Molality links one colligative property to another.")
W(VH,'hard',3,"2024:56/2",[],
 "The vapour pressure of a solvent at 283 K is 100 mm Hg. Calculate the vapour pressure of a dilute solution of 1 mol of a strong electrolyte AB in 50 mol of the solvent, assuming complete dissociation.",
 "AB → A^+ + B^-, so i = 2\n(p° – p)/p° = i n_2/n_1 = 2 × 1/50 = 0.04\np° – p = 0.04 × 100 = 4 mm Hg\np = 96 mm Hg",
 ["i = 2","96"],"i is needed in vapour pressure problems too.")
W(VH,'hard',3,"2026:56/4",[],
 "61 g of benzoic acid (M = 122 g mol^-1) is dissolved in 500 g of benzene (M = 78 g mol^-1). The vapour pressure of pure benzene is 66 torr. Calculate the vapour pressure of the solution if benzoic acid dimerises completely.",
 "Complete dimerisation: i = 0.5\nn_2 = 61/122 = 0.5 mol; n_1 = 500/78 = 6.41 mol\n(p° – p)/p° = i n_2/n_1 = 0.5 × 0.5/6.41 = 0.039\np° – p = 0.039 × 66 = 2.57 torr\np = 63.4 torr",
 ["i = 0.5/0.5","63.4/63.6/63.5"],"If you divide by n_1 + n_2 instead of n_1, you get 63.6 torr. The board accepted this too.")
W(CP,'medium',3,"2025:56/1",[],
 "An aqueous glucose solution boils at 100.20 °C. Calculate its freezing point.\n(For water K_f = 1.86 and K_b = 0.512 K kg mol^-1)",
 "m = ΔT_b/K_b = 0.20/0.512 = 0.39 mol kg^-1\nΔT_f = K_f m = 1.86 × 0.39 = 0.73 K\nFreezing point = –0.73 °C (272.42 K)",
 ["0.39","0.73/0.726/0.727","-0.73/272.42/272.27"],"The molality is the same, so ΔT_f/ΔT_b = K_f/K_b.")
W(CP,'medium',2,"2023:56/5",[],
 "When 25.6 g of sulphur is dissolved in 1000 g of benzene, the freezing point falls by 0.512 K. Find the formula of sulphur, S_x.\n(K_f for benzene = 5.12 K kg mol^-1, atomic mass of S = 32)",
 "m = ΔT_f/K_f = 0.512/5.12 = 0.1 mol kg^-1\nM = 25.6/0.1 = 256 g mol^-1\nx = 256/32 = 8, so the formula is S8.",
 ["256","S8/8"],"x is the number of atoms in one molecule: molar mass ÷ atomic mass.")
W(CP,'hard',2,"2023:56/C C",[],
 "Adding 1 mol of NaCl to 1 L of water raises its boiling point, but adding 1 mol of methanol to 1 L of water lowers it. Explain.",
 "NaCl is non-volatile. It lowers the vapour pressure of water, so the boiling point rises.\nMethanol is volatile, more so than water. It adds its own vapour, the total vapour pressure rises, and the solution boils at a lower temperature.",
 ["NaCl non-volatile/non-volatile/nonvolatile","methanol volatile/volatile","vapour pressure"],"The colligative formulas hold only for non-volatile solutes.")
M(CP,'medium',"2026:56/7 C",[],
 "Match the property with its formula.\nList-I\nA. Osmotic pressure\nB. Elevation of boiling point\nC. Depression of freezing point\nD. Relative lowering of vapour pressure\nList-II\nI. ΔT_f = K_f m\nII. Π = CRT\nIII. (w_2 × M_1)/(M_2 × w_1)\nIV. ΔT_b = K_b m",
 ["A-I, B-II, C-III, D-IV","A-II, B-I, C-III, D-IV","A-IV, B-III, C-II, D-I","A-II, B-IV, C-I, D-III"],3,
 "Osmotic pressure is CRT, elevation uses K_b, depression uses K_f, and the relative lowering for a dilute solution is n_2/n_1 = (w_2 × M_1)/(M_2 × w_1).\nKey idea: K_b goes with boiling and K_f with freezing.")
W(OS,'medium',2,"2023:56/C C",[],
 "The osmotic pressure of a solution of 3.5 g of a protein in 0.05 L of solution is 0.035 atm at 310 K. Calculate the molar mass of the protein.\n(R = 0.0821 L atm K^-1 mol^-1)",
 "M_2 = w_2RT/(ΠV)\n= (3.5 × 0.0821 × 310)/(0.035 × 0.05)\n= 5.09 × 10^4 g mol^-1",
 ["w_2 RT/Π V/wRT/0.0821","5.09 × 10^4/50902/50900/5.09"],"Such a large molar mass is normal for a protein.")
W(OS,'medium',2,"2026:56/2",[],
 "Calculate the amount of CaCl2 (i = 2.59) dissolved in 2.46 L of water so that its osmotic pressure is 0.70 atm at 27 °C.\n(R = 0.082 L atm K^-1 mol^-1, M = 111 g mol^-1)",
 "Π = i (w/M)(1/V) RT\nw = Π M V/(i R T)\n= (0.70 × 111 × 2.46)/(2.59 × 0.082 × 300)\n= 3.0 g",
 ["0.70 × 111/w = Π M V/2.59","3 g/3.0/3"],"Use the value of i given in the question, not 3.")
W(VH,'hard',3,"2025:56/4",["Observed molar mass 28 g mol^-1: i = 1.43, about 43% dissociation. (2025)"],
 "The molar mass of NaOH in an aqueous solution, found from osmotic pressure at 27 °C, is 25 g mol^-1. Calculate the percentage dissociation of NaOH.\n(Na = 23, O = 16, H = 1)",
 "Normal molar mass = 40 g mol^-1\ni = normal/observed = 40/25 = 1.6\nNaOH → Na^+ + OH^-, so i = 1 + α\nα = 0.6, i.e. 60% dissociation",
 ["i = 1.6/1.6","60"],"Dissociation makes the observed molar mass smaller than the real one.")
W(VH,'hard',3,"2023:56/4",[],
 "The osmotic pressure of 6.1 g of benzoic acid (M = 122 g mol^-1) in 100 mL of benzene solution is 6.5 atm at 27 °C. Find the percentage association if it forms a dimer.\n(R = 0.0821 L atm K^-1 mol^-1)",
 "C = (6.1/122)/0.100 = 0.5 mol L^-1\nExpected Π = CRT = 0.5 × 0.0821 × 300 = 12.3 atm\ni = 6.5/12.3 = 0.528\ni = 1 – α/2, so α = 2 × (1 – 0.528) = 0.944\nAssociation = 94.4%",
 ["12.3/12.315","0.528/0.527/0.53","94.4/94.5/94"],"Same method as for freezing point: i = observed ÷ expected.")
W(VH,'hard',3,"2026:56/1",[],
 "0.61 g of benzoic acid (M = 122 g mol^-1) is dissolved in 5 g of CS2, where it is 88% dimerised. Calculate the boiling point of the solution.\n(CS2: boiling point 46.2 °C, K_b = 2.3 K kg mol^-1)",
 "i = 1 – α/2 = 1 – 0.44 = 0.56\nMolality = (0.61/122) ÷ 0.005 = 1 mol kg^-1\nΔT_b = i K_b m = 0.56 × 2.3 × 1 = 1.29 K\nBoiling point = 46.2 + 1.29 = 47.49 °C",
 ["0.56","1.29/1.288","47.49/47.488/47.5"],"Add ΔT_b to the boiling point of the solvent, CS₂, not to 100 °C.")
W(VH,'hard',3,"2023:56/2",[],
 "19.5 g of CH2FCOOH (M = 78 g mol^-1) in 500 g of water lowers the freezing point by 1.0 °C. Calculate the degree of dissociation.\n(K_f for water = 1.86 K kg mol^-1)",
 "Molality = (19.5/78) ÷ 0.500 = 0.5 mol kg^-1\nExpected ΔT_f = 1.86 × 0.5 = 0.93 K\ni = 1.0/0.93 = 1.075\ni = 1 + α, so α = 0.075 (7.5%)",
 ["0.93","1.075/1.07/1.0753","0.075/7.5/0.07"],"Use i = 1 + α because the acid gives two ions.")
W(VH,'hard',3,"2024:56/1",[],
 "A 1 molal aqueous solution of an electrolyte A₂B₃ is 60% ionised. Calculate its boiling point.\n(K_b for water = 0.52 K kg mol^-1)",
 "A₂B₃ gives 5 ions, so i = 1 + (n – 1)α = 1 + 4 × 0.6 = 3.4\nΔT_b = 3.4 × 0.52 × 1 = 1.77 K\nBoiling point = 101.77 °C (374.92 K)",
 ["i = 3.4/3.4","1.77/1.768","101.77/374.92/374.768/374.77/101.768"],"n is the number of ions from one formula unit: 2 + 3 = 5.")
W(VH,'medium',2,"2026:56/5",[],
 "A 1.00 molal aqueous solution of trichloroacetic acid boils at 100.18 °C. Calculate the van't Hoff factor.\n(K_b for water = 0.512 K kg mol^-1)",
 "ΔT_b = 100.18 – 100 = 0.18 K\ni = ΔT_b/(K_b m) = 0.18/(0.512 × 1.00) = 0.35",
 ["0.18","0.35"],"Work with the data given. (In real solutions this acid dissociates in water, and i is more than 1.)")
W(CO,'medium',3,"2026:VI",[],
 "Calculate the molality and molarity of a 20% (mass/mass) aqueous solution of KI of density 1.2 g mL^-1.\n(Molar mass of KI = 166 g mol^-1)",
 "Take 100 g of solution: 20 g KI and 80 g water.\nMoles of KI = 20/166 = 0.1205 mol\nMolality = 0.1205/0.080 = 1.51 mol kg^-1\nVolume of solution = 100/1.2 = 83.3 mL = 0.0833 L\nMolarity = 0.1205/0.0833 = 1.45 mol L^-1",
 ["0.1205/0.120/0.12","1.51/1.50/1.5","1.45/1.44"],"Molality uses the mass of solvent; molarity uses the volume of solution.")
M(CO,'medium',"2026:56/3",[],
 "What is the mole fraction of the solute in a 2.0 molal aqueous solution?",
 ["1.87","0.347","0.0347","0.00347"],2,
 "2.0 mol of solute is in 1000 g of water, which is 1000/18 = 55.5 mol. x = 2.0/(2.0 + 55.5) = 0.0347.\nKey idea: 1 kg of water is 55.5 mol.",["A mole fraction can never be more than 1, so 1.87 is out at once."])
M(ID,'medium',"2023:56/3",[],
 "Which pair of liquids does not form an ideal solution?",
 ["Benzene and toluene","Nitric acid and water","n-Hexane and n-heptane","Ethyl chloride and ethyl bromide"],1,
 "The other three pairs have very similar molecules, so the forces between them are nearly equal. Nitric acid and water attract each other strongly and show negative deviation.\nKey idea: Like molecules give nearly ideal solutions.")
W(ID,'medium',1,"2023:56/C C",[],
 "Which of these mixtures show positive deviation from Raoult's law: carbon disulphide + acetone, phenol + aniline, ethanol + acetone?",
 "Carbon disulphide + acetone, and ethanol + acetone. Phenol + aniline shows negative deviation.",
 ["carbon disulphide and acetone/CS2/disulphide","ethanol and acetone/ethanol"],"In CS₂ + acetone, the dipole attractions between acetone molecules are weakened.")
M(RA,'medium',"2026:56/4",[],
 "A liquid and its vapour are in equilibrium. What happens when the pressure is suddenly decreased?",
 ["The vapour pressure increases","Heat is given out","Cooling takes place","The equilibrium is not affected"],2,
 "At lower pressure more liquid evaporates. Evaporation needs heat, which is taken from the liquid itself, so it cools.\nKey idea: Evaporation absorbs heat.")
W(CO,'easy',1,"2023:VI",[],
 "Why does the molarity of a solution change with temperature, while its molality does not?",
 "Molarity is moles of solute per litre of solution, and the volume of a solution changes with temperature. Molality is moles per kilogram of solvent, and mass does not change with temperature.",
 ["volume changes with temperature/volume","mass does not change/mass"],"The board asked the molarity part as an assertion–reason question.")
M(VH,'medium',"2025:56/1",[],
 "What happens to the measured molar mass when solute molecules associate in a solution?",
 ["It is lower than the normal value","It is higher than the normal value","It is the same as the normal value","It becomes zero"],1,
 "Association makes fewer particles, so the colligative property is smaller. Molar mass is inversely proportional to the colligative property, so the measured value is higher.\nKey idea: Fewer particles → smaller effect → larger measured molar mass.",["Dissociation does the opposite: the measured molar mass is lower."])
M(HE,'medium',"2023:56/1",[],
 "A beaker feels cool when NH4Cl is dissolved in water in it. When does the salt dissolve fastest?",
 ["When it is powdered and in cold water","When it is powdered and in hot water","When it is in lumps and in hot water","When it is in lumps and in cold water"],1,
 "The beaker feels cool, so dissolving absorbs heat; heating therefore helps. Powder has a larger surface area, so it dissolves faster than lumps.\nKey idea: Cooling means an endothermic process.")
P=S.build()
