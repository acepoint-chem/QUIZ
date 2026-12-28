import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-1','exemplar')
MT_,SF,LW,MO,PC,ST,CO=range(7)

# ---------- MCQ-I ----------
b.M('1',SF,'easy','Two students each weighed the same object twice. Its true mass is 3.0 g.\nStudent A: 3.01 g and 2.99 g\nStudent B: 3.05 g and 2.95 g\nWhich statement about their results is correct?',
 ['Neither student has accurate or precise results.','The results of B are precise but not accurate.','The results of A are both precise and accurate.','The results of B are both precise and accurate.'],2,
 'Precise means the readings are close to each other. Accurate means they are close to the true value.\nThe readings of A differ by only 0.02 g and each is within 0.01 g of 3.0 g, so they are precise and accurate.\nThe readings of B differ by 0.10 g and each is 0.05 g away from the true value, so B is less precise and less accurate.\n(One wrong choice is changed here, because the original question had two choices that could both be called correct.)',
 ['A has two close readings and both are almost 3.0 g. Tip: check each student separately.','The readings of B are 0.10 g apart, so they are spread out, not precise. Tip: precision = closeness of readings to each other.','The average of B is 3.00 g, but each single reading is 0.05 g off and the two are far apart. Tip: look at the readings, not only at the average.'])
b.M('2',MT_,'easy','A thermometer reads 200 °F. What is this temperature on the Celsius scale?',
 ['40 °C','93.3 °C','94 °C','30 °C'],1,
 'Use °F = (9/5) × °C + 32, so °C = (5/9) × (°F – 32).\n°C = (5/9) × (200 – 32) = (5/9) × 168 = 93.3 °C.',
 ['This is far too low: water boils at 212 °F (100 °C), so 200 °F must be near 100 °C. Tip: estimate before you calculate.','This is a careless rounding: 93.33 rounds to 93.3 or 93, not 94. Tip: round only at the last step.','30 °C is only 86 °F, a warm day. Tip: put your answer back in °F = (9/5) × °C + 32 to check.'])
b.M('3',CO,'easy','A solution has 5.85 g of NaCl dissolved in 500 mL of solution. What is its molarity? (Molar mass of NaCl = 58.5 g mol^-1)',
 ['4 mol L^-1','20 mol L^-1','2 mol L^-1','0.2 mol L^-1'],3,
 'Moles of NaCl = 5.85 g ÷ 58.5 g mol^-1 = 0.1 mol.\nVolume = 500 mL = 0.5 L.\nMolarity = 0.1 mol ÷ 0.5 L = 0.2 mol L^-1.',
 ['This would need 2 mol of NaCl (117 g) in 500 mL. Tip: find the moles first.','The decimal point is wrong by a factor of 100. Tip: 5.85 is one tenth of 58.5, so there is only 0.1 mol.','This comes from taking 5.85 g as 1 mol. Tip: 1 mol of NaCl is 58.5 g.'],time=90)
b.M('4',CO,'easy','Water is added to 500 mL of a 5 M solution until the volume is 1500 mL. What is the new molarity?',
 ['1.67 M','1.5 M','0.017 M','1.59 M'],0,
 'Dilution does not change the moles of solute, so M_1 × V_1 = M_2 × V_2.\n5 M × 500 mL = M_2 × 1500 mL\nM_2 = 2500 ÷ 1500 = 1.67 M. (Some copies cut this value short to 1.66 M.)',
 ['1.5 is the new volume in litres, not the molarity. Tip: the volume becomes 3 times, so the molarity becomes one third of 5.','The decimal point is misplaced by a factor of 100. Tip: one third of 5 must be between 1 and 2.','This is a division slip. Tip: 5 ÷ 3 = 1.67.'],time=90)
b.M('5',MO,'medium','One mole of any element has the Avogadro number of atoms. Which sample has the greatest number of atoms? (Atomic masses: He = 4 u, Na = 23 u, Ca = 40 u)',
 ['4 g of He','46 g of Na','12 g of He','0.40 g of Ca'],2,
 'More moles of atoms means more atoms.\n4 g He = 4 ÷ 4 = 1 mol; 46 g Na = 46 ÷ 23 = 2 mol; 0.40 g Ca = 0.40 ÷ 40 = 0.01 mol; 12 g He = 12 ÷ 4 = 3 mol.\nSo 12 g of He has the most atoms.',
 ['This is only 1 mol of atoms. Tip: divide every mass by its atomic mass.','It has the largest mass but only 2 mol of atoms. Tip: the largest mass need not have the most atoms.','This is only 0.01 mol, the fewest atoms of all. Tip: compare moles, not the size of the atom.'],time=90)
b.M('6',CO,'easy','A blood sample has 0.9 g of glucose (C6H12O6) in each litre. What is the molarity of glucose in the blood?',
 ['5 M','0.005 M','50 M','0.5 M'],1,
 'Molar mass of C6H12O6 = 6 × 12 + 12 × 1 + 6 × 16 = 180 g mol^-1.\nMolarity = 0.9 g L^-1 ÷ 180 g mol^-1 = 0.005 mol L^-1 = 0.005 M.',
 ['5 is the value in millimoles per litre, not moles per litre. Tip: 1 mmol = 10^-3 mol.','This would need 9000 g of glucose in one litre, which is impossible. Tip: check if the answer is sensible.','The decimal point is wrong by a factor of 100. Tip: 0.5 M glucose has 90 g in one litre.'],time=90)
b.M('7',CO,'easy','18.25 g of HCl gas is dissolved in 500 g of water. What is the molality of the solution? (Molar mass of HCl = 36.5 g mol^-1)',
 ['0.1 mol kg^-1','1 mol L^-1','0.5 mol kg^-1','1 mol kg^-1'],3,
 'Moles of HCl = 18.25 ÷ 36.5 = 0.5 mol.\nMass of water = 500 g = 0.5 kg.\nMolality = 0.5 mol ÷ 0.5 kg = 1 mol kg^-1, also written 1 m.',
 ['This is a wrong division. Tip: 18.25 is half of 36.5, so there is 0.5 mol.','The number is the same but the unit is that of molarity. Tip: molality uses kg of solvent, molarity uses litres of solution.','0.5 is the number of moles; it is not yet divided by 0.5 kg. Tip: molality = moles ÷ kg of solvent.'],time=90)
b.M('8',MO,'medium','How many molecules of H2SO4 were dissolved to make 100 mL of a 0.02 M H2SO4 solution? (Avogadro number = 6.022 × 10^23)',
 ['12.044 × 10^20 molecules','6.022 × 10^23 molecules','1 × 10^23 molecules','12.044 × 10^23 molecules'],0,
 'Moles = molarity × volume in litres = 0.02 × 0.100 = 0.002 mol.\nMolecules = 0.002 × 6.022 × 10^23 = 12.044 × 10^20 (that is 1.2044 × 10^21).',
 ['This is the number in 1 mol, but there is only 0.002 mol here. Tip: find the moles first.','This would be about 0.17 mol. Tip: multiply 0.02 by 0.1 L, not by any other number.','The digits are right but the power of ten is wrong; this is 2 mol. Tip: 0.002 = 2 × 10^-3, so 23 becomes 20.'],time=120)
b.M('9',PC,'easy','What is the mass percent of carbon in carbon dioxide?',
 ['0.034%','3.4%','27.27%','28.7%'],2,
 'Molar mass of CO2 = 12 + 2 × 16 = 44 g mol^-1.\nMass percent of C = (12 ÷ 44) × 100 = 27.27%.',
 ['This is far too small: 12 g out of 44 g is more than one quarter. Tip: estimate first.','This is also far below one quarter. Tip: 11 g out of 44 g is already 25%.','This is a division slip. Tip: 12 ÷ 44 = 3 ÷ 11 = 0.2727.'])
b.M('10',PC,'easy','A compound has the empirical formula CH2O and a molar mass of 180 g mol^-1. What is its molecular formula?',
 ['C9H18O9','C6H12O6','CH2O','C2H4O2'],1,
 'Empirical formula mass of CH2O = 12 + 2 + 16 = 30.\nn = 180 ÷ 30 = 6.\nMolecular formula = 6 × (CH2O) = C6H12O6.',
 ['Its molar mass is 9 × 30 = 270 g mol^-1. Tip: n = molar mass ÷ empirical formula mass.','This is the empirical formula; its mass is only 30. Tip: multiply all subscripts by n.','Its molar mass is 2 × 30 = 60 g mol^-1. Tip: check the mass of your final formula.'])
b.M('11',SF,'medium','A solution has a density of 3.12 g mL^-1. What is the mass of 1.5 mL of it, written with the correct number of significant figures?',
 ['4680 × 10^-3 g','4.680 g','46.80 g','4.7 g'],3,
 'Mass = density × volume = 3.12 × 1.5 = 4.68 g.\nIn multiplication the answer keeps only as many significant figures as the least precise number. 1.5 has two, so 4.68 is rounded to 4.7 g.',
 ['Writing it with a power of ten does not remove the extra digits. Tip: the answer can have only two significant figures.','This shows four significant figures. Tip: a calculation cannot make data more precise.','The decimal point is wrong and there are too many figures. Tip: 3 × 1.5 is about 4.5.'],time=90)
b.M('12',MT_,'easy','Which statement about a compound is wrong?',
 ['Its molecule contains atoms of different elements.','It keeps the physical properties of the elements it is made of.','Physical methods cannot separate it into its elements.','The atoms of its elements are present in a fixed ratio.'],1,
 'A compound has properties that are different from those of its elements. For example, hydrogen burns and oxygen supports burning, but water puts out fire. The other three statements are true.',
 ['This is true, for example H2O has H and O atoms. Tip: the question asks for the wrong statement.','This is true; a chemical method such as electrolysis is needed. Tip: only mixtures separate by physical methods.','This is true, for example H : O is always 2 : 1 in water. Tip: fixed ratio = compound.'])
b.M('13',LW,'medium','Iron and oxygen are mixed in exactly the mole ratio needed for this reaction:\n4Fe(s) + 3O2(g) → 2Fe2O3(s)\nWhich statement is correct?',
 ['The total mass of iron and oxygen is the same before and after the reaction, so the law of conservation of mass is obeyed.','The total mass of reactants equals the mass of product, so the law of multiple proportions is obeyed.','Adding more of only one reactant gives more Fe2O3.','Adding more of only one reactant gives less Fe2O3.'],0,
 'Mass is neither made nor lost in a chemical reaction, so the mass of iron and oxygen used equals the mass of Fe2O3 formed. This is the law of conservation of mass.\nAn excess of one reactant is simply left over, so the amount of product stays the same.\n(Fe2O3 is a solid; the state symbol (g) in some copies is a misprint.)',
 ['Equal mass is right, but the law named is wrong. Tip: multiple proportions compares two or more compounds of the same elements.','The other reactant runs out, so no extra product forms. Tip: the limiting reagent fixes the amount of product.','The extra reactant stays unused; it does not reduce the product. Tip: excess = left over.'])
b.M('14',LW,'easy','Which equation, as written, does not obey the law of conservation of mass?',
 ['2Mg(s) + O2(g) → 2MgO(s)','P4(s) + 5O2(g) → P4O10(s)','C3H8(g) + O2(g) → CO2(g) + H2O(g)','CH4(g) + 2O2(g) → CO2(g) + 2H2O(g)'],2,
 'An equation obeys the law only if each element has the same number of atoms on both sides.\nThe propane equation has 3 C and 8 H on the left but only 1 C and 2 H on the right.\nThe balanced form is C3H8 + 5O2 → 3CO2 + 4H2O.',
 ['It has 2 Mg and 2 O on each side, so it is balanced. Tip: count each element.','It has 4 P and 10 O on each side, so it is balanced. Tip: 5O2 means 10 O atoms.','It has 1 C, 4 H and 4 O on each side, so it is balanced. Tip: add the O atoms of both products.'])
b.M('15',LW,'medium','Which statement is an example of the law of multiple proportions?',
 ['Carbon dioxide from any source always has carbon and oxygen in the same mass ratio.','When magnesium burns in oxygen, the mass of magnesium taken equals the mass of magnesium present in the oxide.','At constant temperature and pressure, 200 mL of hydrogen combines with 100 mL of oxygen to give 200 mL of water vapour.','Carbon forms CO2 and CO, and the masses of oxygen that combine with a fixed mass of carbon are in the ratio 2 : 1.'],3,
 'The law of multiple proportions needs two elements that form more than one compound. With 12 g of carbon, CO2 has 32 g of oxygen and CO has 16 g. The ratio 32 : 16 = 2 : 1 is a simple whole number ratio.',
 ['This is the law of definite proportions. Tip: one compound, fixed composition.','This is the law of conservation of mass. Tip: same mass before and after.','This is the law of gaseous volumes given by Gay Lussac. Tip: volumes of gases in a simple ratio.'])

# ---------- MCQ-II ----------
b.MU('16',MO,'easy','Which of these are equal to one mole of oxygen gas (O2) at STP? (More than one may be correct)',
 ['6.022 × 10^23 molecules of oxygen','6.022 × 10^23 atoms of oxygen','16 g of oxygen','32 g of oxygen'],[0,3],
 'Oxygen gas is made of O2 molecules. One mole has 6.022 × 10^23 molecules and a mass of 2 × 16 = 32 g.\nEach molecule has 2 atoms, so one mole of O2 has 2 × 6.022 × 10^23 = 1.2044 × 10^24 atoms.',
 ['One mole of O2 has two moles of O atoms, so do not mix up atoms and molecules.','16 g is the mass of one mole of O atoms, or half a mole of O2.'])
b.MU('17',ST,'hard','1 L of 0.1 M H2SO4 is mixed with 1 L of 0.1 M NaOH. They react as:\nH2SO4 + 2NaOH → Na2SO4 + 2H2O\nTake the final volume as 2 L. Which values are correct for the Na2SO4 formed (its mass or its molarity in the mixture)? (Molar mass of Na2SO4 = 142 g mol^-1. More than one may be correct)',
 ['0.1 mol L^-1','7.10 g','3.55 g','0.025 mol L^-1'],[1,3],
 'Moles taken: H2SO4 = 0.1 mol and NaOH = 0.1 mol.\n0.1 mol of H2SO4 needs 0.2 mol of NaOH, so NaOH is the limiting reagent.\n2 mol NaOH gives 1 mol Na2SO4, so 0.1 mol NaOH gives 0.05 mol Na2SO4.\nMass = 0.05 × 142 = 7.10 g.\nMolarity = 0.05 mol ÷ 2 L = 0.025 mol L^-1.',
 ['Equal moles of the two reactants do not mean that both are used up; the acid is in excess.','The final volume is 2 L, not 1 L.','0.1 mol of NaOH gives only half as many moles of Na2SO4.'],time=150)
b.MU('18',MO,'medium','In which pairs do both samples have the same number of atoms? (Atomic masses: H = 1, C = 12, N = 14, O = 16, Na = 23. More than one may be correct)',
 ['28 g of N2 and 32 g of O2','16 g of O2 and 4 g of H2','12 g of C(s) and 23 g of Na(s)','16 g of O2 and 44 g of CO2'],[0,2],
 'Find the moles of atoms in each sample.\n28 g N2 = 1 mol = 2 mol of atoms, and 32 g O2 = 1 mol = 2 mol of atoms: equal.\n12 g C = 1 mol of atoms, and 23 g Na = 1 mol of atoms: equal.\n16 g O2 = 0.5 mol = 1 mol of atoms, but 4 g H2 = 2 mol = 4 mol of atoms.\n16 g O2 has 1 mol of atoms, but 44 g CO2 = 1 mol = 3 mol of atoms.',
 ['Multiply the moles of molecules by the number of atoms in one molecule.','C and Na are counted as single atoms, but O2, N2 and H2 have two atoms in each molecule.'],time=120)
b.MU('19',CO,'medium','Which of these solutions have the same molarity? (Molar masses: NaOH = 40 g mol^-1, KOH = 56 g mol^-1. More than one may be correct)',
 ['40 g of NaOH in 100 mL of solution','20 g of NaOH in 200 mL of solution','20 g of KOH in 200 mL of solution','0.5 mol of KCl in 200 mL of solution'],[1,3],
 'Molarity = moles ÷ volume in litres.\n20 g NaOH = 0.5 mol; 0.5 ÷ 0.2 = 2.5 M.\n0.5 mol KCl in 0.2 L = 2.5 M.\n40 g NaOH = 1 mol; 1 ÷ 0.1 = 10 M.\n20 g KOH = 0.357 mol; 0.357 ÷ 0.2 = 1.79 M.\nSo the 20 g NaOH solution and the KCl solution match.',
 ['Equal masses of NaOH and KOH are not equal moles, because their molar masses differ.','Change mL to L and check the volume of each solution.'],time=120)
b.MU('20',MO,'easy','Which samples have the same number of molecules as 16 g of oxygen gas (O2)? (More than one may be correct)',
 ['14 g of N2','16 g of CO','1.0 g of H2','28 g of N2'],[0,2],
 '16 g O2 = 16 ÷ 32 = 0.5 mol.\n14 g N2 = 14 ÷ 28 = 0.5 mol and 1.0 g H2 = 1.0 ÷ 2 = 0.5 mol, so these match.\n16 g CO = 16 ÷ 28 = 0.57 mol and 28 g N2 = 1 mol, so these do not.',
 ['Equal mass (16 g of CO) does not mean equal number of molecules.','Use the molar mass of the molecule: 32 for O2, 28 for N2 and 2 for H2.'])
b.MU('21',CO,'easy','Which of these quantities have no unit? (More than one may be correct)',
 ['Molality','Mole fraction','Molarity','Mass percent'],[1,3],
 'Mole fraction = moles ÷ total moles, and mass percent = (mass ÷ total mass) × 100. The units cancel in both.\nMolality has the unit mol kg^-1 and molarity has the unit mol L^-1.',
 ['A quantity is unitless only when it is a ratio of two similar quantities.','Molality and molarity divide moles by a mass or a volume, so a unit remains.'])
b.MU('22',LW,'medium','One idea in the atomic theory of Dalton is that a compound forms when atoms of different elements join in a fixed ratio. Which laws are not related to this idea? (More than one may be correct)',
 ['Law of conservation of mass','Law of definite proportions','Avogadro law','Law of multiple proportions'],[0,2],
 'A fixed ratio of atoms explains why a compound has a fixed composition (definite proportions). It also explains simple whole number ratios when the same elements form two or more compounds (multiple proportions).\nConservation of mass comes from another idea of Dalton: atoms are only rearranged, not made or destroyed.\nAvogadro law is about equal volumes of gases having equal numbers of molecules.',
 ['The question asks for the laws that are NOT related.','Conservation of mass is explained by the theory of Dalton, but by a different statement in it.'])

# ---------- Short answer ----------
b.W('23',MO,'easy',2,'Calculate the mass, in grams, of a single atom of carbon-12. (Avogadro number = 6.022 × 10^23 mol^-1)',
 '1 mol of carbon-12 atoms has a mass of 12 g.\n1 mol contains 6.022 × 10^23 atoms.\nMass of one atom = molar mass ÷ Avogadro number\n= 12 g mol^-1 ÷ (6.022 × 10^23 mol^-1)\n= 1.993 × 10^-23 g',
 ['12 g','6.022 × 10^23','1.993 × 10^-23 / 1.99 × 10^-23 / 1.9926 × 10^-23'],'Divide the molar mass by the Avogadro number. The answer must be extremely small; if you get a huge number, you have multiplied by mistake.')
b.W('24',SF,'easy',2,'How many significant figures should the answer to this calculation have? Give a reason.\n(2.5 × 1.25 × 3.5) ÷ 2.01',
 'Significant figures in each number: 2.5 has 2, 1.25 has 3, 3.5 has 2 and 2.01 has 3.\nIn multiplication and division, the answer cannot have more significant figures than the number with the fewest.\nThe fewest is 2, so the answer should have 2 significant figures.\n(The calculator shows 5.4415…, which is written as 5.4.)',
 ['2 significant figures / two significant figures','fewest / least / minimum','5.4'],'For × and ÷ count significant figures. For + and – count decimal places instead.')
b.W('25',MO,'easy',2,'Write the symbol of the SI unit mole. Define the mole.',
 'Symbol: mol.\nThe mole is the SI unit of amount of substance.\nOne mole contains exactly 6.02214076 × 10^23 elementary entities (atoms, molecules, ions, electrons or other particles).\nThis number is called the Avogadro number.',
 ['mol','amount of substance','6.022 × 10^23 / 6.02214076 × 10^23','entities / particles / atoms'],'This is the present SI definition. The older one said: as many particles as there are atoms in exactly 12 g of carbon-12. Always state which particles you are counting.')
b.W('26',CO,'easy',2,'How is molality different from molarity? Give two differences.',
 '1. Molality is the number of moles of solute in 1 kg of solvent. Molarity is the number of moles of solute in 1 L of solution.\n2. Molality does not change with temperature because it uses mass. Molarity changes with temperature because it uses volume.\nUnits: molality is in mol kg^-1 (m) and molarity is in mol L^-1 (M).',
 ['kg of solvent / kilogram of solvent','L of solution / litre of solution','does not change with temperature / independent of temperature','changes with temperature / depends on temperature'],'Look at the denominator: solvent in kilograms for molality, whole solution in litres for molarity.')
b.W('27',PC,'medium',3,'Find the mass percent of calcium, phosphorus and oxygen in calcium phosphate, Ca3(PO4)2. (Atomic masses: Ca = 40 u, P = 31 u, O = 16 u)',
 'Molar mass of Ca3(PO4)2 = 3 × 40 + 2 × 31 + 8 × 16 = 120 + 62 + 128 = 310 g mol^-1\nMass percent = (mass of the element in 1 mol ÷ molar mass) × 100\nCa = (120 ÷ 310) × 100 = 38.71%\nP = (62 ÷ 310) × 100 = 20.00%\nO = (128 ÷ 310) × 100 = 41.29%\nCheck: 38.71 + 20.00 + 41.29 = 100%',
 ['310','38.71 / 38.7','20.00 / 20','41.29 / 41.3'],'The subscript 2 outside the bracket applies to both P and O, so there are 2 P and 8 O atoms. The three values must add up to 100%.')
b.W('28',LW,'easy',2,'45.4 L of nitrogen gas reacts with 22.7 L of oxygen gas and 45.4 L of nitrous oxide gas forms. All volumes are measured at the same temperature and pressure.\n2N2(g) + O2(g) → 2N2O(g)\nWhich law does this experiment show? State the law.',
 'Ratio of volumes N2 : O2 : N2O = 45.4 : 22.7 : 45.4 = 2 : 1 : 2, a simple whole number ratio.\nThis shows the Gay Lussac law of gaseous volumes.\nStatement: when gases combine or are produced in a chemical reaction, their volumes are in a simple ratio, provided all the gases are at the same temperature and pressure.',
 ['Gay Lussac / gaseous volumes','2 : 1 : 2','simple ratio / simple whole number ratio','same temperature and pressure'],'Volumes of gases need not add up: 45.4 L + 22.7 L gives only 45.4 L. Mass is conserved, volume is not.')
b.W('29',LW,'easy',3,'Read this statement: "When two elements form more than one compound, the masses of one element that join with a fixed mass of the other are in a whole number ratio."\n(a) Is it true?\n(b) Which law says so?\n(c) Give one example.',
 '(a) Yes, the statement is true.\n(b) It is the law of multiple proportions, given by Dalton.\n(c) Hydrogen and oxygen form water and hydrogen peroxide.\nIn water (H2O), 2 g of hydrogen combines with 16 g of oxygen.\nIn hydrogen peroxide (H2O2), 2 g of hydrogen combines with 32 g of oxygen.\nMasses of oxygen for the same 2 g of hydrogen = 16 : 32 = 1 : 2, a simple whole number ratio.',
 ['yes / true','multiple proportions','water / H2O','hydrogen peroxide / H2O2','1 : 2'],'Keep the mass of one element fixed first, and only then compare the masses of the other element.')
b.W('30',MO,'medium',2,'Use this data to find the average atomic mass of hydrogen.\n^1H: natural abundance 99.985%, molar mass 1 g mol^-1\n^2H: natural abundance 0.015%, molar mass 2 g mol^-1',
 'Average atomic mass = sum of (abundance × mass) ÷ 100\n= [(99.985 × 1) + (0.015 × 2)] ÷ 100\n= (99.985 + 0.030) ÷ 100\n= 100.015 ÷ 100\n= 1.00015 u',
 ['99.985 × 1','0.015 × 2','1.00015'],'It is a weighted average, not (1 + 2) ÷ 2. The answer is very close to 1 because almost all hydrogen atoms are the lighter isotope.')
b.W('31',ST,'medium',2,'Zinc granules react with dilute HCl in the laboratory to give hydrogen:\nZn + 2HCl → ZnCl2 + H2\nWhat volume of H2, measured at STP, is given by 32.65 g of zinc? (At STP 1 mol of gas occupies 22.7 L; atomic mass of Zn = 65.3 u)',
 'Moles of Zn = 32.65 g ÷ 65.3 g mol^-1 = 0.5 mol\nFrom the equation, 1 mol of Zn gives 1 mol of H2.\nSo moles of H2 = 0.5 mol\nVolume of H2 at STP = 0.5 mol × 22.7 L mol^-1 = 11.35 L',
 ['0.5 mol','1 mol of Zn gives 1 mol of H2 / 1 mol of H2','11.35 L / 11.35 / 11.4 L'],'Change mass to moles, use the mole ratio, then change moles to volume. The 2 in front of HCl does not affect the Zn : H2 ratio, which is 1 : 1.')
b.W('32',CO,'hard',3,'A 3 molal NaOH solution has a density of 1.110 g mL^-1. Find its molarity. (Molar mass of NaOH = 40 g mol^-1)',
 '3 molal means 3 mol of NaOH in 1000 g of water.\nMass of NaOH = 3 × 40 = 120 g\nMass of solution = 1000 + 120 = 1120 g\nVolume of solution = mass ÷ density = 1120 g ÷ 1.110 g mL^-1 = 1009 mL = 1.009 L\nMolarity = moles of NaOH ÷ volume in litres = 3 mol ÷ 1.009 L = 2.97 M',
 ['1120 g / 1120','1009 mL / 1.009 L','2.97 M / 2.97 mol L^-1 / 2.97'],'Density belongs to the whole solution, so add the mass of the solute to 1000 g of water before finding the volume.')
b.W('33',CO,'easy',2,'The volume of a solution changes when its temperature changes. Does its molality also change with temperature? Give a reason.',
 'No, the molality does not change with temperature.\nMolality = moles of solute ÷ mass of solvent in kg.\nIt depends on mass, not on volume. The mass of the solvent and the moles of solute stay the same when the temperature changes.',
 ['no / does not change','mass of solvent / mass of the solvent','not on volume / no volume'],'Molarity does change with temperature, because it has volume in the denominator.')
b.W('34',CO,'medium',3,'4 g of NaOH is dissolved in 36 g of water. Find\n(a) the mole fraction of each component\n(b) the molarity of the solution.\n(Density of the solution = 1 g mL^-1; molar mass of NaOH = 40 g mol^-1)',
 'Moles of NaOH = 4 ÷ 40 = 0.1 mol\nMoles of H2O = 36 ÷ 18 = 2 mol\nTotal moles = 0.1 + 2 = 2.1 mol\n(a) Mole fraction of H2O = 2 ÷ 2.1 = 0.952\nMole fraction of NaOH = 0.1 ÷ 2.1 = 0.048\n(b) Mass of solution = 36 + 4 = 40 g\nVolume of solution = 40 g ÷ 1 g mL^-1 = 40 mL = 0.040 L\nMolarity = 0.1 mol ÷ 0.040 L = 2.5 M',
 ['0.1 mol','2 mol','0.952 / 0.95','0.048 / 0.047','2.5 M / 2.5 mol L^-1 / 2.5'],'The two mole fractions must add up to 1: 0.952 + 0.048 = 1. (0.1 ÷ 2.1 = 0.0476, which rounds to 0.048, not 0.047.) Use the volume of the whole solution for molarity.')
b.W('35',ST,'medium',3,'The limiting reagent is the reactant that gets used up completely. In the reaction\n2A + 4B → 3C + 4D\n5 mol of A is mixed with 6 mol of B.\n(a) Which one is the limiting reagent?\n(b) How many moles of C form?',
 '(a) From the equation, 2 mol of A needs 4 mol of B.\nSo 5 mol of A needs 5 × (4 ÷ 2) = 10 mol of B.\nOnly 6 mol of B is present, so B is the limiting reagent.\n(b) 4 mol of B gives 3 mol of C.\nSo 6 mol of B gives 6 × (3 ÷ 4) = 4.5 mol of C.',
 ['10 mol of B / 10 mol','B is the limiting reagent / limiting reagent is B','4.5 mol'],'Always calculate the product from the limiting reagent. Here 3 mol of A is used and 2 mol of A is left over.')

# ---------- Matching ----------
b.MT('36',MO,'medium','Match each sample with its amount. Use each amount once only. (Take STP as 273.15 K and 1 atm, where 1 mol of gas occupies 22.4 L.)',
 ['88 g of CO2','6.022 × 10^23 molecules of H2O','5.6 L of O2 at STP','96 g of O2','1 mol of any gas'],
 ['0.25 mol','2 mol','1 mol','6.022 × 10^23 molecules','3 mol'],
 ['P-2, Q-3, R-5, S-1, T-4','P-5, Q-3, R-1, S-2, T-4','P-2, Q-3, R-1, S-5, T-4','P-3, Q-2, R-1, S-5, T-4'],2,
 '88 g CO2 = 88 ÷ 44 = 2 mol.\n6.022 × 10^23 molecules of H2O = 1 mol.\n5.6 L of O2 = 5.6 ÷ 22.4 = 0.25 mol.\n96 g O2 = 96 ÷ 32 = 3 mol.\n1 mol of any gas has 6.022 × 10^23 molecules.',
 ['The values for 5.6 L and 96 g of O2 are exchanged. Tip: 5.6 L is one quarter of 22.4 L.','The values for 88 g of CO2 and 96 g of O2 are exchanged. Tip: divide by 44 for CO2 and by 32 for O2.','The values for CO2 and H2O are exchanged. Tip: 6.022 × 10^23 molecules is always 1 mol.'],time=120)
# 8 rows: the site's List-I/List-II table reads only 6 rows, so this one uses the | a | b | table
b.M('37',MT_,'medium','Match each physical quantity with its unit. One quantity matches two units.\n| Quantity | Unit |\n| P. Molarity | 1. g mL^-1 |\n| Q. Mole fraction | 2. mol |\n| R. Amount of substance | 3. pascal |\n| S. Molality | 4. no unit |\n| T. Pressure | 5. mol L^-1 |\n| U. Luminous intensity | 6. candela |\n| V. Density | 7. mol kg^-1 |\n| W. Mass | 8. N m^-2 |\n|   | 9. kg |\nChoose the correct matching.',
 ['P-5, Q-4, R-2, S-7, T-3 and 8, U-6, V-1, W-9','P-7, Q-4, R-2, S-5, T-3 and 8, U-6, V-1, W-9','P-5, Q-2, R-4, S-7, T-3 and 8, U-6, V-1, W-9','P-5, Q-4, R-2, S-7, T-3 and 6, U-8, V-1, W-9'],0,
 'Molarity is moles per litre of solution (mol L^-1) and molality is moles per kg of solvent (mol kg^-1). Mole fraction is a ratio, so it has no unit. Amount of substance is in mol, luminous intensity in candela, density in g mL^-1 and mass in kg.\nPressure is force ÷ area, so its unit is N m^-2, which is the same as pascal. (Some copies print N m^-1 here; that is a misprint.)',
 ['Molarity and molality are exchanged. Tip: molaRity goes with litRe; molality goes with kg.','Mole fraction and amount of substance are exchanged. Tip: a fraction has no unit.','Candela is not a unit of pressure; it measures light. Tip: 1 pascal = 1 N m^-2.'],time=120,g='Matching')

# ---------- Assertion-Reason ----------
b.AR('38',PC,'easy','The empirical formula mass of ethene is half of its molecular mass.','The empirical formula shows the simplest whole number ratio of the atoms in a compound.',0,
 'Ethene is C2H4, with a molecular mass of 28 u. The simplest ratio of C : H is 1 : 2, so the empirical formula is CH2, with a mass of 14 u. This is half of 28 u. It is half because the empirical formula uses the simplest ratio, so R explains A.',
 ['R does explain A: taking the simplest ratio turns C2H4 into CH2. Tip: ask "Is A true because of R?"','R is the correct definition of an empirical formula. Tip: empirical = simplest ratio.','A is correct: 14 u is half of 28 u. Tip: work out both masses.'])
b.AR('39',MO,'medium','One atomic mass unit is one twelfth of the mass of one carbon-12 atom.','Carbon-12 is the most abundant isotope of carbon and it has been chosen as the standard.',1,
 'A is the definition of the atomic mass unit. R is also a true fact: about 98.9% of natural carbon is carbon-12, and it is the standard.\nBut high abundance does not explain why the unit is one twelfth of the mass of the atom. The fraction one twelfth is used because the atom is given a mass of exactly 12 u.',
 ['Abundance does not tell us why the fraction is one twelfth. Tip: two true statements need not be cause and reason.','R is true: carbon-12 is the most abundant isotope and is the standard. Tip: C-13 is only about 1% and C-14 is a trace.','A is the accepted definition. Tip: 1 u = mass of a C-12 atom ÷ 12.'])
b.AR('40',SF,'medium','0.200 has 3 significant figures, but 200 has only 1.','Zeros at the right end of a number are significant if they are not on the right side of the decimal point.',2,
 'A is correct. In 0.200 the two zeros at the end come after the decimal point, so they count: 3 significant figures. In 200 there is no decimal point, so the zeros at the end are not counted: 1 significant figure.\nR is incorrect because it states the rule the wrong way round. Zeros at the end are significant when they are on the right side of the decimal point.',
 ['R gives the opposite of the real rule. Tip: read the word "not" carefully.','R is not correct, so this cannot be the answer. Tip: test R with 200; it would give 3 significant figures.','A is correct and R is not; this has them reversed. Tip: 0.200 has 3 and 200 has 1.'])
b.AR('41',ST,'medium','Burning 16 g of methane completely gives 18 g of water.','Water is one of the products when methane burns.',3,
 'CH4 + 2O2 → CO2 + 2H2O.\n16 g of CH4 is 1 mol and it gives 2 mol of H2O = 2 × 18 = 36 g. So A is incorrect.\nThe products are carbon dioxide and water, so R is correct.',
 ['A is not correct: 36 g of water forms, not 18 g. Tip: balance the equation first.','A gives the mass of only 1 mol of water. Tip: 4 H atoms in CH4 make 2 H2O.','It is the other way round: A is incorrect and R is correct. Tip: check the numbers in A with the balanced equation.'])

# ---------- Long answer ----------
b.W('42',MO,'hard',4,'A vessel holds 1.6 g of O2 at 273.15 K and 1 atm. All the gas is moved to another vessel at the same temperature, and its pressure falls to half. Find\n(a) the volume of the new vessel\n(b) the number of O2 molecules.\n(At 273.15 K and 1 atm, 1 mol of gas occupies 22.4 L. At constant temperature p_1 × V_1 = p_2 × V_2.)',
 'Moles of O2 = 1.6 g ÷ 32 g mol^-1 = 0.05 mol\n(a) Volume of the first vessel, V_1 = 0.05 × 22.4 = 1.12 L\nPressures: p_1 = 1 atm and p_2 = 0.5 atm\nTemperature is constant, so p_1 × V_1 = p_2 × V_2 (Boyle law)\nV_2 = (1 atm × 1.12 L) ÷ 0.5 atm = 2.24 L\n(b) Number of molecules = 0.05 × 6.022 × 10^23 = 3.011 × 10^22',
 ['0.05 mol','1.12 L','Boyle / constant temperature','2.24 L','3.011 × 10^22 / 3.01 × 10^22'],'Use 22.4 L here because the pressure is 1 atm; 22.7 L is for 1 bar. Moving the gas changes its volume and pressure but not the number of molecules.')
b.W('43',ST,'hard',4,'250 mL of 0.76 M HCl is added to 1000 g of CaCO3:\nCaCO3(s) + 2HCl(aq) → CaCl2(aq) + CO2(g) + H2O(l)\n(a) Name the limiting reagent.\n(b) How many moles of CaCl2 form?\n(c) What mass of CaCl2 forms?\n(Molar masses: CaCO3 = 100 g mol^-1, CaCl2 = 111 g mol^-1)',
 'Moles of HCl = 0.76 mol L^-1 × 0.250 L = 0.19 mol\nMoles of CaCO3 = 1000 g ÷ 100 g mol^-1 = 10 mol\n(a) 1 mol of CaCO3 needs 2 mol of HCl, so 10 mol of CaCO3 needs 20 mol of HCl.\nOnly 0.19 mol is present, so HCl is the limiting reagent.\n(b) 2 mol of HCl gives 1 mol of CaCl2.\nMoles of CaCl2 = 0.19 ÷ 2 = 0.095 mol\n(c) Mass of CaCl2 = 0.095 mol × 111 g mol^-1 = 10.5 g',
 ['0.19 mol','10 mol','HCl is the limiting reagent / limiting reagent is HCl','0.095 mol','10.5 g / 10.54 g / 10.545 g'],'Use the 2 : 1 ratio of HCl to CaCl2; forgetting to divide by 2 doubles the answer. Most of the CaCO3 is left over.')
b.W('44',LW,'medium',5,'State the law of multiple proportions. Explain it with two examples. How does this law support the idea that atoms exist?',
 'Law: when two elements combine to form more than one compound, the masses of one element that combine with a fixed mass of the other are in a ratio of small whole numbers.\nExample 1: carbon and oxygen form CO and CO2.\nWith 12 g of carbon, CO has 16 g of oxygen and CO2 has 32 g of oxygen.\nRatio of oxygen = 16 : 32 = 1 : 2\nExample 2: hydrogen and oxygen form H2O and H2O2.\nWith 2 g of hydrogen, H2O has 16 g of oxygen and H2O2 has 32 g of oxygen.\nRatio of oxygen = 16 : 32 = 1 : 2\nLink to atoms: if matter could be divided without limit, any mass ratio would be possible.\nThe ratios are always small whole numbers, so elements must combine as whole particles of fixed mass. These particles are atoms.\nOne C atom can join with 1 or 2 O atoms, but not with 1.3 atoms.',
 ['more than one compound','fixed mass','small whole numbers / simple whole number','CO and CO2 / H2O and H2O2 / SO2 and SO3','whole particles / whole atoms / indivisible'],'The key idea is that atoms combine only in whole numbers. Other good examples are SO2 and SO3 (2 : 3) or the oxides of nitrogen.')
b.W('45',LW,'hard',4,'One box has identical red balls, A, of mass 2 g each. Another box has identical blue balls, B, of mass 5 g each. They are joined to make AB, AB2, A2B and A2B3. Show that the law of multiple proportions holds for these combinations.',
 'Find the mass of B that joins with a fixed mass of A. Take the fixed mass as 2 g of A (one ball).\nAB: 2 g of A with 5 g of B, so 5 g of B\nAB2: 2 g of A with 10 g of B, so 10 g of B\nA2B: 4 g of A with 5 g of B, so 2.5 g of B for 2 g of A\nA2B3: 4 g of A with 15 g of B, so 7.5 g of B for 2 g of A\nRatio of the masses of B = 5 : 10 : 2.5 : 7.5\nDivide each by 2.5: ratio = 2 : 4 : 1 : 3\nThis is a ratio of small whole numbers, so the law of multiple proportions holds.',
 ['fixed mass of A / fixed mass','2.5 g','7.5 g','2 : 4 : 1 : 3','small whole numbers / simple whole number'],'A2B and A2B3 contain 4 g of A, so halve their masses of B before comparing. The balls act like atoms: only whole balls can join.')
