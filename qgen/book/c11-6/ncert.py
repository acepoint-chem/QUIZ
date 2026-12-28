import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-6','ncert')
PH,KK,QQ,PP,WK,HY_,BU,SP=range(8)
S=dict(g='solved')

# ---------- Solved examples ----------
b.W('6.1',KK,'easy',2,'An equilibrium mixture at 500 K contains nitrogen, hydrogen and ammonia:\n[N2] = 1.5 × 10^-2 M\n[H2] = 3.0 × 10^-2 M\n[NH3] = 1.2 × 10^-2 M\nFind K_c for N2(g) + 3H2(g) ⇌ 2NH3(g).',
'''K_c = [NH3]^2 ÷ ([N2] × [H2]^3)
[NH3]^2 = (1.2 × 10^-2)^2 = 1.44 × 10^-4
[H2]^3 = (3.0 × 10^-2)^3 = 2.7 × 10^-5
K_c = 1.44 × 10^-4 ÷ (1.5 × 10^-2 × 2.7 × 10^-5)
K_c = 1.44 × 10^-4 ÷ 4.05 × 10^-7
K_c = 3.56 × 10^2''',
['[NH3]^2 ÷ ([N2] × [H2]^3) / [NH3]^2 [N2] [H2]^3','1.44 × 10^-4','2.7 × 10^-5','3.56 × 10^2 / 3.55 × 10^2 / 356 / 355'],
'Each concentration is raised to its coefficient in the balanced equation. Forgetting the cube on [H2] is the usual slip.',**S)

b.W('6.2',KK,'easy',2,'N2(g) + O2(g) ⇌ 2NO(g) has reached equilibrium in a closed vessel at 800 K. The mixture has 3.0 × 10^-3 M N2, 4.2 × 10^-3 M O2 and 2.8 × 10^-3 M NO. Work out K_c.',
'''K_c = [NO]^2 ÷ ([N2] × [O2])
[NO]^2 = (2.8 × 10^-3)^2 = 7.84 × 10^-6
[N2] × [O2] = 3.0 × 10^-3 × 4.2 × 10^-3 = 1.26 × 10^-5
K_c = 7.84 × 10^-6 ÷ 1.26 × 10^-5
K_c = 0.622''',
['[NO]^2 ÷ ([N2] × [O2]) / [NO]^2 [N2] [O2]','7.84 × 10^-6','1.26 × 10^-5','0.622 / 0.62'],
'There are 2 mol of gas on each side, so the concentration units cancel and K_c has no unit.',**S)

b.W('6.3',KK,'easy',2,'At 500 K, PCl5 ⇌ PCl3 + Cl2 is at equilibrium with [PCl5] = 1.41 M and [PCl3] = [Cl2] = 1.59 M. What is the value of K_c?',
'''K_c = [PCl3] × [Cl2] ÷ [PCl5]
K_c = (1.59 × 1.59) ÷ 1.41
K_c = 2.528 ÷ 1.41
K_c = 1.79''',
['[PCl3] × [Cl2] ÷ [PCl5] / [PCl3][Cl2] [PCl5]','1.59 × 1.59 / 1.59^2 / 2.528','1.79'],
'Products go on top and the reactant goes below. All values must be equilibrium concentrations.',**S)

b.W('6.4',KK,'hard',4,'CO and steam are mixed at 800 K, each at 0.10 M. No product is present at the start.\nCO(g) + H2O(g) ⇌ CO2(g) + H2(g), K_c = 4.24 at 800 K\nFind the concentrations of all four gases at equilibrium.',
'''Let x mol L^-1 of CO react.
At equilibrium: [CO] = [H2O] = 0.10 – x and [CO2] = [H2] = x
K_c = x^2 ÷ (0.10 – x)^2 = 4.24
This gives 3.24x^2 – 0.848x + 0.0424 = 0
x = [0.848 ± √(0.848^2 – 4 × 3.24 × 0.0424)] ÷ (2 × 3.24)
x = (0.848 ± 0.412) ÷ 6.48
x = 0.067 or x = 0.194
x cannot be more than 0.10, so 0.194 is rejected and x = 0.067.
[CO2] = [H2] = 0.067 M
[CO] = [H2O] = 0.10 – 0.067 = 0.033 M''',
['0.10 – x / 0.1 – x','x^2 ÷ (0.10 – x)^2 / 3.24x^2 – 0.848x + 0.0424','0.194 is rejected / x cannot be more than 0.10','0.067 M / 0.067','0.033 M / 0.033'],
'Quick way: the left side is a perfect square, so take the square root. x ÷ (0.10 – x) = 2.06 gives x = 0.067 with no quadratic.',**S)

b.W('6.5',KK,'medium',3,'For 2NOCl(g) ⇌ 2NO(g) + Cl2(g), K_c = 3.75 × 10^-6 at 1069 K. Convert this to K_p.\nUse R = 0.0831 L bar mol^-1 K^-1.',
'''K_p = K_c × (RT) to the power Δn, where Δn = moles of gaseous products – moles of gaseous reactants
Δn = (2 + 1) – 2 = 1
RT = 0.0831 × 1069 = 88.8
K_p = 3.75 × 10^-6 × 88.8
K_p = 3.33 × 10^-4''',
['Δn = (2 + 1) – 2 = 1 / Δn = 1','RT = 0.0831 × 1069 / 88.8','K_p = K_c × (RT) / Kp = Kc(RT)','3.33 × 10^-4 / 3.3 × 10^-4'],
'Some copies of the book print 0.033; the correct value is 3.33 × 10^-4. As Δn is positive and RT is large, K_p is bigger than K_c.',**S)

b.W('6.6',KK,'hard',4,'CO2 at 0.48 bar is kept with pure graphite at 1000 K. There is no CO at the start.\nCO2(g) + C(s) ⇌ 2CO(g), K_p = 3.0 at 1000 K\nWhat are the partial pressures of CO and CO2 at equilibrium?',
'''Let the pressure of CO2 fall by x bar.
At equilibrium: p(CO2) = 0.48 – x and p(CO) = 2x
Graphite is a pure solid, so it is not in the expression.
K_p = p(CO)^2 ÷ p(CO2) = (2x)^2 ÷ (0.48 – x) = 3.0
4x^2 + 3x – 1.44 = 0
x = [–3 + √(9 + 23.04)] ÷ 8 = (–3 + 5.66) ÷ 8
x = 0.33 (the negative root has no meaning)
p(CO) = 2x = 0.66 bar
p(CO2) = 0.48 – 0.33 = 0.15 bar''',
['0.48 – x','2x','4x^2 + 3x – 1.44 = 0 / (2x)^2 ÷ (0.48 – x) = 3.0','pure solid / solid is not in the expression','0.66 bar / 0.66 / 0.67','0.15 bar / 0.15'],
'One CO2 makes two CO, so CO is 2x, not x. The whole 2x is then squared.',**S)

b.W('6.7',QQ,'easy',2,'For 2A ⇌ B + C, K_c = 2 × 10^-3. At one moment A, B and C are each present at 3 × 10^-4 M. Which way will the reaction move from here?',
'''Find the reaction quotient Q_c from the present concentrations.
Q_c = [B] × [C] ÷ [A]^2
Q_c = (3 × 10^-4) × (3 × 10^-4) ÷ (3 × 10^-4)^2 = 1
K_c = 2 × 10^-3, so Q_c > K_c.
There is too much product, so the reaction moves in the reverse direction (B and C form A).''',
['[B] × [C] ÷ [A]^2 / [B][C] [A]^2','Q_c = 1 / = 1','Q_c > K_c / Qc is greater than Kc','reverse direction / backward'],
'Q has the same form as K but uses the concentrations at any moment. Q > K means reverse; Q < K means forward.',**S)

b.W('6.8',KK,'hard',5,'A 1 L vessel at 400 K is filled with 13.8 g of N2O4, which forms NO2:\nN2O4(g) ⇌ 2NO2(g)\nWhen equilibrium is reached the total pressure is 9.15 bar. Find the partial pressure of each gas, K_p and K_c.\nMolar mass of N2O4 = 92 g mol^-1; R = 0.083 L bar mol^-1 K^-1.',
'''Moles of N2O4 taken = 13.8 ÷ 92 = 0.15 mol
Starting pressure p = nRT ÷ V = 0.15 × 0.083 × 400 ÷ 1 = 4.98 bar
Let the pressure of N2O4 fall by x bar.
At equilibrium: p(N2O4) = 4.98 – x and p(NO2) = 2x
Total pressure = 4.98 – x + 2x = 4.98 + x = 9.15
x = 4.17 bar
p(N2O4) = 4.98 – 4.17 = 0.81 bar
p(NO2) = 2 × 4.17 = 8.34 bar
K_p = p(NO2)^2 ÷ p(N2O4) = (8.34)^2 ÷ 0.81 = 85.87
Δn = 2 – 1 = 1, so K_c = K_p ÷ RT
K_c = 85.87 ÷ (0.083 × 400) = 2.59, which is about 2.6''',
['0.15 mol / 0.15','4.98 bar / 4.98','4.98 + x = 9.15 / 4.17','0.81 bar / 0.81','8.34 bar / 8.34','85.87 / 85.9 / 86'],
'At fixed volume and temperature, pressure is proportional to moles. So the rise in total pressure directly tells you how much N2O4 has split.',**S)

b.W('6.9',KK,'medium',3,'3.00 mol of PCl5 is put in a closed 1 L vessel at 380 K. K_c for PCl5 ⇌ PCl3 + Cl2 is 1.80. What is the composition of the mixture when equilibrium is reached?',
'''Volume is 1 L, so the starting [PCl5] = 3.00 M.
Let x mol L^-1 of PCl5 split up.
At equilibrium: [PCl5] = 3.00 – x, [PCl3] = x, [Cl2] = x
K_c = x^2 ÷ (3.00 – x) = 1.80
x^2 + 1.80x – 5.40 = 0
x = [–1.80 + √(3.24 + 21.6)] ÷ 2 = (–1.80 + 4.98) ÷ 2
x = 1.59
[PCl3] = [Cl2] = 1.59 M
[PCl5] = 3.00 – 1.59 = 1.41 M''',
['3.00 – x / 3 – x','x^2 + 1.80x – 5.40 = 0 / x^2 ÷ (3.00 – x)','1.59 M / 1.59','1.41 M / 1.41'],
'Here x is more than half of 3.00, so it cannot be ignored against 3.00. The full quadratic must be solved.',**S)

b.W('6.10',KK,'medium',3,'In glycolysis, the step that adds phosphate to glucose has ΔG° = 13.8 kJ mol^-1. Find K_c for this step at 298 K.\nR = 8.314 J K^-1 mol^-1.',
'''ΔG° = –RT ln K_c
ΔG° = 13.8 kJ mol^-1 = 13800 J mol^-1
ln K_c = –ΔG° ÷ RT = –13800 ÷ (8.314 × 298)
ln K_c = –5.57
log K_c = –5.57 ÷ 2.303 = –2.419
K_c = antilog(–2.419) = 3.81 × 10^-3''',
['ΔG° = –RT ln K_c / –RT ln K / -2.303 RT log K','13800 J mol^-1 / 13800','–5.57 / 5.57','3.81 × 10^-3 / 3.8 × 10^-3'],
'A positive ΔG° always means K is less than 1. Change kJ to J first, because R is in joules.',**S)

b.W('6.11',KK,'medium',2,'Sucrose + H2O ⇌ Glucose + Fructose\nK_c for this hydrolysis is 2 × 10^13 at 300 K. Find ΔG° at the same temperature.\nR = 8.314 J K^-1 mol^-1.',
'''ΔG° = –RT ln K_c
ln K_c = 2.303 × log(2 × 10^13) = 2.303 × 13.301 = 30.63
ΔG° = –8.314 × 300 × 30.63
ΔG° = –7.64 × 10^4 J mol^-1 (–76.4 kJ mol^-1)''',
['ΔG° = –RT ln K_c / –RT ln K / -2.303 RT log K','30.63 / 30.6 / 13.301 / 13.3','–7.64 × 10^4 J mol^-1 / –76.4 kJ mol^-1'],
'A very large K goes with a large negative ΔG°, so sucrose breaks up almost completely at equilibrium.',**S)

b.W('6.12',PP,'easy',2,'Each of these can give away a proton: HF, H2SO4, HCO3^-. Name the conjugate base that is left in each case.',
'''A conjugate base is what remains after the acid loses one H^+.
HF – H^+ gives F^-
H2SO4 – H^+ gives HSO4^-
HCO3^- – H^+ gives CO3^2-''',
['loses one H^+ / loses one proton','F^-','HSO4^-','CO3^2-'],
'Take away only one H^+, and lower the charge by one. So H2SO4 gives HSO4^-, not SO4^2-.',**S)

b.W('6.13',PP,'easy',2,'What is the conjugate acid of each of these Brönsted bases?\nNH2^-, NH3, HCOO^-',
'''A conjugate acid forms when the base takes up one H^+.
NH2^- + H^+ gives NH3
NH3 + H^+ gives NH4^+
HCOO^- + H^+ gives HCOOH''',
['takes up one H^+ / gains one proton / accepts a proton','NH3','NH4^+','HCOOH'],
'Adding H^+ raises the charge by one: –1 becomes 0, and 0 becomes +1.',**S)

b.W('6.14',PP,'medium',4,'H2O, HCO3^-, HSO4^- and NH3 can all accept a proton and can all donate one. For each species, give its conjugate acid and its conjugate base.',
'''Add one H^+ to get the conjugate acid. Remove one H^+ to get the conjugate base.
H2O: conjugate acid H3O^+, conjugate base OH^-
HCO3^-: conjugate acid H2CO3, conjugate base CO3^2-
HSO4^-: conjugate acid H2SO4, conjugate base SO4^2-
NH3: conjugate acid NH4^+, conjugate base NH2^-''',
['H3O^+ and OH^- / H3O^+ conjugate base OH^-','H2CO3 and CO3^2- / H2CO3 conjugate base CO3^2-','H2SO4 and SO4^2- / H2SO4 conjugate base SO4^2-','NH4^+ and NH2^- / NH4^+ conjugate base NH2^-'],
'A species that can act both as an acid and as a base is called amphoteric (amphiprotic).',**S)

b.W('6.15',PP,'medium',4,'Decide whether each species behaves as a Lewis acid or as a Lewis base, and give the reason:\n(a) HO^-\n(b) F^-\n(c) H^+\n(d) BCl3',
'''A Lewis acid accepts an electron pair. A Lewis base donates an electron pair.
(a) HO^- is a Lewis base. Oxygen has lone pairs and can donate one of them.
(b) F^- is a Lewis base. It has four lone pairs and can donate any one.
(c) H^+ is a Lewis acid. Its 1s orbital is empty, so it accepts a lone pair from ions like HO^- or F^-.
(d) BCl3 is a Lewis acid. Boron has only six electrons, so it accepts a lone pair from NH3 or an amine.''',
['Lewis acid accepts an electron pair / accepts a lone pair','Lewis base donates an electron pair / donate a lone pair','HO^- is a Lewis base / OH^- is a Lewis base','F^- is a Lewis base','H^+ is a Lewis acid','BCl3 is a Lewis acid'],
'Look for lone pairs (Lewis base) or for an empty orbital or incomplete octet (Lewis acid).',**S)

b.W('6.16',PP,'easy',2,'In a soft drink [H^+] = 3.8 × 10^-3 M. Find the pH of the drink. Is it acidic or basic? (log 3.8 = 0.58)',
'''pH = –log[H^+]
pH = –log(3.8 × 10^-3)
pH = –(log 3.8 + log 10^-3) = –(0.58 – 3)
pH = 2.42
The pH is less than 7, so the drink is acidic.''',
['pH = –log[H^+] / -log','2.42','acidic'],
'[H^+] lies between 10^-3 and 10^-2 M, so the pH must lie between 2 and 3. Use this as a quick check.',**S)

b.W('6.17',PP,'hard',3,'A solution of HCl is only 1.0 × 10^-8 M. What is its pH at 298 K? (K_w = 1.0 × 10^-14)',
'''The acid is so dilute that H^+ from water cannot be ignored.
Let water give x mol L^-1 of H3O^+ and x mol L^-1 of OH^-.
Total [H3O^+] = 10^-8 + x and [OH^-] = x
K_w = (10^-8 + x) × x = 10^-14
x^2 + 10^-8 x – 10^-14 = 0
x = [OH^-] = 9.5 × 10^-8 M
pOH = –log(9.5 × 10^-8) = 7.02
pH = 14 – 7.02 = 6.98''',
['H^+ from water / ionisation of water / both sources','(10^-8 + x) × x = 10^-14 / (10^-8 + x)','9.5 × 10^-8','7.02','6.98'],
'Using pH = –log(10^-8) gives 8, which is wrong: diluting an acid can never make it basic.',**S)

b.W('6.18',WK,'hard',4,'HF has K_a = 3.2 × 10^-4. For a 0.02 M solution of HF, find\n(a) the degree of dissociation α\n(b) the concentrations of H3O^+, F^- and HF\n(c) the pH.',
'''HF + H2O ⇌ H3O^+ + F^-
At equilibrium: [HF] = 0.02(1 – α), [H3O^+] = [F^-] = 0.02α
K_a = (0.02α)^2 ÷ [0.02(1 – α)] = 0.02α^2 ÷ (1 – α) = 3.2 × 10^-4
α^2 + 1.6 × 10^-2 α – 1.6 × 10^-2 = 0
(a) α = 0.12 (the negative root is rejected)
(b) [H3O^+] = [F^-] = 0.02 × 0.12 = 2.4 × 10^-3 M
[HF] = 0.02 × (1 – 0.12) = 1.76 × 10^-2 M
(c) pH = –log(2.4 × 10^-3) = 2.62''',
['0.02α^2 ÷ (1 – α) / α^2 + 1.6 × 10^-2 α – 1.6 × 10^-2 = 0','0.12','2.4 × 10^-3 M / 2.4 × 10^-3','1.76 × 10^-2 M / 17.6 × 10^-3','2.62'],
'α is 12%, which is more than 5%, so (1 – α) must not be taken as 1 here. H^+ from water is tiny because K_a is far bigger than K_w.',**S)

b.W('6.19',WK,'medium',3,'A 0.1 M solution of a monobasic acid HA has pH 4.50. Find [H^+], [A^-] and [HA] at equilibrium. Then find K_a and pK_a.',
'''[H^+] = antilog(–pH) = antilog(–4.50) = 3.16 × 10^-5 M
HA ⇌ H^+ + A^-, so [A^-] = [H^+] = 3.16 × 10^-5 M
[HA] = 0.1 – 3.16 × 10^-5, which is nearly 0.1 M
K_a = [H^+] × [A^-] ÷ [HA] = (3.16 × 10^-5)^2 ÷ 0.1
K_a = 1.0 × 10^-8
pK_a = –log(1.0 × 10^-8) = 8''',
['3.16 × 10^-5 M / 3.16 × 10^-5','[A^-] = [H^+] / [H^+] = [A^-]','nearly 0.1 M / 0.1 M','1.0 × 10^-8 / 10^-8','pK_a = –log(1.0 × 10^-8) = 8 / = 8'],
'The pH gives [H^+], and each HA that splits gives one H^+ and one A^-, so the two are equal.',**S)

b.W('6.20',WK,'medium',3,'Take the ionisation constant of hypochlorous acid, HOCl, as 2.5 × 10^-5. For a 0.08 M solution, find the pH and the percent dissociation.',
'''HOCl + H2O ⇌ H3O^+ + ClO^-
Let [H3O^+] = [ClO^-] = x. Then [HOCl] = 0.08 – x, which is nearly 0.08.
K_a = x^2 ÷ 0.08 = 2.5 × 10^-5
x^2 = 2.0 × 10^-6
x = [H^+] = 1.41 × 10^-3 M
pH = –log(1.41 × 10^-3) = 2.85
Percent dissociation = (1.41 × 10^-3 ÷ 0.08) × 100 = 1.76%''',
['x^2 ÷ 0.08 / 2.0 × 10^-6','1.41 × 10^-3 M / 1.41 × 10^-3','2.85','1.76% / 1.76 / 1.77'],
'Only 1.76% splits, so taking 0.08 – x as 0.08 is safe. The K_a given is for practice; real HOCl is much weaker (about 3 × 10^-8).',**S)

b.W('6.21',WK,'medium',3,'Hydrazine, NH2NH2, is a weak base. Its 0.004 M solution has pH 9.7. Find K_b and pK_b of hydrazine. (K_w = 1.0 × 10^-14)',
'''NH2NH2 + H2O ⇌ NH2NH3^+ + OH^-
[H^+] = antilog(–9.7) = 2.0 × 10^-10 M
[OH^-] = K_w ÷ [H^+] = 1.0 × 10^-14 ÷ 2.0 × 10^-10 = 5.0 × 10^-5 M
[NH2NH3^+] = [OH^-] = 5.0 × 10^-5 M
[NH2NH2] is nearly 0.004 M, as very little has ionised.
K_b = (5.0 × 10^-5)^2 ÷ 0.004 = 6.25 × 10^-7
pK_b = –log(6.25 × 10^-7) = 6.20''',
['2.0 × 10^-10','5.0 × 10^-5','(5.0 × 10^-5)^2 ÷ 0.004 / [NH2NH3^+] = [OH^-]','6.25 × 10^-7 / 6.3 × 10^-7','6.20 / 6.2'],
'Some copies of the book take antilog(–9.7) as 1.67 × 10^-10 and get K_b = 8.96 × 10^-7; the correct antilog is 2.0 × 10^-10, so K_b is 6.25 × 10^-7.',**S)

b.W('6.22',BU,'medium',3,'One solution contains both 0.2 M NH4Cl and 0.1 M NH3. The pK_b of ammonia is 4.75. Find the pH of the solution.',
'''K_b = antilog(–4.75) = 1.77 × 10^-5
NH3 + H2O ⇌ NH4^+ + OH^-
Let [OH^-] = x. Then [NH4^+] = 0.2 + x and [NH3] = 0.1 – x.
K_b is small and NH4^+ is already present, so x is ignored next to 0.2 and 0.1.
K_b = 0.2 × x ÷ 0.1 = 1.77 × 10^-5
x = [OH^-] = 0.885 × 10^-5 M
[H^+] = 10^-14 ÷ (0.885 × 10^-5) = 1.13 × 10^-9 M
pH = –log(1.13 × 10^-9) = 8.95''',
['1.77 × 10^-5 / 1.78 × 10^-5','0.2 × x ÷ 0.1 / 0.2 + x','0.885 × 10^-5 / 0.88 × 10^-5 / 8.85 × 10^-6','1.13 × 10^-9 / 1.12 × 10^-9','8.95'],
'Shortcut for this basic buffer: pOH = pK_b + log([salt] ÷ [base]) = 4.75 + log 2 = 5.05, so pH = 8.95.',**S)

b.W('6.23',WK,'medium',4,'Ammonia has K_b = 1.77 × 10^-5. For a 0.05 M ammonia solution, find the degree of ionisation and the pH. Also find the ionisation constant K_a of the conjugate acid, NH4^+.',
'''NH3 + H2O ⇌ NH4^+ + OH^-
K_b = cα^2 ÷ (1 – α). α is small, so K_b = cα^2.
α = √(K_b ÷ c) = √(1.77 × 10^-5 ÷ 0.05) = 0.0188
[OH^-] = cα = 0.05 × 0.0188 = 9.4 × 10^-4 M
[H^+] = 10^-14 ÷ (9.4 × 10^-4) = 1.06 × 10^-11 M
pH = –log(1.06 × 10^-11) = 10.97
For a conjugate pair, K_a × K_b = K_w
K_a of NH4^+ = 10^-14 ÷ (1.77 × 10^-5) = 5.65 × 10^-10''',
['√(K_b ÷ c) / K_b = cα^2','0.0188 / 0.018 / 0.019','9.4 × 10^-4','10.97','K_a × K_b = K_w','5.65 × 10^-10 / 5.64 × 10^-10'],
'Ammonia gives OH^-, so find [OH^-] first and only then [H^+]. The weaker the base, the stronger its conjugate acid.',**S)

b.W('6.24',BU,'hard',5,'(a) Find the pH of 0.10 M ammonia solution.\n(b) 25.0 mL of 0.10 M HCl is now added to 50.0 mL of this ammonia solution. Find the new pH.\nK_b of ammonia = 1.77 × 10^-5.',
'''(a) NH3 + H2O ⇌ NH4^+ + OH^-
Let [OH^-] = x. x^2 ÷ 0.10 = 1.77 × 10^-5
x = 1.33 × 10^-3 M
[H^+] = 10^-14 ÷ (1.33 × 10^-3) = 7.5 × 10^-12 M
pH = 11.12
(b) NH3 at the start = 50.0 mL × 0.10 M = 5.0 mmol
HCl added = 25.0 mL × 0.10 M = 2.5 mmol
NH3 + HCl → NH4^+ + Cl^-
NH3 left = 5.0 – 2.5 = 2.5 mmol, and NH4^+ formed = 2.5 mmol
Total volume = 75 mL, so [NH3] = [NH4^+] = 2.5 ÷ 75 = 0.033 M
K_b = [NH4^+] × [OH^-] ÷ [NH3], so [OH^-] = K_b = 1.77 × 10^-5 M
[H^+] = 10^-14 ÷ (1.77 × 10^-5) = 5.65 × 10^-10 M
pH = 9.25''',
['1.33 × 10^-3','11.12','2.5 mmol','0.033 M / [NH3] = [NH4^+]','[OH^-] = K_b / 1.77 × 10^-5 M','9.25 / 9.24'],
'Half of the ammonia is neutralised, so base and conjugate acid are equal in amount. At this half-way point pOH = pK_b.',**S)

b.W('6.25',HY_,'easy',2,'Ammonium acetate is a salt of a weak acid and a weak base. pK_a of acetic acid = 4.76 and pK_b of ammonium hydroxide = 4.75. Find the pH of its solution.',
'''For a salt of a weak acid and a weak base: pH = 7 + ½(pK_a – pK_b)
pH = 7 + ½(4.76 – 4.75)
pH = 7 + ½ × 0.01 = 7 + 0.005
pH = 7.005 (almost neutral)''',
['7 + ½(pK_a – pK_b) / 7 + ½(pKa – pKb)','4.76 – 4.75 / 0.005','7.005'],
'This pH does not depend on the concentration of the salt. It is above 7 when pK_a is larger than pK_b.',**S)

b.W('6.26',SP,'medium',3,'The salt A2X3 has K_sp = 1.1 × 10^-23. Its ions do not react with water. How much of it dissolves in pure water, in mol L^-1?',
'''A2X3(s) ⇌ 2A^3+ + 3X^2-
Let the solubility be S mol L^-1. Then [A^3+] = 2S and [X^2-] = 3S.
K_sp = [A^3+]^2 × [X^2-]^3 = (2S)^2 × (3S)^3 = 108 S^5
108 S^5 = 1.1 × 10^-23
S^5 = 1.0 × 10^-25
S = 1.0 × 10^-5 mol L^-1''',
['2S','3S','(2S)^2 × (3S)^3 / 108 S^5','1.0 × 10^-5 mol L^-1 / 10^-5'],
'The number (2 or 3) is used twice: once to get the ion concentration and once as the power.',**S)

b.W('6.27',SP,'medium',4,'K_sp of Ni(OH)2 is 2.0 × 10^-15 and K_sp of AgCN is 6 × 10^-17. Which of the two dissolves more in water? Show your working.',
'''AgCN ⇌ Ag^+ + CN^-
Let its solubility be x. K_sp = x × x = x^2 = 6 × 10^-17
x = 7.7 × 10^-9 mol L^-1
Ni(OH)2 ⇌ Ni^2+ + 2OH^-
Let its solubility be y. K_sp = y × (2y)^2 = 4y^3 = 2.0 × 10^-15
y^3 = 5.0 × 10^-16
y = 7.9 × 10^-6 mol L^-1
y is about 1000 times larger than x, so Ni(OH)2 is more soluble than AgCN.''',
['x^2 = 6 × 10^-17 / x^2','7.7 × 10^-9 / 7.8 × 10^-9 / 7.75 × 10^-9','4y^3 = 2.0 × 10^-15 / y × (2y)^2 / 4y^3','7.9 × 10^-6 / 7.94 × 10^-6','Ni(OH)2 is more soluble / Ni(OH)2 dissolves more'],
'The salts give different numbers of ions, so compare solubilities, not K_sp values. Some copies of the book print 0.58 × 10^-4 for Ni(OH)2; the correct value is 7.9 × 10^-6 mol L^-1.',**S)

b.W('6.28',SP,'medium',3,'How many moles of Ni(OH)2 can dissolve in 1 L of 0.10 M NaOH? K_sp of Ni(OH)2 = 2.0 × 10^-15.',
'''Ni(OH)2 ⇌ Ni^2+ + 2OH^-
Let the solubility be S mol L^-1. Then [Ni^2+] = S.
NaOH already gives 0.10 M OH^-, so [OH^-] = 0.10 + 2S.
K_sp is very small, so 2S is ignored and [OH^-] = 0.10 M.
K_sp = [Ni^2+] × [OH^-]^2
2.0 × 10^-15 = S × (0.10)^2
S = 2.0 × 10^-13 mol L^-1
So 2.0 × 10^-13 mol dissolves in 1 L.''',
['0.10 + 2S / 0.10 M OH^-','[Ni^2+] × [OH^-]^2 / S × (0.10)^2','2.0 × 10^-13 / 2 × 10^-13'],
'OH^- is the common ion. It cuts the solubility from about 8 × 10^-6 M in pure water to 2 × 10^-13 M.',**S)

# ---------- Exercises 6.1–6.17 ----------
b.W('6.1',PH,'medium',3,'A closed container holds a liquid and its vapour at equilibrium. The temperature is kept constant. Suddenly the container is made larger.\n(a) What happens to the vapour pressure at first?\n(b) How do the rates of evaporation and condensation compare at first?\n(c) What happens in the end, and what is the final vapour pressure?',
'''(a) The vapour pressure falls at first, because the same amount of vapour now fills a larger volume.
(b) The rate of evaporation stays the same, because the temperature and the liquid surface have not changed. The rate of condensation falls, because fewer vapour molecules hit the surface each second. So evaporation is faster than condensation.
(c) More liquid evaporates, so the vapour pressure rises and condensation speeds up. In the end the two rates become equal and equilibrium returns.
The final vapour pressure is the same as the original one, because vapour pressure depends only on temperature.''',
['vapour pressure falls / vapour pressure decreases','rate of evaporation stays the same / evaporation rate remains constant','rate of condensation falls / condensation rate decreases','rates become equal / equilibrium returns','same as the original / final vapour pressure is the same'],
'Volume does not fix the vapour pressure of a liquid; temperature does. This is true as long as some liquid is still left.')

b.W('6.2',KK,'easy',2,'2SO2(g) + O2(g) ⇌ 2SO3(g)\nAn equilibrium mixture has 0.60 M SO2, 0.82 M O2 and 1.90 M SO3. Find K_c.',
'''K_c = [SO3]^2 ÷ ([SO2]^2 × [O2])
K_c = (1.90)^2 ÷ [(0.60)^2 × 0.82]
K_c = 3.61 ÷ (0.36 × 0.82)
K_c = 3.61 ÷ 0.2952
K_c = 12.2 L mol^-1''',
['[SO3]^2 ÷ ([SO2]^2 × [O2]) / [SO3]^2 [SO2]^2 [O2]','3.61','0.2952 / 0.295','12.2 / 12.23 / 12.229'],
'Three moles of gas become two, so one concentration unit is left below. That is why the unit is L mol^-1.')

b.W('6.3',KK,'medium',3,'Iodine vapour splits as I2(g) ⇌ 2I(g). At a certain temperature the total pressure is 10^5 Pa, and I atoms make up 40% of the gas by volume. Find K_p.',
'''For gases, volume % = mole %. So partial pressure = mole fraction × total pressure.
p(I) = 0.40 × 10^5 = 4.0 × 10^4 Pa
p(I2) = 0.60 × 10^5 = 6.0 × 10^4 Pa
K_p = p(I)^2 ÷ p(I2)
K_p = (4.0 × 10^4)^2 ÷ (6.0 × 10^4)
K_p = 2.67 × 10^4 Pa''',
['p(I) = 0.40 × 10^5 / 4.0 × 10^4 / 0.4 × 10^5','6.0 × 10^4 / 0.60 × 10^5','p(I)^2 ÷ p(I2)','2.67 × 10^4'],
'The rest of the gas, 60%, is I2. If pressures are used in bar, K_p comes out as 0.267, so always state the unit used.')

b.W('6.4',KK,'medium',5,'Give the K_c expression for each equilibrium:\n(i) 2NOCl(g) ⇌ 2NO(g) + Cl2(g)\n(ii) 2Cu(NO3)2(s) ⇌ 2CuO(s) + 4NO2(g) + O2(g)\n(iii) CH3COOC2H5(aq) + H2O(l) ⇌ CH3COOH(aq) + C2H5OH(aq)\n(iv) Fe^3+(aq) + 3OH^-(aq) ⇌ Fe(OH)3(s)\n(v) I2(s) + 5F2(g) ⇌ 2IF5(l)',
'''Pure solids and pure liquids are left out, because their concentrations are constant.
(i) K_c = [NO]^2 × [Cl2] ÷ [NOCl]^2
(ii) K_c = [NO2]^4 × [O2]
(iii) K_c = [CH3COOH] × [C2H5OH] ÷ [CH3COOC2H5]
(iv) K_c = 1 ÷ ([Fe^3+] × [OH^-]^3)
(v) K_c = 1 ÷ [F2]^5''',
['Pure solids and pure liquids are left out / solids are left out','[NO]^2 × [Cl2] ÷ [NOCl]^2','[NO2]^4 × [O2]','[CH3COOH] × [C2H5OH] ÷ [CH3COOC2H5]','1 ÷ ([Fe^3+] × [OH^-]^3)','1 ÷ [F2]^5'],
'In (iii) water is the solvent and is in large excess, so it is left out. In (v) IF5 is a liquid; if it were a gas, [IF5]^2 would appear on top.')

b.W('6.5',KK,'medium',4,'Change these K_p values (pressures in bar) into K_c. Use R = 0.0831 L bar mol^-1 K^-1.\n(i) 2NOCl(g) ⇌ 2NO(g) + Cl2(g), K_p = 1.8 × 10^-2 at 500 K\n(ii) CaCO3(s) ⇌ CaO(s) + CO2(g), K_p = 167 at 1073 K',
'''K_p = K_c × (RT) to the power Δn, where Δn counts only gas moles.
(i) Δn = (2 + 1) – 2 = 1, so K_c = K_p ÷ RT
RT = 0.0831 × 500 = 41.55
K_c = 1.8 × 10^-2 ÷ 41.55 = 4.33 × 10^-4
(ii) Δn = 1 – 0 = 1, because only CO2 is a gas
RT = 0.0831 × 1073 = 89.17
K_c = 167 ÷ 89.17 = 1.87''',
['K_c = K_p ÷ RT / Kp = Kc(RT)','Δn = 1 / = 1','4.33 × 10^-4 / 4.3 × 10^-4 / 4.4 × 10^-4','1.87 / 1.90 / 1.9'],
'Never count solids in Δn. If R = 0.0821 L atm mol^-1 K^-1 is used for part (ii), the answer is 1.90.')

b.W('6.6',KK,'easy',1,'NO(g) + O3(g) ⇌ NO2(g) + O2(g)\nK_c = 6.3 × 10^14 at 1000 K. The forward and the reverse reaction each take place in one step between two molecules. What is K_c for the reverse reaction at 1000 K?',
'''Reversing an equation turns its equilibrium constant upside down.
K_c (reverse) = 1 ÷ K_c (forward)
K_c (reverse) = 1 ÷ (6.3 × 10^14)
K_c (reverse) = 1.59 × 10^-15''',
['1 ÷ K_c / 1 ÷ (6.3 × 10^14)','1.59 × 10^-15 / 1.6 × 10^-15'],
'A huge K forward means a tiny K backward: NO2 and O2 hardly react to give NO and O3.')

b.W('6.7',KK,'easy',2,'An equilibrium constant expression leaves out pure solids and pure liquids. Give the reason.',
'''Molar concentration = moles ÷ volume = density ÷ molar mass (in matching units).
For a pure solid or liquid, density and molar mass are fixed at a given temperature.
So its concentration is constant. It does not depend on how much of it is present.
This constant is joined with the equilibrium constant, so it is not written in the expression.
In short, its activity is taken as 1.''',
['density ÷ molar mass / density and molar mass are fixed','concentration is constant / constant concentration','does not depend on how much / independent of amount','joined with the equilibrium constant / included in the equilibrium constant / activity is taken as 1'],
'The solid or liquid must still be present for the equilibrium to exist, even though it is not written.')

b.W('6.8',KK,'hard',4,'0.482 mol of N2 and 0.933 mol of O2 are put in a 10 L vessel. They form a little N2O:\n2N2(g) + O2(g) ⇌ 2N2O(g), K_c = 2.0 × 10^-37\nFind the concentration of each gas at equilibrium.',
'''Starting concentrations: [N2] = 0.482 ÷ 10 = 0.0482 M, [O2] = 0.933 ÷ 10 = 0.0933 M
K_c is extremely small, so almost no N2 or O2 is used up.
At equilibrium: [N2] = 0.0482 M and [O2] = 0.0933 M
K_c = [N2O]^2 ÷ ([N2]^2 × [O2])
[N2O]^2 = 2.0 × 10^-37 × (0.0482)^2 × 0.0933 = 4.34 × 10^-41
[N2O] = 6.6 × 10^-21 M''',
['0.0482 M / 0.0482','0.0933 M / 0.0933','K_c is extremely small / K_c is very small / almost no N2 or O2 is used up','[N2O]^2 ÷ ([N2]^2 × [O2])','6.6 × 10^-21 / 6.58 × 10^-21'],
'When K is this small, treat the reactant concentrations as unchanged. No cubic equation is needed.')

b.W('6.9',KK,'medium',3,'2NO(g) + Br2(g) ⇌ 2NOBr(g)\n0.087 mol of NO and 0.0437 mol of Br2 are mixed in a closed vessel at constant temperature. At equilibrium there is 0.0518 mol of NOBr. How many moles of NO and of Br2 are left?',
'''2 mol NOBr needs 2 mol NO, so NO used = 0.0518 mol
2 mol NOBr needs 1 mol Br2, so Br2 used = 0.0518 ÷ 2 = 0.0259 mol
NO left = 0.087 – 0.0518 = 0.0352 mol
Br2 left = 0.0437 – 0.0259 = 0.0178 mol''',
['NO used = 0.0518 mol / 0.0518','0.0259 mol / 0.0259','0.0352 mol / 0.0352 / 0.035','0.0178 mol / 0.0178'],
'Use the mole ratio of the equation for the amounts used, then subtract. K is not needed here.')

b.W('6.10',KK,'medium',3,'2SO2(g) + O2(g) ⇌ 2SO3(g)\nK_p = 2.0 × 10^10 bar^-1 at 450 K. What is K_c at 450 K? Use R = 0.0831 L bar mol^-1 K^-1.',
'''K_p = K_c × (RT) to the power Δn
Δn = 2 – (2 + 1) = –1
So K_p = K_c ÷ RT, which gives K_c = K_p × RT
RT = 0.0831 × 450 = 37.4 L bar mol^-1
K_c = 2.0 × 10^10 × 37.4
K_c = 7.48 × 10^11 L mol^-1''',
['Δn = 2 – (2 + 1) = –1 / –1','K_c = K_p × RT','37.4 / 37.395 / 37.35','7.48 × 10^11 / 7.47 × 10^11 / 7.5 × 10^11'],
'Δn is negative, so K_c is larger than K_p here. A quick check on the sign of Δn saves the whole answer.')

b.W('6.11',KK,'medium',3,'HI(g) is filled into a flask at 0.2 atm. It splits as 2HI(g) ⇌ H2(g) + I2(g). When equilibrium is reached, p(HI) is 0.04 atm. Find K_p.',
'''Fall in pressure of HI = 0.2 – 0.04 = 0.16 atm
2 mol HI gives 1 mol H2 and 1 mol I2.
p(H2) = p(I2) = 0.16 ÷ 2 = 0.08 atm
K_p = p(H2) × p(I2) ÷ p(HI)^2
K_p = (0.08 × 0.08) ÷ (0.04)^2
K_p = 0.0064 ÷ 0.0016 = 4.0''',
['0.16 atm / 0.16','0.08 atm / 0.08','p(H2) × p(I2) ÷ p(HI)^2','4.0 / = 4'],
'Half of the HI pressure that is lost goes to H2 and half to I2. Using 0.16 for each is the common mistake.')

b.W('6.12',QQ,'medium',4,'A 20 L vessel at 500 K contains 1.57 mol N2, 1.92 mol H2 and 8.13 mol NH3.\nN2(g) + 3H2(g) ⇌ 2NH3(g), K_c = 1.7 × 10^2 at 500 K\nCheck whether this mixture is at equilibrium. If it is not, which way will the net reaction go?',
'''[N2] = 1.57 ÷ 20 = 0.0785 M
[H2] = 1.92 ÷ 20 = 0.096 M
[NH3] = 8.13 ÷ 20 = 0.4065 M
Q_c = [NH3]^2 ÷ ([N2] × [H2]^3)
Q_c = (0.4065)^2 ÷ [0.0785 × (0.096)^3]
Q_c = 2.38 × 10^3
Q_c is not equal to K_c, so the mixture is not at equilibrium.
Q_c > K_c, so the net reaction goes in the reverse direction: NH3 breaks up into N2 and H2.''',
['0.0785','0.4065 / 0.407','2.38 × 10^3 / 2.379 × 10^3 / 2.4 × 10^3','not at equilibrium','Q_c > K_c','reverse direction / backward'],
'Change moles to concentration first. The volume does not cancel, because the two sides have different numbers of gas moles.')

b.W('6.13',KK,'easy',2,'A gas reaction has this equilibrium constant expression:\nK_c = [NH3]^4 × [O2]^5 ÷ ([NO]^4 × [H2O]^6)\nWrite its balanced equation.',
'''The top terms are the products and the bottom terms are the reactants. The powers are the coefficients.
Products: 4NH3 and 5O2
Reactants: 4NO and 6H2O
4NO(g) + 6H2O(g) ⇌ 4NH3(g) + 5O2(g)
Check: N 4 = 4, H 12 = 12, O 4 + 6 = 10 = 5 × 2''',
['top terms are the products / numerator products','powers are the coefficients / power coefficient','4NO(g) + 6H2O(g) ⇌ 4NH3(g) + 5O2(g) / 4NO + 6H2O ⇌ 4NH3 + 5O2'],
'Products are always in the numerator. Writing the familiar oxidation of ammonia, 4NH3 + 5O2 → products, gives the equation backwards.')

b.W('6.14',KK,'medium',3,'1 mol of H2O and 1 mol of CO are heated to 725 K in a 10 L vessel.\nH2O(g) + CO(g) ⇌ H2(g) + CO2(g)\nWhen equilibrium is reached, 40% of the water (by mass) has reacted. Find K_c.',
'''Water used = 40% of 1 mol = 0.4 mol
At equilibrium: H2O = 1 – 0.4 = 0.6 mol and CO = 0.6 mol
H2 = 0.4 mol and CO2 = 0.4 mol
In 10 L: [H2O] = [CO] = 0.06 M and [H2] = [CO2] = 0.04 M
K_c = [H2] × [CO2] ÷ ([H2O] × [CO])
K_c = (0.04 × 0.04) ÷ (0.06 × 0.06)
K_c = 0.44''',
['0.4 mol / 0.04 M','0.6 mol / 0.06 M','[H2] × [CO2] ÷ ([H2O] × [CO])','0.44 / 0.444'],
'40% by mass of one substance is also 40% of its moles. The 10 L cancels because both sides have 2 mol of gas.')

b.W('6.15',KK,'medium',3,'H2(g) + I2(g) ⇌ 2HI(g), K_c = 54.8 at 700 K\nOnly HI was put in the vessel at the start. At equilibrium [HI] = 0.5 mol L^-1. What are [H2] and [I2]?',
'''Only HI was taken, and 2HI gives 1 H2 and 1 I2. So [H2] = [I2] = x.
K_c = [HI]^2 ÷ ([H2] × [I2])
54.8 = (0.5)^2 ÷ x^2
x^2 = 0.25 ÷ 54.8 = 4.56 × 10^-3
x = 0.068
[H2] = [I2] = 0.068 mol L^-1''',
['[H2] = [I2] = x / [H2] = [I2]','[HI]^2 ÷ ([H2] × [I2])','4.56 × 10^-3 / 0.00456','0.068 / 0.0675'],
'K_c belongs to the equation as written (HI as product). For the splitting of HI you would use 1 ÷ 54.8 and get the same answer.')

b.W('6.16',KK,'hard',4,'2ICl(g) ⇌ I2(g) + Cl2(g), K_c = 0.14\nThe starting concentration of ICl is 0.78 M, with no I2 or Cl2. Find all three concentrations at equilibrium.',
'''Let [I2] = [Cl2] = x at equilibrium. Then [ICl] = 0.78 – 2x.
K_c = x^2 ÷ (0.78 – 2x)^2 = 0.14
Take the square root of both sides: x ÷ (0.78 – 2x) = 0.374
x = 0.292 – 0.748x
1.748x = 0.292
x = 0.167
[I2] = [Cl2] = 0.167 M
[ICl] = 0.78 – 2 × 0.167 = 0.446 M''',
['0.78 – 2x','x^2 ÷ (0.78 – 2x)^2 / 0.374','0.167 M / 0.167','0.446 M / 0.446 / 0.45'],
'Two ICl are lost for each I2 formed, so write 2x. Taking the square root avoids a quadratic.')

b.W('6.17',KK,'hard',3,'Ethane at 4.0 atm is put in a flask at 899 K and left to reach equilibrium:\nC2H6(g) ⇌ C2H4(g) + H2(g), K_p = 0.04 atm\nWhat is the pressure of C2H6 at equilibrium?',
'''Let the pressure of C2H6 fall by x atm.
At equilibrium: p(C2H6) = 4.0 – x and p(C2H4) = p(H2) = x
K_p = x^2 ÷ (4.0 – x) = 0.04
x^2 + 0.04x – 0.16 = 0
x = [–0.04 + √(0.0016 + 0.64)] ÷ 2 = (–0.04 + 0.80) ÷ 2
x = 0.38 atm
p(C2H6) = 4.0 – 0.38 = 3.62 atm''',
['4.0 – x / 4 – x','x^2 + 0.04x – 0.16 = 0 / x^2 ÷ (4.0 – x)','0.38 atm / 0.38','3.62 atm / 3.62'],
'x is about 10% of 4.0, so solving the quadratic is safer than ignoring x.')

# ---------- Exercises 6.18–6.34 ----------
b.W('6.18',QQ,'hard',5,'Acetic acid and ethanol form an ester:\nCH3COOH(l) + C2H5OH(l) ⇌ CH3COOC2H5(l) + H2O(l)\nHere water is only a product. It is not a solvent and not in excess.\n(i) Write the reaction quotient Q_c.\n(ii) At 293 K, 1.00 mol of acid and 0.18 mol of ethanol give 0.171 mol of ester at equilibrium. Find K_c.\n(iii) In another run at 293 K, 1.0 mol of acid and 0.5 mol of ethanol give 0.214 mol of ester after some time. Is this mixture at equilibrium?',
'''(i) Q_c = [CH3COOC2H5] × [H2O] ÷ ([CH3COOH] × [C2H5OH])
The volume V cancels because there are 2 mol on each side, so moles can be used directly.
(ii) At equilibrium: ester = water = 0.171 mol
Acid = 1.00 – 0.171 = 0.829 mol
Ethanol = 0.18 – 0.171 = 0.009 mol
K_c = (0.171 × 0.171) ÷ (0.829 × 0.009) = 3.92
(iii) Ester = water = 0.214 mol
Acid = 1.0 – 0.214 = 0.786 mol
Ethanol = 0.5 – 0.214 = 0.286 mol
Q_c = (0.214 × 0.214) ÷ (0.786 × 0.286) = 0.204
Q_c < K_c, so equilibrium has not been reached. More ester will form.''',
['[CH3COOC2H5] × [H2O] ÷ ([CH3COOH] × [C2H5OH])','0.829','0.009','3.92 / 3.9','0.204 / 0.2037 / 0.20','equilibrium has not been reached / not at equilibrium'],
'Water must be included here because its concentration changes. It is left out only when it is the solvent in large excess.')

b.W('6.19',KK,'medium',3,'Pure PCl5 is put in an empty vessel at 473 K:\nPCl5(g) ⇌ PCl3(g) + Cl2(g), K_c = 8.3 × 10^-3\nAt equilibrium [PCl5] = 0.5 × 10^-1 mol L^-1. Find [PCl3] and [Cl2].',
'''Pure PCl5 gives equal moles of PCl3 and Cl2. So [PCl3] = [Cl2] = x.
K_c = x^2 ÷ [PCl5]
x^2 = 8.3 × 10^-3 × 0.05 = 4.15 × 10^-4
x = 0.02
[PCl3] = [Cl2] = 0.02 mol L^-1''',
['[PCl3] = [Cl2] = x / [PCl3] = [Cl2]','4.15 × 10^-4','0.02 mol L^-1 / 0.02 / 0.0204'],
'0.05 M is already the equilibrium value of PCl5, so do not subtract x from it.')

b.W('6.20',QQ,'hard',4,'In steel making, iron(II) oxide is reduced by carbon monoxide:\nFeO(s) + CO(g) ⇌ Fe(s) + CO2(g), K_p = 0.265 at 1050 K\nThe starting pressures are p(CO) = 1.4 atm and p(CO2) = 0.80 atm. Find both pressures at equilibrium.',
'''Solids are left out, so K_p = p(CO2) ÷ p(CO).
Q_p = 0.80 ÷ 1.4 = 0.571
Q_p > K_p, so the reaction goes in the reverse direction. CO2 falls and CO rises by x atm.
At equilibrium: p(CO2) = 0.80 – x and p(CO) = 1.4 + x
(0.80 – x) ÷ (1.4 + x) = 0.265
0.80 – x = 0.371 + 0.265x
1.265x = 0.429
x = 0.339 atm
p(CO) = 1.4 + 0.339 = 1.739 atm
p(CO2) = 0.80 – 0.339 = 0.461 atm''',
['p(CO2) ÷ p(CO)','0.571 / 0.57','reverse direction / Q_p > K_p / backward','0.339','1.739 atm / 1.739 / 1.74','0.461 atm / 0.461 / 0.46'],
'Find Q first to know the sign of x. One gas molecule forms from one, so K_p has no unit and the total pressure stays 2.2 atm.')

b.W('6.21',QQ,'medium',3,'N2(g) + 3H2(g) ⇌ 2NH3(g), K_c = 0.061 at 500 K\nA sample of the reaction mixture has 3.0 mol L^-1 N2, 2.0 mol L^-1 H2 and 0.5 mol L^-1 NH3. Has equilibrium been reached? If not, which way does the reaction go?',
'''Q_c = [NH3]^2 ÷ ([N2] × [H2]^3)
Q_c = (0.5)^2 ÷ (3.0 × (2.0)^3)
Q_c = 0.25 ÷ 24 = 0.0104
K_c = 0.061, so Q_c < K_c and the mixture is not at equilibrium.
The reaction goes in the forward direction and makes more NH3 until Q_c = K_c.''',
['[NH3]^2 ÷ ([N2] × [H2]^3)','0.0104 / 0.0104 / 0.01','Q_c < K_c','not at equilibrium','forward direction / more NH3'],
'Q smaller than K means there is too little product, so the reaction moves forward.')

b.W('6.22',KK,'hard',4,'2BrCl(g) ⇌ Br2(g) + Cl2(g), K_c = 32 at 500 K\nPure BrCl is taken at 3.3 × 10^-3 mol L^-1. What is [BrCl] when equilibrium is reached?',
'''Let [Br2] = [Cl2] = x. Then [BrCl] = 3.3 × 10^-3 – 2x.
K_c = x^2 ÷ (3.3 × 10^-3 – 2x)^2 = 32
Take the square root: x ÷ (3.3 × 10^-3 – 2x) = 5.66
x = 18.68 × 10^-3 – 11.32x
12.32x = 18.68 × 10^-3
x = 1.516 × 10^-3
[BrCl] = 3.3 × 10^-3 – 2 × 1.516 × 10^-3
[BrCl] = 0.268 × 10^-3, which is about 3 × 10^-4 mol L^-1''',
['3.3 × 10^-3 – 2x','5.66 / 5.65','1.516 × 10^-3 / 1.5 × 10^-3 / 1.52 × 10^-3','3 × 10^-4 / 2.7 × 10^-4 / 2.68 × 10^-4 / 0.268 × 10^-3'],
'The answer is a small difference of two close numbers, so keep x to four figures. Rounding x too early spoils the result.')

b.W('6.23',KK,'hard',5,'C(s) + CO2(g) ⇌ 2CO(g)\nAt 1127 K and a total pressure of 1 atm, the gas in equilibrium with solid carbon has 90.55% CO by mass. The rest is CO2. Find K_c.\nMolar masses: CO = 28, CO2 = 44 g mol^-1. R = 0.0821 L atm mol^-1 K^-1.',
'''Take 100 g of the gas mixture: 90.55 g CO and 9.45 g CO2.
Moles of CO = 90.55 ÷ 28 = 3.234 mol
Moles of CO2 = 9.45 ÷ 44 = 0.215 mol
Total = 3.449 mol
p(CO) = (3.234 ÷ 3.449) × 1 atm = 0.938 atm
p(CO2) = (0.215 ÷ 3.449) × 1 atm = 0.0623 atm
K_p = p(CO)^2 ÷ p(CO2) = (0.938)^2 ÷ 0.0623 = 14.1
Δn = 2 – 1 = 1, so K_c = K_p ÷ RT
K_c = 14.1 ÷ (0.0821 × 1127) = 14.1 ÷ 92.5
K_c = 0.15''',
['3.234 / 3.23','0.215 / 0.2148 / 0.21','0.938','14.1 / 14.12 / 14.2 / 14.19','K_c = K_p ÷ RT','0.15 / 0.153 / 0.149 / 0.154'],
'Mass % must be changed to moles before finding partial pressures. Small rounding differences give 0.149 to 0.154.')

b.W('6.24',KK,'medium',4,'NO(g) + ½O2(g) ⇌ NO2(g) at 298 K\nΔ_fG°(NO2) = 52.0 kJ mol^-1\nΔ_fG°(NO) = 87.0 kJ mol^-1\nΔ_fG°(O2) = 0\nFind (a) ΔG° of the reaction and (b) its equilibrium constant. R = 8.314 J K^-1 mol^-1.',
'''(a) ΔG° = sum of Δ_fG° of products – sum of Δ_fG° of reactants
ΔG° = 52.0 – (87.0 + ½ × 0)
ΔG° = –35.0 kJ mol^-1
(b) ΔG° = –2.303 RT log K
log K = 35000 ÷ (2.303 × 8.314 × 298)
log K = 35000 ÷ 5705.8 = 6.134
K = antilog(6.134) = 1.36 × 10^6''',
['52.0 – (87.0 + ½ × 0) / products – reactants / 52.0 – 87.0','–35.0 kJ mol^-1 / –35 kJ mol^-1','ΔG° = –2.303 RT log K / -RT ln K','6.134 / 6.13 / 14.13','1.36 × 10^6 / 1.365 × 10^6 / 1.4 × 10^6'],
'A negative ΔG° gives K greater than 1. Put ΔG° in joules when R is in J K^-1 mol^-1.')

b.W('6.25',QQ,'medium',3,'The volume of each equilibrium mixture below is increased, so the pressure falls. Will the moles of products increase, decrease or stay the same?\n(a) PCl5(g) ⇌ PCl3(g) + Cl2(g)\n(b) CaO(s) + CO2(g) ⇌ CaCO3(s)\n(c) 3Fe(s) + 4H2O(g) ⇌ Fe3O4(s) + 4H2(g)',
'''When pressure falls, the equilibrium shifts to the side with more moles of gas.
(a) Gas moles: 1 on the left, 2 on the right. It shifts forward, so the products increase.
(b) Gas moles: 1 on the left, 0 on the right. It shifts backward, so the product decreases.
(c) Gas moles: 4 on the left, 4 on the right. There is no shift, so the products stay the same.''',
['side with more moles of gas / more gas moles','(a) products increase / shifts forward so the products increase','(b) product decreases / shifts backward so the product decreases','(c) products stay the same / no shift'],
'Count only the gases. Solids such as CaO, Fe and Fe3O4 do not matter for pressure changes.')

b.W('6.26',QQ,'medium',4,'Which of these equilibria are disturbed when the pressure is raised? For each one that is, say if it moves forward or backward.\n(i) COCl2(g) ⇌ CO(g) + Cl2(g)\n(ii) CH4(g) + 2S2(g) ⇌ CS2(g) + 2H2S(g)\n(iii) CO2(g) + C(s) ⇌ 2CO(g)\n(iv) 2H2(g) + CO(g) ⇌ CH3OH(g)\n(v) CaCO3(s) ⇌ CaO(s) + CO2(g)\n(vi) 4NH3(g) + 5O2(g) ⇌ 4NO(g) + 6H2O(g)',
'''Higher pressure pushes an equilibrium to the side with fewer moles of gas.
(i) 1 → 2 gas moles: affected, moves backward
(ii) 3 → 3 gas moles: not affected
(iii) 1 → 2 gas moles: affected, moves backward
(iv) 3 → 1 gas moles: affected, moves forward
(v) 0 → 1 gas moles: affected, moves backward
(vi) 9 → 10 gas moles: affected, moves backward
So all except (ii) are affected. Only (iv) moves forward.''',
['side with fewer moles of gas / fewer gas moles','(ii) not affected / not affected','(iv) moves forward / Only (iv) moves forward','(i) moves backward / affected, moves backward','all except (ii) are affected'],
'Leave out solids while counting. In (iii) carbon is a solid, so it is 1 gas mole against 2, not 2 against 2.')

b.W('6.27',KK,'hard',4,'H2(g) + Br2(g) ⇌ 2HBr(g), K_p = 1.6 × 10^5 at 1024 K\nA sealed container at 1024 K is filled with HBr at 10.0 bar. Find the pressure of each gas at equilibrium.',
'''HBr splits: 2HBr(g) ⇌ H2(g) + Br2(g)
K for this reverse reaction = 1 ÷ (1.6 × 10^5) = 6.25 × 10^-6
Let p(H2) = p(Br2) = x. Then p(HBr) = 10.0 – 2x.
x^2 ÷ (10.0 – 2x)^2 = 6.25 × 10^-6
Take the square root: x ÷ (10.0 – 2x) = 2.5 × 10^-3
x = 2.5 × 10^-2 – 5.0 × 10^-3 x
x = 2.5 × 10^-2 bar
p(H2) = p(Br2) = 2.5 × 10^-2 bar
p(HBr) = 10.0 – 0.05 = 9.95 bar, which is about 10 bar''',
['6.25 × 10^-6','10.0 – 2x / 10 – 2x','2.5 × 10^-3','2.5 × 10^-2 bar / 0.025 / 2.5 × 10^-2','9.95 bar / 10 bar / 10.0 bar'],
'We start from the product side, so use 1 ÷ K. As K is large, very little HBr splits.')

b.W('6.28',QQ,'medium',4,'Hydrogen can be made from natural gas and steam. The forward reaction is endothermic:\nCH4(g) + H2O(g) ⇌ CO(g) + 3H2(g)\n(a) Write the expression for K_p.\n(b) What happens to K_p and to the composition of the equilibrium mixture when\n(i) the pressure is increased\n(ii) the temperature is increased\n(iii) a catalyst is added?',
'''(a) K_p = p(CO) × p(H2)^3 ÷ [p(CH4) × p(H2O)]
(b) (i) Higher pressure: K_p does not change. There are 2 gas moles on the left and 4 on the right, so the equilibrium shifts backward. There is less CO and H2.
(ii) Higher temperature: K_p increases because the reaction is endothermic. The equilibrium shifts forward. There is more CO and H2.
(iii) Catalyst: K_p does not change and the composition does not change. Equilibrium is only reached faster.''',
['p(CO) × p(H2)^3 ÷ [p(CH4) × p(H2O)]','shifts backward','K_p increases','shifts forward','composition does not change / reached faster','K_p does not change'],
'Only temperature changes the value of K. Pressure can move the position of equilibrium, but not K.')

b.W('6.29',QQ,'easy',2,'2H2(g) + CO(g) ⇌ CH3OH(g) is at equilibrium. Which way does it shift when\n(a) H2 is added\n(b) CH3OH is added\n(c) CO is removed\n(d) CH3OH is removed?',
'''The equilibrium shifts so as to use up what is added, or to replace what is removed.
(a) H2 added: shifts forward, more CH3OH forms
(b) CH3OH added: shifts backward, more H2 and CO form
(c) CO removed: shifts backward, CH3OH splits to replace CO
(d) CH3OH removed: shifts forward, more CH3OH forms''',
['use up what is added / replace what is removed / Le Chatelier','H2 added: shifts forward','CH3OH added: shifts backward','CO removed: shifts backward','CH3OH removed: shifts forward'],
'None of these changes alters K_c. They change Q_c, and the reaction moves until Q_c equals K_c again.')

b.W('6.30',QQ,'medium',4,'PCl5(g) ⇌ PCl3(g) + Cl2(g), Δ_rH° = +124.0 kJ mol^-1\nK_c = 8.3 × 10^-3 at 473 K\n(a) Write the expression for K_c.\n(b) Find K_c for the reverse reaction at 473 K.\n(c) What happens to K_c if (i) more PCl5 is added, (ii) the pressure is raised, (iii) the temperature is raised?',
'''(a) K_c = [PCl3] × [Cl2] ÷ [PCl5]
(b) K_c (reverse) = 1 ÷ (8.3 × 10^-3) = 120.48
(c) (i) K_c does not change, because the temperature is constant.
(ii) K_c does not change, because the temperature is constant.
(iii) K_c increases, because the reaction is endothermic (ΔH° is positive).''',
['[PCl3] × [Cl2] ÷ [PCl5]','120.48 / 120.5 / 120','K_c does not change / no change','K_c increases','endothermic'],
'Adding PCl5 or raising the pressure can shift the position of equilibrium, but K_c depends only on temperature.')

b.W('6.31',KK,'medium',3,'In the water gas shift reaction, carbon monoxide reacts with steam to give more hydrogen:\nCO(g) + H2O(g) ⇌ CO2(g) + H2(g), K_p = 10.1 at 400 °C\nA vessel at 400 °C is filled with CO and steam, each at 4.0 bar. What is the partial pressure of H2 at equilibrium?',
'''Let p(H2) = p(CO2) = x bar at equilibrium. Then p(CO) = p(H2O) = 4.0 – x.
K_p = x^2 ÷ (4.0 – x)^2 = 10.1
Take the square root: x ÷ (4.0 – x) = 3.178
x = 12.71 – 3.178x
4.178x = 12.71
x = 3.04
p(H2) = 3.04 bar''',
['4.0 – x / 4 – x','x^2 ÷ (4.0 – x)^2','3.178 / 3.18','3.04 bar / 3.04 / 3.0 bar'],
'Some copies of the book print 0.96 bar; that is the pressure of the CO and steam left over (4.0 – 3.04). The correct value for H2 is 3.04 bar.')

b.W('6.32',KK,'easy',2,'In which of these reactions will both reactants and products be present in good amounts at equilibrium? Explain.\n(a) Cl2(g) ⇌ 2Cl(g), K_c = 5 × 10^-39\n(b) Cl2(g) + 2NO(g) ⇌ 2NOCl(g), K_c = 3.7 × 10^8\n(c) Cl2(g) + 2NO2(g) ⇌ 2NO2Cl(g), K_c = 1.8',
'''When K_c lies between about 10^-3 and 10^3, both reactants and products are present in good amounts.
(a) K_c is extremely small, so the mixture is almost all reactant.
(b) K_c is very large, so the mixture is almost all product.
(c) K_c = 1.8 lies in this range, so both are present in good amounts.
Answer: reaction (c)''',
['10^-3 and 10^3','almost all reactant / mostly reactants','almost all product / mostly products','reaction (c) / (c) K_c = 1.8'],
'K much below 10^-3 means almost no reaction. K much above 10^3 means almost complete reaction.')

b.W('6.33',KK,'medium',3,'3O2(g) ⇌ 2O3(g), K_c = 2.0 × 10^-50 at 25 °C\nIn air at 25 °C, the equilibrium concentration of O2 is 1.6 × 10^-2 M. Find the concentration of O3.',
'''K_c = [O3]^2 ÷ [O2]^3
[O3]^2 = K_c × [O2]^3
[O3]^2 = 2.0 × 10^-50 × (1.6 × 10^-2)^3
[O3]^2 = 2.0 × 10^-50 × 4.096 × 10^-6 = 8.19 × 10^-56
[O3] = 2.86 × 10^-28 M''',
['[O3]^2 ÷ [O2]^3','4.096 × 10^-6 / 4.1 × 10^-6','8.19 × 10^-56 / 8.2 × 10^-56','2.86 × 10^-28 / 2.9 × 10^-28'],
'The very small K shows that oxygen does not turn into ozone by itself at 25 °C.')

b.W('6.34',KK,'medium',3,'CO(g) + 3H2(g) ⇌ CH4(g) + H2O(g), K_c = 3.90 at 1300 K\nA 1 L flask at 1300 K holds this mixture at equilibrium. It has 0.30 mol CO, 0.10 mol H2, 0.02 mol H2O and some CH4. Find [CH4].',
'''The volume is 1 L, so moles and mol L^-1 have the same number.
K_c = [CH4] × [H2O] ÷ ([CO] × [H2]^3)
[CH4] = K_c × [CO] × [H2]^3 ÷ [H2O]
[CH4] = 3.90 × 0.30 × (0.10)^3 ÷ 0.02
[CH4] = 0.0585 M = 5.85 × 10^-2 M''',
['[CH4] × [H2O] ÷ ([CO] × [H2]^3)','3.90 × 0.30 × (0.10)^3 ÷ 0.02','5.85 × 10^-2 / 0.0585'],
'The cube on [H2] matters most: (0.10)^3 is 0.001, not 0.3.')

# ---------- Exercises 6.35–6.54 ----------
b.W('6.35',PP,'medium',4,'Explain the term conjugate acid–base pair. Then give the conjugate acid or conjugate base of each species:\nHNO2, CN^-, HClO4, F^-, OH^-, CO3^2-, S^2-',
'''A conjugate acid–base pair is an acid and a base that differ by only one proton (H^+).
Acids lose H^+ to give their conjugate bases:
HNO2 → NO2^-
HClO4 → ClO4^-
Bases gain H^+ to give their conjugate acids:
CN^- → HCN
F^- → HF
OH^- → H2O
CO3^2- → HCO3^-
S^2- → HS^-''',
['differ by only one proton / differ by one H^+','HNO2 → NO2^- / NO2^-','HClO4 → ClO4^- / ClO4^-','HCN and HF / HCN F^- → HF','OH^- → H2O / H2O','HCO3^- and HS^- / HCO3^- S^2- → HS^-'],
'First decide if the species is an acid or a base. OH^- can also lose H^+ to give O^2-, but in water it acts as a base.')

b.W('6.36',PP,'medium',3,'Pick out the species that can act as Lewis acids: H2O, BF3, H^+, NH4^+. Give reasons.',
'''A Lewis acid accepts a pair of electrons.
BF3: boron has only six electrons, so it accepts a lone pair. It is a Lewis acid.
H^+: its 1s orbital is empty, so it accepts a lone pair. It is a Lewis acid.
NH4^+: it gives H^+ to a base, and this H^+ accepts the lone pair. In this way it acts as a Lewis acid.
H2O: oxygen has lone pairs to donate, so it is a Lewis base.
Lewis acids: BF3, H^+ and NH4^+''',
['accepts a pair of electrons / accepts an electron pair / accepts a lone pair','boron has only six electrons / incomplete octet','1s orbital is empty / empty orbital','Lewis acids: BF3, H^+ and NH4^+','H2O Lewis base / lone pairs to donate'],
'BF3 and H^+ are the clear cases, as they have an empty orbital. Nitrogen in NH4^+ has a full octet, so NH4^+ works only by handing over its H^+.')

b.W('6.37',PP,'easy',2,'HF, H2SO4 and HCO3^- act as Brönsted acids in water. For each, write the equation with water and mark the conjugate base.',
'''Each acid gives one proton to water.
HF + H2O ⇌ H3O^+ + F^-; the conjugate base is F^-
H2SO4 + H2O → H3O^+ + HSO4^-; the conjugate base is HSO4^-
HCO3^- + H2O ⇌ H3O^+ + CO3^2-; the conjugate base is CO3^2-''',
['gives one proton / loses H^+','conjugate base is F^- / F^-','conjugate base is HSO4^- / HSO4^-','conjugate base is CO3^2- / CO3^2-'],
'H2SO4 is a strong acid, so its conjugate base HSO4^- is a very weak base. CO3^2- comes from a weak acid, so it is a much stronger base.')

b.W('6.38',PP,'easy',2,'Each of the bases NH2^-, NH3 and HCOO^- takes a proton from water. Write the equations and name the conjugate acid formed in each case.',
'''Each base accepts one proton from water.
NH2^- + H2O → NH3 + OH^-; the conjugate acid is NH3 (ammonia)
NH3 + H2O ⇌ NH4^+ + OH^-; the conjugate acid is NH4^+ (ammonium ion)
HCOO^- + H2O ⇌ HCOOH + OH^-; the conjugate acid is HCOOH (formic acid)''',
['accepts one proton / gains H^+','conjugate acid is NH3 / NH3','conjugate acid is NH4^+ / NH4^+','conjugate acid is HCOOH / HCOOH / formic acid'],
'The same species can play both parts: NH3 is the conjugate acid of NH2^- and the base whose conjugate acid is NH4^+.')

b.W('6.39',PP,'medium',4,'H2O, HCO3^-, HSO4^- and NH3 behave as acids with some substances and as bases with others. Show the product formed when each one (i) gains a proton and (ii) loses a proton. Say which product is the conjugate acid and which is the conjugate base.',
'''Gaining H^+ gives the conjugate acid. Losing H^+ gives the conjugate base.
H2O: gains H^+ → H3O^+ (conjugate acid); loses H^+ → OH^- (conjugate base)
HCO3^-: gains H^+ → H2CO3 (conjugate acid); loses H^+ → CO3^2- (conjugate base)
HSO4^-: gains H^+ → H2SO4 (conjugate acid); loses H^+ → SO4^2- (conjugate base)
NH3: gains H^+ → NH4^+ (conjugate acid); loses H^+ → NH2^- (conjugate base)''',
['Gaining H^+ gives the conjugate acid','H3O^+ and OH^- / H3O^+ (conjugate acid); loses H^+ → OH^-','H2CO3 and CO3^2- / H2CO3 (conjugate acid); loses H^+ → CO3^2-','H2SO4 and SO4^2- / H2SO4 (conjugate acid); loses H^+ → SO4^2-','NH4^+ and NH2^- / NH4^+ (conjugate acid); loses H^+ → NH2^-'],
'Check the charge each time: it goes up by one when H^+ is gained and down by one when H^+ is lost.')

b.W('6.40',PP,'medium',4,'Label OH^-, F^-, H^+ and BCl3 as Lewis acid or Lewis base. For each one, write a reaction that shows this behaviour.',
'''OH^- is a Lewis base. It donates a lone pair: OH^- + H^+ → H2O
F^- is a Lewis base. It donates a lone pair: F^- + BF3 → BF4^-
H^+ is a Lewis acid. It accepts a lone pair: H^+ + NH3 → NH4^+
BCl3 is a Lewis acid. Boron has an incomplete octet and accepts a lone pair: BCl3 + NH3 → Cl3B←NH3''',
['OH^- is a Lewis base','F^- is a Lewis base','H^+ is a Lewis acid','BCl3 is a Lewis acid','donates a lone pair / donates an electron pair','accepts a lone pair / accepts an electron pair'],
'In each reaction the base supplies both electrons of the new bond. This is a coordinate bond.')

b.W('6.41',PP,'easy',1,'Tests on a cold drink show 3.8 × 10^-3 mol of H^+ ions in each litre. Calculate its pH.',
'''pH = –log[H^+]
[H^+] = 3.8 × 10^-3 M
pH = 3 – log 3.8 = 3 – 0.58
pH = 2.42''',
['–log[H^+]','3 – 0.58 / 3 – log 3.8','2.42'],
'For [H^+] = a × 10 to the power –n, pH = n – log a. This form avoids sign mistakes.')

b.W('6.42',PP,'easy',2,'A bottle of vinegar has pH 3.76. How much H^+, in mol L^-1, does it contain?',
'''pH = –log[H^+], so [H^+] = antilog(–pH)
[H^+] = antilog(–3.76)
–3.76 = –4 + 0.24
[H^+] = antilog(0.24) × 10^-4
[H^+] = 1.74 × 10^-4 M''',
['antilog(–pH) / antilog(–3.76)','–4 + 0.24 / antilog(0.24)','1.74 × 10^-4 / 1.7 × 10^-4'],
'Log tables need a positive decimal part, so write –3.76 as –4 + 0.24 before taking the antilog.')

b.W('6.43',WK,'easy',3,'At 298 K the K_a values are: HF 6.8 × 10^-4, HCOOH 1.8 × 10^-4, HCN 4.8 × 10^-9. Find K_b for the conjugate base of each acid. (K_w = 1.0 × 10^-14)',
'''For a conjugate acid–base pair, K_a × K_b = K_w. So K_b = 10^-14 ÷ K_a.
F^-: K_b = 10^-14 ÷ (6.8 × 10^-4) = 1.5 × 10^-11
HCOO^-: K_b = 10^-14 ÷ (1.8 × 10^-4) = 5.6 × 10^-11
CN^-: K_b = 10^-14 ÷ (4.8 × 10^-9) = 2.08 × 10^-6''',
['K_a × K_b = K_w','1.5 × 10^-11 / 1.47 × 10^-11','5.6 × 10^-11 / 5.56 × 10^-11','2.08 × 10^-6 / 2.1 × 10^-6'],
'HCN is the weakest of the three acids, so CN^- is the strongest of the three bases.')

b.W('6.44',WK,'medium',4,'Phenol, C6H5OH, has K_a = 1.0 × 10^-10.\n(a) Find the concentration of phenolate ion, C6H5O^-, in 0.05 M phenol.\n(b) Find the degree of ionisation of phenol when the 0.05 M solution also contains 0.01 M sodium phenolate.',
'''C6H5OH ⇌ C6H5O^- + H^+
(a) Let [C6H5O^-] = [H^+] = x. x is tiny, so [C6H5OH] is nearly 0.05 M.
x^2 ÷ 0.05 = 1.0 × 10^-10
x^2 = 5.0 × 10^-12
[C6H5O^-] = 2.2 × 10^-6 M
(b) Sodium phenolate gives 0.01 M C6H5O^-. This is the common ion.
K_a = 0.01 × [H^+] ÷ 0.05 = 1.0 × 10^-10
[H^+] = 5.0 × 10^-10 M
α = [H^+] ÷ c = 5.0 × 10^-10 ÷ 0.05 = 1.0 × 10^-8''',
['5.0 × 10^-12','2.2 × 10^-6 / 2.24 × 10^-6','common ion','5.0 × 10^-10 / 5 × 10^-10','1.0 × 10^-8 / 10^-8'],
'Without the salt α is 4.47 × 10^-5. The common ion cuts it more than 4000 times.')

b.W('6.45',BU,'hard',5,'H2S ionises in two steps with K_a1 = 9.1 × 10^-8 and K_a2 = 1.2 × 10^-13.\n(a) Find [HS^-] in 0.1 M H2S.\n(b) Find [HS^-] if the solution is also 0.1 M in HCl.\n(c) Find [S^2-] in both solutions.',
'''Step 1: H2S ⇌ H^+ + HS^-
Step 2: HS^- ⇌ H^+ + S^2-
(a) Let [HS^-] = [H^+] = x, and [H2S] is nearly 0.1 M.
x^2 = 9.1 × 10^-8 × 0.1 = 9.1 × 10^-9
[HS^-] = 9.54 × 10^-5 M
(b) HCl makes [H^+] = 0.1 M.
9.1 × 10^-8 = 0.1 × [HS^-] ÷ 0.1
[HS^-] = 9.1 × 10^-8 M, so it falls about 1000 times (common ion effect).
(c) K_a2 = [H^+] × [S^2-] ÷ [HS^-]
Without HCl, [H^+] = [HS^-], so [S^2-] = K_a2 = 1.2 × 10^-13 M
With HCl, [S^2-] = 1.2 × 10^-13 × 9.1 × 10^-8 ÷ 0.1 = 1.09 × 10^-19 M''',
['9.54 × 10^-5 / 9.5 × 10^-5','9.1 × 10^-8 M / 9.1 × 10^-8','common ion effect','[S^2-] = K_a2 / 1.2 × 10^-13 M','1.09 × 10^-19 / 1.1 × 10^-19'],
'The second step adds almost no extra H^+, so [H^+] = [HS^-] in plain H2S. This idea is used to control sulphide ion in salt analysis.')

b.W('6.46',WK,'medium',3,'For 0.05 M acetic acid (K_a = 1.74 × 10^-5), find the degree of dissociation, the acetate ion concentration and the pH.',
'''CH3COOH ⇌ CH3COO^- + H^+
α is small, so K_a = cα^2
α = √(K_a ÷ c) = √(1.74 × 10^-5 ÷ 0.05) = √(3.48 × 10^-4)
α = 1.866 × 10^-2 (about 1.9%)
[CH3COO^-] = cα = 0.05 × 1.866 × 10^-2 = 9.3 × 10^-4 M
[H^+] = [CH3COO^-] = 9.3 × 10^-4 M
pH = –log(9.3 × 10^-4) = 3.03''',
['√(K_a ÷ c) / K_a = cα^2','1.866 × 10^-2 / 1.87 × 10^-2 / 0.0187 / 1.86 × 10^-2 / 0.0186','9.3 × 10^-4 / 0.00093 / 9.35 × 10^-4','3.03'],
'α is about 1.9%, below 5%, so taking (1 – α) as 1 is fine.')

b.W('6.47',WK,'medium',3,'An organic acid HA is a weak acid. The pH of its 0.01 M solution is 4.15. Find [A^-], K_a and pK_a.',
'''[H^+] = antilog(–4.15) = 7.08 × 10^-5 M
HA ⇌ H^+ + A^-, so [A^-] = [H^+] = 7.08 × 10^-5 M
[HA] = 0.01 – 7.08 × 10^-5, which is nearly 0.01 M
K_a = [H^+] × [A^-] ÷ [HA] = (7.08 × 10^-5)^2 ÷ 0.01
K_a = 5.0 × 10^-7
pK_a = –log(5.0 × 10^-7) = 6.30''',
['7.08 × 10^-5','[A^-] = [H^+]','5.0 × 10^-7 / 5.01 × 10^-7 / 5.05 × 10^-7 / 5.08 × 10^-7','6.30 / 6.3 / 6.29'],
'If the small loss from 0.01 M is not ignored, K_a is 5.05 × 10^-7. Values near 5.0 × 10^-7 and pK_a 6.29 to 6.30 are all accepted.')

b.W('6.48',PP,'easy',4,'Find the pH of each solution. Treat every solute as fully ionised.\n(a) 0.003 M HCl\n(b) 0.005 M NaOH\n(c) 0.002 M HBr\n(d) 0.002 M KOH',
'''Acids: pH = –log[H^+]. Bases: pOH = –log[OH^-] and pH = 14 – pOH.
(a) [H^+] = 3 × 10^-3 M, pH = 3 – log 3 = 2.52
(b) [OH^-] = 5 × 10^-3 M, pOH = 3 – log 5 = 2.30, pH = 11.70
(c) [H^+] = 2 × 10^-3 M, pH = 3 – log 2 = 2.70
(d) [OH^-] = 2 × 10^-3 M, pOH = 3 – log 2 = 2.70, pH = 11.30''',
['pH = 14 – pOH / 14 – pOH','2.52','11.70 / 11.7','2.70 / 2.7','11.30 / 11.3'],
'For NaOH and KOH, –log of the concentration gives pOH, not pH. A base must have a pH above 7.')

b.W('6.49',PP,'medium',5,'Find the pH of each solution. All solutes are fully ionised.\n(a) 2 g of TlOH in 2 L of solution\n(b) 0.3 g of Ca(OH)2 in 500 mL of solution\n(c) 0.3 g of NaOH in 200 mL of solution\n(d) 1 mL of 13.6 M HCl made up to 1 L with water\nMolar masses in g mol^-1: TlOH = 221.4, Ca(OH)2 = 74.1, NaOH = 40.',
'''(a) [OH^-] = 2 ÷ (221.4 × 2) = 4.52 × 10^-3 M
pOH = 2.35, pH = 14 – 2.35 = 11.65
(b) [Ca(OH)2] = 0.3 ÷ (74.1 × 0.5) = 8.10 × 10^-3 M
[OH^-] = 2 × 8.10 × 10^-3 = 1.62 × 10^-2 M
pOH = 1.79, pH = 14 – 1.79 = 12.21
(c) [OH^-] = 0.3 ÷ (40 × 0.2) = 3.75 × 10^-2 M
pOH = 1.43, pH = 14 – 1.43 = 12.57
(d) M1V1 = M2V2: 13.6 × 1 = M2 × 1000
[H^+] = 1.36 × 10^-2 M, pH = 1.87''',
['11.65','2 × 8.10 × 10^-3 / 1.62 × 10^-2','12.21','12.57','1.36 × 10^-2 / 0.0136','1.87'],
'Each Ca(OH)2 gives two OH^- ions, so its concentration must be doubled before finding pOH.')

b.W('6.50',WK,'medium',3,'Bromoacetic acid in a 0.1 M solution is ionised to a degree of 0.132. Find the pH of the solution and pK_a of the acid.',
'''[H^+] = cα = 0.1 × 0.132 = 1.32 × 10^-2 M
pH = –log(1.32 × 10^-2) = 1.88
K_a = cα^2 ÷ (1 – α)
K_a = 0.1 × (0.132)^2 ÷ (1 – 0.132)
K_a = 1.742 × 10^-3 ÷ 0.868 = 2.01 × 10^-3
pK_a = –log(2.01 × 10^-3) = 2.70''',
['1.32 × 10^-2 / 0.0132','1.88','cα^2 ÷ (1 – α)','2.01 × 10^-3 / 2.0 × 10^-3','2.70 / 2.7'],
'α is 13.2%, so (1 – α) cannot be taken as 1. Ignoring it gives pK_a 2.76, which is not correct.')

b.W('6.51',WK,'medium',3,'Codeine, C18H21NO3, is a weak base. Its 0.005 M solution has pH 9.95. Find K_b and pK_b.',
'''Cod + H2O ⇌ CodH^+ + OH^- (Cod = codeine)
pOH = 14 – 9.95 = 4.05
[OH^-] = antilog(–4.05) = 8.91 × 10^-5 M
[CodH^+] = [OH^-], and [Cod] is nearly 0.005 M
K_b = (8.91 × 10^-5)^2 ÷ 0.005
K_b = 1.59 × 10^-6
pK_b = –log(1.59 × 10^-6) = 5.80''',
['14 – 9.95 / 4.05','8.91 × 10^-5 / 8.9 × 10^-5','(8.91 × 10^-5)^2 ÷ 0.005','1.59 × 10^-6 / 1.6 × 10^-6 / 1.58 × 10^-6','5.80 / 5.8'],
'For a weak base go pH → pOH → [OH^-]. Using [H^+] in the K_b expression is the usual mistake.')

b.W('6.52',WK,'medium',4,'Aniline, C6H5NH2, has K_b = 4.27 × 10^-10 at 298 K. For a 0.001 M solution, find the pH and the degree of ionisation. Also find K_a of its conjugate acid, C6H5NH3^+.',
'''C6H5NH2 + H2O ⇌ C6H5NH3^+ + OH^-
[OH^-] = √(K_b × c) = √(4.27 × 10^-10 × 0.001) = 6.53 × 10^-7 M
pOH = –log(6.53 × 10^-7) = 6.18
pH = 14 – 6.18 = 7.82
α = [OH^-] ÷ c = 6.53 × 10^-7 ÷ 0.001 = 6.53 × 10^-4
K_a × K_b = K_w
K_a = 10^-14 ÷ (4.27 × 10^-10) = 2.34 × 10^-5''',
['√(K_b × c) / K_b = cα^2','6.53 × 10^-7','7.82 / 7.8 / 7.81','6.53 × 10^-4','K_a × K_b = K_w','2.34 × 10^-5 / 2.35 × 10^-5'],
'Aniline is so weak that its solution is only just basic. Counting the OH^- from water changes the pH only in the second decimal place.')

b.W('6.53',BU,'medium',4,'pK_a of acetic acid is 4.74. Find the degree of ionisation of 0.05 M acetic acid\n(a) in water alone\n(b) when the solution also contains 0.01 M HCl\n(c) when the solution also contains 0.1 M HCl.',
'''K_a = antilog(–4.74) = 1.82 × 10^-5
(a) α = √(K_a ÷ c) = √(1.82 × 10^-5 ÷ 0.05) = 0.0191
(b) HCl supplies the common ion H^+, so [H^+] is nearly 0.01 M.
K_a = [H^+] × cα ÷ c = [H^+] × α
α = 1.82 × 10^-5 ÷ 0.01 = 1.82 × 10^-3
(c) [H^+] is nearly 0.1 M
α = 1.82 × 10^-5 ÷ 0.1 = 1.82 × 10^-4
The degree of ionisation falls as more HCl is present.''',
['1.82 × 10^-5','0.0191 / 0.019 / 1.91 × 10^-2','common ion','1.82 × 10^-3 / 0.0018','1.82 × 10^-4 / 0.00018','degree of ionisation falls / decreases'],
'With a strong acid present, α = K_a ÷ [H^+]. Ten times more H^+ makes α ten times smaller.')

b.W('6.54',BU,'hard',4,'Dimethylamine, (CH3)2NH, has K_b = 5.4 × 10^-4.\n(a) Find its degree of ionisation in a 0.02 M solution.\n(b) What percentage is ionised if the solution is also 0.1 M in NaOH?',
'''(CH3)2NH + H2O ⇌ (CH3)2NH2^+ + OH^-
(a) K_b = cα^2 ÷ (1 – α)
0.02α^2 ÷ (1 – α) = 5.4 × 10^-4
α^2 + 0.027α – 0.027 = 0
α = (–0.027 + √(0.000729 + 0.108)) ÷ 2 = (–0.027 + 0.330) ÷ 2
α = 0.15
(b) NaOH supplies 0.1 M OH^-, the common ion.
K_b = [OH^-] × α ÷ (1 – α), and α is now very small, so α = K_b ÷ [OH^-]
α = 5.4 × 10^-4 ÷ 0.1 = 5.4 × 10^-3
Percentage ionised = 0.54%''',
['α^2 + 0.027α – 0.027 = 0 / cα^2 ÷ (1 – α)','0.15 / 0.151 / 0.164','common ion','5.4 × 10^-3 / 0.0054','0.54%'],
'The short formula √(K_b ÷ c) gives 0.164, but α is above 5%, so the quadratic value 0.15 is more exact.')

# ---------- Exercises 6.55–6.73 ----------
b.W('6.55',PP,'easy',4,'The pH values of four body fluids are given. Find [H^+] in each.\nMuscle fluid: 6.83\nStomach fluid: 1.2\nBlood: 7.38\nSaliva: 6.4',
'''[H^+] = antilog(–pH)
Muscle fluid: antilog(–6.83) = 1.48 × 10^-7 M
Stomach fluid: antilog(–1.2) = 6.3 × 10^-2 M (0.063 M)
Blood: antilog(–7.38) = 4.17 × 10^-8 M
Saliva: antilog(–6.4) = 3.98 × 10^-7 M''',
['antilog(–pH)','1.48 × 10^-7 / 1.5 × 10^-7','6.3 × 10^-2 / 0.063','4.17 × 10^-8 / 4.2 × 10^-8','3.98 × 10^-7 / 4.0 × 10^-7'],
'A lower pH means more H^+. Stomach fluid has over a million times more H^+ than blood.')

b.W('6.56',PP,'easy',5,'Find the hydrogen ion concentration of each item from its pH.\nMilk: 6.8\nBlack coffee: 5.0\nTomato juice: 4.2\nLemon juice: 2.2\nEgg white: 7.8',
'''[H^+] = antilog(–pH)
Milk: antilog(–6.8) = 1.58 × 10^-7 M
Black coffee: antilog(–5.0) = 1.0 × 10^-5 M
Tomato juice: antilog(–4.2) = 6.31 × 10^-5 M
Lemon juice: antilog(–2.2) = 6.31 × 10^-3 M
Egg white: antilog(–7.8) = 1.58 × 10^-8 M''',
['1.58 × 10^-7 / 1.5 × 10^-7 / 1.6 × 10^-7','1.0 × 10^-5 / 10^-5','6.31 × 10^-5 / 6.3 × 10^-5','6.31 × 10^-3 / 6.3 × 10^-3','1.58 × 10^-8 / 1.6 × 10^-8'],
'Milk and egg white differ by exactly 1 pH unit, so their [H^+] differ by exactly 10 times. Egg white is the only basic item here.')

b.W('6.57',PP,'medium',4,'0.561 g of KOH is dissolved in water and made up to 200 mL at 298 K. Find [K^+], [OH^-], [H^+] and the pH. (Molar mass of KOH = 56.1 g mol^-1, K_w = 1.0 × 10^-14)',
'''Moles of KOH = 0.561 ÷ 56.1 = 0.010 mol
Volume = 200 mL = 0.200 L
[KOH] = 0.010 ÷ 0.200 = 0.05 M
KOH is a strong base, so [K^+] = [OH^-] = 0.05 M
[H^+] = K_w ÷ [OH^-] = 1.0 × 10^-14 ÷ 0.05 = 2.0 × 10^-13 M
pH = –log(2.0 × 10^-13) = 12.70''',
['0.010 mol / 0.01 mol','[K^+] = [OH^-] = 0.05 M / 0.05 M','2.0 × 10^-13 / 2 × 10^-13','12.70 / 12.7'],
'Even a strong base has some H^+ in it: K_w fixes the product [H^+] × [OH^-] in every water solution.')

b.W('6.58',SP,'medium',3,'At 298 K, one litre of saturated solution contains 19.23 g of Sr(OH)2. The dissolved Sr(OH)2 is fully ionised. Find [Sr^2+], [OH^-] and the pH. (Molar mass of Sr(OH)2 = 121.6 g mol^-1)',
'''Molarity of Sr(OH)2 = 19.23 ÷ 121.6 = 0.1581 M
Sr(OH)2 → Sr^2+ + 2OH^-
[Sr^2+] = 0.1581 M
[OH^-] = 2 × 0.1581 = 0.3162 M
pOH = –log(0.3162) = 0.50
pH = 14 – 0.50 = 13.50''',
['19.23 ÷ 121.6 / 0.1581','[Sr^2+] = 0.1581 M / 0.158 M','0.3162 / 0.316','0.50 / 0.5','13.50 / 13.5'],
'One Sr(OH)2 gives two OH^- ions, so [OH^-] is double the molarity.')

b.W('6.59',BU,'medium',4,'Propanoic acid has K_a = 1.32 × 10^-5.\n(a) For its 0.05 M solution, find the degree of ionisation and the pH.\n(b) What does the degree of ionisation become if the solution also has 0.01 M HCl?',
'''(a) α is small, so α = √(K_a ÷ c)
α = √(1.32 × 10^-5 ÷ 0.05) = √(2.64 × 10^-4) = 1.625 × 10^-2
[H^+] = cα = 0.05 × 1.625 × 10^-2 = 8.12 × 10^-4 M
pH = –log(8.12 × 10^-4) = 3.09
(b) HCl gives the common ion H^+, so [H^+] is nearly 0.01 M.
α = K_a ÷ [H^+] = 1.32 × 10^-5 ÷ 0.01
α = 1.32 × 10^-3''',
['√(K_a ÷ c) / K_a = cα^2','1.625 × 10^-2 / 1.62 × 10^-2 / 1.63 × 10^-2 / 0.0162 / 0.0163','3.09','common ion','1.32 × 10^-3 / 0.00132'],
'The added H^+ pushes the ionisation backward, so α becomes about 12 times smaller.')

b.W('6.60',WK,'medium',3,'A 0.1 M solution of cyanic acid, HCNO, has pH 2.34. Find the degree of ionisation and K_a of the acid.',
'''[H^+] = antilog(–2.34) = 4.57 × 10^-3 M
α = [H^+] ÷ c = 4.57 × 10^-3 ÷ 0.1 = 0.0457
α is below 5%, so (1 – α) is taken as 1.
K_a = cα^2 = 0.1 × (0.0457)^2
K_a = 2.09 × 10^-4''',
['4.57 × 10^-3','0.0457 / 4.57 × 10^-2 / 0.046','cα^2','2.09 × 10^-4 / 2.1 × 10^-4 / 2.19 × 10^-4 / 2.2 × 10^-4'],
'α is close to the 5% limit. If (1 – α) is kept, K_a is 2.19 × 10^-4, which is also correct.')

b.W('6.61',HY_,'hard',4,'Nitrous acid, HNO2, has K_a = 4.5 × 10^-4. For a 0.04 M solution of sodium nitrite, NaNO2, find the degree of hydrolysis and the pH. (K_w = 1.0 × 10^-14)',
'''NO2^- is the anion of a weak acid, so it reacts with water:
NO2^- + H2O ⇌ HNO2 + OH^-
Hydrolysis constant K_h = K_w ÷ K_a = 10^-14 ÷ (4.5 × 10^-4) = 2.22 × 10^-11
K_h = ch^2, where h is the degree of hydrolysis
h = √(2.22 × 10^-11 ÷ 0.04) = 2.36 × 10^-5
[OH^-] = ch = 0.04 × 2.36 × 10^-5 = 9.44 × 10^-7 M
pOH = –log(9.44 × 10^-7) = 6.03
pH = 14 – 6.03 = 7.97''',
['NO2^- + H2O ⇌ HNO2 + OH^-','K_w ÷ K_a','2.22 × 10^-11 / 2.2 × 10^-11','2.36 × 10^-5','9.44 × 10^-7 / 9.43 × 10^-7 / 9.4 × 10^-7','7.97'],
'A salt of a weak acid and a strong base is always basic, so the pH must be above 7.')

b.W('6.62',HY_,'hard',4,'Pyridinium hydrochloride, C5H5NHCl, is the salt of the weak base pyridine and HCl. Its 0.02 M solution has pH 3.44. Find K_b of pyridine. (K_w = 1.0 × 10^-14)',
'''The pyridinium ion acts as a weak acid:
C5H5NH^+ + H2O ⇌ C5H5N + H3O^+
[H3O^+] = antilog(–3.44) = 3.63 × 10^-4 M
[C5H5N] = [H3O^+] = 3.63 × 10^-4 M, and [C5H5NH^+] is nearly 0.02 M
K_a of C5H5NH^+ = (3.63 × 10^-4)^2 ÷ 0.02 = 6.59 × 10^-6
K_b of pyridine = K_w ÷ K_a = 10^-14 ÷ (6.59 × 10^-6)
K_b = 1.5 × 10^-9''',
['3.63 × 10^-4 / 3.6 × 10^-4','(3.63 × 10^-4)^2 ÷ 0.02','6.59 × 10^-6 / 6.6 × 10^-6','K_w ÷ K_a / K_a × K_b = K_w','1.5 × 10^-9 / 1.52 × 10^-9'],
'The pH gives K_a of the cation, not K_b of the base. One more step with K_w is needed.')

b.W('6.63',HY_,'easy',3,'Sort the water solutions of these salts into neutral, acidic and basic, with reasons:\nNaCl, KBr, NaCN, NH4NO3, NaNO2, KF',
'''Neutral: NaCl and KBr. They come from a strong acid and a strong base, so no ion reacts with water.
Basic: NaCN, NaNO2 and KF. They come from a strong base and a weak acid (HCN, HNO2, HF). The anion reacts with water and gives OH^-.
Acidic: NH4NO3. It comes from a strong acid (HNO3) and a weak base (NH3). NH4^+ reacts with water and gives H3O^+.''',
['Neutral: NaCl and KBr','Basic: NaCN, NaNO2 and KF','Acidic: NH4NO3','strong acid and a strong base','strong base and a weak acid','strong acid and a weak base / strong acid (HNO3) and a weak base'],
'The stronger parent decides: strong base gives a basic salt solution, strong acid gives an acidic one.')

b.W('6.64',HY_,'hard',5,'Chloroacetic acid, ClCH2COOH, has K_a = 1.35 × 10^-3. Find the pH of\n(a) 0.1 M chloroacetic acid\n(b) 0.1 M sodium chloroacetate.\n(K_w = 1.0 × 10^-14)',
'''(a) Let [H^+] = x.
K_a = x^2 ÷ (0.1 – x) = 1.35 × 10^-3
x^2 + 1.35 × 10^-3 x – 1.35 × 10^-4 = 0
x = 1.10 × 10^-2 M
pH = –log(1.10 × 10^-2) = 1.96
(b) The anion reacts with water: ClCH2COO^- + H2O ⇌ ClCH2COOH + OH^-
K_h = K_w ÷ K_a = 10^-14 ÷ (1.35 × 10^-3) = 7.41 × 10^-12
[OH^-] = √(K_h × c) = √(7.41 × 10^-12 × 0.1) = 8.61 × 10^-7 M
pOH = –log(8.61 × 10^-7) = 6.07
pH = 14 – 6.07 = 7.93''',
['x^2 ÷ (0.1 – x) / √(K_a × c) / 1.10 × 10^-2','1.96 / 1.94 / 1.93 / 1.9','K_w ÷ K_a / 7.41 × 10^-12','8.61 × 10^-7 / 8.6 × 10^-7','7.93 / 7.94 / 7.9'],
'In (a) more than 5% of the acid ionises, so the quadratic is more exact. The short formula √(K_a × c) gives pH 1.93.')

b.W('6.65',PP,'easy',2,'K_w of water is 2.7 × 10^-14 at 310 K (body temperature). Find the pH of neutral water at 310 K.',
'''In neutral water [H^+] = [OH^-], so K_w = [H^+]^2
[H^+] = √(2.7 × 10^-14) = 1.64 × 10^-7 M
pH = –log(1.64 × 10^-7) = 6.78''',
['[H^+] = [OH^-] / [H^+]^2','1.64 × 10^-7 / 1.6 × 10^-7','6.78 / 6.79'],
'pH 6.78 is still neutral here, because [H^+] and [OH^-] are equal. pH 7 is neutral only at 298 K.')

b.W('6.66',PP,'medium',5,'What is the pH after mixing\n(a) 10 mL of 0.2 M Ca(OH)2 with 25 mL of 0.1 M HCl\n(b) 10 mL of 0.01 M H2SO4 with 10 mL of 0.01 M Ca(OH)2\n(c) 10 mL of 0.1 M H2SO4 with 10 mL of 0.1 M KOH?\nTake both acids and both bases as fully ionised.',
'''Find mmol of H^+ and OH^-, subtract, then divide by the total volume.
(a) OH^- = 10 × 0.2 × 2 = 4.0 mmol; H^+ = 25 × 0.1 = 2.5 mmol
OH^- left = 1.5 mmol in 35 mL, so [OH^-] = 0.0429 M
pOH = 1.37, pH = 14 – 1.37 = 12.63
(b) H^+ = 10 × 0.01 × 2 = 0.2 mmol; OH^- = 10 × 0.01 × 2 = 0.2 mmol
They cancel exactly, so the solution is neutral and pH = 7.0
(c) H^+ = 10 × 0.1 × 2 = 2.0 mmol; OH^- = 10 × 0.1 = 1.0 mmol
H^+ left = 1.0 mmol in 20 mL, so [H^+] = 0.05 M
pH = 1.30''',
['1.5 mmol','0.0429 / 0.043','12.63 / 12.6','pH = 7.0 / neutral','0.05 M','1.30 / 1.3'],
'Count two H^+ for H2SO4 and two OH^- for Ca(OH)2, and use the total volume after mixing.')

b.W('6.67',SP,'hard',5,'K_sp values at 298 K:\nAg2CrO4: 1.1 × 10^-12\nBaCrO4: 1.2 × 10^-10\nFe(OH)3: 1.0 × 10^-38\nPbCl2: 1.6 × 10^-5\nHg2I2: 4.5 × 10^-29\nFind the solubility S of each salt and the molarity of each ion. Consider only the ions that come from the salt.',
'''Ag2CrO4 ⇌ 2Ag^+ + CrO4^2-: K_sp = (2S)^2 × S = 4S^3
S = 6.5 × 10^-5 M; [Ag^+] = 1.30 × 10^-4 M; [CrO4^2-] = 6.5 × 10^-5 M
BaCrO4 ⇌ Ba^2+ + CrO4^2-: K_sp = S^2
S = 1.1 × 10^-5 M; [Ba^2+] = [CrO4^2-] = 1.1 × 10^-5 M
Fe(OH)3 ⇌ Fe^3+ + 3OH^-: K_sp = S × (3S)^3 = 27S^4
S = 1.39 × 10^-10 M; [Fe^3+] = 1.39 × 10^-10 M; [OH^-] = 4.17 × 10^-10 M
PbCl2 ⇌ Pb^2+ + 2Cl^-: K_sp = 4S^3
S = 1.59 × 10^-2 M; [Pb^2+] = 1.59 × 10^-2 M; [Cl^-] = 3.18 × 10^-2 M
Hg2I2 ⇌ Hg2^2+ + 2I^-: K_sp = 4S^3
S = 2.24 × 10^-10 M; [Hg2^2+] = 2.24 × 10^-10 M; [I^-] = 4.48 × 10^-10 M''',
['4S^3 and 27S^4 / 4S^3','6.5 × 10^-5 / 0.65 × 10^-4','1.1 × 10^-5','1.39 × 10^-10','1.59 × 10^-2 / 0.0159','2.24 × 10^-10'],
'Mercury(I) is the double ion Hg2^2+, not two Hg^+. For Fe(OH)3 in real water, the 10^-7 M OH^- of water is far more than the salt gives, so its true solubility is even lower.')

b.W('6.68',SP,'medium',3,'K_sp of Ag2CrO4 = 1.1 × 10^-12 and K_sp of AgBr = 5.0 × 10^-13. Saturated solutions of both salts are made. What is the ratio of their molarities?',
'''Ag2CrO4 ⇌ 2Ag^+ + CrO4^2-
K_sp = 4x^3 = 1.1 × 10^-12, where x is its molarity
x^3 = 0.275 × 10^-12, so x = 6.50 × 10^-5 M
AgBr ⇌ Ag^+ + Br^-
K_sp = y^2 = 5.0 × 10^-13, where y is its molarity
y = 7.07 × 10^-7 M
Ratio x ÷ y = 6.50 × 10^-5 ÷ (7.07 × 10^-7) = 91.9
Silver chromate is about 92 times more soluble than silver bromide.''',
['4x^3 / 4S^3','6.50 × 10^-5 / 6.5 × 10^-5 / 0.65 × 10^-4','7.07 × 10^-7 / 7.1 × 10^-7','91.9 / 92'],
'The two K_sp values are nearly equal, yet the solubilities differ 92 times, because Ag2CrO4 gives three ions and AgBr gives two.')

b.W('6.69',SP,'medium',3,'0.002 M sodium iodate (NaIO3) is mixed with an equal volume of 0.002 M cupric chlorate, Cu(ClO3)2. K_sp of cupric iodate, Cu(IO3)2, is 7.4 × 10^-8. Will cupric iodate precipitate?',
'''Mixing equal volumes halves each concentration.
[IO3^-] = 0.002 ÷ 2 = 0.001 M
[Cu^2+] = 0.002 ÷ 2 = 0.001 M
Cu(IO3)2 ⇌ Cu^2+ + 2IO3^-
Ionic product Q = [Cu^2+] × [IO3^-]^2 = 10^-3 × (10^-3)^2 = 1 × 10^-9
Q (1 × 10^-9) < K_sp (7.4 × 10^-8), so there is no precipitate.''',
['0.001 M / 10^-3','[Cu^2+] × [IO3^-]^2','1 × 10^-9 / 10^-9','no precipitate / no precipitation'],
'A precipitate forms only when the ionic product is greater than K_sp. Always halve the concentrations first.')

b.W('6.70',SP,'hard',5,'Benzoic acid, C6H5COOH, has K_a = 6.46 × 10^-5. Silver benzoate, C6H5COOAg, has K_sp = 2.5 × 10^-13. Compare its solubility in a buffer of pH 3.19 with its solubility in pure water. How many times greater is it?',
'''In pure water, ignoring hydrolysis: K_sp = S^2
S = √(2.5 × 10^-13) = 5.0 × 10^-7 M
In the buffer, [H^+] = antilog(–3.19) = 6.46 × 10^-4 M
H^+ changes some benzoate ion (Bz^-) into benzoic acid (HBz).
K_a = [H^+] × [Bz^-] ÷ [HBz], so [HBz] ÷ [Bz^-] = 6.46 × 10^-4 ÷ (6.46 × 10^-5) = 10
Let the solubility in the buffer be S'. Then [Ag^+] = S' and [Bz^-] + [HBz] = S'
[Bz^-] + 10[Bz^-] = S', so [Bz^-] = S' ÷ 11
K_sp = S' × S' ÷ 11 = 2.5 × 10^-13
S' = √(11 × 2.5 × 10^-13) = 1.66 × 10^-6 M
S' ÷ S = 1.66 × 10^-6 ÷ (5.0 × 10^-7) = 3.32
Silver benzoate is about 3.3 times more soluble in the buffer.''',
['5.0 × 10^-7 / 5 × 10^-7','6.46 × 10^-4','[HBz] ÷ [Bz^-] / = 10','S\' ÷ 11 / 11','1.66 × 10^-6','3.32 / 3.3 / 3.317'],
'At low pH the anion of a weak acid is protonated and removed, so more salt dissolves. The ratio is √(([H^+] + K_a) ÷ K_a) = √11.')

b.W('6.71',SP,'medium',3,'Solutions of FeSO4 and Na2S have the same molarity. Equal volumes of the two are mixed. What is the highest molarity they can have before mixing so that no FeS precipitates? (K_sp of FeS = 6.3 × 10^-18)',
'''Let each solution be c M before mixing.
After mixing equal volumes: [Fe^2+] = [S^2-] = c ÷ 2
At the limit, the ionic product equals K_sp:
(c ÷ 2) × (c ÷ 2) = 6.3 × 10^-18
c ÷ 2 = √(6.3 × 10^-18) = 2.51 × 10^-9 M
c = 5.02 × 10^-9 M
So each solution can be at most 5.02 × 10^-9 M.''',
['c ÷ 2','ionic product equals K_sp / 6.3 × 10^-18','2.51 × 10^-9 / 2.5 × 10^-9','5.02 × 10^-9 / 5.0 × 10^-9 / 5 × 10^-9'],
'Some copies of the book print 2.5 × 10^-9 M; that is the concentration after mixing. The correct value for the solutions before mixing is 5.02 × 10^-9 M.')

b.W('6.72',SP,'medium',3,'What is the smallest volume of water that can dissolve 1 g of calcium sulphate at 298 K? (K_sp of CaSO4 = 9.1 × 10^-6, molar mass = 136 g mol^-1)',
'''CaSO4 ⇌ Ca^2+ + SO4^2-
K_sp = S^2 = 9.1 × 10^-6
S = √(9.1 × 10^-6) = 3.02 × 10^-3 mol L^-1
Solubility in g L^-1 = 3.02 × 10^-3 × 136 = 0.411 g L^-1
Volume needed for 1 g = 1 ÷ 0.411 = 2.43 L''',
['K_sp = S^2 / S^2','3.02 × 10^-3 / 3.0 × 10^-3','0.411 / 0.41','2.43 L / 2.44 L / 2.4 L'],
'The smallest volume is the one that makes a just-saturated solution. K_sp gives mol L^-1, so change to g L^-1 before using 1 g.')

b.W('6.73',SP,'hard',5,'0.1 M HCl saturated with H2S has [S^2-] = 1.0 × 10^-19 M. 10 mL of this solution is added to 5 mL of a 0.04 M solution of each salt: FeSO4, MnCl2, ZnCl2 and CdCl2. In which solutions will a metal sulphide precipitate?\nK_sp: FeS = 6.3 × 10^-18, MnS = 2.5 × 10^-13, ZnS = 1.6 × 10^-24, CdS = 8.0 × 10^-27',
'''Total volume = 10 + 5 = 15 mL
[S^2-] = 1.0 × 10^-19 × 10 ÷ 15 = 6.67 × 10^-20 M
[M^2+] = 0.04 × 5 ÷ 15 = 1.33 × 10^-2 M (M is the metal)
Ionic product Q = 1.33 × 10^-2 × 6.67 × 10^-20 = 8.9 × 10^-22
A precipitate forms if Q > K_sp.
FeS: Q < 6.3 × 10^-18, no precipitate
MnS: Q < 2.5 × 10^-13, no precipitate
ZnS: Q > 1.6 × 10^-24, precipitate forms
CdS: Q > 8.0 × 10^-27, precipitate forms
So precipitation takes place in the ZnCl2 and CdCl2 solutions.''',
['6.67 × 10^-20 / 6.7 × 10^-20','1.33 × 10^-2 / 0.0133','8.9 × 10^-22 / 8.87 × 10^-22 / 8.89 × 10^-22','Q > K_sp','ZnCl2 and CdCl2'],
'Some copies of the book name only CdCl2. With these K_sp values the ionic product is also above K_sp of ZnS, so ZnS precipitates too.')
