import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-1','ncert')
TC,HL,VP,ID,BF,OS,AB=range(7)
S=dict(g='solved'); I=dict(g='intext')

# ---------- Solved examples ----------
b.W('1.1',TC,'easy',2,'An aqueous solution of ethylene glycol (C2H6O2) contains 20% of the glycol by mass. Find the mole fraction of glycol and of water in it.\nMolar masses: C2H6O2 = 62, H2O = 18 g mol^-1.',
'''Take 100 g of solution. It has 20 g glycol and 80 g water.
Moles of glycol = 20 ÷ 62 = 0.3226 mol
Moles of water = 80 ÷ 18 = 4.444 mol
Mole fraction = moles of one component ÷ total moles
x(glycol) = 0.3226 ÷ (0.3226 + 4.444) = 0.068
x(water) = 1 – 0.068 = 0.932''',
['0.3226 mol / 0.322 mol / 0.323 mol / 0.32 mol','4.444 mol / 4.44 mol','moles of one component ÷ total moles / total moles','0.068','0.932'],
'You may start with any mass of solution, because mole fraction is a ratio. 100 g makes the percentages easy to use.',**S)

b.W('1.2',TC,'easy',2,'5 g of NaOH is dissolved and the solution is made up to 450 mL. What is its molarity? (Molar mass of NaOH = 40 g mol^-1)',
'''Molarity = moles of solute ÷ volume of solution in litres
Moles of NaOH = 5 g ÷ 40 g mol^-1 = 0.125 mol
Volume = 450 mL = 0.450 L
Molarity = 0.125 mol ÷ 0.450 L = 0.278 mol L^-1 (0.278 M)''',
['moles of solute ÷ volume of solution in litres / volume of solution','0.125 mol','0.450 L / 0.45 L','0.278 mol L^-1 / 0.278 M / 0.28 M'],
'Molarity uses the volume of the whole solution, not of the water added. Change mL to L before dividing.',**S)

b.W('1.3',TC,'easy',2,'75 g of benzene is used to dissolve 2.5 g of ethanoic acid (CH3COOH, molar mass 60 g mol^-1). Work out the molality of the solution.',
'''Molality = moles of solute ÷ mass of solvent in kg
Moles of ethanoic acid = 2.5 ÷ 60 = 0.0417 mol
Mass of benzene = 75 g = 0.075 kg
Molality = 0.0417 mol ÷ 0.075 kg = 0.556 mol kg^-1''',
['moles of solute ÷ mass of solvent in kg / mass of solvent','0.0417 mol / 0.0416 mol / 0.042 mol','0.075 kg','0.556 mol kg^-1 / 0.556 m / 0.56 mol kg^-1'],
'Molality uses the mass of the solvent only (75 g), not the mass of the solution (77.5 g).',**S)

b.W('1.4',HL,'medium',3,'Nitrogen gas at a partial pressure of 0.987 bar is bubbled through 1 L of water at 293 K. How many millimoles of N2 dissolve? Henry’s law constant K_H for N2 at 293 K is 76.48 kbar. (1 L of water contains 55.56 mol of water.)',
'''Henry’s law: p = K_H × x, where x is the mole fraction of the dissolved gas.
K_H = 76.48 kbar = 76480 bar
x(N2) = p ÷ K_H = 0.987 ÷ 76480 = 1.29 × 10^-5
Let n mol of N2 dissolve. Then x(N2) = n ÷ (n + 55.56).
n is very small compared with 55.56, so x(N2) = n ÷ 55.56.
n = 1.29 × 10^-5 × 55.56 = 7.17 × 10^-4 mol
n = 7.17 × 10^-4 × 1000 mmol = 0.717 mmol''',
['p = K_H × x / x = p ÷ K_H / Henry’s law','1.29 × 10^-5','n is very small / n is very small compared with 55.56 / neglect n','0.717 mmol / 0.716 mmol / 0.72 mmol'],
'Both pressures must be in the same unit before you divide. If you take 55.5 mol of water in 1 L you get 0.716 mmol, which is also fine.',**S)

b.W('1.5',VP,'hard',5,'At 298 K the vapour pressure of pure chloroform (CHCl3) is 200 mm Hg and that of pure dichloromethane (CH2Cl2) is 415 mm Hg. 25.5 g of CHCl3 is mixed with 40 g of CH2Cl2 at this temperature. Find\n(i) the vapour pressure of the solution,\n(ii) the mole fraction of each liquid in the vapour.\nMolar masses: CHCl3 = 119.5, CH2Cl2 = 85 g mol^-1.',
'''(i) Moles of CHCl3 = 25.5 ÷ 119.5 = 0.2134 mol
Moles of CH2Cl2 = 40 ÷ 85 = 0.4706 mol
Total moles = 0.6840 mol
In the liquid: x(CH2Cl2) = 0.4706 ÷ 0.6840 = 0.688 and x(CHCl3) = 1 – 0.688 = 0.312
Raoult’s law: partial pressure = mole fraction in liquid × vapour pressure of the pure liquid
p(CH2Cl2) = 0.688 × 415 = 285.5 mm Hg
p(CHCl3) = 0.312 × 200 = 62.4 mm Hg
p_total = 285.5 + 62.4 = 347.9 mm Hg
(ii) Mole fraction in vapour, y = partial pressure ÷ total pressure
y(CH2Cl2) = 285.5 ÷ 347.9 = 0.82
y(CHCl3) = 62.4 ÷ 347.9 = 0.18''',
['0.688 / 0.69','0.312 / 0.31','partial pressure = mole fraction in liquid × vapour pressure of the pure liquid / Raoult’s law','347.9 mm Hg / 348 mm Hg','0.82','0.18'],
'The vapour has more of the more volatile liquid: CH2Cl2 is 0.688 in the liquid but 0.82 in the vapour.',**S)

b.W('1.6',VP,'medium',3,'0.5 g of a non-volatile, non-electrolyte solid is dissolved in 39.0 g of benzene (molar mass 78 g mol^-1). The vapour pressure falls from 0.850 bar (pure benzene) to 0.845 bar. Find the molar mass of the solid, treating the solution as dilute.',
'''For a dilute solution: (p° – p) ÷ p° = n_2 ÷ n_1 = (w_2 × M_1) ÷ (M_2 × w_1)
Here 1 is the solvent, 2 is the solute, w is mass and M is molar mass.
Relative lowering = (0.850 – 0.845) ÷ 0.850 = 0.005 ÷ 0.850
0.005 ÷ 0.850 = (0.5 × 78) ÷ (M_2 × 39.0)
M_2 = (0.5 × 78 × 0.850) ÷ (39.0 × 0.005)
M_2 = 170 g mol^-1''',
['(p° – p) ÷ p° = n_2 ÷ n_1 / relative lowering','0.005 ÷ 0.850 / 0.00588 / 0.0059','170 g mol^-1 / 169 g mol^-1'],
'In a dilute solution the moles of solute are neglected beside the moles of solvent. Without this step the answer is 169 g mol^-1, almost the same.',**S)

b.W('1.7',BF,'easy',2,'A pan holds 1 kg of water in which 18 g of glucose (C6H12O6, molar mass 180 g mol^-1) is dissolved. At what temperature will it boil at 1.013 bar? Pure water boils at 373.15 K at this pressure and K_b of water is 0.52 K kg mol^-1.',
'''Moles of glucose = 18 ÷ 180 = 0.1 mol
Molality m = 0.1 mol ÷ 1 kg = 0.1 mol kg^-1
Elevation of boiling point: ΔT_b = K_b × m = 0.52 × 0.1 = 0.052 K
Boiling point of solution = 373.15 + 0.052 = 373.202 K''',
['0.1 mol kg^-1 / 0.1 mol','ΔT_b = K_b × m / K_b × m','0.052 K / 0.052','373.202 K / 373.20 K'],
'A non-volatile solute lowers the vapour pressure, so the solution must be heated a little more before it boils.',**S)

b.W('1.8',BF,'medium',3,'Pure benzene boils at 353.23 K. After 1.80 g of a non-volatile solute is dissolved in 90 g of benzene, the liquid boils at 354.11 K. What is the molar mass of the solute? K_b of benzene = 2.53 K kg mol^-1.',
'''ΔT_b = 354.11 – 353.23 = 0.88 K
Formula: M_2 = (K_b × w_2 × 1000) ÷ (ΔT_b × w_1), with w_2 = mass of solute and w_1 = mass of solvent in grams
M_2 = (2.53 × 1.80 × 1000) ÷ (0.88 × 90)
M_2 = 4554 ÷ 79.2 = 57.5 g mol^-1
Molar mass of the solute = 58 g mol^-1 (two significant figures)''',
['0.88 K / 0.88','(K_b × w_2 × 1000) ÷ (ΔT_b × w_1) / K_b × w_2 × 1000','58 g mol^-1 / 57.5 g mol^-1'],
'The factor 1000 changes the mass of solvent from grams to kilograms.',**S)

b.W('1.9',BF,'medium',3,'600 g of water is mixed with 45 g of ethylene glycol (C2H6O2, molar mass 62 g mol^-1). Find\n(a) the depression in freezing point,\n(b) the freezing point of the solution.\nK_f of water = 1.86 K kg mol^-1; pure water freezes at 273.15 K.',
'''(a) Moles of ethylene glycol = 45 ÷ 62 = 0.726 mol
Mass of water = 0.600 kg
Molality = 0.726 ÷ 0.600 = 1.21 mol kg^-1
ΔT_f = K_f × m = 1.86 × 1.21 = 2.25 K
(b) Freezing point = 273.15 – 2.25 = 270.90 K''',
['1.21 mol kg^-1 / 1.2 mol kg^-1','ΔT_f = K_f × m / K_f × m','2.25 K / 2.2 K / 2.3 K','270.90 K / 270.95 K / 270.9 K'],
'If the molality is cut to 1.2 mol kg^-1 first, you get 2.2 K and 270.95 K, which is also accepted. This is why glycol is used as antifreeze.',**S)

b.W('1.10',BF,'easy',2,'The freezing point of benzene drops by 0.40 K when 1.00 g of a non-electrolyte is dissolved in 50 g of it. K_f of benzene is 5.12 K kg mol^-1. Calculate the molar mass of the non-electrolyte.',
'''M_2 = (K_f × w_2 × 1000) ÷ (ΔT_f × w_1), with w_2 = mass of solute and w_1 = mass of solvent in grams
M_2 = (5.12 × 1.00 × 1000) ÷ (0.40 × 50)
M_2 = 5120 ÷ 20
M_2 = 256 g mol^-1''',
['(K_f × w_2 × 1000) ÷ (ΔT_f × w_1) / K_f × w_2 × 1000','5120 ÷ 20 / 5120','256 g mol^-1 / 256'],
'0.40 K is the drop in freezing point, not the freezing point, so use it directly as ΔT_f.',**S)

b.W('1.11',OS,'medium',3,'The osmotic pressure of 200 cm^3 of a protein solution is 2.57 × 10^-3 bar at 300 K. The solution contains 1.26 g of protein in water. Find the molar mass of the protein. (R = 0.083 L bar mol^-1 K^-1)',
'''Osmotic pressure: Π × V = n × R × T = (w_2 ÷ M_2) × R × T
So M_2 = (w_2 × R × T) ÷ (Π × V)
V = 200 cm^3 = 0.200 L
M_2 = (1.26 × 0.083 × 300) ÷ (2.57 × 10^-3 × 0.200)
M_2 = 31.374 ÷ (5.14 × 10^-4)
M_2 = 6.10 × 10^4 g mol^-1 (about 61000 g mol^-1)''',
['(w_2 × R × T) ÷ (Π × V) / Π × V = n × R × T','0.200 L / 0.2 L','6.10 × 10^4 g mol^-1 / 6.1 × 10^4 g mol^-1 / 61000 g mol^-1 / 61022 g mol^-1 / 61039 g mol^-1'],
'Osmotic pressure is the best method for proteins and polymers: it can be measured even for very dilute solutions, at room temperature.',**S)

b.W('1.12',AB,'hard',5,'Benzoic acid (C6H5COOH, molar mass 122 g mol^-1) forms dimers in benzene. When 2 g of it is dissolved in 25 g of benzene, the freezing point falls by 1.62 K. K_f of benzene is 4.9 K kg mol^-1. What percentage of the acid is associated?',
'''Observed molar mass: M_2 = (K_f × w_2 × 1000) ÷ (ΔT_f × w_1)
M_2 = (4.9 × 2 × 1000) ÷ (1.62 × 25) = 241.98 g mol^-1
van’t Hoff factor i = normal molar mass ÷ observed molar mass = 122 ÷ 241.98 = 0.504
Dimer formation: 2C6H5COOH ⇌ (C6H5COOH)2
Start with 1 mol and let x be the degree of association.
At equilibrium: monomer = 1 – x, dimer = x ÷ 2
Total moles = 1 – x + x ÷ 2 = 1 – x ÷ 2 = i
x ÷ 2 = 1 – 0.504 = 0.496
x = 0.992
Percentage association = 99.2%''',
['241.98 g mol^-1 / 242 g mol^-1','0.504 / 0.50','1 – x ÷ 2 / 1 – x + x ÷ 2','0.992 / 0.99','99.2%'],
'Dimers halve the number of particles, so i is close to 0.5 and the observed molar mass is close to double the true value.',**S)

b.W('1.13',AB,'hard',5,'0.6 mL of acetic acid (CH3COOH, density 1.06 g mL^-1, molar mass 60 g mol^-1) is dissolved in 1 L of water (mass 1 kg). The freezing point falls by 0.0205 °C. K_f of water = 1.86 K kg mol^-1. Find the van’t Hoff factor and the dissociation constant of the acid. (Take the volume of the solution as 1 L.)',
'''Mass of acid = 0.6 × 1.06 = 0.636 g
Moles of acid = 0.636 ÷ 60 = 0.0106 mol, so molality = 0.0106 mol kg^-1
ΔT_f expected without dissociation = 1.86 × 0.0106 = 0.01972 K
i = observed ΔT_f ÷ calculated ΔT_f = 0.0205 ÷ 0.01972 = 1.040
CH3COOH ⇌ H^+ + CH3COO^-
If x is the degree of dissociation: i = 1 – x + x + x = 1 + x
x = 1.040 – 1 = 0.040
K_a = [H^+][CH3COO^-] ÷ [CH3COOH] = C × x^2 ÷ (1 – x), with C = 0.0106 mol L^-1
K_a = 0.0106 × (0.040)^2 ÷ (1 – 0.040)
K_a = 1.77 × 10^-5, about 1.8 × 10^-5''',
['0.0106 mol kg^-1 / 0.0106 mol','0.01972 K / 0.0197 K','1.040 / 1.041 / 1.04','i = 1 – x + x + x = 1 + x / 1 + x','0.040 / 0.041 / 0.04','1.77 × 10^-5 / 1.86 × 10^-5 / 1.8 × 10^-5'],
'x comes from a small difference, so rounding matters: using 0.0197 K gives i = 1.041 and K_a = 1.86 × 10^-5, which is also accepted.',**S)

# ---------- Intext ----------
b.W('1.1',TC,'easy',2,'A solution is made from 22 g of benzene (C6H6) and 122 g of carbon tetrachloride (CCl4). What is the mass percentage of each liquid?',
'''Mass of solution = 22 + 122 = 144 g
Mass % = (mass of component ÷ mass of solution) × 100
Benzene: (22 ÷ 144) × 100 = 15.28%
Carbon tetrachloride: 100 – 15.28 = 84.72%''',
['144 g / 144','15.28% / 15.3%','84.72% / 84.7%'],
'Divide by the total mass of the solution, not by the mass of the other liquid.',**I)

b.W('1.2',TC,'easy',2,'A solution of benzene in carbon tetrachloride contains 30% benzene by mass. Calculate the mole fraction of benzene.\nMolar masses: C6H6 = 78, CCl4 = 154 g mol^-1.',
'''Take 100 g of solution: 30 g benzene and 70 g CCl4.
Moles of benzene = 30 ÷ 78 = 0.3846 mol
Moles of CCl4 = 70 ÷ 154 = 0.4545 mol
Total moles = 0.8391 mol
x(benzene) = 0.3846 ÷ 0.8391 = 0.458
(x(CCl4) = 1 – 0.458 = 0.542)''',
['0.3846 mol / 0.385 mol / 0.38 mol','0.4545 mol / 0.455 mol / 0.45 mol','0.458 / 0.459 / 0.46'],
'Mass per cent and mole fraction differ because the two molecules have different molar masses. Rounding the moles early gives 0.459, which is also fine.',**I)

b.W('1.3',TC,'easy',3,'Find the molarity of each solution.\n(a) 4.3 L of solution that contains 30 g of Co(NO3)2·6H2O (molar mass 291 g mol^-1)\n(b) the solution made by diluting 30 mL of 0.5 M H2SO4 to 500 mL',
'''(a) Moles of Co(NO3)2·6H2O = 30 ÷ 291 = 0.103 mol
Molarity = 0.103 mol ÷ 4.3 L = 0.024 M
(b) Dilution does not change the moles of solute: M1V1 = M2V2
0.5 × 30 = M2 × 500
M2 = 15 ÷ 500 = 0.03 M''',
['0.103 mol / 0.10 mol','0.024 M / 0.024 mol L^-1','M1V1 = M2V2 / moles of solute','0.03 M / 0.030 M'],
'Count the water of crystallisation in the molar mass of a hydrated salt. In (b) both volumes can stay in mL.',**I)

b.W('1.4',TC,'medium',3,'What mass of urea (NH2CONH2, molar mass 60 g mol^-1) is needed to prepare 2.5 kg of a 0.25 molal solution in water?',
'''0.25 molal means 0.25 mol of urea in 1 kg (1000 g) of water.
Mass of 0.25 mol urea = 0.25 × 60 = 15 g
So 15 g of urea is present in 1000 + 15 = 1015 g of solution.
Mass of urea in 2.5 kg (2500 g) of solution = (15 ÷ 1015) × 2500
= 36.95 g (about 37 g)''',
['0.25 mol of urea in 1 kg / 1 kg (1000 g) of water','15 g','1015 g','36.95 g / 36.946 g / 37 g / 36.9 g'],
'2.5 kg is the mass of the solution, not of the water. Taking it as water gives the wrong answer, 37.5 g.',**I)

b.W('1.5',TC,'medium',4,'An aqueous solution is 20% KI by mass and its density is 1.202 g mL^-1. Calculate for KI\n(a) the molality,\n(b) the molarity,\n(c) the mole fraction.\nMolar mass of KI = 166 g mol^-1.',
'''Take 100 g of solution: 20 g KI and 80 g water.
Moles of KI = 20 ÷ 166 = 0.1205 mol
(a) Molality = 0.1205 ÷ 0.080 kg = 1.51 mol kg^-1
(b) Volume of solution = mass ÷ density = 100 ÷ 1.202 = 83.19 mL = 0.08319 L
Molarity = 0.1205 ÷ 0.08319 = 1.45 mol L^-1
(c) Moles of water = 80 ÷ 18 = 4.444 mol
x(KI) = 0.1205 ÷ (0.1205 + 4.444) = 0.0264''',
['0.1205 mol / 0.120 mol / 0.12 mol','1.51 mol kg^-1 / 1.5 mol kg^-1 / 1.506 mol kg^-1','0.08319 L / 83.19 mL / 83.2 mL','1.45 mol L^-1 / 1.45 M / 1.448 mol L^-1','0.0264 / 0.0263 / 0.026'],
'Only molarity needs the density. Molality uses 80 g of water; molarity uses the volume of all 100 g of solution.',**I)

b.W('1.6',HL,'medium',3,'H2S is a poisonous gas that smells of rotten eggs. Its solubility in water at STP (273 K, gas pressure 1 bar) is 0.195 m. Calculate the Henry’s law constant K_H of H2S in water.',
'''0.195 m means 0.195 mol of H2S in 1000 g of water.
Moles of water = 1000 ÷ 18 = 55.56 mol
x(H2S) = 0.195 ÷ (0.195 + 55.56) = 0.0035
Henry’s law: p = K_H × x
K_H = p ÷ x = 1 bar ÷ 0.0035
K_H = 286 bar''',
['55.56 mol / 55.5 mol / 55.55 mol','0.0035 / 0.00350 / 0.003497','p = K_H × x / K_H = p ÷ x','286 bar / 285.7 bar / 282 bar / 285.9 bar'],
'Molality must first be changed to mole fraction, because K_H here goes with p = K_H × x. Some answers take the pressure as 0.987 bar and get 282 bar.',**I)

b.W('1.7',HL,'medium',3,'A 500 mL bottle of soda water is sealed at 298 K under CO2 at 2.5 atm. K_H for CO2 in water at 298 K is 1.67 × 10^8 Pa. What mass of CO2 is dissolved?\n(1 atm = 1.013 × 10^5 Pa; take 500 mL of soda water as 500 g of water; molar mass of CO2 = 44 g mol^-1)',
'''p(CO2) = 2.5 × 1.013 × 10^5 = 2.533 × 10^5 Pa
Henry’s law: x(CO2) = p ÷ K_H = (2.533 × 10^5) ÷ (1.67 × 10^8) = 1.517 × 10^-3
Moles of water = 500 ÷ 18 = 27.78 mol
Very little CO2 dissolves, so x(CO2) = n(CO2) ÷ 27.78
n(CO2) = 1.517 × 10^-3 × 27.78 = 0.0421 mol
Mass of CO2 = 0.0421 × 44 = 1.85 g''',
['x(CO2) = p ÷ K_H / Henry’s law','1.517 × 10^-3 / 1.52 × 10^-3','27.78 mol / 27.8 mol','0.0421 mol / 0.042 mol','1.85 g / 1.848 g / 1.854 g / 1.86 g'],
'K_H is in pascal, so change the pressure from atm to Pa first.',**I)

b.W('1.8',VP,'medium',4,'At 350 K, pure liquid A has a vapour pressure of 450 mm Hg and pure liquid B 700 mm Hg. A mixture of the two (ideal) has a total vapour pressure of 600 mm Hg. Find the composition of\n(a) the liquid,\n(b) the vapour.',
'''(a) Let x_A be the mole fraction of A in the liquid. Then x_B = 1 – x_A.
p_total = 450 × x_A + 700 × (1 – x_A)
600 = 700 – 250 × x_A
x_A = 100 ÷ 250 = 0.40 and x_B = 0.60
(b) p_A = 0.40 × 450 = 180 mm Hg
p_B = 0.60 × 700 = 420 mm Hg
Mole fraction in vapour = partial pressure ÷ total pressure
y_A = 180 ÷ 600 = 0.30
y_B = 420 ÷ 600 = 0.70''',
['0.40 / 0.4','0.60 / 0.6','180 mm Hg / 180','420 mm Hg / 420','0.30 / 0.3','0.70 / 0.7'],
'B is more volatile, so its share rises from 0.60 in the liquid to 0.70 in the vapour.',**I)

b.W('1.9',VP,'medium',3,'50 g of urea (NH2CONH2, molar mass 60 g mol^-1) is dissolved in 850 g of water at 298 K. Pure water has a vapour pressure of 23.8 mm Hg at this temperature. Find the vapour pressure of water over the solution and the relative lowering of vapour pressure.',
'''Moles of urea = 50 ÷ 60 = 0.833 mol
Moles of water = 850 ÷ 18 = 47.22 mol
Relative lowering of vapour pressure = mole fraction of solute
(p° – p) ÷ p° = 0.833 ÷ (47.22 + 0.833) = 0.0173
Lowering = 0.0173 × 23.8 = 0.41 mm Hg
Vapour pressure of solution, p = 23.8 – 0.41 = 23.4 mm Hg''',
['0.833 mol / 0.83 mol','47.22 mol / 47.2 mol','mole fraction of solute','0.0173 / 0.017','23.4 mm Hg / 23.39 mm Hg'],
'Relative lowering has no unit, because it is one pressure divided by another.',**I)

b.W('1.10',BF,'medium',3,'At a pressure of 750 mm Hg water boils at 99.63 °C. What mass of sucrose (C12H22O11, molar mass 342 g mol^-1) must be dissolved in 500 g of water so that it boils at 100 °C at this pressure? K_b of water = 0.52 K kg mol^-1.',
'''ΔT_b = 100 – 99.63 = 0.37 °C = 0.37 K
ΔT_b = K_b × m, so molality m = 0.37 ÷ 0.52 = 0.7115 mol kg^-1
Moles of sucrose in 0.500 kg of water = 0.7115 × 0.500 = 0.3558 mol
Mass of sucrose = 0.3558 × 342 = 121.7 g''',
['0.37 K / 0.37','0.7115 mol kg^-1 / 0.71 mol kg^-1 / 0.712 mol kg^-1','0.3558 mol / 0.356 mol','121.7 g / 121.67 g / 122 g'],
'A temperature difference has the same value in °C and in K, so 0.37 °C can be used as 0.37 K.',**I)

b.W('1.11',BF,'medium',3,'How much ascorbic acid (vitamin C, C6H8O6, molar mass 176 g mol^-1) must be added to 75 g of acetic acid to lower its melting point by 1.5 °C? K_f of acetic acid = 3.9 K kg mol^-1.',
'''ΔT_f = K_f × m
Molality m = 1.5 ÷ 3.9 = 0.3846 mol kg^-1
Mass of acetic acid (solvent) = 0.075 kg
Moles of ascorbic acid = 0.3846 × 0.075 = 0.02885 mol
Mass of ascorbic acid = 0.02885 × 176 = 5.08 g''',
['ΔT_f = K_f × m / K_f × m','0.3846 mol kg^-1 / 0.385 mol kg^-1 / 0.38 mol kg^-1','0.02885 mol / 0.0288 mol / 0.029 mol','5.08 g / 5.077 g / 5.1 g'],
'Here acetic acid is the solvent, so use its own K_f, not that of water.',**I)

b.W('1.12',OS,'medium',3,'1.0 g of a polymer of molar mass 185000 g mol^-1 is dissolved in 450 mL of water at 37 °C. Calculate the osmotic pressure of the solution in pascal. Take the volume of solution as 450 mL. (R = 8.314 × 10^3 Pa L K^-1 mol^-1)',
'''T = 37 + 273 = 310 K
Moles of polymer n = 1.0 ÷ 185000 = 5.405 × 10^-6 mol
V = 450 mL = 0.450 L
Osmotic pressure Π = n × R × T ÷ V
Π = (5.405 × 10^-6 × 8.314 × 10^3 × 310) ÷ 0.450
Π = 30.96 Pa (about 31 Pa)''',
['310 K','5.405 × 10^-6 mol / 5.41 × 10^-6 mol / 5.4 × 10^-6 mol','Π = n × R × T ÷ V / n × R × T','30.96 Pa / 31 Pa / 30.95 Pa / 31.0 Pa'],
'Match the units of R with the units you want: Pa and L here. Use the temperature in kelvin.',**I)

# ---------- Exercises ----------
b.W('1.1',TC,'easy',5,'What is a solution? Into which types are solutions divided? Give a short note and an example for each type.',
'''A solution is a homogeneous mixture of two or more substances. Its composition and properties are the same in every part.
The component in the largest amount is usually the solvent. It decides the physical state of the solution. The other components are solutes.
There are three types by the state of the solvent, and each has three kinds by the state of the solute (nine kinds in all).
1. Gaseous solutions (solvent is a gas)
Gas in gas: air (oxygen and nitrogen)
Liquid in gas: chloroform vapour in nitrogen
Solid in gas: camphor vapour in nitrogen
2. Liquid solutions (solvent is a liquid)
Gas in liquid: oxygen dissolved in water
Liquid in liquid: ethanol in water
Solid in liquid: glucose in water
3. Solid solutions (solvent is a solid)
Gas in solid: hydrogen in palladium
Liquid in solid: mercury in sodium (an amalgam)
Solid in solid: copper in gold''',
['homogeneous mixture','gaseous solutions','liquid solutions','solid solutions','air / oxygen and nitrogen','glucose in water / ethanol in water / oxygen dissolved in water','copper in gold / hydrogen in palladium / amalgam'],
'The state of the solvent decides the type. So oxygen in water is a liquid solution, though oxygen is a gas.')

b.W('1.2',TC,'easy',1,'Name one solid solution whose solute is a gas.',
'''Hydrogen gas dissolved in palladium metal.
Palladium (solid) is the solvent and hydrogen (gas) is the solute.''',
['hydrogen','palladium'],
'Palladium takes up a large volume of hydrogen between its atoms and still stays a solid.')

b.W('1.3',TC,'easy',4,'Write what each term means, with its formula.\n(i) Mole fraction\n(ii) Molality\n(iii) Molarity\n(iv) Mass percentage',
'''(i) Mole fraction: moles of one component divided by the total moles of all components.
x_A = n_A ÷ (n_A + n_B). It has no unit.
(ii) Molality (m): moles of solute in 1 kg of solvent.
m = moles of solute ÷ mass of solvent in kg. Unit: mol kg^-1.
(iii) Molarity (M): moles of solute in 1 litre of solution.
M = moles of solute ÷ volume of solution in L. Unit: mol L^-1.
(iv) Mass percentage: grams of a component in 100 g of solution.
Mass % = (mass of component ÷ total mass of solution) × 100''',
['divided by the total moles / total moles','1 kg of solvent / mass of solvent in kg','1 litre of solution / volume of solution in L','100 g of solution / total mass of solution'],
'Only molarity changes with temperature, because it uses volume. The other three use mass or moles.')

b.W('1.4',TC,'medium',3,'The concentrated nitric acid in a laboratory bottle is 68% HNO3 by mass in water and its density is 1.504 g mL^-1. What is its molarity? (Molar mass of HNO3 = 63 g mol^-1)',
'''Take 100 g of the acid solution. It contains 68 g of HNO3.
Moles of HNO3 = 68 ÷ 63 = 1.079 mol
Volume of solution = mass ÷ density = 100 ÷ 1.504 = 66.49 mL = 0.06649 L
Molarity = 1.079 ÷ 0.06649 = 16.23 M''',
['1.079 mol / 1.08 mol','66.49 mL / 0.06649 L / 66.5 mL','16.23 M / 16.23 mol L^-1 / 16.2 M'],
'Density belongs to the whole solution, so divide 100 g (not 68 g) by the density to get the volume.')

b.W('1.5',TC,'medium',4,'A bottle of glucose solution in water carries the label 10% w/w. Find the molality of the solution and the mole fraction of glucose and of water. If the density is 1.2 g mL^-1, find the molarity too.\nMolar masses: glucose = 180, water = 18 g mol^-1.',
'''10% w/w means 10 g of glucose in 100 g of solution, so water = 90 g.
Moles of glucose = 10 ÷ 180 = 0.05556 mol
Moles of water = 90 ÷ 18 = 5 mol
Molality = 0.05556 ÷ 0.090 kg = 0.617 mol kg^-1
x(glucose) = 0.05556 ÷ (0.05556 + 5) = 0.011 (about 0.01)
x(water) = 1 – 0.011 = 0.989 (about 0.99)
Volume of solution = 100 ÷ 1.2 = 83.33 mL = 0.08333 L
Molarity = 0.05556 ÷ 0.08333 = 0.67 mol L^-1''',
['0.617 mol kg^-1 / 0.617 m / 0.62 mol kg^-1','0.011 / 0.01','0.989 / 0.99','83.33 mL / 0.08333 L / 83.3 mL','0.67 mol L^-1 / 0.67 M / 0.667 mol L^-1'],
'w/w means mass of solute per mass of solution. The water is 90 g, not 100 g.')

b.W('1.6',TC,'hard',4,'1 g of a mixture has equal moles of Na2CO3 and NaHCO3. What volume of 0.1 M HCl, in mL, reacts completely with it? (Molar masses: Na2CO3 = 106, NaHCO3 = 84 g mol^-1)',
'''Let there be x mol of each salt.
106x + 84x = 1
x = 1 ÷ 190 = 0.005263 mol
Na2CO3 + 2HCl → 2NaCl + H2O + CO2 (needs 2x mol HCl)
NaHCO3 + HCl → NaCl + H2O + CO2 (needs x mol HCl)
Total HCl = 3x = 3 × 0.005263 = 0.01579 mol
Volume = moles ÷ molarity = 0.01579 ÷ 0.1 = 0.1579 L
Volume of HCl = 157.9 mL''',
['0.005263 mol / 0.00526 mol / 0.0053 mol','Na2CO3 + 2HCl → 2NaCl + H2O + CO2','NaHCO3 + HCl → NaCl + H2O + CO2','0.01579 mol / 0.0158 mol / 0.01578 mol','157.9 mL / 157.8 mL / 158 mL'],
'Equal moles does not mean equal masses, so do not take 0.5 g of each. One mole of Na2CO3 needs two moles of HCl.')

b.W('1.7',TC,'easy',2,'300 g of a 25% solution and 400 g of a 40% solution (both by mass, same solute) are mixed. What is the mass percentage of solute in the mixture? Give the percentage of solvent too.',
'''Solute from the first solution = 25% of 300 g = 75 g
Solute from the second solution = 40% of 400 g = 160 g
Total solute = 75 + 160 = 235 g
Total solution = 300 + 400 = 700 g
Mass % of solute = (235 ÷ 700) × 100 = 33.6%
Mass % of solvent = 100 – 33.6 = 66.4%''',
['75 g','160 g','235 g','33.6% / 33.57% / 33.5%','66.4% / 66.43% / 66.5%'],
'Do not take the simple average of 25 and 40. The masses mixed are different, so add the solute and then divide.')

b.W('1.8',TC,'medium',3,'222.6 g of ethylene glycol (C2H6O2, molar mass 62 g mol^-1) is mixed with 200 g of water to make an antifreeze. Find its molality. The density of the mixture is 1.072 g mL^-1; find its molarity as well.',
'''Moles of glycol = 222.6 ÷ 62 = 3.590 mol
Molality = 3.590 ÷ 0.200 kg = 17.95 mol kg^-1
Mass of solution = 222.6 + 200 = 422.6 g
Volume of solution = 422.6 ÷ 1.072 = 394.2 mL = 0.3942 L
Molarity = 3.590 ÷ 0.3942 = 9.11 mol L^-1''',
['3.590 mol / 3.59 mol','17.95 mol kg^-1 / 17.95 m / 18 mol kg^-1','422.6 g','394.2 mL / 0.3942 L','9.11 mol L^-1 / 9.11 M / 9.10 M / 9.1 M'],
'In a concentrated solution molality and molarity are far apart. In a very dilute water solution they are nearly equal.')

b.W('1.9',TC,'medium',3,'Tests on a drinking water sample showed 15 ppm (by mass) of chloroform (CHCl3), which may cause cancer.\n(i) Write this level as a percentage by mass.\n(ii) Find the molality of chloroform in the water. (Molar mass of CHCl3 = 119.5 g mol^-1)',
'''15 ppm means 15 g of CHCl3 in 10^6 g of the water sample.
(i) Mass % = (15 ÷ 10^6) × 100 = 1.5 × 10^-3 %
(ii) Moles of CHCl3 = 15 ÷ 119.5 = 0.1255 mol
Mass of water is nearly 10^6 g = 1000 kg, because 15 g is negligible.
Molality = 0.1255 ÷ 1000 = 1.26 × 10^-4 mol kg^-1''',
['15 g of CHCl3 in 10^6 g / 10^6 g','1.5 × 10^-3','0.1255 mol / 0.126 mol / 0.125 mol','1.26 × 10^-4 mol kg^-1 / 1.25 × 10^-4 mol kg^-1 / 1.255 × 10^-4 mol kg^-1'],
'ppm is parts in a million and per cent is parts in a hundred, so divide ppm by 10^4 to get per cent.')

b.W('1.10',ID,'medium',2,'How do the forces between molecules affect a solution of alcohol in water?',
'''Both alcohol and water have O–H groups, so both form hydrogen bonds with their own molecules.
On mixing, alcohol and water molecules also form hydrogen bonds with each other. This is why alcohol mixes with water in all proportions.
But the alcohol–water attraction is weaker than the attractions in the pure liquids.
Molecules therefore escape more easily into the vapour. The vapour pressure is higher than Raoult’s law predicts (positive deviation), and the solution boils at a lower temperature than expected.''',
['hydrogen bonds','weaker','positive deviation','vapour pressure is higher / escape more easily'],
'Compare the new A–B attraction with the old A–A and B–B ones. A weaker A–B attraction means positive deviation.')

b.W('1.11',HL,'easy',2,'Heating a liquid drives out the gas dissolved in it. Give the reason why gases become less soluble in liquids at higher temperature.',
'''Dissolving a gas in a liquid gives out heat (exothermic): gas + liquid ⇌ solution + heat
This is a dynamic equilibrium, so Le Chatelier’s principle applies.
When the temperature is raised, the equilibrium shifts in the direction that absorbs heat, which is backward.
So dissolved gas leaves the solution and the solubility falls.''',
['exothermic / gives out heat','Le Chatelier’s principle','backward / absorbs heat','solubility falls'],
'This is why cold water holds more oxygen than warm water, and why fish are more comfortable in cold water.')

b.W('1.12',HL,'easy',4,'What does Henry’s law state? Describe three of its uses.',
'''Henry’s law: at constant temperature, the partial pressure of a gas above a liquid is directly proportional to the mole fraction of the gas in the solution.
p = K_H × x, where K_H is Henry’s law constant.
Uses:
1. Soft drinks and soda water: bottles are sealed under high pressure of CO2 so that more CO2 dissolves.
2. Scuba diving: under water the high pressure makes more nitrogen dissolve in the blood. When the diver comes up, the pressure falls and nitrogen bubbles form. They block capillaries. This painful condition is called bends. Tanks are filled with air diluted with helium to avoid it.
3. High altitudes: the partial pressure of oxygen is low, so less oxygen dissolves in the blood. Climbers feel weak and cannot think clearly. This is called anoxia.''',
['directly proportional','mole fraction of the gas','p = K_H × x','soft drinks / soda water','scuba diving / bends','high altitudes / anoxia'],
'A higher K_H means a lower solubility at the same pressure.')

b.W('1.13',HL,'easy',2,'A solution that holds 6.56 × 10^-3 g of dissolved ethane is in equilibrium with ethane gas at 1 bar. What must the partial pressure of ethane be if the same volume of solvent holds 5.00 × 10^-2 g at the same temperature?',
'''By Henry’s law, the mass of gas dissolved in a fixed amount of solvent is proportional to its partial pressure: m = k × p
So m_1 ÷ p_1 = m_2 ÷ p_2
p_2 = p_1 × m_2 ÷ m_1
p_2 = 1 bar × (5.00 × 10^-2) ÷ (6.56 × 10^-3)
p_2 = 7.62 bar''',
['proportional to its partial pressure / m = k × p / Henry’s law','m_1 ÷ p_1 = m_2 ÷ p_2 / p_2 = p_1 × m_2 ÷ m_1','7.62 bar / 7.6 bar'],
'So little ethane dissolves that its mole fraction is proportional to its mass. That is why the masses can be compared directly.')

b.W('1.14',ID,'medium',4,'Explain positive deviation and negative deviation from Raoult’s law. What is the sign of Δ_mixH in each case, and why?',
'''Let the two liquids be A and B.
Positive deviation: the vapour pressure of the solution is higher than Raoult’s law predicts.
A–B attractions are weaker than A–A and B–B attractions, so molecules escape easily.
Breaking the old attractions needs more heat than the new ones give out. Heat is absorbed, so Δ_mixH is positive (Δ_mixH > 0).
Example: ethanol and acetone.
Negative deviation: the vapour pressure of the solution is lower than Raoult’s law predicts.
A–B attractions are stronger than A–A and B–B attractions, so fewer molecules escape.
The new attractions give out more heat than is used. Heat is released, so Δ_mixH is negative (Δ_mixH < 0).
Example: chloroform and acetone (a hydrogen bond forms between them).''',
['higher than Raoult’s law predicts / vapour pressure of the solution is higher','A–B attractions are weaker','Δ_mixH is positive / heat is absorbed','lower than Raoult’s law predicts / vapour pressure of the solution is lower','A–B attractions are stronger','Δ_mixH is negative / heat is released'],
'For an ideal solution the A–B attractions are about equal to A–A and B–B, so Δ_mixH = 0.')

b.W('1.15',VP,'medium',3,'A 2% (by mass) aqueous solution of a non-volatile solute has a vapour pressure of 1.004 bar at 373.15 K, the normal boiling point of water. Find the molar mass of the solute. (Vapour pressure of pure water at this temperature = 1.013 bar)',
'''Take 100 g of solution: 2 g solute and 98 g water.
Moles of water n_1 = 98 ÷ 18 = 5.444 mol
From Raoult’s law: (p° – p) ÷ p° = n_2 ÷ (n_1 + n_2), which can be written as n_2 ÷ n_1 = (p° – p) ÷ p
n_2 ÷ 5.444 = (1.013 – 1.004) ÷ 1.004 = 0.008964
n_2 = 5.444 × 0.008964 = 0.0488 mol
Molar mass = 2 ÷ 0.0488 = 41.0 g mol^-1''',
['1.013','5.444 mol / 5.44 mol','0.008964 / 0.00896 / 0.009','0.0488 mol / 0.049 mol','41.0 g mol^-1 / 41 g mol^-1 / 40.9 g mol^-1 / 41.3 g mol^-1 / 41.35 g mol^-1'],
'At the normal boiling point the vapour pressure of pure water is 1 atm = 1.013 bar. The dilute-solution formula gives 41.3 g mol^-1, which is close.')

b.W('1.16',ID,'medium',3,'26.0 g of heptane (C7H16) is mixed with 35 g of octane (C8H18). The mixture is ideal. At 373 K pure heptane has a vapour pressure of 105.2 kPa and pure octane 46.8 kPa. What is the vapour pressure of the mixture at 373 K?\nMolar masses: heptane = 100, octane = 114 g mol^-1.',
'''Moles of heptane = 26.0 ÷ 100 = 0.2600 mol
Moles of octane = 35 ÷ 114 = 0.3070 mol
Total = 0.5670 mol
x(heptane) = 0.2600 ÷ 0.5670 = 0.4586
x(octane) = 1 – 0.4586 = 0.5414
p(heptane) = 0.4586 × 105.2 = 48.24 kPa
p(octane) = 0.5414 × 46.8 = 25.34 kPa
p_total = 48.24 + 25.34 = 73.58 kPa''',
['0.4586 / 0.459 / 0.458 / 0.456 / 0.46','0.5414 / 0.541 / 0.542 / 0.544 / 0.54','48.24 kPa / 48.2 kPa','25.34 kPa / 25.3 kPa','73.58 kPa / 73.6 kPa / 73.43 kPa / 73.57 kPa'],
'The total pressure must lie between 46.8 kPa and 105.2 kPa. This is a quick check of your answer.')

b.W('1.17',VP,'easy',2,'Water has a vapour pressure of 12.3 kPa at 300 K. A non-volatile solute is dissolved in it to make a 1 molal solution. Find the vapour pressure of the solution.',
'''1 molal means 1 mol of solute in 1000 g of water.
Moles of water = 1000 ÷ 18 = 55.56 mol
x(water) = 55.56 ÷ (55.56 + 1) = 0.9823
Raoult’s law: p = p° × x(water) = 12.3 × 0.9823
p = 12.08 kPa''',
['55.56 mol / 55.5 mol / 55.55 mol','0.9823 / 0.982','p = p° × x(water) / Raoult’s law','12.08 kPa / 12.1 kPa'],
'Use the mole fraction of the solvent to get the vapour pressure. The mole fraction of the solute (0.0177) gives only the relative lowering.')

b.W('1.18',VP,'medium',3,'A non-volatile solute has molar mass 40 g mol^-1. What mass of it must be dissolved in 114 g of octane (molar mass 114 g mol^-1) so that the vapour pressure becomes 80% of that of pure octane?',
'''p = 80% of p°, so p ÷ p° = 0.80 = mole fraction of octane
Mole fraction of solute = 1 – 0.80 = 0.20
Moles of octane = 114 ÷ 114 = 1 mol
Let n be the moles of solute: n ÷ (n + 1) = 0.20
n = 0.20n + 0.20
0.80n = 0.20
n = 0.25 mol
Mass of solute = 0.25 × 40 = 10 g''',
['0.20 / 0.2','1 mol','0.25 mol / 0.25','10 g'],
'The solution is not dilute, so n cannot be neglected in n + 1. The dilute-solution formula gives 8 g, which is wrong here.')

b.W('1.19',VP,'hard',5,'30 g of a non-volatile solute in 90 g of water gives a solution of vapour pressure 2.8 kPa at 298 K. When 18 g more water is added, the vapour pressure rises to 2.9 kPa at the same temperature. Find\n(i) the molar mass of the solute,\n(ii) the vapour pressure of pure water at 298 K.',
'''Let M be the molar mass of the solute and p° the vapour pressure of pure water.
Raoult’s law can be written as (p° – p) ÷ p = n(solute) ÷ n(water)
Moles of solute = 30 ÷ M
First solution: n(water) = 90 ÷ 18 = 5 mol
(p° – 2.8) ÷ 2.8 = 30 ÷ (5M) = 6 ÷ M
p° = 2.8 + 16.8 ÷ M … (1)
Second solution: n(water) = 108 ÷ 18 = 6 mol
(p° – 2.9) ÷ 2.9 = 30 ÷ (6M) = 5 ÷ M
p° = 2.9 + 14.5 ÷ M … (2)
From (1) and (2): 16.8 ÷ M – 14.5 ÷ M = 2.9 – 2.8
2.3 ÷ M = 0.1
(i) M = 23 g mol^-1
(ii) p° = 2.8 + 16.8 ÷ 23 = 2.8 + 0.73 = 3.53 kPa''',
['(p° – p) ÷ p = n(solute) ÷ n(water) / Raoult’s law','5 mol','6 mol','23 g mol^-1 / 23','3.53 kPa / 3.53 / 3.5 kPa'],
'The solution is concentrated, so the dilute-solution formula must not be used: it gives 34 g mol^-1. Two unknowns need two equations.')

b.W('1.20',BF,'medium',3,'A 5% (by mass) solution of cane sugar (C12H22O11, molar mass 342 g mol^-1) in water freezes at 271 K. At what temperature will a 5% (by mass) solution of glucose (molar mass 180 g mol^-1) in water freeze? Pure water freezes at 273.15 K. Find K_f from the data given.',
'''In both cases 5 g of solute is present in 95 g (0.095 kg) of water.
Cane sugar: ΔT_f = 273.15 – 271 = 2.15 K
Molality = (5 ÷ 342) ÷ 0.095 = 0.1539 mol kg^-1
K_f = ΔT_f ÷ m = 2.15 ÷ 0.1539 = 13.97 K kg mol^-1
Glucose: molality = (5 ÷ 180) ÷ 0.095 = 0.2924 mol kg^-1
ΔT_f = 13.97 × 0.2924 = 4.08 K
Freezing point = 273.15 – 4.08 = 269.07 K''',
['2.15 K / 2.15','0.1539 mol kg^-1 / 0.154 mol kg^-1','0.2924 mol kg^-1 / 0.292 mol kg^-1','4.08 K / 4.09 K / 4.085 K','269.07 K / 269.06 K / 269.1 K'],
'Shortcut: for equal masses of solute, ΔT_f is inversely proportional to molar mass, so 2.15 × 342 ÷ 180 = 4.08 K. The data of this question give a K_f far above the real value for water (1.86), so do not use 1.86 here.')

b.W('1.21',BF,'hard',4,'Elements A and B form two compounds, AB2 and AB4. 1 g of AB2 dissolved in 20 g of benzene lowers its freezing point by 2.3 K. 1.0 g of AB4 in 20 g of benzene lowers it by 1.3 K. K_f of benzene is 5.1 K kg mol^-1. Find the atomic masses of A and B.',
'''M_2 = (K_f × w_2 × 1000) ÷ (ΔT_f × w_1), with w_2 = mass of solute and w_1 = mass of solvent in grams
M(AB2) = (5.1 × 1 × 1000) ÷ (2.3 × 20) = 110.87 g mol^-1
M(AB4) = (5.1 × 1 × 1000) ÷ (1.3 × 20) = 196.15 g mol^-1
Let the atomic masses be A and B.
A + 2B = 110.87
A + 4B = 196.15
Subtract: 2B = 85.28, so B = 42.64 u
A = 110.87 – 85.28 = 25.59 u''',
['110.87 g mol^-1 / 110.86 g mol^-1 / 110.9 g mol^-1','196.15 g mol^-1 / 196.2 g mol^-1','A + 2B = 110.87 / A + 2B','A + 4B = 196.15 / A + 4B','42.64 u / 42.64 / 42.6 u','25.59 u / 25.58 u / 25.6 u'],
'The two compounds differ by two B atoms, so the difference of the molar masses is 2B.')

b.W('1.22',OS,'easy',2,'One litre of a glucose solution contains 36 g of glucose (molar mass 180 g mol^-1). Its osmotic pressure at 300 K is 4.98 bar. Another glucose solution has an osmotic pressure of 1.52 bar at the same temperature. What is its concentration?',
'''Π = C × R × T, so at the same temperature Π is proportional to C.
C_1 = (36 ÷ 180) mol in 1 L = 0.2 mol L^-1
Π_1 ÷ Π_2 = C_1 ÷ C_2
C_2 = 0.2 × 1.52 ÷ 4.98
C_2 = 0.061 mol L^-1''',
['Π = C × R × T / Π is proportional to C','0.2 mol L^-1 / 0.2 M / 0.20 mol L^-1','0.061 mol L^-1 / 0.061 M / 0.0610 mol L^-1'],
'R and T cancel in the ratio, so you do not need the value of R.')

b.W('1.23',ID,'easy',5,'Which attractive force between the particles is the most important in each pair?\n(i) n-hexane and n-octane\n(ii) I2 and CCl4\n(iii) NaClO4 and water\n(iv) methanol and acetone\n(v) acetonitrile (CH3CN) and acetone (C3H6O)',
'''(i) n-hexane and n-octane: London dispersion forces, because both molecules are non-polar.
(ii) I2 and CCl4: London dispersion forces, because both molecules are non-polar.
(iii) NaClO4 and water: ion–dipole interaction, between Na^+ and ClO4^- ions and polar water molecules.
(iv) Methanol and acetone: hydrogen bonding, between the O–H hydrogen of methanol and the C=O oxygen of acetone.
(v) Acetonitrile and acetone: dipole–dipole interaction, because both molecules are polar but neither has H joined to N or O.''',
['London dispersion forces / dispersion forces','non-polar','ion–dipole interaction / ion–dipole','hydrogen bonding / hydrogen bond','dipole–dipole interaction / dipole–dipole'],
'First ask if ions are present, then if H is joined to N, O or F, then if the molecules are polar. If none fits, only dispersion forces are left.')

b.W('1.24',HL,'medium',3,'Put these in order of increasing solubility in n-octane and give reasons: cyclohexane, KCl, CH3OH, CH3CN.',
'''Increasing solubility in n-octane: KCl < CH3OH < CH3CN < cyclohexane
n-Octane is a non-polar solvent. Like dissolves like, so the less polar the solute, the more it dissolves.
KCl is ionic. Octane cannot attract its ions strongly enough to break the crystal, so it is practically insoluble.
CH3OH is polar and its molecules are held together by hydrogen bonds, so it dissolves only a little.
CH3CN is polar but has no hydrogen bonds between its molecules, so it dissolves more than CH3OH.
Cyclohexane is non-polar like octane. Both have dispersion forces, so it mixes completely.''',
['KCl < CH3OH < CH3CN < cyclohexane','non-polar solvent / non-polar','like dissolves like','KCl is ionic / ionic','hydrogen bonds'],
'Solute–solvent attractions must be able to replace the solute–solute attractions. In octane only dispersion forces are available.')

b.W('1.25',HL,'medium',3,'Sort these compounds into insoluble, partially soluble and highly soluble in water, with reasons.\n(i) phenol\n(ii) toluene\n(iii) formic acid\n(iv) ethylene glycol\n(v) chloroform\n(vi) pentanol',
'''Insoluble: toluene and chloroform. They cannot form strong hydrogen bonds with water.
Partially soluble: phenol and pentanol. The –OH group forms hydrogen bonds with water, but the large hydrocarbon part (C6H5 or C5H11) does not mix with water.
Highly soluble: formic acid and ethylene glycol. They are small and form many hydrogen bonds with water.''',
['insoluble: toluene and chloroform / toluene and chloroform','partially soluble: phenol and pentanol / phenol and pentanol','highly soluble: formic acid and ethylene glycol / formic acid and ethylene glycol','hydrogen bonds','large hydrocarbon part'],
'Balance the two parts of the molecule: –OH or –COOH groups help it dissolve in water, a bigger hydrocarbon part hinders it.')

b.W('1.26',TC,'medium',2,'Water from a salt lake has a density of 1.25 g mL^-1. Each kilogram of this lake water contains 92 g of Na^+ ions. What is the molarity of Na^+ in the lake? (Atomic mass of Na = 23)',
'''Moles of Na^+ in 1 kg of lake water = 92 ÷ 23 = 4 mol
Volume of 1 kg of lake water = 1000 g ÷ 1.25 g mL^-1 = 800 mL = 0.800 L
Molarity = 4 mol ÷ 0.800 L = 5 mol L^-1 (5 M)''',
['4 mol','800 mL / 0.800 L / 0.8 L','5 mol L^-1 / 5 M'],
'The 1 kg here is lake water, that is, the solution. Some copies print the answer as 5 m; the correct unit is 5 M, because molarity was asked.')

b.W('1.27',HL,'easy',2,'CuS has a solubility product K_sp of 6 × 10^-16. What is the highest molarity of CuS that its solution in water can have?',
'''CuS(s) ⇌ Cu^2+(aq) + S^2-(aq)
Let the solubility be s mol L^-1. Then [Cu^2+] = [S^2-] = s
K_sp = s × s = s^2
s = √(6 × 10^-16) = 2.45 × 10^-8 mol L^-1
The highest molarity is 2.45 × 10^-8 M.''',
['CuS(s) ⇌ Cu^2+(aq) + S^2-(aq) / Cu^2+(aq) + S^2-(aq)','K_sp = s × s = s^2 / K_sp = s × s','2.45 × 10^-8 mol L^-1 / 2.45 × 10^-8 M / 2.4 × 10^-8 M'],
'A solution has its highest molarity when it is saturated, and then the ion product equals K_sp.')

b.W('1.28',TC,'easy',1,'450 g of acetonitrile (CH3CN) dissolves 6.5 g of aspirin (C9H8O4). Find the mass percentage of aspirin in the solution.',
'''Mass of solution = 6.5 + 450 = 456.5 g
Mass % of aspirin = (6.5 ÷ 456.5) × 100 = 1.424%''',
['456.5 g','1.424% / 1.42% / 1.4%'],
'Add the mass of the solute to the solvent before dividing. Dividing by 450 g gives 1.44%, which is wrong.')

b.W('1.29',TC,'medium',3,'Nalorphene (C19H21NO3) is a medicine related to morphine. The usual dose is 1.5 mg. What mass of a 1.5 × 10^-3 m aqueous solution gives this dose?\nAtomic masses: C = 12, H = 1, N = 14, O = 16.',
'''Molar mass = 19 × 12 + 21 × 1 + 14 + 3 × 16 = 311 g mol^-1
Moles in one dose = 1.5 × 10^-3 g ÷ 311 g mol^-1 = 4.823 × 10^-6 mol
Molality = moles of solute ÷ mass of water in kg
Mass of water = 4.823 × 10^-6 ÷ (1.5 × 10^-3) = 3.215 × 10^-3 kg = 3.215 g
Mass of solution = 3.215 g + 0.0015 g = 3.2 g''',
['311 g mol^-1 / 311','4.823 × 10^-6 mol / 4.82 × 10^-6 mol / 4.8 × 10^-6 mol','3.215 g / 3.22 g / 3.21 g','3.2 g'],
'Here m stands for molality. The drug adds only 1.5 mg, so the mass of the solution is almost the same as the mass of the water.')

b.W('1.30',TC,'easy',2,'250 mL of a 0.15 M solution of benzoic acid (C6H5COOH, molar mass 122 g mol^-1) in methanol is to be made. What mass of benzoic acid is needed?',
'''Moles needed = molarity × volume in litres = 0.15 × 0.250 = 0.0375 mol
Mass = 0.0375 mol × 122 g mol^-1 = 4.575 g''',
['molarity × volume in litres / molarity × volume','0.0375 mol / 0.0375','4.575 g / 4.58 g / 4.6 g'],
'The solvent (methanol) does not matter here, because molarity uses only the volume of the solution.')

b.W('1.31',AB,'medium',3,'Equal moles of acetic acid, trichloroacetic acid and trifluoroacetic acid are dissolved in equal masses of water. The depression in freezing point increases in this order. Explain why.',
'''Depression in freezing point depends on the number of particles: ΔT_f = i × K_f × m. K_f and m are the same here, so only i (the van’t Hoff factor) differs.
i is larger when the acid is more ionised, that is, when it is stronger.
Cl and F pull electrons (–I effect). This weakens the O–H bond and stabilises the carboxylate ion, so the acid ionises more.
F is more electronegative than Cl, so its –I effect is stronger. CH3COOH has no such atom.
Acid strength: CH3COOH < CCl3COOH < CF3COOH
Number of particles, and so ΔT_f, follows the same order.''',
['number of particles','more ionised / ionises more','–I effect / pull electrons','F is more electronegative than Cl / more electronegative','CH3COOH < CCl3COOH < CF3COOH'],
'A colligative property does not depend on what the acid is, only on how many particles it gives.')

b.W('1.32',AB,'hard',5,'10 g of 2-chlorobutanoic acid, CH3CH2CHClCOOH (molar mass 122.5 g mol^-1), is dissolved in 250 g of water. Find the depression in freezing point.\nK_a = 1.4 × 10^-3, K_f of water = 1.86 K kg mol^-1. Take molarity equal to molality.',
'''Moles of acid = 10 ÷ 122.5 = 0.08163 mol
Molality = 0.08163 ÷ 0.250 = 0.3265 mol kg^-1
CH3CH2CHClCOOH ⇌ CH3CH2CHClCOO^- + H^+
If α is the degree of dissociation and C the concentration, K_a = C × α^2 ÷ (1 – α). As α is small, K_a = C × α^2.
α = √(K_a ÷ C) = √(1.4 × 10^-3 ÷ 0.3265) = 0.0655
van’t Hoff factor i = 1 + α = 1.0655
ΔT_f = i × K_f × m = 1.0655 × 1.86 × 0.3265
ΔT_f = 0.65 K''',
['0.3265 mol kg^-1 / 0.326 mol kg^-1 / 0.33 mol kg^-1','√(K_a ÷ C) / K_a = C × α^2','0.0655 / 0.065 / 0.066','1.0655 / 1.065 / 1.066','0.65 K / 0.65 / 0.647 K / 0.650 K'],
'The acid is weak but not very weak, so each mole gives about 1.07 mol of particles. Without i you would get 0.61 K.')

b.W('1.33',AB,'hard',5,'500 g of water contains 19.5 g of fluoroacetic acid, CH2FCOOH (molar mass 78 g mol^-1). The solution freezes 1.0 °C below pure water. Calculate the van’t Hoff factor and the dissociation constant K_a of the acid.\nK_f of water = 1.86 K kg mol^-1. Take molarity equal to molality.',
'''Moles of acid = 19.5 ÷ 78 = 0.25 mol
Molality = 0.25 ÷ 0.500 = 0.50 mol kg^-1
ΔT_f calculated (no dissociation) = 1.86 × 0.50 = 0.93 K
i = observed ΔT_f ÷ calculated ΔT_f = 1.0 ÷ 0.93 = 1.0753
CH2FCOOH ⇌ CH2FCOO^- + H^+
i = 1 + α, so degree of dissociation α = 0.0753
K_a = C × α^2 ÷ (1 – α)
K_a = 0.50 × (0.0753)^2 ÷ (1 – 0.0753)
K_a = 3.07 × 10^-3''',
['0.50 mol kg^-1 / 0.5 mol kg^-1 / 0.50 m','0.93 K / 0.93','1.0753 / 1.075 / 1.08','0.0753 / 0.075','3.07 × 10^-3 / 3.0 × 10^-3 / 3.06 × 10^-3 / 3.1 × 10^-3'],
'i is only a little more than 1, so the acid is weak: about 7.5% of it is ionised.')

b.W('1.34',VP,'easy',3,'25 g of glucose (molar mass 180 g mol^-1) is dissolved in 450 g of water at 293 K. Pure water has a vapour pressure of 17.535 mm Hg at 293 K. What is the vapour pressure of the solution?',
'''Moles of glucose = 25 ÷ 180 = 0.1389 mol
Moles of water = 450 ÷ 18 = 25 mol
x(water) = 25 ÷ (25 + 0.1389) = 0.9945
p = p° × x(water) = 17.535 × 0.9945
p = 17.44 mm Hg''',
['0.1389 mol / 0.139 mol / 0.14 mol','25 mol','0.9945 / 0.994 / 0.995','17.44 mm Hg / 17.4 mm Hg'],
'Glucose is non-volatile, so all the vapour comes from water. The drop is very small because the solution is dilute.')

b.W('1.35',HL,'easy',2,'Henry’s law constant K_H for methane in benzene at 298 K is 4.27 × 10^5 mm Hg. Find the solubility of methane in benzene, as a mole fraction, at 298 K when the pressure of methane is 760 mm Hg.',
'''Henry’s law: p = K_H × x, where x is the mole fraction of methane in the solution.
x = p ÷ K_H = 760 ÷ (4.27 × 10^5)
x = 1.78 × 10^-3''',
['p = K_H × x / x = p ÷ K_H','1.78 × 10^-3 / 178 × 10^-5 / 0.00178'],
'K_H is in mm Hg, a pressure unit, so p ÷ K_H has no unit. It is a mole fraction, not a molality.')

b.W('1.36',VP,'hard',4,'100 g of liquid A (molar mass 140 g mol^-1) is dissolved in 1000 g of liquid B (molar mass 180 g mol^-1). Pure B has a vapour pressure of 500 torr and the solution has a total vapour pressure of 475 torr. Find\n(i) the vapour pressure of A in the solution,\n(ii) the vapour pressure of pure A.',
'''Moles of A = 100 ÷ 140 = 0.7143 mol
Moles of B = 1000 ÷ 180 = 5.5556 mol
Total = 6.2699 mol
x_A = 0.7143 ÷ 6.2699 = 0.1139
x_B = 1 – 0.1139 = 0.8861
p_B = 500 × 0.8861 = 443.05 torr
(i) p_A = p_total – p_B = 475 – 443.05 = 31.95 torr, about 32 torr
(ii) p_A = p°_A × x_A, where p°_A is the vapour pressure of pure A
p°_A = 31.95 ÷ 0.1139 = 280.5 torr''',
['0.1139 / 0.114 / 0.11','0.8861 / 0.886 / 0.89','443.05 torr / 443 torr','32 torr / 31.95 torr / 31.96 torr / 32.0 torr','280.5 torr / 280.6 torr / 280.7 torr / 281 torr / 280 torr'],
'p_A is a small difference of two large numbers, so rounding changes the last digit: 280.5 to 280.7 torr are all accepted.')

b.W('1.37',ID,'hard',5,'At 328 K the vapour pressure of pure acetone is 741.8 mm Hg and that of pure chloroform is 632.8 mm Hg.\n(i) Take the mixture as ideal and plot p_total, p(chloroform) and p(acetone) against x(acetone).\n(ii) On the same graph plot the measured values below.\n(iii) Does the mixture show positive or negative deviation from ideal behaviour?\n| 100 × x(acetone) | p(acetone) in mm Hg | p(chloroform) in mm Hg |\n| 0 | 0 | 632.8 |\n| 11.8 | 54.9 | 548.1 |\n| 23.4 | 110.1 | 469.4 |\n| 36.0 | 202.4 | 359.7 |\n| 50.8 | 322.7 | 257.7 |\n| 58.2 | 405.9 | 193.6 |\n| 64.5 | 454.1 | 161.2 |\n| 72.1 | 521.1 | 120.7 |',
'''(i) Ideal lines, from Raoult’s law. All three are straight lines.
p(acetone) = 741.8 × x: from 0 (x = 0) to 741.8 mm Hg (x = 1)
p(chloroform) = 632.8 × (1 – x): from 632.8 mm Hg (x = 0) to 0 (x = 1)
p_total = 632.8 + 109.0 × x: from 632.8 to 741.8 mm Hg
(ii) Measured total = p(acetone) + p(chloroform). Compare it with the ideal total.
| x(acetone) | measured p_total in mm Hg | ideal p_total in mm Hg |
| 0 | 632.8 | 632.8 |
| 0.118 | 603.0 | 645.7 |
| 0.234 | 579.5 | 658.3 |
| 0.360 | 562.1 | 672.0 |
| 0.508 | 580.4 | 688.2 |
| 0.582 | 599.5 | 696.2 |
| 0.645 | 615.3 | 703.1 |
| 0.721 | 641.8 | 711.4 |
(iii) All the measured curves lie below the ideal lines, so the mixture shows negative deviation.
Reason: a hydrogen bond forms between the H of chloroform and the O of acetone. These attractions are stronger than those in the pure liquids, so fewer molecules escape.''',
['straight lines / Raoult’s law','632.8 + 109.0 × x / p_total','below the ideal lines','negative deviation','hydrogen bond'],
'If the measured total is below the straight line, the deviation is negative; if it is above, the deviation is positive.',aimg='c12-1-N37s')

b.W('1.38',ID,'medium',4,'80 g of benzene is mixed with 100 g of toluene at 300 K to give an ideal solution. The vapour pressures of the pure liquids at 300 K are 50.71 mm Hg (benzene) and 32.06 mm Hg (toluene). Find the mole fraction of benzene in the vapour.\nMolar masses: benzene = 78, toluene = 92 g mol^-1.',
'''Moles of benzene = 80 ÷ 78 = 1.0256 mol
Moles of toluene = 100 ÷ 92 = 1.0870 mol
In the liquid: x(benzene) = 1.0256 ÷ 2.1126 = 0.4855 and x(toluene) = 0.5145
p(benzene) = 0.4855 × 50.71 = 24.62 mm Hg
p(toluene) = 0.5145 × 32.06 = 16.49 mm Hg
p_total = 24.62 + 16.49 = 41.11 mm Hg
In the vapour: y(benzene) = 24.62 ÷ 41.11 = 0.60
(y(toluene) = 0.40)''',
['0.4855 / 0.486 / 0.485 / 0.49','24.62 mm Hg / 24.6 mm Hg','16.49 mm Hg / 16.5 mm Hg','41.11 mm Hg / 41.1 mm Hg','0.60 / 0.6 / 0.599'],
'Benzene is more volatile, so its mole fraction is higher in the vapour (0.60) than in the liquid (0.49).')

b.W('1.39',HL,'medium',3,'Air has about 20% oxygen and 79% nitrogen by volume. Water at 298 K is in equilibrium with air at a total pressure of 10 atm. K_H at 298 K is 3.30 × 10^7 mm Hg for oxygen and 6.51 × 10^7 mm Hg for nitrogen. Find the mole fraction of each gas dissolved in the water. (1 atm = 760 mm Hg)',
'''Total pressure = 10 × 760 = 7600 mm Hg
In a gas mixture, volume % = mole %, so partial pressure = fraction × total pressure.
p(O2) = 0.20 × 7600 = 1520 mm Hg
p(N2) = 0.79 × 7600 = 6004 mm Hg
Henry’s law: x = p ÷ K_H
x(O2) = 1520 ÷ (3.30 × 10^7) = 4.61 × 10^-5
x(N2) = 6004 ÷ (6.51 × 10^7) = 9.22 × 10^-5''',
['7600 mm Hg','1520 mm Hg','6004 mm Hg','4.61 × 10^-5 / 4.6 × 10^-5','9.22 × 10^-5 / 9.2 × 10^-5'],
'N2 is about four times as plentiful as O2 in air but only twice as plentiful in water, because O2 is more soluble (lower K_H).')

b.W('1.40',AB,'medium',3,'What amount of CaCl2 must be present in 2.5 L of an aqueous solution so that its osmotic pressure is 0.75 atm at 27 °C? The van’t Hoff factor i of CaCl2 here is 2.47. (R = 0.0821 L atm K^-1 mol^-1; molar mass of CaCl2 = 111 g mol^-1)',
'''Π = i × n × R × T ÷ V, where n = moles of CaCl2
T = 27 + 273 = 300 K
n = Π × V ÷ (i × R × T)
n = (0.75 × 2.5) ÷ (2.47 × 0.0821 × 300)
n = 1.875 ÷ 60.84 = 0.0308 mol
Mass = 0.0308 × 111 = 3.42 g''',
['Π = i × n × R × T ÷ V / n = Π × V ÷ (i × R × T)','300 K','0.0308 mol / 0.03 mol / 0.031 mol','3.42 g / 3.4 g'],
'Full dissociation of CaCl2 would give i = 3. The value 2.47 shows that the ions do not all act as separate particles.')

b.W('1.41',AB,'medium',3,'25 mg of K2SO4 (molar mass 174 g mol^-1) is dissolved in water to give 2 L of solution at 25 °C. Assume that it dissociates completely. Find the osmotic pressure. (R = 0.0821 L atm K^-1 mol^-1)',
'''K2SO4 → 2K^+ + SO4^2-
One formula unit gives 3 ions, so i = 3
Moles of K2SO4 = 0.025 g ÷ 174 g mol^-1 = 1.437 × 10^-4 mol
T = 25 + 273 = 298 K
Π = i × n × R × T ÷ V
Π = (3 × 1.437 × 10^-4 × 0.0821 × 298) ÷ 2
Π = 5.27 × 10^-3 atm''',
['K2SO4 → 2K^+ + SO4^2-','i = 3 / 3 ions','1.437 × 10^-4 mol / 1.44 × 10^-4 mol','298 K','5.27 × 10^-3 atm / 5.3 × 10^-3 atm'],
'For a salt that ionises completely, i is the number of ions from one formula unit. Forgetting i gives one third of the right answer.')
