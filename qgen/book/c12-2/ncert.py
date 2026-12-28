import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-2','ncert')
AA,BB,CC,DD,EE,FF,GG,HH=range(8)
S=dict(g='solved'); T=dict(g='intext'); N=dict(g='exercise')

# ---------- Solved examples ----------
b.W('2.1',BB,'medium',3,'A galvanic cell works by this reaction at 298 K:\nMg(s) + 2Ag^+(0.0001 M) → Mg^2+(0.130 M) + 2Ag(s)\nIts standard cell potential E°_cell is 3.17 V. Write the cell notation and find E_cell.\n(Use 2.303RT ÷ F = 0.059 V)',
'''Mg is oxidised, so it is the anode and is written on the left. Ag^+ is reduced, so silver is the cathode and is written on the right.
Cell: Mg(s) | Mg^2+(0.130 M) || Ag^+(0.0001 M) | Ag(s)
Two electrons are transferred, so n = 2.
Nernst equation: E_cell = E°_cell – (0.059 ÷ n) log ([Mg^2+] ÷ [Ag^+]^2)
[Mg^2+] ÷ [Ag^+]^2 = 0.130 ÷ (0.0001)^2 = 1.30 × 10^7
log (1.30 × 10^7) = 7.114
E_cell = 3.17 – (0.059 ÷ 2) × 7.114 = 3.17 – 0.21
E_cell = 2.96 V''',
['Mg(s) | Mg^2+(0.130 M) || Ag^+(0.0001 M) | Ag(s) / Mg | Mg^2+ || Ag^+ | Ag','n = 2','[Mg^2+] ÷ [Ag^+]^2 / Nernst equation','2.96 V / 2.96'],
'The concentration of Ag^+ is squared because the balanced equation has 2Ag^+. Solids do not appear in the Nernst equation.',**S)

b.W('2.2',CC,'medium',3,'For the reaction Cu(s) + 2Ag^+(aq) → Cu^2+(aq) + 2Ag(s), the standard cell potential is 0.46 V at 298 K. What is the equilibrium constant K_c?\n(Use 2.303RT ÷ F = 0.059 V)',
'''At equilibrium E_cell = 0, so the Nernst equation becomes E°_cell = (0.059 ÷ n) log K_c.
Cu loses 2 electrons and 2Ag^+ gain them, so n = 2.
log K_c = n × E°_cell ÷ 0.059 = (2 × 0.46) ÷ 0.059 = 15.593
K_c = antilog 15.593 = 3.92 × 10^15''',
['E_cell = 0 / cell potential is zero at equilibrium','n = 2','15.593 / 15.6 / 15.59','3.92 × 10^15 / 3.9 × 10^15'],
'A cell potential of less than half a volt already gives a huge K_c. Take the antilog of 15.593; if you cut the log to 15.6 first, you get 3.98 × 10^15.',**S)

b.W('2.3',CC,'easy',2,'The Daniell cell has E°_cell = 1.1 V. Its reaction is Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s). Find the standard Gibbs energy change Δ_rG° of this reaction. (F = 96487 C mol^-1)',
'''Formula: Δ_rG° = –nFE°_cell
Zn gives 2 electrons to Cu^2+, so n = 2.
Δ_rG° = –2 × 96487 C mol^-1 × 1.1 V
= –212271 J mol^-1 (1 C × 1 V = 1 J)
= –212.27 kJ mol^-1''',
['Δ_rG° = –nFE°_cell / –nFE°','n = 2','–212.27 kJ mol^-1 / 212.27 kJ / 212.3 kJ / 212271 J'],
'A positive E°_cell always gives a negative Δ_rG°, so the reaction is spontaneous. Some copies of the book print –21227 J mol^-1; the correct value is –212271 J mol^-1.',**S)

b.W('2.4',DD,'medium',4,'A conductivity cell has a resistance of 100 Ω when it holds 0.1 mol L^-1 KCl, whose conductivity is 1.29 S m^-1. The same cell shows 520 Ω with 0.02 mol L^-1 KCl. For the 0.02 mol L^-1 solution, find (i) the conductivity and (ii) the molar conductivity.',
'''Step 1: Cell constant G* = conductivity × resistance
G* = 1.29 S m^-1 × 100 Ω = 129 m^-1 (= 1.29 cm^-1)
Step 2: The cell is the same, so G* is the same.
Conductivity κ = G* ÷ R = 129 m^-1 ÷ 520 Ω = 0.248 S m^-1 (= 0.248 × 10^-2 S cm^-1)
Step 3: Concentration c = 0.02 mol L^-1 = 0.02 × 1000 mol m^-3 = 20 mol m^-3
Molar conductivity Λ_m = κ ÷ c = 0.248 S m^-1 ÷ 20 mol m^-3 = 124 × 10^-4 S m^2 mol^-1
Λ_m = 124 S cm^2 mol^-1''',
['conductivity × resistance','129 m^-1 / 1.29 cm^-1','0.248 S m^-1 / 0.00248 S cm^-1 / 0.248 × 10^-2 S cm^-1','124 S cm^2 mol^-1 / 124 × 10^-4 S m^2 mol^-1 / 0.0124 S m^2 mol^-1'],
'The cell constant belongs to the cell, not to the solution. Find it from the known solution and use it for the other one.',**S)

b.W('2.5',DD,'medium',4,'A column of 0.05 mol L^-1 NaOH solution is 50 cm long and 1 cm in diameter. Its electrical resistance is 5.55 × 10^3 Ω. Find its resistivity, conductivity and molar conductivity. (π = 3.14)',
'''Radius = 1 cm ÷ 2 = 0.5 cm
Area of cross-section A = πr^2 = 3.14 × (0.5)^2 = 0.785 cm^2
Resistance R = ρ × l ÷ A, so resistivity ρ = R × A ÷ l
ρ = (5.55 × 10^3 Ω × 0.785 cm^2) ÷ 50 cm = 87.135 Ω cm
Conductivity κ = 1 ÷ ρ = 1 ÷ 87.135 = 0.01148 S cm^-1
Molar conductivity Λ_m = (κ × 1000) ÷ c
Λ_m = (0.01148 × 1000) ÷ 0.05 = 229.6 S cm^2 mol^-1''',
['0.785 cm^2','87.135 Ω cm / 87.1 / 0.871 Ω m','0.01148 S cm^-1 / 0.0115 / 1.148 S m^-1','229.6 S cm^2 mol^-1 / 229.5 / 229.6 × 10^-4 S m^2 mol^-1'],
'Use the radius, not the diameter, in πr^2. Conductivity is simply the inverse of resistivity.',**S)

b.W('2.6',DD,'hard',5,'''The molar conductivity Λ_m of KCl was measured at 298 K for four dilute solutions:
| c (mol L^-1) | Λ_m (S cm^2 mol^-1) |
| 0.000198 | 148.61 |
| 0.000309 | 148.29 |
| 0.000521 | 147.81 |
| 0.000989 | 147.09 |
Show that Λ_m plotted against √c gives a straight line. Then find the limiting molar conductivity Λ°_m and the constant A for KCl.''',
'''For a strong electrolyte: Λ_m = Λ°_m – A√c. This is a straight line with slope –A and intercept Λ°_m.
First find √c for each solution:
| √c (c in mol L^-1) | Λ_m (S cm^2 mol^-1) |
| 0.01407 | 148.61 |
| 0.01758 | 148.29 |
| 0.02283 | 147.81 |
| 0.03145 | 147.09 |
The four points lie almost exactly on one straight line (see the graph).
Slope = (147.09 – 148.61) ÷ (0.03145 – 0.01407) = –1.52 ÷ 0.01738 = –87.46
So A = 87.46, with Λ_m in S cm^2 mol^-1 and c in mol L^-1
Intercept: Λ°_m = Λ_m + A√c = 148.61 + 87.46 × 0.01407 = 149.84
Λ°_m = 149.8 S cm^2 mol^-1, which is about 150 S cm^2 mol^-1''',
['Λ_m = Λ°_m – A√c / intercept','straight line','slope = / slope','87.46 / 87.5 / 87.4','149.8 / 150 / 150.0'],
'The intercept is the molar conductivity at zero concentration. If you read it from a hand-drawn graph, 150 S cm^2 mol^-1 is also fine. This method works only for strong electrolytes.',aimg='c12-2-S06s',**S)

b.W('2.7',EE,'easy',2,'Use the limiting molar conductivities of the ions to find Λ°_m of (i) CaCl2 and (ii) MgSO4.\nλ° in S cm^2 mol^-1: Ca^2+ = 119.0, Mg^2+ = 106.0, Cl^- = 76.3, SO4^2- = 160.0',
'''Kohlrausch’s law: Λ°_m of an electrolyte is the sum of the λ° values of all its ions.
(i) CaCl2 gives one Ca^2+ and two Cl^- ions.
Λ°_m = λ°(Ca^2+) + 2λ°(Cl^-) = 119.0 + 2 × 76.3 = 119.0 + 152.6 = 271.6 S cm^2 mol^-1
(ii) MgSO4 gives one Mg^2+ and one SO4^2- ion.
Λ°_m = λ°(Mg^2+) + λ°(SO4^2-) = 106.0 + 160.0 = 266.0 S cm^2 mol^-1''',
['Kohlrausch’s law / Kohlrausch / sum of the λ° values','2λ°(Cl^-) / 2 × 76.3 / 152.6','271.6 S cm^2 mol^-1 / 271.6','266.0 S cm^2 mol^-1 / 266 S cm^2 mol^-1 / 266'],
'Multiply each ion’s value by the number of those ions in the formula. CaCl2 has two Cl^- ions.',**S)

b.W('2.8',EE,'easy',2,'Find the limiting molar conductivity of acetic acid (HAc) from these Λ°_m values in S cm^2 mol^-1:\nHCl = 425.9, NaAc = 91.0, NaCl = 126.4\n(Ac^- is the acetate ion.)',
'''By Kohlrausch’s law, Λ°_m(HAc) = λ°(H^+) + λ°(Ac^-).
Add HCl and NaAc, then take away NaCl. The Na^+ and Cl^- terms cancel.
Λ°_m(HAc) = Λ°_m(HCl) + Λ°_m(NaAc) – Λ°_m(NaCl)
= 425.9 + 91.0 – 126.4
= 390.5 S cm^2 mol^-1''',
['λ°(H^+) + λ°(Ac^-) / Kohlrausch’s law','Λ°_m(HCl) + Λ°_m(NaAc) – Λ°_m(NaCl) / 425.9 + 91.0 – 126.4','390.5 S cm^2 mol^-1 / 390.5'],
'Acetic acid is a weak electrolyte, so its Λ°_m cannot be read from a graph against √c. It is found from three strong electrolytes.',**S)

b.W('2.9',EE,'medium',4,'A 0.001028 mol L^-1 solution of acetic acid has a conductivity of 4.95 × 10^-5 S cm^-1. The limiting molar conductivity of the acid is 390.5 S cm^2 mol^-1. Work out its dissociation constant.',
'''Step 1: Molar conductivity Λ_m = (κ × 1000) ÷ c
Λ_m = (4.95 × 10^-5 × 1000) ÷ 0.001028 = 48.15 S cm^2 mol^-1
Step 2: Degree of dissociation α = Λ_m ÷ Λ°_m
α = 48.15 ÷ 390.5 = 0.1233
Step 3: Dissociation constant K_a = cα^2 ÷ (1 – α)
K_a = 0.001028 × (0.1233)^2 ÷ (1 – 0.1233)
K_a = 1.78 × 10^-5 mol L^-1''',
['48.15 S cm^2 mol^-1 / 48.15 / 48.2','α = Λ_m ÷ Λ°_m / degree of dissociation','0.1233 / 0.123','cα^2 ÷ (1 – α)','1.78 × 10^-5'],
'Here α is about 12%, so 1 – α cannot be taken as 1. Keep it in the formula.',**S)

b.W('2.10',FF,'easy',3,'A current of 1.5 A is passed through CuSO4 solution for 10 minutes. How much copper is deposited at the cathode? (Molar mass of Cu = 63 g mol^-1, F = 96487 C mol^-1)',
'''Time = 10 × 60 = 600 s
Charge Q = current × time = 1.5 A × 600 s = 900 C
Cathode reaction: Cu^2+(aq) + 2e^- → Cu(s)
So 2 mol of electrons (2 × 96487 C) deposits 1 mol of Cu, which is 63 g.
Mass of Cu = (63 × 900) ÷ (2 × 96487) = 0.2938 g''',
['900 C','Cu^2+(aq) + 2e^- → Cu(s) / Cu^2+ + 2e^- → Cu','2 × 96487 / 2 mol of electrons','0.2938 g / 0.294 g / 0.29 g'],
'Change minutes to seconds before finding the charge. One Cu^2+ ion needs two electrons, so divide by 2F, not by F.',**S)

# ---------- Intext ----------
b.W('2.1',AA,'medium',3,'You are given a magnesium rod and all the usual laboratory solutions. Describe how you would find the standard electrode potential of the Mg^2+ | Mg electrode.',
'''Make a cell from the magnesium electrode and a standard hydrogen electrode (SHE).
Magnesium half-cell: a Mg rod dipped in 1 M Mg^2+ solution (for example MgSO4) at 298 K.
SHE: platinum coated with platinum black in 1 M H^+ solution, with H2 gas at 1 bar bubbled over it. Its potential is taken as zero.
Join the two solutions with a salt bridge and connect the electrodes through a high-resistance voltmeter.
Cell: Mg(s) | Mg^2+(1 M) || H^+(1 M) | H2(g, 1 bar) | Pt(s)
The voltmeter shows that Mg is the negative electrode, so Mg is the anode.
E°_cell = E°(cathode) – E°(anode) = 0 – E°(Mg^2+|Mg)
The reading is about 2.37 V, so E°(Mg^2+|Mg) = –2.37 V''',
['standard hydrogen electrode / SHE','1 M Mg^2+','Mg(s) | Mg^2+(1 M) || H^+(1 M) | H2(g, 1 bar) | Pt(s) / Mg | Mg^2+ || H^+ | H2 | Pt','Mg is the anode / Mg is the negative electrode','E°_cell = E°(cathode) – E°(anode) / 0 – E°(Mg^2+|Mg)'],
'One electrode potential cannot be measured alone. We always measure the difference from a reference electrode, and the SHE is fixed at 0 V.',**T)

b.W('2.2',AA,'easy',2,'A student wants to keep copper sulphate solution in a zinc container. Is this safe for the container? Explain with E° values.\nE°(Zn^2+|Zn) = –0.76 V, E°(Cu^2+|Cu) = 0.34 V',
'''No, copper sulphate solution cannot be stored in a zinc pot.
Zinc has the lower electrode potential, so it is the stronger reducing agent. It loses electrons to Cu^2+ ions.
Reaction: Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s)
E°_cell = E°(Cu^2+|Cu) – E°(Zn^2+|Zn) = 0.34 – (–0.76) = 1.10 V
E°_cell is positive, so the reaction is spontaneous. The zinc pot slowly dissolves and copper is deposited on it.''',
['No, copper sulphate solution cannot be stored / cannot be stored / no','Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s) / Zn + Cu^2+ → Zn^2+ + Cu / zinc displaces copper','1.10 V / 1.1 V','spontaneous / E°_cell is positive'],
'A metal displaces another metal from its salt solution if its own E° is lower.',**T)

b.W('2.3',AA,'medium',3,'''Some standard reduction potentials are listed below. Pick any three species that can oxidise Fe^2+ to Fe^3+ under standard conditions, and explain your choice.
Fe^3+ | Fe^2+: +0.77 V
F2 | F^-: +2.87 V
MnO4^-, H^+ | Mn^2+: +1.51 V
Cl2 | Cl^-: +1.36 V
Cr2O7^2-, H^+ | Cr^3+: +1.33 V
Br2 | Br^-: +1.09 V
Ag^+ | Ag: +0.80 V
I2 | I^-: +0.54 V
Cu^2+ | Cu: +0.34 V''',
'''Fe^2+ must lose an electron: Fe^2+(aq) → Fe^3+(aq) + e^-
The oxidising agent takes this electron, so it acts as the cathode.
E°_cell = E°(oxidising agent) – 0.77 V
This must be positive, so the oxidising agent needs E° greater than 0.77 V.
Three suitable species are F2, Cl2 and Br2.
MnO4^- and Cr2O7^2- in acid, and Ag^+, also work.
I2 and Cu^2+ cannot do it because their E° values are below 0.77 V.''',
['greater than 0.77 V / more than 0.77 V / higher than 0.77 V / E°_cell = E°(oxidising agent) – 0.77 V','F2, Cl2 and Br2 / F2 / Cl2 / Br2 / MnO4^- / Cr2O7^2- / Ag^+','positive / E°_cell is positive'],
'A species can oxidise the reduced form of any couple that has a lower E° than its own. Any three from F2, Cl2, Br2, acidified MnO4^-, acidified Cr2O7^2- and Ag^+ get full marks.',**T)

b.W('2.4',BB,'easy',2,'A hydrogen electrode (H2 gas at 1 bar, 298 K) dips into a solution of pH 10. Find its electrode potential. (Use 2.303RT ÷ F = 0.059 V)',
'''pH = 10, so [H^+] = 10^-10 M
Electrode reaction: H^+(aq) + e^- → ½H2(g), so n = 1
Nernst equation: E = E° – (0.059 ÷ 1) log (1 ÷ [H^+])
log (1 ÷ [H^+]) = pH = 10, and E° = 0 V
E = 0 – 0.059 × 10 = –0.59 V''',
['10^-10 M / 10^-10','H^+(aq) + e^- → ½H2(g) / H^+ + e^- → ½H2 / 2H^+ + 2e^- → H2 / n = 1','E = E° – (0.059 ÷ 1) log (1 ÷ [H^+]) / E = –0.059 × pH / Nernst equation','–0.59 V / –0.591 V'],
'For a hydrogen electrode at 1 bar, E = –0.059 × pH. A higher pH makes the potential more negative.',**T)

b.W('2.5',BB,'medium',3,'The reaction below runs in a galvanic cell at 298 K. What is the emf of the cell?\nNi(s) + 2Ag^+(0.002 M) → Ni^2+(0.160 M) + 2Ag(s)\nE°_cell = 1.05 V. (Use 2.303RT ÷ F = 0.059 V)',
'''Ni loses 2 electrons, so n = 2.
Nernst equation: E_cell = E°_cell – (0.059 ÷ 2) log ([Ni^2+] ÷ [Ag^+]^2)
[Ni^2+] ÷ [Ag^+]^2 = 0.160 ÷ (0.002)^2 = 4.0 × 10^4
log (4.0 × 10^4) = 4.602
E_cell = 1.05 – 0.0295 × 4.602 = 1.05 – 0.136
E_cell = 0.914 V, or about 0.91 V''',
['n = 2','[Ni^2+] ÷ [Ag^+]^2','4.0 × 10^4 / 4 × 10^4 / 40000','0.914 V / 0.91 V'],
'The product ion is concentrated and Ag^+ is dilute, so the emf is lower than E°_cell. Do not forget to square [Ag^+].',**T)

b.W('2.6',CC,'medium',4,'A cell runs on this reaction at 298 K, with E°_cell = 0.236 V:\n2Fe^3+(aq) + 2I^-(aq) → 2Fe^2+(aq) + I2(s)\nFind (i) the standard Gibbs energy change and (ii) the equilibrium constant.\n(F = 96487 C mol^-1, R = 8.314 J K^-1 mol^-1)',
'''2Fe^3+ gain 2 electrons and 2I^- lose 2 electrons, so n = 2.
(i) Δ_rG° = –nFE°_cell
= –2 × 96487 × 0.236 = –45542 J mol^-1
= –45.54 kJ mol^-1
(ii) Δ_rG° = –2.303RT log K_c
log K_c = 45542 ÷ (2.303 × 8.314 × 298) = 45542 ÷ 5706 = 7.981
K_c = antilog 7.981 = 9.6 × 10^7''',
['n = 2','Δ_rG° = –nFE°_cell / –nFE°','–45.54 kJ mol^-1 / 45.54 kJ / 45.5 kJ / 45.55 kJ','Δ_rG° = –2.303RT log K_c / log K_c','9.6 × 10^7 / 9.62 × 10^7 / 9.57 × 10^7 / 1.0 × 10^8 / 10^8'],
'K_c is the antilog of a number, so a small rounding in the log changes it a lot. With the short form log K_c = nE° ÷ 0.059 you get 8.0 and K_c = 1.0 × 10^8, which is also accepted.',**T)

b.W('2.7',DD,'easy',2,'When water is added to an electrolyte solution, its conductivity becomes smaller. Give the reason.',
'''Conductivity is the conductance of a unit volume (1 cm^3) of the solution.
It depends on how many ions are present in that unit volume.
On dilution the total volume increases, so the number of ions per unit volume decreases.
Fewer ions carry the current in each cm^3, so the conductivity falls.''',
['unit volume / 1 cm^3','number of ions per unit volume decreases / number of ions per unit volume / fewer ions'],
'This is true for both strong and weak electrolytes. Do not mix it up with molar conductivity, which increases on dilution.',**T)

b.W('2.8',EE,'medium',2,'Water ionises only slightly, so its limiting molar conductivity Λ°_m cannot be measured directly. Suggest a way to find it.',
'''Use Kohlrausch’s law of independent migration of ions.
Λ°_m(H2O) = λ°(H^+) + λ°(OH^-)
Measure Λ°_m of three strong electrolytes: HCl, NaOH and NaCl. For each one, plot Λ_m against √c and extend the line to zero concentration.
Then combine them so that Na^+ and Cl^- cancel:
Λ°_m(H2O) = Λ°_m(HCl) + Λ°_m(NaOH) – Λ°_m(NaCl)''',
['Kohlrausch’s law / Kohlrausch','λ°(H^+) + λ°(OH^-)','HCl, NaOH and NaCl / strong electrolytes','Λ°_m(HCl) + Λ°_m(NaOH) – Λ°_m(NaCl)'],
'With λ°(H^+) = 349.6 and λ°(OH^-) = 199.1 S cm^2 mol^-1, the answer is 548.7 S cm^2 mol^-1.',**T)

b.W('2.9',EE,'medium',3,'Methanoic acid, HCOOH, has Λ_m = 46.1 S cm^2 mol^-1 at a concentration of 0.025 mol L^-1. Find its degree of dissociation and its dissociation constant.\nλ°(H^+) = 349.6 S cm^2 mol^-1, λ°(HCOO^-) = 54.6 S cm^2 mol^-1',
'''Step 1: Λ°_m(HCOOH) = λ°(H^+) + λ°(HCOO^-) = 349.6 + 54.6 = 404.2 S cm^2 mol^-1
Step 2: Degree of dissociation α = Λ_m ÷ Λ°_m = 46.1 ÷ 404.2 = 0.114
Step 3: K_a = cα^2 ÷ (1 – α)
= 0.025 × (0.114)^2 ÷ (1 – 0.114)
= 3.67 × 10^-4 mol L^-1''',
['404.2 S cm^2 mol^-1 / 404.2','α = Λ_m ÷ Λ°_m','0.114 / 11.4%','cα^2 ÷ (1 – α)','3.67 × 10^-4 / 3.7 × 10^-4'],
'Λ°_m comes from adding the ion values; Λ_m is the measured value. Their ratio tells what part of the acid has ionised.',**T)

b.W('2.10',FF,'easy',2,'A metal wire carries a current of 0.5 A for 2 hours. How many electrons pass through it?\n(F = 96500 C mol^-1, N_A = 6.022 × 10^23 mol^-1)',
'''Time = 2 × 60 × 60 = 7200 s
Charge Q = current × time = 0.5 A × 7200 s = 3600 C
96500 C is the charge on 1 mol of electrons, that is 6.022 × 10^23 electrons.
Number of electrons = (3600 ÷ 96500) × 6.022 × 10^23
= 2.25 × 10^22 electrons''',
['7200 s','3600 C','6.022 × 10^23','2.25 × 10^22 / 2.246 × 10^22 / 2.247 × 10^22'],
'You can also divide 3600 C by the charge on one electron, 1.602 × 10^-19 C. The answer is the same.',**T)

b.W('2.11',FF,'easy',2,'Name some metals that are obtained from their compounds by electrolysis. Why is electrolysis used for them?',
'''Metals extracted by electrolysis: sodium (Na), potassium (K), lithium (Li), calcium (Ca), magnesium (Mg) and aluminium (Al).
These metals have very negative E° values, so they are very strong reducing agents.
Their ions are very hard to reduce with chemical reducing agents such as carbon.
So their molten salts or oxides are electrolysed, and the metal forms at the cathode.''',
['sodium (Na) / potassium (K) / calcium (Ca) / sodium','magnesium (Mg) / magnesium','aluminium (Al) / aluminium','very negative E° / strong reducing agents / hard to reduce'],
'Molten compounds are used, not aqueous solutions, because in water H2 would form at the cathode in place of these metals.',**T)

b.W('2.12',FF,'easy',2,'Acidified dichromate is reduced as follows:\nCr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O\nHow many coulombs of charge are needed to reduce 1 mol of Cr2O7^2-? (F = 96500 C mol^-1)',
'''The equation shows that 1 mol of Cr2O7^2- needs 6 mol of electrons.
Charge on 1 mol of electrons = 1 F = 96500 C
Charge needed = 6 F = 6 × 96500 C
= 579000 C = 5.79 × 10^5 C''',
['6 mol of electrons / 6 F','6 × 96500','5.79 × 10^5 C / 579000 C / 578922 C'],
'Each Cr goes from +6 to +3 and gains 3 electrons. The ion has two Cr atoms, so 6 electrons are needed.',**T)

b.W('2.13',GG,'medium',3,'A discharged lead storage battery is connected to a charger. Write the reaction at each electrode and the overall reaction during charging. Name the substances used up and the substances formed.',
'''Charging is the reverse of discharging. An outside source drives the current, so the battery works as an electrolytic cell.
Cathode (reduction): PbSO4(s) + 2e^- → Pb(s) + SO4^2-(aq)
Anode (oxidation): PbSO4(s) + 2H2O(l) → PbO2(s) + SO4^2-(aq) + 4H^+(aq) + 2e^-
Overall: 2PbSO4(s) + 2H2O(l) → Pb(s) + PbO2(s) + 2H2SO4(aq)
Used up: lead sulphate (PbSO4) and water.
Formed: lead (Pb), lead dioxide (PbO2) and sulphuric acid (H2SO4).''',
['PbSO4(s) + 2e^- → Pb(s) + SO4^2-(aq) / PbSO4 + 2e^- → Pb + SO4^2-','PbSO4(s) + 2H2O(l) → PbO2(s) + SO4^2-(aq) + 4H^+(aq) + 2e^- / PbSO4 + 2H2O → PbO2 + SO4^2- + 4H^+ + 2e^-','2PbSO4(s) + 2H2O(l) → Pb(s) + PbO2(s) + 2H2SO4(aq) / 2PbSO4 + 2H2O → Pb + PbO2 + 2H2SO4','reverse of discharging / electrolytic cell'],
'Sulphuric acid is made again during charging, so the acid becomes more concentrated and denser. This is how the charge of the battery can be checked.',**T)

b.W('2.14',GG,'easy',1,'Hydrogen is a common fuel for fuel cells. Name two other substances that can be used as the fuel.',
'''Methane (CH4) and methanol (CH3OH) can be used as fuels in fuel cells.
They are oxidised at the anode while oxygen is reduced at the cathode.''',
['methane (CH4) / methane / CH4','methanol (CH3OH) / methanol / CH3OH'],
'A fuel cell changes the energy of combustion of a fuel directly into electrical energy. Any fuel that can be oxidised at the anode may be used.',**T)

b.W('2.15',HH,'medium',3,'Rusting of iron can be treated as the working of a tiny electrochemical cell on the iron surface. Explain this with the reactions at the anode and the cathode.\nE°(Fe^2+|Fe) = –0.44 V; E° for O2, H^+ | H2O = 1.23 V',
'''CO2 from the air dissolves in the water film on iron and gives H^+ ions. This water film is the electrolyte.
Anode: one spot on the iron loses electrons.
2Fe(s) → 2Fe^2+(aq) + 4e^-
The electrons move through the metal to another spot, which acts as the cathode.
Cathode: O2(g) + 4H^+(aq) + 4e^- → 2H2O(l)
Overall: 2Fe(s) + O2(g) + 4H^+(aq) → 2Fe^2+(aq) + 2H2O(l)
E°_cell = 1.23 – (–0.44) = 1.67 V, so the reaction is spontaneous.
Oxygen of the air then oxidises Fe^2+ to Fe^3+, which forms rust, hydrated iron(III) oxide, Fe2O3.xH2O.''',
['2Fe(s) → 2Fe^2+(aq) + 4e^- / Fe → Fe^2+ + 2e^- / anode','O2(g) + 4H^+(aq) + 4e^- → 2H2O(l) / O2 + 4H^+ + 4e^- → 2H2O','electrons move through the metal','1.67 V / spontaneous','hydrated iron(III) oxide / Fe2O3.xH2O / hydrated ferric oxide'],
'A cell needs an anode, a cathode, a metal path for electrons and an electrolyte. A wet iron surface has all four.',**T)

# ---------- Exercises ----------
b.W('2.1',AA,'easy',2,'Each of these metals can push another one out of its salt solution: Al, Cu, Fe, Mg, Zn. Arrange them so that every metal displaces the ones after it.\nE° (V): Al^3+|Al = –1.66, Cu^2+|Cu = 0.34, Fe^2+|Fe = –0.44, Mg^2+|Mg = –2.37, Zn^2+|Zn = –0.76',
'''A metal with a lower (more negative) E° loses electrons more easily. It displaces a metal with a higher E° from its salt solution.
So arrange the metals from the lowest E° to the highest E°:
Mg (–2.37 V), Al (–1.66 V), Zn (–0.76 V), Fe (–0.44 V), Cu (0.34 V)
Order: Mg > Al > Zn > Fe > Cu''',
['lower (more negative) E° / lower E° / more negative','Mg > Al > Zn > Fe > Cu / Mg, Al, Zn, Fe, Cu'],
'For example, Zn displaces Cu and Fe from solution, but it cannot displace Al or Mg.',**N)

b.W('2.2',AA,'easy',2,'Put the metals K, Ag, Hg, Mg and Cr in increasing order of reducing power.\nE° (V): K^+|K = –2.93, Ag^+|Ag = 0.80, Hg^2+|Hg = 0.79, Mg^2+|Mg = –2.37, Cr^3+|Cr = –0.74',
'''A reducing agent gives away electrons. The lower the reduction potential E°, the more easily the metal is oxidised, so the stronger it is as a reducing agent.
Arrange from the highest E° to the lowest E°:
Ag (0.80 V), Hg (0.79 V), Cr (–0.74 V), Mg (–2.37 V), K (–2.93 V)
Increasing reducing power: Ag < Hg < Cr < Mg < K''',
['lower the reduction potential / lower E° / more negative E°','Ag < Hg < Cr < Mg < K / Ag, Hg, Cr, Mg, K'],
'Reducing power goes opposite to E°: silver has the highest E° here and is the weakest reducing agent.',**N)

b.W('2.3',AA,'medium',4,'A galvanic cell is based on the reaction Zn(s) + 2Ag^+(aq) → Zn^2+(aq) + 2Ag(s). Write its cell notation and draw the cell. Then answer:\n(i) Which electrode carries the negative charge?\n(ii) What carries the current in the cell?\n(iii) What reaction takes place at each electrode?',
'''Zn is oxidised (anode) and Ag^+ is reduced (cathode).
Cell: Zn(s) | Zn^2+(aq) || Ag^+(aq) | Ag(s) (see the picture)
(i) The zinc electrode is negatively charged, because zinc atoms leave electrons on it when they form Zn^2+.
(ii) In the outer wire, electrons carry the current. They flow from zinc to silver. Inside the solutions and the salt bridge, ions carry the current.
(iii) Anode: Zn(s) → Zn^2+(aq) + 2e^-
Cathode: 2Ag^+(aq) + 2e^- → 2Ag(s)''',
['Zn(s) | Zn^2+(aq) || Ag^+(aq) | Ag(s) / Zn | Zn^2+ || Ag^+ | Ag','zinc electrode is negatively charged / zinc / Zn','electrons carry the current / electrons','ions carry the current / ions','Zn(s) → Zn^2+(aq) + 2e^- / Zn → Zn^2+ + 2e^-','2Ag^+(aq) + 2e^- → 2Ag(s) / Ag^+ + e^- → Ag'],
'In a galvanic cell the anode is the negative electrode. The conventional current flows opposite to the electrons, from silver to zinc in the outer wire.',aimg='c12-2-N03s',**N)

b.W('2.4',CC,'hard',5,'Two galvanic cells use these reactions at 298 K:\n(i) 2Cr(s) + 3Cd^2+(aq) → 2Cr^3+(aq) + 3Cd(s)\n(ii) Fe^2+(aq) + Ag^+(aq) → Fe^3+(aq) + Ag(s)\nFor each one find E°_cell, Δ_rG° and the equilibrium constant K.\nE° (V): Cr^3+|Cr = –0.74, Cd^2+|Cd = –0.40, Ag^+|Ag = 0.80, Fe^3+|Fe^2+ = 0.77\n(F = 96500 C mol^-1, R = 8.314 J K^-1 mol^-1)',
'''Formulas: E°_cell = E°(cathode) – E°(anode); Δ_rG° = –nFE°_cell; log K = –Δ_rG° ÷ (2.303RT)
At 298 K, 2.303RT = 2.303 × 8.314 × 298 = 5706 J mol^-1
(i) Cr is oxidised and Cd^2+ is reduced.
E°_cell = –0.40 – (–0.74) = 0.34 V
2Cr lose 6 electrons, so n = 6.
Δ_rG° = –6 × 96500 × 0.34 = –196860 J mol^-1 = –196.86 kJ mol^-1
log K = 196860 ÷ 5706 = 34.50
K = 3.2 × 10^34
(ii) Fe^2+ is oxidised and Ag^+ is reduced.
E°_cell = 0.80 – 0.77 = 0.03 V
One electron is transferred, so n = 1.
Δ_rG° = –1 × 96500 × 0.03 = –2895 J mol^-1 = –2.895 kJ mol^-1
log K = 2895 ÷ 5706 = 0.507
K = 3.2''',
['0.34 V','n = 6','–196.86 kJ mol^-1 / 196.86 kJ / 196.9 kJ','3.2 × 10^34 / 3.1 × 10^34 / 3.12 × 10^34 / 3.17 × 10^34 / 3.8 × 10^34','0.03 V','–2.895 kJ mol^-1 / 2.895 kJ / 2.9 kJ','K = 3.2 / 3.2'],
'K in part (i) depends strongly on rounding. The short form log K = nE° ÷ 0.059 gives 34.58 and K = 3.8 × 10^34, so any value from 3.1 to 3.8 × 10^34 is fine.',**N)

b.W('2.5',BB,'hard',5,'Write the Nernst equation and find the emf at 298 K for each cell:\n(i) Mg(s) | Mg^2+(0.001 M) || Cu^2+(0.0001 M) | Cu(s)\n(ii) Fe(s) | Fe^2+(0.001 M) || H^+(1 M) | H2(g, 1 bar) | Pt(s)\n(iii) Sn(s) | Sn^2+(0.050 M) || H^+(0.020 M) | H2(g, 1 bar) | Pt(s)\n(iv) Pt(s) | Br^-(0.010 M) | Br2(l) || H^+(0.030 M) | H2(g, 1 bar) | Pt(s)\nE° (V): Mg^2+|Mg = –2.37, Cu^2+|Cu = 0.34, Fe^2+|Fe = –0.44, Sn^2+|Sn = –0.14, Br2|Br^- = 1.09\n(Use 2.303RT ÷ F = 0.059 V)',
'''In every cell n = 2, so E_cell = E°_cell – (0.059 ÷ 2) log Q = E°_cell – 0.0295 log Q
(i) Mg + Cu^2+ → Mg^2+ + Cu
E°_cell = 0.34 – (–2.37) = 2.71 V
E_cell = 2.71 – 0.0295 log ([Mg^2+] ÷ [Cu^2+]) = 2.71 – 0.0295 log (0.001 ÷ 0.0001)
= 2.71 – 0.0295 × 1 = 2.68 V
(ii) Fe + 2H^+ → Fe^2+ + H2
E°_cell = 0 – (–0.44) = 0.44 V
E_cell = 0.44 – 0.0295 log ([Fe^2+] × p(H2) ÷ [H^+]^2) = 0.44 – 0.0295 log (0.001)
= 0.44 + 0.0885 = 0.53 V
(iii) Sn + 2H^+ → Sn^2+ + H2
E°_cell = 0 – (–0.14) = 0.14 V
E_cell = 0.14 – 0.0295 log ([Sn^2+] × p(H2) ÷ [H^+]^2) = 0.14 – 0.0295 log (0.050 ÷ (0.020)^2)
= 0.14 – 0.0295 log 125 = 0.14 – 0.062 = 0.078 V, about 0.08 V
(iv) 2Br^- + 2H^+ → Br2 + H2
E°_cell = 0 – 1.09 = –1.09 V
E_cell = –1.09 – 0.0295 log (p(H2) ÷ ([Br^-]^2 × [H^+]^2)) = –1.09 – 0.0295 log (1 ÷ ((0.010)^2 × (0.030)^2))
= –1.09 – 0.0295 log (1.11 × 10^7) = –1.09 – 0.208 = –1.298 V''',
['2.68 V','0.53 V','0.078 V / 0.08 V','–1.298 V / –1.30 V','[Mg^2+] ÷ [Cu^2+]','n = 2'],
'The emf of cell (iv) is negative, so the reaction does not go in the direction written. In a real cell the hydrogen electrode would be the anode and the bromine electrode the cathode.',**N)

b.W('2.6',CC,'medium',3,'Silver oxide button cells power watches. The cell reaction is\nZn(s) + Ag2O(s) + H2O(l) → Zn^2+(aq) + 2Ag(s) + 2OH^-(aq)\nFind E°_cell and Δ_rG°.\nZn^2+(aq) + 2e^- → Zn(s), E° = –0.76 V\nAg2O(s) + H2O(l) + 2e^- → 2Ag(s) + 2OH^-(aq), E° = 0.344 V\n(F = 96500 C mol^-1)',
'''Anode: Zn(s) → Zn^2+(aq) + 2e^-
Cathode: Ag2O(s) + H2O(l) + 2e^- → 2Ag(s) + 2OH^-(aq)
E°_cell = E°(cathode) – E°(anode) = 0.344 – (–0.76) = 1.104 V
Two electrons are transferred, so n = 2.
Δ_rG° = –nFE°_cell = –2 × 96500 × 1.104 = –213072 J mol^-1
Δ_rG° = –213.1 kJ mol^-1''',
['1.104 V / 1.10 V / 1.1 V','n = 2','Δ_rG° = –nFE°_cell / –nFE°','–213.1 kJ mol^-1 / 213.1 kJ / 213.07 kJ / 213.04 kJ / 212.3 kJ / 213 kJ'],
'Silver is present as solid Ag2O, not as Ag^+ ions, so the Ag^+|Ag value of 0.80 V must not be used. Some copies of the book print 1.56 V, which comes from that value; the correct value is 1.10 V.',**N)

b.W('2.7',DD,'medium',5,'What is meant by (i) the conductivity and (ii) the molar conductivity of an electrolyte solution? How does each one change when the concentration changes?',
'''(i) Conductivity (κ) is the conductance of a solution placed between two electrodes of unit area (1 cm^2) that are unit distance (1 cm) apart. It is the inverse of resistivity. Unit: S cm^-1 or S m^-1.
(ii) Molar conductivity (Λ_m) is the conducting power of all the ions given by 1 mol of electrolyte. It is the conductance of the volume of solution that holds 1 mol of electrolyte, kept between large electrodes that are unit distance apart.
Λ_m = κ ÷ c. Unit: S cm^2 mol^-1 or S m^2 mol^-1.
Change of κ: conductivity decreases on dilution, for strong and weak electrolytes, because the number of ions per unit volume decreases.
Change of Λ_m: molar conductivity increases on dilution, because the volume that holds 1 mol of electrolyte increases more than κ decreases.
Strong electrolyte: Λ_m increases slowly and follows Λ_m = Λ°_m – A√c. The plot against √c is a straight line in dilute solution.
Weak electrolyte: Λ_m is low at higher concentration and rises steeply near zero concentration, because the degree of dissociation increases.''',
['unit area / 1 cm^2 / inverse of resistivity','Λ_m = κ ÷ c / 1 mol of electrolyte','conductivity decreases on dilution','molar conductivity increases on dilution','number of ions per unit volume','degree of dissociation increases / degree of dissociation'],
'Conductivity counts the ions in 1 cm^3; molar conductivity counts the ions from 1 mol. That is why they change in opposite ways on dilution.',aimg='c12-2-N07s',**N)

b.W('2.8',DD,'easy',2,'What is the molar conductivity of 0.20 M KCl solution at 298 K if its conductivity is 0.0248 S cm^-1?',
'''Formula: Λ_m = (κ × 1000) ÷ M, with κ in S cm^-1 and M in mol L^-1
Λ_m = (0.0248 × 1000) ÷ 0.20
Λ_m = 124 S cm^2 mol^-1''',
['(κ × 1000) ÷ M / κ × 1000','124 S cm^2 mol^-1 / 124 / 0.0124 S m^2 mol^-1'],
'The factor 1000 changes litres to cm^3 (1 L = 1000 cm^3). Without it the answer has the wrong unit.',**N)

b.W('2.9',DD,'easy',2,'A conductivity cell is filled with 0.001 M KCl at 298 K and shows a resistance of 1500 Ω. The conductivity of this solution is 0.146 × 10^-3 S cm^-1. Find the cell constant.',
'''Conductivity κ = cell constant ÷ resistance
So cell constant G* = κ × R
G* = 0.146 × 10^-3 S cm^-1 × 1500 Ω
G* = 0.219 cm^-1''',
['κ × R / conductivity × resistance','0.219 cm^-1 / 0.219 / 21.9 m^-1'],
'The cell constant is the distance between the electrodes divided by their area (l ÷ A), so its unit is cm^-1.',**N)

b.W('2.10',DD,'hard',5,'''The conductivity κ of NaCl solutions was measured at 298 K:
| c (M) | κ (S m^-1) |
| 0.001 | 1.237 × 10^-2 |
| 0.010 | 11.85 × 10^-2 |
| 0.020 | 23.15 × 10^-2 |
| 0.050 | 55.53 × 10^-2 |
| 0.100 | 106.74 × 10^-2 |
Find Λ_m at each concentration, plot Λ_m against √c, and use the graph to find Λ°_m.''',
'''Change units first: 1 S m^-1 = 0.01 S cm^-1
Λ_m = (κ in S cm^-1 × 1000) ÷ c
For c = 0.001 M: κ = 1.237 × 10^-4 S cm^-1, so Λ_m = (1.237 × 10^-4 × 1000) ÷ 0.001 = 123.7 S cm^2 mol^-1
In the same way for the others:
| c (M) | √c (c in M) | Λ_m (S cm^2 mol^-1) |
| 0.001 | 0.032 | 123.7 |
| 0.010 | 0.100 | 118.5 |
| 0.020 | 0.141 | 115.8 |
| 0.050 | 0.224 | 111.1 |
| 0.100 | 0.316 | 106.7 |
Plot Λ_m on the y-axis and √c on the x-axis. The points lie close to a straight line that slopes down.
Extend the line back to √c = 0. The intercept is Λ°_m.
Λ°_m ≈ 125 S cm^2 mol^-1''',
['123.7','118.5','115.8 / 115.75 / 115.7','111.1 / 111.06 / 111','106.7 / 106.74','intercept','125 / 124 / 124.0 / 124.7 / 124.8 / 126'],
'Any value between 124 and 126 S cm^2 mol^-1 is fine, because the line is drawn by eye. NaCl is a strong electrolyte, so its line can be extended to zero concentration.',aimg='c12-2-N10s',**N)

b.W('2.11',EE,'medium',4,'The conductivity of 0.00241 M acetic acid is 7.896 × 10^-5 S cm^-1. The limiting molar conductivity of the acid is 390.5 S cm^2 mol^-1. Find its molar conductivity and its dissociation constant.',
'''Step 1: Λ_m = (κ × 1000) ÷ c
Λ_m = (7.896 × 10^-5 × 1000) ÷ 0.00241 = 32.76 S cm^2 mol^-1
Step 2: Degree of dissociation α = Λ_m ÷ Λ°_m = 32.76 ÷ 390.5 = 0.0839
Step 3: K_a = cα^2 ÷ (1 – α)
= 0.00241 × (0.0839)^2 ÷ (1 – 0.0839)
= 1.85 × 10^-5 mol L^-1''',
['32.76 S cm^2 mol^-1 / 32.76 / 32.8','0.0839 / 0.084 / 8.39%','cα^2 ÷ (1 – α)','1.85 × 10^-5 / 1.86 × 10^-5'],
'If you leave out 1 – α, you get 1.70 × 10^-5, which is too small. Keep this term when α is more than about 5%.',**N)

b.W('2.12',FF,'easy',3,'Find the charge in faradays and in coulombs needed to reduce 1 mol of each ion:\n(i) Al^3+ to Al\n(ii) Cu^2+ to Cu\n(iii) MnO4^- to Mn^2+\n(F = 96500 C mol^-1)',
'''Charge = number of moles of electrons × F
(i) Al^3+ + 3e^- → Al
Charge = 3 F = 3 × 96500 = 289500 C = 2.895 × 10^5 C
(ii) Cu^2+ + 2e^- → Cu
Charge = 2 F = 2 × 96500 = 193000 C = 1.93 × 10^5 C
(iii) MnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O
Mn goes from +7 to +2, so it gains 5 electrons.
Charge = 5 F = 5 × 96500 = 482500 C = 4.825 × 10^5 C''',
['3 F / 289500 C / 2.895 × 10^5 C','2 F / 193000 C / 1.93 × 10^5 C','5 F / 482500 C / 4.825 × 10^5 C','Mn goes from +7 to +2 / 5e^- / 5 electrons'],
'For a simple ion the number of electrons equals its charge. For MnO4^- use the change in the oxidation number of Mn, not the charge on the ion.',**N)

b.W('2.13',FF,'medium',3,'How many faradays of electricity are needed to obtain (i) 20.0 g of calcium from molten CaCl2 and (ii) 40.0 g of aluminium from molten Al2O3?\n(Atomic masses: Ca = 40, Al = 27)',
'''(i) Ca^2+ + 2e^- → Ca, so 1 mol of Ca needs 2 F.
Moles of Ca = 20.0 ÷ 40 = 0.5 mol
Electricity needed = 0.5 × 2 F = 1 F
(ii) Al^3+ + 3e^- → Al, so 1 mol of Al needs 3 F.
Moles of Al = 40.0 ÷ 27 = 1.481 mol
Electricity needed = 1.481 × 3 F = 4.44 F''',
['0.5 mol / 0.50 mol','1 F','1.481 mol / 1.48 mol','4.44 F'],
'Change the mass to moles first, then multiply by the number of electrons for one ion.',**N)

b.W('2.14',FF,'medium',3,'Find the charge in coulombs needed to oxidise (i) 1 mol of H2O to O2 and (ii) 1 mol of FeO to Fe2O3. (F = 96500 C mol^-1)',
'''(i) 2H2O → O2 + 4H^+ + 4e^-
2 mol of H2O gives 4 mol of electrons, so 1 mol of H2O gives 2 mol of electrons.
Charge = 2 F = 2 × 96500 = 193000 C = 1.93 × 10^5 C
(ii) Iron changes from Fe^2+ in FeO to Fe^3+ in Fe2O3: Fe^2+ → Fe^3+ + e^-
1 mol of FeO gives 1 mol of electrons.
Charge = 1 F = 96500 C = 9.65 × 10^4 C''',
['2 mol of electrons / 2 F','193000 C / 1.93 × 10^5 C','Fe^2+ → Fe^3+ + e^- / 1 mol of electrons / 1 F','96500 C / 9.65 × 10^4 C'],
'Count the electrons for 1 mol of the substance asked. The balanced equation for O2 has 2H2O, so its 4 electrons must be halved.',**N)

b.W('2.15',FF,'medium',3,'Ni(NO3)2 solution is electrolysed with platinum electrodes. A current of 5 A flows for 20 minutes. Find the mass of nickel deposited at the cathode. (Atomic mass of Ni = 58.7, F = 96500 C mol^-1)',
'''Time = 20 × 60 = 1200 s
Charge Q = current × time = 5 A × 1200 s = 6000 C
Cathode reaction: Ni^2+(aq) + 2e^- → Ni(s)
So 2 × 96500 C deposits 58.7 g of Ni.
Mass of Ni = (58.7 × 6000) ÷ (2 × 96500) = 1.825 g''',
['6000 C','Ni^2+(aq) + 2e^- → Ni(s) / Ni^2+ + 2e^- → Ni','2 × 96500 / 193000 C','1.825 g / 1.83 g / 1.82 g / 1.8258 g'],
'Platinum is inert, so it only passes the current. The mass depends only on the charge and on the two electrons that each Ni^2+ ion needs.',**N)

b.W('2.16',FF,'hard',5,'Three electrolytic cells are joined in series: A has ZnSO4 solution, B has AgNO3 solution and C has CuSO4 solution. A steady current of 1.5 A is passed until 1.45 g of silver has formed at the cathode of cell B. Find (i) the time for which the current was passed and (ii) the masses of copper and zinc deposited.\n(Atomic masses: Ag = 108, Cu = 63.5, Zn = 65.4; F = 96500 C mol^-1)',
'''Cells in series get the same charge.
(i) Cell B: Ag^+ + e^- → Ag
Moles of Ag = 1.45 ÷ 108 = 0.013426 mol, so moles of electrons = 0.013426 mol
Charge Q = 0.013426 × 96500 = 1295.6 C
Time = Q ÷ current = 1295.6 ÷ 1.5 = 863.7 s = 14.40 min
(ii) Cell C: Cu^2+ + 2e^- → Cu
Moles of Cu = 0.013426 ÷ 2 = 0.006713 mol
Mass of Cu = 0.006713 × 63.5 = 0.426 g
Cell A: Zn^2+ + 2e^- → Zn
Moles of Zn = 0.006713 mol
Mass of Zn = 0.006713 × 65.4 = 0.439 g''',
['same charge','1295.6 C / 1296 C / 1295 C','14.40 min / 14.4 min / 863.7 s / 864 s','0.426 g / 0.427 g / 0.43 g','0.439 g / 0.438 g / 0.437 g / 0.44 g'],
'The same charge gives half as many moles of Cu or Zn as of Ag, because Cu^2+ and Zn^2+ need two electrons each. Some copies of the book print 0.427 g and 0.437 g; the small difference comes from rounding.',**N)

b.W('2.17',AA,'medium',5,'Use the E° values to decide whether these pairs can react under standard conditions:\n(i) Fe^3+(aq) and I^-(aq)\n(ii) Ag^+(aq) and Cu(s)\n(iii) Fe^3+(aq) and Br^-(aq)\n(iv) Ag(s) and Fe^3+(aq)\n(v) Br2(aq) and Fe^2+(aq)\nE° (V): Fe^3+|Fe^2+ = 0.77, I2|I^- = 0.54, Ag^+|Ag = 0.80, Cu^2+|Cu = 0.34, Br2|Br^- = 1.09',
'''A reaction is feasible if E°_cell = E°(reduced species) – E°(oxidised species) is positive.
(i) 2Fe^3+ + 2I^- → 2Fe^2+ + I2
E°_cell = 0.77 – 0.54 = 0.23 V. Feasible.
(ii) 2Ag^+ + Cu → 2Ag + Cu^2+
E°_cell = 0.80 – 0.34 = 0.46 V. Feasible.
(iii) 2Fe^3+ + 2Br^- → 2Fe^2+ + Br2
E°_cell = 0.77 – 1.09 = –0.32 V. Not feasible.
(iv) Ag + Fe^3+ → Ag^+ + Fe^2+
E°_cell = 0.77 – 0.80 = –0.03 V. Not feasible.
(v) Br2 + 2Fe^2+ → 2Br^- + 2Fe^3+
E°_cell = 1.09 – 0.77 = 0.32 V. Feasible.''',
['E°_cell / positive','0.23 V','0.46 V','–0.32 V','–0.03 V','0.32 V'],
'Take E° of the couple being reduced minus E° of the couple being oxidised. Parts (iii) and (v) are the same reaction in opposite directions, so only one of them can be feasible.',**N)

b.W('2.18',FF,'hard',5,'What forms at the cathode and at the anode when each of these is electrolysed?\n(i) Aqueous AgNO3 with silver electrodes\n(ii) Aqueous AgNO3 with platinum electrodes\n(iii) Dilute H2SO4 with platinum electrodes\n(iv) Aqueous CuCl2 with platinum electrodes\nReduction potentials E° (V): Ag^+|Ag = 0.80, Cu^2+|Cu = 0.34, H^+|H2 = 0.00, O2, H^+|H2O = 1.23, Cl2|Cl^- = 1.36, S2O8^2-|SO4^2- = 1.96',
'''At the cathode, the species with the higher E° is reduced first. At the anode, the species with the lower E° is oxidised first, unless overpotential changes this.
(i) Cathode: Ag^+ + e^- → Ag, silver is deposited.
Anode: Ag → Ag^+ + e^-, the silver anode dissolves, because silver is oxidised more easily than water.
(ii) Cathode: Ag^+ + e^- → Ag, silver is deposited.
Anode: 2H2O → O2 + 4H^+ + 4e^-, oxygen gas is given off, because platinum is inert and NO3^- is not oxidised.
(iii) Cathode: 2H^+ + 2e^- → H2, hydrogen gas is given off.
Anode: 2H2O → O2 + 4H^+ + 4e^-, oxygen gas is given off, because water is oxidised more easily than SO4^2-.
(iv) Cathode: Cu^2+ + 2e^- → Cu, copper is deposited.
Anode: 2Cl^- → Cl2 + 2e^-, chlorine gas is given off, because oxygen has a high overpotential.''',
['silver anode dissolves / Ag → Ag^+ + e^-','silver is deposited / Ag^+ + e^- → Ag','oxygen gas / O2','hydrogen gas / H2','copper is deposited / Cu^2+ + 2e^- → Cu','chlorine gas / Cl2'],
'First ask if the electrode is inert. A silver anode takes part in the reaction, but platinum does not. In (iv), E° alone would suggest O2, but overpotential makes Cl2 the product.',**N)
