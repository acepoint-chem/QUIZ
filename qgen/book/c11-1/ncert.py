import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-1','ncert')
AA,BB,CC,DD,EE,FF,GG=range(7)
S=dict(g='solved')

# ---------- Solved examples ----------
b.W('1.1',DD,'easy',2,'Find the molecular mass of one glucose molecule, C6H12O6.\nAtomic masses: C = 12.011 u, H = 1.008 u, O = 16.00 u.',
'''Molecular mass = sum of the atomic masses of all the atoms in the molecule.
Carbon: 6 × 12.011 u = 72.066 u
Hydrogen: 12 × 1.008 u = 12.096 u
Oxygen: 6 × 16.00 u = 96.00 u
Total = 72.066 + 12.096 + 96.00 = 180.162 u
Molecular mass of glucose = 180.16 u (to two decimal places)''',
['sum of the atomic masses / add atomic masses','72.066 u / 72.07 u / 72 u','12.096 u / 12.1 u / 12 u','180.162 u / 180.16 u / 180 u'],
'The mass of one molecule is given in u. The mass of one mole of glucose has the same number, but in g mol^-1.',**S)

b.W('1.2',EE,'medium',4,'A compound has 4.07% hydrogen, 24.27% carbon and 71.65% chlorine by mass. Its molar mass is 98.96 g mol^-1. Find its empirical formula and its molecular formula.\nAtomic masses: H = 1.008, C = 12.01, Cl = 35.453.',
'''Take 100 g of the compound. It contains 4.07 g H, 24.27 g C and 71.65 g Cl.
Moles of H = 4.07 ÷ 1.008 = 4.04 mol
Moles of C = 24.27 ÷ 12.01 = 2.021 mol
Moles of Cl = 71.65 ÷ 35.453 = 2.021 mol
Divide by the smallest value, 2.021: H : C : Cl = 2 : 1 : 1
Empirical formula = CH2Cl
Empirical formula mass = 12.01 + 2 × 1.008 + 35.453 = 49.48 g mol^-1
n = molar mass ÷ empirical formula mass = 98.96 ÷ 49.48 = 2
Molecular formula = 2 × (CH2Cl) = C2H4Cl2''',
['4.04 mol / 4.04','2.021 mol / 2.021 / 2.02','2 : 1 : 1','CH2Cl','49.48','C2H4Cl2'],
'Percentages give only the simplest ratio of atoms. The molar mass is needed to go from the empirical formula to the molecular formula.',**S)

b.W('1.3',FF,'easy',2,'16 g of methane is burnt completely in oxygen. What mass of water vapour is formed? (Atomic masses: C = 12, H = 1, O = 16)',
'''Balanced equation: CH4(g) + 2O2(g) → CO2(g) + 2H2O(g)
Molar mass of CH4 = 12 + 4 × 1 = 16 g mol^-1
Moles of CH4 = 16 ÷ 16 = 1 mol
From the equation, 1 mol CH4 gives 2 mol H2O.
Mass of water = 2 mol × 18 g mol^-1 = 36 g''',
['CH4(g) + 2O2(g) → CO2(g) + 2H2O(g) / CH4 + 2O2 → CO2 + 2H2O / balanced equation','1 mol','2 mol H2O / 2 mol','36 g'],
'Balance the equation first. The coefficients give the mole ratio, not the mass ratio.',**S)

b.W('1.4',FF,'easy',2,'How many moles of methane must be burnt completely to give 22 g of carbon dioxide? (Atomic masses: C = 12, O = 16)',
'''Balanced equation: CH4(g) + 2O2(g) → CO2(g) + 2H2O(g)
Molar mass of CO2 = 12 + 2 × 16 = 44 g mol^-1
Moles of CO2 = 22 ÷ 44 = 0.5 mol
From the equation, 1 mol CO2 comes from 1 mol CH4.
So moles of CH4 needed = 0.5 mol''',
['44 g mol^-1 / 44','1 mol CO2 comes from 1 mol CH4 / 1 mol CH4','0.5 mol / 0.50 mol'],
'One CH4 has one carbon atom and one CO2 has one carbon atom, so their moles are equal.',**S)

b.W('1.5',FF,'hard',4,'50.0 kg of N2(g) is mixed with 10.0 kg of H2(g) to make ammonia. Which gas is the limiting reagent? What mass of NH3(g) can form if the reaction goes to completion?\nMolar masses: N2 = 28.0, H2 = 2.016, NH3 = 17.0 g mol^-1.',
'''Balanced equation: N2(g) + 3H2(g) ⇌ 2NH3(g)
Moles of N2 = 50000 g ÷ 28.0 g mol^-1 = 1.786 × 10^3 mol
Moles of H2 = 10000 g ÷ 2.016 g mol^-1 = 4.96 × 10^3 mol
H2 needed for all the N2 = 3 × 1.786 × 10^3 = 5.36 × 10^3 mol
Only 4.96 × 10^3 mol H2 is present, which is less than needed.
So dihydrogen (H2) is the limiting reagent.
3 mol H2 gives 2 mol NH3, so moles of NH3 = (2 ÷ 3) × 4.96 × 10^3 = 3.31 × 10^3 mol
Mass of NH3 = 3.31 × 10^3 mol × 17.0 g mol^-1 = 5.62 × 10^4 g = 56.2 kg''',
['N2(g) + 3H2(g) ⇌ 2NH3(g) / N2 + 3H2 → 2NH3 / balanced equation','1.786 × 10^3 / 1786','4.96 × 10^3 / 4960','dihydrogen (H2) is the limiting reagent / hydrogen is limiting / H2 is limiting','56.2 kg / 56.1 kg'],
'Compare the moles needed with the moles present; do not compare masses. If the moles of NH3 are cut to 3.30 × 10^3 before the last step, you get 56.1 kg, which is also accepted.',**S)

b.W('1.6',GG,'easy',2,'2 g of a substance A is dissolved in 18 g of water. Find the mass per cent of A in the solution.',
'''Mass per cent = (mass of solute ÷ mass of solution) × 100
Mass of solution = 2 g + 18 g = 20 g
Mass per cent of A = (2 ÷ 20) × 100 = 10%''',
['mass of solute ÷ mass of solution','20 g','10%'],
'Divide by the mass of the whole solution, not by the mass of water alone.',**S)

b.W('1.7',GG,'easy',2,'4 g of NaOH is dissolved in water and the solution is made up to 250 mL. Find its molarity. (Molar mass of NaOH = 40 g mol^-1)',
'''Molarity = moles of solute ÷ volume of solution in litres
Moles of NaOH = 4 g ÷ 40 g mol^-1 = 0.1 mol
Volume of solution = 250 mL = 0.250 L
Molarity = 0.1 mol ÷ 0.250 L = 0.4 mol L^-1 = 0.4 M''',
['moles of solute ÷ volume of solution','0.1 mol / 0.10 mol','0.250 L / 0.25 L','0.4 mol L^-1 / 0.4 M / 0.40 M'],
'Change mL to L before dividing. Molarity changes with temperature because the volume of a solution changes with temperature.',**S)

b.W('1.8',GG,'medium',3,'A 3 M solution of NaCl has a density of 1.25 g mL^-1. Find the molality of this solution. (Molar mass of NaCl = 58.5 g mol^-1)',
'''Take 1 L of the solution. It contains 3 mol of NaCl.
Mass of NaCl = 3 × 58.5 = 175.5 g
Mass of 1 L of solution = 1000 mL × 1.25 g mL^-1 = 1250 g
Mass of water = 1250 – 175.5 = 1074.5 g = 1.0745 kg
Molality = moles of solute ÷ mass of solvent in kg
Molality = 3 mol ÷ 1.0745 kg = 2.79 mol kg^-1 = 2.79 m''',
['175.5 g','1250 g','1074.5 g / 1.0745 kg','moles of solute ÷ mass of solvent','2.79 m / 2.79 mol kg^-1 / 2.8 m'],
'Molality uses the mass of the solvent only, so subtract the mass of the salt from the mass of the solution. Molality does not change with temperature.',**S)

# ---------- Exercises ----------
b.W('1.1',DD,'easy',3,'Find the molar mass of each compound.\n(i) H2O\n(ii) CO2\n(iii) CH4\nAtomic masses: H = 1.008, C = 12.01, O = 16.00.',
'''Molar mass = sum of the molar masses of all the atoms in the formula.
(i) H2O: 2 × 1.008 + 16.00 = 18.02 g mol^-1
(ii) CO2: 12.01 + 2 × 16.00 = 44.01 g mol^-1
(iii) CH4: 12.01 + 4 × 1.008 = 16.04 g mol^-1''',
['18.02 g mol^-1 / 18 g mol^-1 / 18.02 / 18.0','44.01 g mol^-1 / 44 g mol^-1 / 44.01 / 44.0','16.04 g mol^-1 / 16 g mol^-1 / 16.04'],
'Multiply each atomic mass by its subscript before adding. The unit of molar mass is g mol^-1.')

b.W('1.2',EE,'easy',3,'Find the mass per cent of each element in sodium sulphate, Na2SO4.\nAtomic masses: Na = 23.0, S = 32.0, O = 16.0.',
'''Molar mass of Na2SO4 = 2 × 23.0 + 32.0 + 4 × 16.0 = 142.0 g mol^-1
Mass % of an element = (mass of the element in 1 mol ÷ molar mass) × 100
Na: (46.0 ÷ 142.0) × 100 = 32.4%
S: (32.0 ÷ 142.0) × 100 = 22.5%
O: (64.0 ÷ 142.0) × 100 = 45.1%
Check: 32.4 + 22.5 + 45.1 = 100%''',
['142.0 g mol^-1 / 142 / 142.04','32.4% / 32.39% / 32.37%','22.5% / 22.54% / 22.6% / 22.57%','45.1% / 45.07% / 45.06%'],
'Count every atom in the formula: 2 Na, 1 S and 4 O. The percentages must add up to 100.')

b.W('1.3',EE,'medium',3,'An oxide of iron has 69.9% iron and 30.1% oxygen by mass. Find its empirical formula. (Atomic masses: Fe = 55.85, O = 16.00)',
'''Take 100 g of the oxide. It has 69.9 g Fe and 30.1 g O.
Moles of Fe atoms = 69.9 ÷ 55.85 = 1.25 mol
Moles of O atoms = 30.1 ÷ 16.00 = 1.88 mol
Divide by the smaller value: Fe : O = 1 : 1.5
Multiply by 2 to get whole numbers: Fe : O = 2 : 3
Empirical formula = Fe2O3''',
['1.25 mol / 1.25','1.88 mol / 1.88','1 : 1.5','2 : 3','Fe2O3'],
'Use 16 for oxygen, because the formula counts O atoms, not O2 molecules. Do not round 1.5 to 2; multiply the whole ratio by 2.')

b.W('1.4',FF,'medium',3,'What mass of carbon dioxide can form in each case? Take CO2 as the only product.\n(i) 1 mol of carbon is burnt in plenty of air.\n(ii) 1 mol of carbon is burnt in 16 g of O2.\n(iii) 2 mol of carbon is burnt in 16 g of O2.\n(Molar masses: O2 = 32, CO2 = 44 g mol^-1)',
'''Equation: C(s) + O2(g) → CO2(g)
So 1 mol C needs 1 mol O2 and gives 1 mol CO2.
(i) Air is in excess, so carbon is limiting.
1 mol C gives 1 mol CO2 = 44 g
(ii) Moles of O2 = 16 ÷ 32 = 0.5 mol
O2 is limiting. CO2 formed = 0.5 mol × 44 g mol^-1 = 22 g
(iii) O2 is still 0.5 mol, so O2 is limiting again.
CO2 formed = 0.5 mol = 22 g''',
['C(s) + O2(g) → CO2(g) / C + O2 → CO2','44 g','0.5 mol / 0.50 mol','O2 is limiting / oxygen is limiting / dioxygen is limiting','22 g'],
'The limiting reagent fixes the amount of product. Adding more carbon in case (iii) does not help, because the oxygen is already used up.')

b.W('1.5',GG,'easy',2,'What mass of sodium acetate, CH3COONa, is needed to make 500 mL of a 0.375 M aqueous solution? (Molar mass = 82.0245 g mol^-1)',
'''Moles of solute = molarity × volume in litres
Moles = 0.375 mol L^-1 × 0.500 L = 0.1875 mol
Mass = moles × molar mass
Mass = 0.1875 mol × 82.0245 g mol^-1 = 15.38 g
Mass of sodium acetate needed = 15.4 g (3 significant figures)''',
['molarity × volume','0.1875 mol / 0.188 mol','15.38 g / 15.4 g'],
'Half a litre of solution needs half the moles present in one litre. Convert mL to L first.')

b.W('1.6',GG,'medium',3,'A sample of nitric acid is 69% HNO3 by mass and has a density of 1.41 g mL^-1. Find its concentration in mol L^-1. (Molar mass of HNO3 = 63 g mol^-1)',
'''Take 1 L (1000 mL) of the acid.
Mass of 1 L of solution = 1000 mL × 1.41 g mL^-1 = 1410 g
Mass of HNO3 in it = (69 ÷ 100) × 1410 = 972.9 g
Moles of HNO3 = 972.9 ÷ 63 = 15.44 mol
This is present in 1 L, so molarity = 15.4 mol L^-1''',
['1410 g','972.9 g / 973 g','15.44 mol / 15.4 mol L^-1 / 15.44 M / 15.4 M'],
'Density gives the mass of the whole solution. Only 69% of that mass is nitric acid.')

b.W('1.7',EE,'easy',2,'What is the maximum mass of copper that can be obtained from 100 g of copper sulphate, CuSO4? (Atomic masses: Cu = 63.5, S = 32, O = 16)',
'''Molar mass of CuSO4 = 63.5 + 32 + 4 × 16 = 159.5 g mol^-1
1 mol CuSO4 contains 1 mol Cu.
So 159.5 g CuSO4 contains 63.5 g Cu.
Mass of Cu in 100 g CuSO4 = (63.5 ÷ 159.5) × 100 = 39.8 g''',
['159.5 g mol^-1 / 159.5 g / 159.6','63.5 g / 63.5','39.8 g / 39.81 g'],
'The salt here is anhydrous CuSO4. For the blue crystals, CuSO4·5H2O, the molar mass is larger and less copper is obtained.')

b.W('1.8',EE,'medium',3,'An oxide of iron contains 69.9% iron and 30.1% oxygen by mass. Its molar mass is 159.7 g mol^-1. Find its molecular formula. (Atomic masses: Fe = 55.85, O = 16.00)',
'''Take 100 g of the oxide.
Moles of Fe = 69.9 ÷ 55.85 = 1.25 mol
Moles of O = 30.1 ÷ 16.00 = 1.88 mol
Fe : O = 1 : 1.5 = 2 : 3, so the empirical formula is Fe2O3.
Empirical formula mass = 2 × 55.85 + 3 × 16.00 = 159.7 g mol^-1
n = molar mass ÷ empirical formula mass = 159.7 ÷ 159.7 = 1
Molecular formula = Fe2O3''',
['1.25 mol / 1.25','1.88 mol / 1.88','empirical formula is Fe2O3 / empirical formula Fe2O3','159.7','n = 1 / 159.7 ÷ 159.7 = 1','molecular formula = Fe2O3 / Fe2O3'],
'The percentages alone give only the empirical formula. The molar mass has been added to this question because without it the molecular formula cannot be fixed.')

b.W('1.9',DD,'easy',2,'Find the average atomic mass of chlorine from this data.\n^35Cl: abundance 75.77%, molar mass 34.9689 g mol^-1\n^37Cl: abundance 24.23%, molar mass 36.9659 g mol^-1',
'''Average atomic mass = sum of (fraction of each isotope × its mass)
^35Cl part = 0.7577 × 34.9689 = 26.496
^37Cl part = 0.2423 × 36.9659 = 8.957
Average = 26.496 + 8.957 = 35.453
Average atomic mass of chlorine = 35.45 u (molar mass 35.45 g mol^-1)''',
['fraction of each isotope × its mass / abundance × mass','26.496 / 26.5','8.957 / 8.96','35.45 u / 35.453 / 35.5 u'],
'This is a weighted average, so it lies closer to 35 than to 37, because ^35Cl is more common.')

b.W('1.10',DD,'easy',3,'For 3 mol of ethane, C2H6, find:\n(i) the moles of carbon atoms\n(ii) the moles of hydrogen atoms\n(iii) the number of ethane molecules',
'''One C2H6 molecule has 2 C atoms and 6 H atoms.
(i) Moles of C atoms = 3 × 2 = 6 mol
(ii) Moles of H atoms = 3 × 6 = 18 mol
(iii) Number of molecules = moles × Avogadro constant
= 3 × 6.022 × 10^23 = 1.807 × 10^24 molecules''',
['6 mol','18 mol','moles × Avogadro constant / 3 × 6.022 × 10^23','1.807 × 10^24 / 1.8066 × 10^24 / 1.81 × 10^24 / 18.066 × 10^23'],
'The subscripts give the moles of atoms in 1 mol of the compound. Multiply by 6.022 × 10^23 only when a number of particles is asked.')

b.W('1.11',GG,'easy',2,'20 g of sugar, C12H22O11, is dissolved in water and the solution is made up to 2 L. Find its concentration in mol L^-1.',
'''Molar mass of C12H22O11 = 12 × 12 + 22 × 1 + 11 × 16 = 342 g mol^-1
Moles of sugar = 20 ÷ 342 = 0.0585 mol
Molarity = moles ÷ volume of solution in litres
Molarity = 0.0585 mol ÷ 2 L = 0.029 mol L^-1''',
['342 g mol^-1 / 342','0.0585 mol / 0.058 mol / 0.0585','0.029 mol L^-1 / 0.0292 mol L^-1 / 0.029 M / 0.0292 M / 0.0293 M'],
'The final volume of the solution, 2 L, is used. It is not the volume of water added.')

b.W('1.12',GG,'medium',3,'Methanol, CH3OH, has a density of 0.793 kg L^-1. What volume of methanol is needed to make 2.5 L of a 0.25 M solution? (Molar mass of CH3OH = 32 g mol^-1)',
'''Moles of methanol needed = 0.25 mol L^-1 × 2.5 L = 0.625 mol
Mass of methanol = 0.625 mol × 32 g mol^-1 = 20 g = 0.020 kg
Volume = mass ÷ density
Volume = 0.020 kg ÷ 0.793 kg L^-1 = 0.0252 L = 25.2 mL
About 25 mL of methanol is needed.''',
['0.625 mol','20 g / 0.020 kg / 0.02 kg','mass ÷ density','25.2 mL / 0.0252 L / 25 mL'],
'Match the units before dividing: 0.793 kg L^-1 is the same as 0.793 g mL^-1.')

b.W('1.13',AA,'medium',3,'Pressure is force per unit area, and 1 Pa = 1 N m^-2. The air above each square centimetre of the ground at sea level has a mass of 1034 g. Find the air pressure in pascal. (g = 9.8 m s^-2)',
'''Mass of air above 1 cm^2 = 1034 g = 1.034 kg
Force = weight of this air = m × g = 1.034 kg × 9.8 m s^-2 = 10.13 N
Area = 1 cm^2 = 10^-4 m^2
Pressure = force ÷ area = 10.13 N ÷ 10^-4 m^2
Pressure = 1.013 × 10^5 N m^-2 = 1.013 × 10^5 Pa''',
['1.034 kg','m × g / weight','10.13 N / 10.1 N','10^-4 m^2','1.013 × 10^5 Pa / 1.01 × 10^5 Pa / 1.0133 × 10^5 Pa / 1.013 × 10^5'],
'Mass is not force, so multiply by g. Also, 1 cm^2 is 10^-4 m^2, not 10^-2 m^2.')

b.W('1.14',AA,'easy',2,'Name the SI unit of mass. How is this unit defined at present?',
'''The SI unit of mass is the kilogram (kg).
It is defined by fixing the value of the Planck constant, h.
h is taken as exactly 6.62607015 × 10^-34 J s, where J s is the same as kg m^2 s^-1.
The metre and the second in this unit are already fixed by the speed of light and the caesium frequency, so fixing h fixes the kilogram.''',
['kilogram / kg','Planck constant / Planck\'s constant','6.62607015 × 10^-34 / 6.626 × 10^-34 / fixing the value'],
'The older definition used a platinum–iridium cylinder kept in France. Since 2019 the kilogram is based on a constant of nature instead.')

b.W('1.15',AA,'easy',3,'Match each prefix with its correct multiple.\nPrefixes: (i) micro, (ii) deca, (iii) mega, (iv) giga, (v) femto\nMultiples: 10^6, 10^9, 10^-6, 10^-15, 10',
'''(i) micro = 10^-6
(ii) deca = 10
(iii) mega = 10^6
(iv) giga = 10^9
(v) femto = 10^-15''',
['micro = 10^-6','deca = 10','mega = 10^6','giga = 10^9','femto = 10^-15'],
'Mega and micro both start with m, but mega (M) is a million times and micro (μ) is a millionth part.')

b.W('1.16',BB,'easy',2,'What are significant figures? Give one example.',
'''Significant figures are the meaningful digits in a measured value.
They include all the digits known with certainty plus one last digit that is estimated (uncertain).
Example: a volume of 11.2 mL has three significant figures. The digits 1 and 1 are certain, and the last digit 2 is uncertain.''',
['meaningful digits','known with certainty / certain digits / certain','last digit / uncertain / estimated','three significant figures / example'],
'The number of significant figures shows how precise a measurement is. More significant figures mean a more precise measurement.')

b.W('1.17',GG,'medium',3,'A drinking water sample contains 15 ppm (by mass) of chloroform, CHCl3, which is thought to cause cancer.\n(i) Write this level as a per cent by mass.\n(ii) Find the molality of chloroform in the water.\n(Molar mass of CHCl3 = 119.5 g mol^-1)',
'''15 ppm means 15 g of CHCl3 in 10^6 g of the sample.
(i) Per cent by mass = (15 ÷ 10^6) × 100 = 1.5 × 10^-3 %
(ii) The amount of CHCl3 is very small, so mass of water ≈ 10^6 g = 10^3 kg
Moles of CHCl3 = 15 ÷ 119.5 = 0.1255 mol
Molality = 0.1255 mol ÷ 10^3 kg = 1.26 × 10^-4 mol kg^-1
So the molality is about 1.3 × 10^-4 m (2 significant figures).''',
['15 g of CHCl3 in 10^6 g / 15 g in 10^6 g','1.5 × 10^-3 % / 15 × 10^-4 % / 0.0015%','0.1255 mol / 0.126 mol / 0.125 mol','1.26 × 10^-4 / 1.25 × 10^-4 / 1.255 × 10^-4 / 1.3 × 10^-4'],
'ppm is parts in 10^6 and per cent is parts in 10^2, so divide ppm by 10^4 to get per cent. A value of 1.25 × 10^-4 m is also accepted.')

b.W('1.18',BB,'easy',3,'Write each number in scientific notation.\n(i) 0.0048\n(ii) 234,000\n(iii) 8008\n(iv) 500.0\n(v) 6.0012',
'''In scientific notation a number is written as N × 10 to the power n, with N from 1 up to (but not including) 10.
(i) 0.0048 = 4.8 × 10^-3
(ii) 234,000 = 2.34 × 10^5
(iii) 8008 = 8.008 × 10^3
(iv) 500.0 = 5.000 × 10^2
(v) 6.0012 = 6.0012 × 10^0, which is just 6.0012''',
['4.8 × 10^-3','2.34 × 10^5','8.008 × 10^3','5.000 × 10^2','6.0012'],
'Moving the decimal point to the left gives a positive power; moving it to the right gives a negative power. Keep the zeros of 500.0, as they are significant.')

b.W('1.19',BB,'easy',3,'How many significant figures does each number have?\n(i) 0.0025\n(ii) 208\n(iii) 5005\n(iv) 126,000\n(v) 500.0\n(vi) 2.0034',
'''(i) 0.0025 has 2. Zeros before the first non-zero digit are not counted.
(ii) 208 has 3. A zero between non-zero digits is counted.
(iii) 5005 has 4. Both zeros are between non-zero digits.
(iv) 126,000 has 3. End zeros without a decimal point are not counted.
(v) 500.0 has 4. End zeros are counted when a decimal point is shown.
(vi) 2.0034 has 5. Both zeros are between non-zero digits.''',
['0.0025 has 2','208 has 3','5005 has 4','126,000 has 3','500.0 has 4','2.0034 has 5'],
'Look at where the zeros are: zeros at the start never count, zeros in the middle always count, and zeros at the end count only with a decimal point.')

b.W('1.20',BB,'easy',2,'Round off each number to three significant figures.\n(i) 34.216\n(ii) 10.4107\n(iii) 0.04597\n(iv) 2808',
'''(i) 34.216 → 34.2 (the next digit is 1, so 2 stays)
(ii) 10.4107 → 10.4 (the next digit is 1, so 4 stays)
(iii) 0.04597 → 0.0460 (the next digit is 7, so 459 becomes 460)
(iv) 2808 → 2810, or 2.81 × 10^3 (the next digit is 8, so 280 becomes 281)''',
['34.2','10.4','0.0460 / 4.60 × 10^-2','2810 / 2.81 × 10^3'],
'In 0.0460 the last zero must be written, because it is the third significant figure. For large numbers, scientific notation shows the figures clearly.')

b.W('1.21',CC,'medium',5,'(a) Nitrogen and oxygen combine to form different compounds. The masses that combine are:\n(i) N2: 14 g, O2: 16 g\n(ii) N2: 14 g, O2: 32 g\n(iii) N2: 28 g, O2: 32 g\n(iv) N2: 28 g, O2: 80 g\nWhich law of chemical combination does this data follow? State the law.\n(b) Fill in the blanks.\n(i) 1 km = ____ mm = ____ pm\n(ii) 1 mg = ____ kg = ____ ng\n(iii) 1 mL = ____ L = ____ dm^3',
'''(a) Fix the mass of nitrogen at 28 g and find the mass of oxygen in each case:
(i) 32 g (ii) 64 g (iii) 32 g (iv) 80 g
These masses are in the ratio 2 : 4 : 2 : 5, which is a simple whole number ratio.
So the data follows the law of multiple proportions.
Law: when two elements form more than one compound, the masses of one element that combine with a fixed mass of the other element are in a ratio of small whole numbers.
(b) (i) 1 km = 10^6 mm = 10^15 pm
(ii) 1 mg = 10^-6 kg = 10^6 ng
(iii) 1 mL = 10^-3 L = 10^-3 dm^3''',
['law of multiple proportions','fixed mass / fix the mass','2 : 4 : 2 : 5 / 32 g, 64 g, 32 g, 80 g / 2 : 4 : 5 / small whole numbers','10^6 mm = 10^15 pm / 10^15 pm','10^-6 kg = 10^6 ng / 10^-6 kg','10^-3 L = 10^-3 dm^3 / 10^-3 L'],
'Compare oxygen only after making the nitrogen mass the same. Rows (i) and (iii) have the same mass ratio, so they are the same compound.')

b.W('1.22',AA,'easy',2,'Light travels at 3.0 × 10^8 m s^-1. How far does it travel in 2.00 ns?',
'''1 ns = 10^-9 s, so time = 2.00 × 10^-9 s
Distance = speed × time
Distance = 3.0 × 10^8 m s^-1 × 2.00 × 10^-9 s
Distance = 6.0 × 10^-1 m = 0.60 m''',
['2.00 × 10^-9 s / 2 × 10^-9 s / 10^-9 s','speed × time','0.60 m / 0.600 m / 0.6 m / 6.0 × 10^-1 m / 6.00 × 10^-1 m'],
'The speed 3.0 × 10^8 has only two significant figures, so the answer is best written as 0.60 m. Writing 0.600 m would need the speed as 3.00 × 10^8.')

b.W('1.23',FF,'medium',5,'Consider the reaction A + B2 → AB2. Find the limiting reagent, if there is one, in each mixture.\n(i) 300 atoms of A + 200 molecules of B2\n(ii) 2 mol A + 3 mol B2\n(iii) 100 atoms of A + 100 molecules of B2\n(iv) 5 mol A + 2.5 mol B2\n(v) 2.5 mol A + 5 mol B2',
'''From the equation, 1 atom of A reacts with 1 molecule of B2, so 1 mol A reacts with 1 mol B2.
The one present in the smaller amount is used up first and is the limiting reagent.
(i) 200 molecules of B2 use only 200 atoms of A. B2 is limiting; 100 atoms of A are left.
(ii) 2 mol A uses only 2 mol B2. A is limiting; 1 mol B2 is left.
(iii) 100 atoms of A need exactly 100 molecules of B2. There is no limiting reagent.
(iv) 2.5 mol B2 uses only 2.5 mol A. B2 is limiting; 2.5 mol A is left.
(v) 2.5 mol A uses only 2.5 mol B2. A is limiting; 2.5 mol B2 is left.''',
['1 mol A reacts with 1 mol B2 / 1 atom of A reacts with 1 molecule of B2','B2 is limiting / B is limiting / B2 is the limiting reagent','A is limiting / A is the limiting reagent','no limiting reagent / none / neither'],
'Direct comparison of amounts works here only because the ratio is 1 : 1. For any other ratio, divide each amount by its coefficient first.')

b.W('1.24',FF,'hard',5,'Ammonia is made by the reaction N2(g) + 3H2(g) → 2NH3(g). 2.00 × 10^3 g of N2 is mixed with 1.00 × 10^3 g of H2, and the reaction goes to completion.\n(i) What mass of ammonia is formed?\n(ii) Is any reactant left over?\n(iii) If yes, which one, and what mass of it is left?\n(Molar masses: N2 = 28.0, H2 = 2.0, NH3 = 17.0 g mol^-1)',
'''(i) Moles of N2 = 2000 ÷ 28.0 = 71.43 mol
Moles of H2 = 1000 ÷ 2.0 = 500 mol
H2 needed for all the N2 = 3 × 71.43 = 214.3 mol
500 mol H2 is present, so H2 is in excess and N2 is the limiting reagent.
Moles of NH3 = 2 × 71.43 = 142.9 mol
Mass of NH3 = 142.86 × 17.0 = 2.43 × 10^3 g
(ii) Yes, one reactant is left over.
(iii) Dihydrogen (H2) is left over.
Mass of H2 used = 214.3 mol × 2.0 g mol^-1 = 429 g
Mass of H2 left = 1000 – 429 = 571 g (5.71 × 10^2 g)''',
['71.43 mol / 71.4 mol','214.3 mol / 214 mol','N2 is the limiting reagent / N2 is limiting / nitrogen is limiting','2.43 × 10^3 g / 2430 g / 2428.6 g / 2429 g','dihydrogen (H2) is left / hydrogen is left / H2 is left','571 g / 572 g / 571.4 g / 5.71 × 10^2 g / 5.72 × 10^2 g / 568 g'],
'N2 has the larger mass but it is still the limiting reagent, so always compare moles. Rounding in the middle of the working can give 572 g, which is also accepted.')

b.W('1.25',GG,'easy',2,'What is the difference between 0.50 mol Na2CO3 and 0.50 M Na2CO3? (Molar mass of Na2CO3 = 106 g mol^-1)',
'''0.50 mol Na2CO3 is an amount of substance.
Its mass is 0.50 × 106 = 53 g of Na2CO3.
0.50 M Na2CO3 is a concentration (molarity).
It means that 1 L of the solution contains 0.50 mol, that is 53 g, of Na2CO3.
So the first tells how much Na2CO3 there is, and the second tells how much there is in each litre of solution.''',
['amount of substance / number of moles','53 g','concentration / molarity','1 L of the solution / per litre / each litre of solution'],
'mol is an amount, but M means mol L^-1. With 0.50 M you must also know the volume to find the moles.')

b.W('1.26',CC,'easy',2,'10 volumes of dihydrogen gas react with 5 volumes of dioxygen gas. How many volumes of water vapour form? All volumes are measured at the same temperature and pressure.',
'''Equation: 2H2(g) + O2(g) → 2H2O(g)
By Gay Lussac's law, gases react in simple volume ratios, which match the coefficients.
2 volumes H2 + 1 volume O2 → 2 volumes H2O vapour
So 10 volumes H2 + 5 volumes O2 → 10 volumes H2O vapour
10 volumes of water vapour are formed.''',
['2H2(g) + O2(g) → 2H2O(g) / 2H2 + O2 → 2H2O','Gay Lussac / volume ratios','10 volumes of water vapour / 10 volumes / ten volumes'],
'Gas volumes do not simply add up: 10 + 5 does not give 15, because the number of molecules falls in this reaction.')

b.W('1.27',AA,'easy',3,'Convert each quantity to its SI base unit.\n(i) 28.7 pm\n(ii) 15.15 pm\n(iii) 25365 mg',
'''(i) 1 pm = 10^-12 m
28.7 pm = 28.7 × 10^-12 m = 2.87 × 10^-11 m
(ii) 15.15 pm = 15.15 × 10^-12 m = 1.515 × 10^-11 m
(iii) 1 mg = 10^-3 g = 10^-6 kg
25365 mg = 25365 × 10^-6 kg = 2.5365 × 10^-2 kg''',
['1 pm = 10^-12 m / 10^-12 m','2.87 × 10^-11 m','1.515 × 10^-11 m','10^-6 kg','2.5365 × 10^-2 kg / 0.025365 kg'],
'The base unit of mass is the kilogram, not the gram, so mg must be changed to kg.')

b.W('1.28',DD,'medium',3,'Which of these samples has the largest number of atoms?\n(i) 1 g Au(s)\n(ii) 1 g Na(s)\n(iii) 1 g Li(s)\n(iv) 1 g Cl2(g)\nAtomic masses: Au = 197, Na = 23, Li = 7, Cl = 35.5. N_A = 6.022 × 10^23 mol^-1.',
'''Number of atoms = (mass ÷ molar mass of atoms) × N_A
(i) Au: (1 ÷ 197) × 6.022 × 10^23 = 3.06 × 10^21 atoms
(ii) Na: (1 ÷ 23) × 6.022 × 10^23 = 2.62 × 10^22 atoms
(iii) Li: (1 ÷ 7) × 6.022 × 10^23 = 8.60 × 10^22 atoms
(iv) Cl2: (1 ÷ 71) × 2 × 6.022 × 10^23 = 1.70 × 10^22 atoms
So 1 g of lithium, Li(s), has the largest number of atoms.''',
['3.06 × 10^21 / 1 ÷ 197','2.62 × 10^22 / 1 ÷ 23','8.60 × 10^22 / 8.6 × 10^22 / 1 ÷ 7','1.70 × 10^22 / 1.7 × 10^22 / 1 ÷ 71','lithium / Li(s)'],
'For equal masses, the element with the smallest atomic mass has the most atoms. For Cl2, remember to multiply by 2 for atoms.')

b.W('1.29',GG,'hard',3,'The mole fraction of ethanol in a solution of ethanol in water is 0.040. Find the molarity of the solution. Take the density of water as 1 g mL^-1. The solution is dilute, so take its volume as equal to the volume of the water.',
'''Mole fraction of ethanol = n(ethanol) ÷ [n(ethanol) + n(water)] = 0.040
Take 1 L of water. Its mass is 1000 g.
n(water) = 1000 ÷ 18 = 55.55 mol
So n(ethanol) ÷ [n(ethanol) + 55.55] = 0.040
n(ethanol) × (1 – 0.040) = 0.040 × 55.55
n(ethanol) = 2.222 ÷ 0.96 = 2.31 mol
The volume of solution is taken as 1 L, so molarity = 2.31 mol L^-1 = 2.31 M''',
['mole fraction','55.55 mol / 55.5 mol / 55.56 mol / 55.55','0.96','2.31 mol L^-1 / 2.31 M / 2.31 mol / 2.3 M / 2.314 M'],
'1 L of water contains 55.55 mol. The mole fraction of water is 0.96, so the ratio of ethanol to water is 0.040 ÷ 0.96.')

b.W('1.30',DD,'easy',2,'Find the mass of a single ^12C atom in grams. (N_A = 6.022 × 10^23 mol^-1)',
'''1 mol of ^12C atoms has a mass of 12 g and contains 6.022 × 10^23 atoms.
Mass of one atom = molar mass ÷ N_A
Mass of one atom = 12 ÷ (6.022 × 10^23) = 1.993 × 10^-23 g''',
['12 g','molar mass ÷ N_A / 12 ÷ (6.022 × 10^23)','1.993 × 10^-23 g / 1.99 × 10^-23 g / 1.9927 × 10^-23 g / 1.99265 × 10^-23 g / 1.992648 × 10^-23 g'],
'One atom has a mass of 12 u. The value 12 g is for a whole mole of atoms, so divide by the Avogadro constant.')

b.W('1.31',BB,'medium',3,'How many significant figures should the answer of each calculation have?\n(i) (0.02856 × 298.15 × 0.112) ÷ 0.5785\n(ii) 5 × 5.364, where 5 is an exact (counted) number\n(iii) 0.0125 + 0.7864 + 0.0215',
'''(i) In multiplication and division, the answer has as many significant figures as the least precise number.
0.112 has the fewest, 3. So the answer has 3 significant figures (1.65).
(ii) 5 is exact, so it does not limit the answer. 5.364 has 4.
So the answer has 4 significant figures (26.82).
(iii) In addition, the answer has as many decimal places as the number with the fewest decimal places.
All three numbers have 4 decimal places. The sum is 0.8204.
So the answer has 4 significant figures.''',
['0.112 has the fewest / 0.112','3 significant figures (1.65) / 3 significant figures','5 is exact / exact number / exact','4 significant figures (26.82) / 4 significant figures','decimal places','0.8204'],
'Multiplication looks at significant figures, but addition looks at decimal places. If the 5 in (ii) were a measured value, the answer would have only 1 significant figure.')

b.W('1.32',DD,'easy',2,'Find the molar mass of naturally occurring argon from this data.\n^36Ar: molar mass 35.96755 g mol^-1, abundance 0.337%\n^38Ar: molar mass 37.96272 g mol^-1, abundance 0.063%\n^40Ar: molar mass 39.9624 g mol^-1, abundance 99.600%',
'''Average molar mass = sum of (fraction of each isotope × its molar mass)
^36Ar: 0.00337 × 35.96755 = 0.1212
^38Ar: 0.00063 × 37.96272 = 0.0239
^40Ar: 0.99600 × 39.9624 = 39.8026
Sum = 0.1212 + 0.0239 + 39.8026 = 39.9477
Molar mass of argon = 39.948 g mol^-1''',
['fraction of each isotope × its molar mass / abundance × molar mass','0.1212 / 0.121','0.0239 / 0.024','39.8026 / 39.803 / 39.80','39.948 g mol^-1 / 39.948 / 39.95 g mol^-1 / 39.9477'],
'Change each per cent to a fraction by dividing by 100. The answer is very close to 40 because almost all argon is ^40Ar.')

b.W('1.33',DD,'medium',3,'Find the number of atoms in:\n(i) 52 mol of Ar\n(ii) 52 u of He\n(iii) 52 g of He\n(Atomic mass of He = 4 u, N_A = 6.022 × 10^23 mol^-1)',
'''(i) Number of atoms = moles × N_A = 52 × 6.022 × 10^23 = 3.131 × 10^25 atoms
(ii) One He atom has a mass of 4 u.
Number of atoms = 52 u ÷ 4 u = 13 atoms
(iii) Moles of He = 52 g ÷ 4 g mol^-1 = 13 mol
Number of atoms = 13 × 6.022 × 10^23 = 7.829 × 10^24 atoms''',
['moles × N_A / 52 × 6.022 × 10^23','3.131 × 10^25 / 3.13 × 10^25','13 atoms','13 mol','7.829 × 10^24 / 7.83 × 10^24 / 7.8286 × 10^24'],
'u measures the mass of single atoms and g measures bulk samples. So 52 u of He is only 13 atoms, but 52 g of He is 13 mol of atoms.')

b.W('1.34',EE,'hard',5,'A welding gas is made of carbon and hydrogen only. A small sample burnt in oxygen gives 3.38 g of CO2 and 0.690 g of H2O, and nothing else. At STP, 10.0 L of the gas has a mass of 11.6 g. Find:\n(i) its empirical formula\n(ii) its molar mass\n(iii) its molecular formula\n(Take the molar volume of a gas at STP as 22.4 L mol^-1, for 0 °C and 1 atm.)',
'''(i) Moles of C = moles of CO2 = 3.38 ÷ 44 = 0.0768 mol
Moles of H = 2 × moles of H2O = 2 × (0.690 ÷ 18) = 0.0767 mol
C : H = 0.0768 : 0.0767 = 1 : 1
Empirical formula = CH
(ii) Moles in 10.0 L of gas = 10.0 ÷ 22.4 = 0.446 mol
Molar mass = 11.6 g ÷ 0.446 mol = 26.0 g mol^-1
(iii) Empirical formula mass of CH = 12 + 1 = 13 g mol^-1
n = 26.0 ÷ 13 = 2
Molecular formula = C2H2 (ethyne)''',
['0.0768 mol / 0.077 mol / 0.0768','0.0767 mol / 0.0767 / 2 × moles of H2O','empirical formula = CH / empirical formula CH / 1 : 1','26.0 g mol^-1 / 26 g mol^-1 / 25.98 / 26.3 g mol^-1','n = 2 / 26.0 ÷ 13 = 2','C2H2 / ethyne'],
'Each H2O has 2 H atoms, so double the moles of water. With STP as 0 °C and 1 bar (22.7 L mol^-1) the molar mass comes out as 26.3 g mol^-1, and the formula is still C2H2.')

b.W('1.35',FF,'medium',3,'Calcium carbonate reacts with hydrochloric acid:\nCaCO3(s) + 2HCl(aq) → CaCl2(aq) + CO2(g) + H2O(l)\nWhat mass of CaCO3 reacts completely with 25 mL of 0.75 M HCl? (Molar mass of CaCO3 = 100 g mol^-1)',
'''Moles of HCl = molarity × volume in litres = 0.75 × 0.025 = 0.01875 mol
From the equation, 2 mol HCl reacts with 1 mol CaCO3.
Moles of CaCO3 = 0.01875 ÷ 2 = 0.009375 mol
Mass of CaCO3 = 0.009375 mol × 100 g mol^-1 = 0.94 g''',
['0.01875 mol / 0.0188 mol / 0.01875','2 mol HCl reacts with 1 mol CaCO3 / 0.01875 ÷ 2','0.009375 mol / 0.0094 mol / 0.00938 mol','0.94 g / 0.938 g / 0.9375 g'],
'The common mistake is to miss the 2 : 1 ratio of HCl to CaCO3, which gives double the right mass.')

b.W('1.36',FF,'medium',3,'In the laboratory, chlorine is made by this reaction:\n4HCl(aq) + MnO2(s) → 2H2O(l) + MnCl2(aq) + Cl2(g)\nWhat mass of HCl reacts with 5.0 g of MnO2? (Molar masses: MnO2 = 86.9, HCl = 36.5 g mol^-1)',
'''Moles of MnO2 = 5.0 ÷ 86.9 = 0.0575 mol
From the equation, 1 mol MnO2 reacts with 4 mol HCl.
Moles of HCl = 4 × 0.0575 = 0.230 mol
Mass of HCl = 0.230 mol × 36.5 g mol^-1 = 8.4 g''',
['0.0575 mol / 0.0575 / 0.057 mol','4 mol HCl','0.230 mol / 0.23 mol','8.4 g / 8.40 g / 8.39 g'],
'Use the 1 : 4 mole ratio from the balanced equation. Here 8.4 g is the mass of pure HCl, not of the acid solution.')
