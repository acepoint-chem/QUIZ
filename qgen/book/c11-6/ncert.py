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
