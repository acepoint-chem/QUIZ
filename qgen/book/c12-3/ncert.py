import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-3','ncert')
AA,BB,CC,DD,EE,FF=range(6)
S=dict(g='solved'); T=dict(g='intext')

# ---------- Solved examples ----------
b.W('3.1',AA,'medium',4,'''Butyl chloride reacts with water: C4H9Cl + H2O → C4H9OH + HCl. The table shows how much C4H9Cl is left at different times.
| t in s | [C4H9Cl] in mol L^-1 |
| 0 | 0.100 |
| 50 | 0.0905 |
| 100 | 0.0820 |
| 150 | 0.0741 |
| 200 | 0.0671 |
| 300 | 0.0549 |
| 400 | 0.0439 |
| 700 | 0.0210 |
| 800 | 0.0170 |
Find the average rate for each time interval. How does the average rate change as the reaction goes on?''',
'''Average rate = –Δ[C4H9Cl] ÷ Δt = –([C4H9Cl]₂ – [C4H9Cl]₁) ÷ (t₂ – t₁)
0 to 50 s: (0.100 – 0.0905) ÷ 50 = 1.90 × 10^-4 mol L^-1 s^-1
50 to 100 s: (0.0905 – 0.0820) ÷ 50 = 1.70 × 10^-4 mol L^-1 s^-1
100 to 150 s: (0.0820 – 0.0741) ÷ 50 = 1.58 × 10^-4 mol L^-1 s^-1
150 to 200 s: (0.0741 – 0.0671) ÷ 50 = 1.40 × 10^-4 mol L^-1 s^-1
200 to 300 s: (0.0671 – 0.0549) ÷ 100 = 1.22 × 10^-4 mol L^-1 s^-1
300 to 400 s: (0.0549 – 0.0439) ÷ 100 = 1.10 × 10^-4 mol L^-1 s^-1
400 to 700 s: (0.0439 – 0.0210) ÷ 300 = 0.763 × 10^-4 mol L^-1 s^-1
700 to 800 s: (0.0210 – 0.0170) ÷ 100 = 0.40 × 10^-4 mol L^-1 s^-1
The average rate decreases with time, because the concentration of the reactant decreases.''',
['Δ[C4H9Cl] ÷ Δt / change in concentration ÷ time','1.90 × 10^-4 / 1.9 × 10^-4','1.22 × 10^-4','0.40 × 10^-4 / 0.4 × 10^-4 / 4.0 × 10^-5','rate decreases with time / rate falls'],
'The minus sign makes the rate positive, because Δ[reactant] is negative. Check each time gap: some are 50 s, some are 100 s and one is 300 s.',**S)

b.W('3.2',AA,'medium',4,'''N2O5 dissolved in CCl4 breaks down at 318 K: 2N2O5 → 4NO2 + O2. Its concentration falls from 2.33 mol L^-1 to 2.08 mol L^-1 in the first 184 minutes.
(a) Find the average rate of the reaction per minute, per hour and per second.
(b) At what rate is NO2 formed in this time?''',
'''(a) The coefficient of N2O5 is 2, so average rate = –½ × Δ[N2O5] ÷ Δt
= –½ × (2.08 – 2.33) mol L^-1 ÷ 184 min
= 6.79 × 10^-4 mol L^-1 min^-1
Per hour: 6.79 × 10^-4 × 60 = 4.07 × 10^-2 mol L^-1 h^-1
Per second: 6.79 × 10^-4 ÷ 60 = 1.13 × 10^-5 mol L^-1 s^-1
(b) The coefficient of NO2 is 4, so rate = ¼ × Δ[NO2] ÷ Δt
Δ[NO2] ÷ Δt = 4 × 6.79 × 10^-4 = 2.72 × 10^-3 mol L^-1 min^-1''',
['–½ × Δ[N2O5] ÷ Δt / divide by 2','6.79 × 10^-4 / 6.8 × 10^-4','4.07 × 10^-2 / 4.08 × 10^-2','1.13 × 10^-5','2.72 × 10^-3 / 2.7 × 10^-3'],
'Divide by the coefficient to get the rate of reaction. Multiply by the coefficient to go back to the rate of one substance.',**S)

b.W('3.3',BB,'easy',2,'''Two rate laws are given. Work out the overall order in each case.
(a) Rate = k[A]¹ᐟ² [B]³ᐟ²
(b) Rate = k[A]³ᐟ² [B]^-1''',
'''Overall order = sum of the powers of the concentration terms in the rate law.
(a) Order = ½ + 3/2 = 2. The reaction is second order.
(b) Order = 3/2 + (–1) = ½. The reaction is half order.''',
['sum of the powers / add the powers','second order / order = 2','half order / order = ½'],
'Order can be a fraction, and one power can even be negative. Keep the sign when you add.',**S)

b.W('3.4',BB,'easy',2,'''Use the unit of k to find the order of each reaction.
(i) k = 2.3 × 10^-5 L mol^-1 s^-1
(ii) k = 3 × 10^-4 s^-1''',
'''For order n, the unit of k is (mol L^-1)¹⁻ⁿ s^-1.
(i) L mol^-1 s^-1 = (mol L^-1)^-1 s^-1, so 1 – n = –1 and n = 2. The reaction is second order.
(ii) s^-1 has no concentration unit, so 1 – n = 0 and n = 1. The reaction is first order.''',
['second order','first order','(mol L^-1)¹⁻ⁿ s^-1 / unit of k / no concentration unit'],
'The unit of k is enough to find the order. The numerical value of k tells nothing about the order.',**S)

b.W('3.5',CC,'medium',3,'''The reaction N2O5(g) → 2NO2(g) + ½O2(g) is first order. At 318 K, [N2O5] drops from 1.24 × 10^-2 mol L^-1 to 0.20 × 10^-2 mol L^-1 in 60 minutes. Find the rate constant at this temperature. (log 6.2 = 0.7924)''',
'''For a first order reaction: k = (2.303 ÷ t) × log([R]₀/[R])
[R]₀ is the initial concentration and [R] is the concentration at time t.
k = (2.303 ÷ 60 min) × log[(1.24 × 10^-2) ÷ (0.20 × 10^-2)]
k = (2.303 ÷ 60) × log 6.2 = (2.303 ÷ 60) × 0.7924
k = 0.0304 min^-1''',
['k = (2.303 ÷ t) × log / 2.303 ÷ t','log 6.2 / 0.7924 / 0.792','0.0304 min^-1 / 0.0304 / 3.04 × 10^-2'],
'The concentration units cancel in the ratio, so the unit of k is only 1 ÷ time. Here time is in minutes, so k is in min^-1.',**S)

b.W('3.6',CC,'hard',4,'''N2O5 gas decomposes by first order kinetics in a closed vessel of fixed volume: 2N2O5(g) → 2N2O4(g) + O2(g)
| Time in s | Total pressure in atm |
| 0 | 0.5 |
| 100 | 0.512 |
Only N2O5 is present at the start. Find the rate constant. (log 1.0504 = 0.0214)''',
'''Let x atm of O2 form in time t. Then 2x atm of N2O4 forms and 2x atm of N2O5 is used up.
Pressure of N2O5 = 0.5 – 2x
Total pressure P_t = (0.5 – 2x) + 2x + x = 0.5 + x
At 100 s: x = 0.512 – 0.5 = 0.012 atm
Pressure of N2O5 left = 0.5 – 2 × 0.012 = 0.476 atm
k = (2.303 ÷ t) × log(initial pressure ÷ pressure at time t)
k = (2.303 ÷ 100 s) × log(0.5 ÷ 0.476) = (2.303 ÷ 100) × 0.0214
k = 4.93 × 10^-4 s^-1''',
['0.5 + x','0.012 atm / 0.012','0.476 atm / 0.476','4.93 × 10^-4 / 4.92 × 10^-4 / 4.98 × 10^-4 / 4.9 × 10^-4'],
'Do not put the total pressure in the formula; first find the pressure of the reactant that is left. Some copies of the book print 4.98 × 10^-4 s^-1; they use 0.0216 for the log, but the correct log is 0.0214.',**S)

b.W('3.7',DD,'easy',2,'The rate constant of a first order reaction is 5.5 × 10^-14 s^-1. What is its half-life?',
'''Half-life t½ is the time in which half of the reactant is used up.
For a first order reaction: t½ = 0.693 ÷ k
t½ = 0.693 ÷ (5.5 × 10^-14 s^-1)
t½ = 1.26 × 10^13 s''',
['0.693 ÷ k','1.26 × 10^13 / 1.3 × 10^13'],
'A very small k means a very slow reaction, so the half-life is very long.',**S)

b.W('3.8',DD,'medium',3,'For a first order reaction, prove that 99.9% completion takes about ten times as long as the half-life. (log 10^3 = 3)',
'''Let [R]₀ be the initial concentration.
At 99.9% completion, reactant left: [R] = [R]₀ – 0.999[R]₀ = 0.001[R]₀
t = (2.303 ÷ k) × log([R]₀/[R]) = (2.303 ÷ k) × log 10^3
t = (2.303 × 3) ÷ k = 6.909 ÷ k
Half-life: t½ = 0.693 ÷ k
t ÷ t½ = 6.909 ÷ 0.693 = 9.97 ≈ 10
So t for 99.9% completion ≈ 10 × t½''',
['0.001[R]₀','6.909 ÷ k','0.693 ÷ k','9.97 ≈ 10 / 10'],
'After 10 half-lives, 1/1024 of the reactant is left. This is close to 1/1000, which is 0.1% left.',**S)

b.W('3.9',EE,'hard',4,'''A reaction has k = 0.02 s^-1 at 500 K and k = 0.07 s^-1 at 700 K. Find its activation energy E_a and its Arrhenius factor A.
(R = 8.314 J K^-1 mol^-1, log 3.5 = 0.544, log 0.02 = –1.699, antilog 0.205 = 1.60)''',
'''Step 1: log(k₂/k₁) = [E_a ÷ (2.303R)] × [(T₂ – T₁) ÷ (T₁ × T₂)]
log(0.07 ÷ 0.02) = [E_a ÷ (2.303 × 8.314)] × [(700 – 500) ÷ (500 × 700)]
0.544 = (E_a ÷ 19.147) × 5.714 × 10^-4
E_a = 0.544 × 19.147 ÷ (5.714 × 10^-4) = 18230 J mol^-1 = 18.23 kJ mol^-1
Step 2: log A = log k + E_a ÷ (2.303RT)
At 500 K: log A = –1.699 + 18230 ÷ (19.147 × 500)
log A = –1.699 + 1.904 = 0.205
A = 1.60 s^-1''',
['log(k₂ ÷ k₁) = E_a / 2.303R','18230 J mol^-1 / 18.23 kJ mol^-1 / 18.2 kJ mol^-1 / 18230','log A = log k','1.60 s^-1 / 1.6 s^-1 / 1.61 / 1.6'],
'A has the same unit as k, so here it is s^-1. A value of 1.61 is also accepted; it comes from rounding.',**S)

b.W('3.10',EE,'hard',4,'''Ethyl iodide decomposes by a first order reaction: C2H5I(g) → C2H4(g) + HI(g). At 600 K the rate constant is 1.60 × 10^-5 s^-1. The activation energy is 209 kJ mol^-1. What is the rate constant at 700 K?
(R = 8.314 J K^-1 mol^-1, log(1.60 × 10^-5) = –4.796, antilog(–2.197) = 6.35 × 10^-3)''',
'''log k₂ = log k₁ + [E_a ÷ (2.303R)] × [1/T₁ – 1/T₂]
E_a = 209 kJ mol^-1 = 209000 J mol^-1
1/600 – 1/700 = 2.381 × 10^-4 K^-1
E_a ÷ (2.303R) = 209000 ÷ (2.303 × 8.314) = 10916 K
Second term = 10916 × 2.381 × 10^-4 = 2.599
log k₂ = –4.796 + 2.599 = –2.197
k₂ = 6.35 × 10^-3 s^-1''',
['209000 J mol^-1 / 209000','2.599 / 2.60','–2.197','6.35 × 10^-3 / 6.36 × 10^-3 / 6.4 × 10^-3'],
'Change E_a from kJ to J before using R = 8.314 J K^-1 mol^-1. Here a rise of 100 K makes k about 400 times larger. A value of 6.36 × 10^-3 is also accepted (rounding).',**S)

# ---------- Intext questions ----------
b.W('3.1',AA,'easy',2,'A reactant R changes to a product P. In 25 minutes, [R] drops from 0.03 M to 0.02 M. What is the average rate (a) per minute and (b) per second?',
'''Average rate = –Δ[R] ÷ Δt = –(0.02 – 0.03) M ÷ 25 min
(a) Average rate = 0.01 M ÷ 25 min = 4 × 10^-4 M min^-1
(b) 25 min = 25 × 60 = 1500 s
Average rate = 0.01 M ÷ 1500 s = 6.67 × 10^-6 M s^-1''',
['–Δ[R] ÷ Δt / change in concentration ÷ time','4 × 10^-4 / 4.0 × 10^-4 / 0.0004','6.67 × 10^-6 / 6.66 × 10^-6 / 6.7 × 10^-6'],
'M means mol L^-1. The rate per second is 60 times smaller than the rate per minute.',**T)

b.W('3.2',AA,'easy',2,'Consider the reaction 2A → Products. [A] goes down from 0.5 mol L^-1 to 0.4 mol L^-1 in 10 minutes. What is the rate of the reaction in this interval?',
'''The coefficient of A is 2, so rate = –½ × Δ[A] ÷ Δt
Rate = –½ × (0.4 – 0.5) mol L^-1 ÷ 10 min
Rate = ½ × 0.1 ÷ 10 = 0.005 mol L^-1 min^-1
Rate = 5 × 10^-3 mol L^-1 min^-1''',
['–½ × Δ[A] ÷ Δt / divide by 2 / ½','0.005 mol L^-1 min^-1 / 5 × 10^-3 / 0.005'],
'A disappears at 0.01 mol L^-1 min^-1. The rate of reaction is half of this, because two A are used each time the reaction happens.',**T)

b.W('3.3',BB,'easy',1,'The reaction A + B → Product follows the rate law r = k[A]¹ᐟ² [B]^2. What is its overall order?',
'''Order = sum of the powers in the rate law
Order = ½ + 2 = 2.5''',
['sum of the powers / add the powers / ½ + 2','2.5'],
'Read the powers from the rate law, not from the coefficients of the balanced equation.',**T)

b.W('3.4',BB,'easy',2,'X changes to Y by a second order reaction. What happens to the rate of formation of Y if [X] is made three times as large?',
'''Second order: Rate = k[X]^2
Let the first concentration be a. Rate₁ = ka^2
New concentration = 3a. Rate₂ = k(3a)^2 = 9ka^2
Rate₂ ÷ Rate₁ = 9
Y forms 9 times as fast.''',
['Rate = k[X]^2','9 times / nine times'],
'The factor for the concentration is raised to the order: 3 squared = 9.',**T)

b.W('3.5',CC,'medium',3,'A first order reaction has k = 1.15 × 10^-3 s^-1. How much time is needed for 5 g of the reactant to fall to 3 g? (log 5 = 0.6990, log 3 = 0.4771)',
'''For a first order reaction: t = (2.303 ÷ k) × log([R]₀/[R])
Mass is proportional to concentration here, so [R]₀/[R] = 5 g ÷ 3 g
log(5 ÷ 3) = 0.6990 – 0.4771 = 0.2219
t = (2.303 ÷ 1.15 × 10^-3 s^-1) × 0.2219
t = 444 s''',
['(2.303 ÷ k) × log / 2.303 ÷ k','0.2219 / 0.2218 / 0.222','444 s / 444'],
'Only the ratio of the two amounts is needed, so grams can be used in place of mol L^-1.',**T)

b.W('3.6',DD,'easy',2,'SO2Cl2 decomposes by first order kinetics. Half of it is gone in 60 minutes. Find the rate constant.',
'''The time for half of it to react is the half-life, so t½ = 60 min.
For a first order reaction: k = 0.693 ÷ t½
k = 0.693 ÷ 60 min = 0.01155 min^-1
In seconds: k = 0.693 ÷ 3600 s = 1.925 × 10^-4 s^-1''',
['0.693 ÷ t½ / k = 0.693','0.01155 min^-1 / 1.925 × 10^-4 s^-1 / 0.0116 / 1.93 × 10^-4'],
'For first order the half-life does not depend on the starting amount, so the starting amount is not needed. Both units of k are correct.',**T)

b.W('3.7',EE,'easy',2,'How does the rate constant of a reaction change when the temperature is changed? Give the equation that relates them.',
'''The rate constant increases when the temperature increases.
For many reactions, k becomes nearly double for a rise of 10° (10 K).
Arrhenius equation: k = A × e to the power (–E_a ÷ RT), or log k = log A – E_a ÷ (2.303RT)
Here A is the Arrhenius factor, E_a is the activation energy, R is the gas constant and T is the temperature in kelvin.
When T is higher, more molecules have energy equal to or more than E_a, so k is larger.''',
['rate constant increases / k increases','nearly double / doubles / 10 K','Arrhenius equation / log k = log A','more molecules have energy equal to or more than E_a / more molecules'],
'The doubling rule is only an estimate. The exact change depends on E_a.',**T)

b.W('3.8',EE,'medium',3,'The rate of a reaction becomes two times as fast when the temperature is raised by 10 K from 298 K. Calculate the activation energy. (R = 8.314 J K^-1 mol^-1, log 2 = 0.3010)',
'''T₁ = 298 K, T₂ = 308 K and k₂/k₁ = 2
log(k₂/k₁) = [E_a ÷ (2.303R)] × [(T₂ – T₁) ÷ (T₁ × T₂)]
E_a = 2.303 × R × log 2 × (T₁ × T₂) ÷ (T₂ – T₁)
E_a = 2.303 × 8.314 × 0.3010 × (298 × 308) ÷ 10
E_a = 52898 J mol^-1 = 52.9 kJ mol^-1''',
['308 K','log(k₂ ÷ k₁) = E_a / 2.303R / 2.303 × 8.314','52.9 kJ mol^-1 / 52.897 / 52898 J mol^-1 / 52.9'],
'With the same concentrations, the ratio of rates is equal to the ratio of rate constants. Use kelvin, and remember that the first answer is in J mol^-1.',**T)

b.W('3.9',FF,'hard',3,'''The reaction 2HI(g) → H2(g) + I2(g) has an activation energy of 209.5 kJ mol^-1 at 581 K. What fraction of the molecules has energy equal to or more than the activation energy?
(R = 8.314 J K^-1 mol^-1, antilog(–18.832) = 1.47 × 10^-19)''',
'''Let x be the fraction of molecules with energy ≥ E_a.
x = e to the power (–E_a ÷ RT), so log x = –E_a ÷ (2.303RT)
E_a = 209500 J mol^-1
log x = –209500 ÷ (2.303 × 8.314 × 581)
log x = –18.832
x = antilog(–18.832) = 1.47 × 10^-19''',
['–E_a ÷ RT / –E_a ÷ (2.303RT)','209500 J mol^-1 / 209500','–18.832 / –18.83','1.47 × 10^-19 / 1.471 × 10^-19 / 1.5 × 10^-19'],
'The fraction is extremely small. This is why the reaction is slow without a catalyst.',**T)

# ---------- Exercises ----------
b.W('3.1',BB,'medium',4,'''Rate laws of four reactions are given. For each one, find the order and the unit of k. (Concentration in mol L^-1, time in s)
(i) 3NO(g) → N2O(g) + NO2(g); Rate = k[NO]^2
(ii) H2O2(aq) + 3I^-(aq) + 2H^+(aq) → 2H2O(l) + I3^-(aq); Rate = k[H2O2][I^-]
(iii) CH3CHO(g) → CH4(g) + CO(g); Rate = k[CH3CHO]³ᐟ²
(iv) C2H5Cl(g) → C2H4(g) + HCl(g); Rate = k[C2H5Cl]''',
'''Order n = sum of the powers in the rate law.
Unit of k = (mol L^-1 s^-1) ÷ (mol L^-1)ⁿ
(i) n = 2, second order. Unit of k = L mol^-1 s^-1
(ii) n = 1 + 1 = 2, second order. Unit of k = L mol^-1 s^-1
(iii) n = 3/2 = 1.5. Unit of k = (mol L^-1)⁻¹ᐟ² s^-1 = L¹ᐟ² mol⁻¹ᐟ² s^-1
(iv) n = 1, first order. Unit of k = s^-1''',
['sum of the powers / add the powers','L mol^-1 s^-1','second order','1.5 / one and a half','first order'],
'Order comes only from the rate law. In (ii) the coefficients add up to 6, but the order is 2. The H^+ ion does not appear in the rate law, so it is zero order in H^+.')

b.W('3.2',BB,'medium',3,'''The reaction 2A + B → A2B follows Rate = k[A][B]^2, with k = 2.0 × 10^-6 L^2 mol^-2 s^-1.
(a) What is the initial rate when [A] = 0.1 mol L^-1 and [B] = 0.2 mol L^-1?
(b) What is the rate when [A] has dropped to 0.06 mol L^-1?''',
'''(a) Rate = k[A][B]^2 = 2.0 × 10^-6 × 0.1 × (0.2)^2
Rate = 8.0 × 10^-9 mol L^-1 s^-1
(b) A used up = 0.1 – 0.06 = 0.04 mol L^-1
2 mol of A react with 1 mol of B, so B used up = ½ × 0.04 = 0.02 mol L^-1
[B] left = 0.2 – 0.02 = 0.18 mol L^-1
Rate = 2.0 × 10^-6 × 0.06 × (0.18)^2
Rate = 3.89 × 10^-9 mol L^-1 s^-1''',
['8.0 × 10^-9 / 8 × 10^-9','0.02 mol L^-1 / 0.02','0.18 mol L^-1 / 0.18','3.89 × 10^-9 / 3.9 × 10^-9'],
'In part (b), [B] also falls. Using the old value 0.2 mol L^-1 for B is the common mistake.')

b.W('3.3',CC,'medium',3,'''On a platinum surface NH3 decomposes by a zero order reaction: 2NH3(g) → N2(g) + 3H2(g). The rate constant is k = 2.5 × 10^-4 mol L^-1 s^-1. At what rates are N2 and H2 formed?''',
'''Zero order: Rate = k[NH3]^0 = k = 2.5 × 10^-4 mol L^-1 s^-1
From the equation: Rate = –½ Δ[NH3] ÷ Δt = Δ[N2] ÷ Δt = ⅓ Δ[H2] ÷ Δt
Rate of formation of N2 = Rate = 2.5 × 10^-4 mol L^-1 s^-1
Rate of formation of H2 = 3 × Rate = 3 × 2.5 × 10^-4 = 7.5 × 10^-4 mol L^-1 s^-1''',
['Rate = k','2.5 × 10^-4','3 × Rate / 3 × 2.5 × 10^-4 / ⅓','7.5 × 10^-4'],
'A zero order rate does not depend on [NH3]. Some copies of the book print the unit of k as mol^-1 L s^-1; the correct zero order unit is mol L^-1 s^-1.')

b.W('3.4',BB,'easy',2,'''Dimethyl ether, CH3OCH3, decomposes into CH4, H2 and CO. In terms of partial pressure p of the ether, Rate = k × p³ᐟ². If pressure is in bar and time is in minutes, what are the units of the rate and of k?''',
'''Rate = change in pressure ÷ time, so its unit is bar min^-1.
k = Rate ÷ p³ᐟ²
Unit of k = bar min^-1 ÷ bar³ᐟ²
Power of bar = 1 – 3/2 = –½
Unit of k = bar⁻¹ᐟ² min^-1 (bar to the power –½, per minute)''',
['bar min^-1','bar⁻¹ᐟ² min^-1 / bar to the power –½'],
'The time unit in k is the same as the time unit in the rate. Some copies of the book print s^-1 in the answer; here time is in minutes, so it is min^-1.')

b.W('3.5',AA,'easy',3,'What factors decide how fast a chemical reaction goes? State how each one changes the rate.',
'''1. Concentration (pressure for gases): a higher concentration of reactants usually gives a higher rate, because particles collide more often.
2. Temperature: the rate increases when temperature increases. It nearly doubles for a rise of 10° in many reactions.
3. Catalyst: it gives a path with lower activation energy, so the rate increases.
4. Nature of the reactants: reactions in which strong bonds must break are slower.
5. Surface area of solid reactants: a fine powder reacts faster than a big lump.
6. Light: some reactions are started or made faster by light, for example H2 + Cl2.''',
['concentration / pressure','temperature','catalyst','surface area','nature of the reactants / light'],
'The three main factors are concentration (or pressure), temperature and catalyst. A change in concentration changes the rate but not the rate constant.')

b.W('3.6',BB,'easy',2,'A reaction is second order in a reactant. What happens to the rate if the concentration of this reactant is (i) made two times, (ii) cut to half?',
'''Let the concentration be a. Rate = ka^2
(i) New rate = k(2a)^2 = 4ka^2. The rate becomes 4 times.
(ii) New rate = k(a ÷ 2)^2 = ¼ka^2. The rate becomes one-fourth (¼) of the first rate.''',
['Rate = ka^2 / k[R]^2','4 times / four times','one-fourth / ¼ / 0.25'],
'For second order, square the factor by which the concentration changes.')

b.W('3.7',EE,'medium',3,'What does a change in temperature do to the rate constant? Write the equation that shows this effect in numbers, and tell how it is used to find the activation energy.',
'''The rate constant increases with temperature. For a rise of 10°, it nearly doubles in many reactions.
Arrhenius equation: k = A × e to the power (–E_a ÷ RT)
A = Arrhenius (frequency) factor, E_a = activation energy, R = gas constant, T = temperature in kelvin.
Log form: ln k = ln A – E_a ÷ (RT)
A graph of ln k against 1/T is a straight line with slope = –E_a ÷ R and intercept = ln A.
For two temperatures: log(k₂/k₁) = [E_a ÷ (2.303R)] × [(T₂ – T₁) ÷ (T₁ × T₂)]''',
['rate constant increases / k increases','Arrhenius equation / ln k = ln A','nearly doubles / doubles','slope = –E_a ÷ R / log(k₂ ÷ k₁)'],
'In the Arrhenius equation T must be in kelvin, and E_a must have the same energy unit as R.')

b.W('3.8',AA,'easy',2,'''A pseudo first order reaction is carried out in water. The concentration of A is measured:
| t in s | [A] in mol L^-1 |
| 0 | 0.55 |
| 30 | 0.31 |
| 60 | 0.17 |
| 90 | 0.085 |
What is the average rate between 30 s and 60 s?''',
'''Average rate = –Δ[A] ÷ Δt
= –(0.17 – 0.31) mol L^-1 ÷ (60 – 30) s
= 0.14 ÷ 30
= 4.67 × 10^-3 mol L^-1 s^-1''',
['–Δ[A] ÷ Δt / change in concentration ÷ time','4.67 × 10^-3 / 4.66 × 10^-3 / 4.7 × 10^-3'],
'Use only the two readings at the ends of the interval. The word "pseudo first order" does not matter for an average rate.')

b.W('3.9',BB,'easy',3,'''A reaction is first order in A and second order in B.
(i) Write its differential rate equation.
(ii) [B] is made three times. How does the rate change?
(iii) [A] and [B] are both doubled. How does the rate change?''',
'''(i) Rate = –d[R] ÷ dt = k[A][B]^2
(ii) New rate = k[A](3[B])^2 = 9 × k[A][B]^2. The rate becomes 9 times.
(iii) New rate = k(2[A])(2[B])^2 = 2 × 4 × k[A][B]^2 = 8 × k[A][B]^2. The rate becomes 8 times.''',
['k[A][B]^2','9 times / nine times','8 times / eight times'],
'When both concentrations change, multiply the two effects: 2 for A and 4 for B give 8, not 6.')

b.W('3.10',BB,'hard',4,'''The initial rate r₀ of a reaction between A and B was measured in three experiments. Find the order in A and the order in B.
| [A] in mol L^-1 | [B] in mol L^-1 | r₀ in mol L^-1 s^-1 |
| 0.20 | 0.30 | 5.07 × 10^-5 |
| 0.20 | 0.10 | 5.07 × 10^-5 |
| 0.40 | 0.05 | 1.43 × 10^-4 |
(log 2.821 = 0.4504, log 2 = 0.3010)''',
'''Let r₀ = k[A]ˣ[B]ʸ
Experiments 1 and 2: [A] is the same. [B] changes from 0.30 to 0.10, but the rate stays the same.
So the rate does not depend on [B], and y = 0.
Experiments 2 and 3: [B] has no effect, so the change is due to [A] only.
(1.43 × 10^-4) ÷ (5.07 × 10^-5) = (0.40 ÷ 0.20)ˣ
2.821 = 2ˣ
x = log 2.821 ÷ log 2 = 0.4504 ÷ 0.3010 = 1.5
The order in A is 1.5 and the order in B is zero.''',
['order in B is zero / y = 0','2.821 / 2.82','0.4504 ÷ 0.3010 / x = 1.5','order in A is 1.5 / 1.5'],
'In experiment 3 both concentrations change. This is not a problem, because B was already found to be zero order.')

b.W('3.11',BB,'medium',4,'''For the reaction 2A + B → C + D, these initial rates of formation of D were found. Find the rate law and the value of k.
| Experiment | [A] in mol L^-1 | [B] in mol L^-1 | Rate in mol L^-1 min^-1 |
| I | 0.1 | 0.1 | 6.0 × 10^-3 |
| II | 0.3 | 0.2 | 7.2 × 10^-2 |
| III | 0.3 | 0.4 | 2.88 × 10^-1 |
| IV | 0.4 | 0.1 | 2.40 × 10^-2 |''',
'''Let Rate = k[A]ˣ[B]ʸ
Experiments I and IV: [B] is the same and [A] becomes 4 times. The rate becomes (2.40 × 10^-2) ÷ (6.0 × 10^-3) = 4 times. So x = 1.
Experiments II and III: [A] is the same and [B] becomes 2 times. The rate becomes (2.88 × 10^-1) ÷ (7.2 × 10^-2) = 4 times. So y = 2.
Rate law: Rate = k[A][B]^2
From experiment I: k = 6.0 × 10^-3 ÷ [0.1 × (0.1)^2]
k = 6.0 L^2 mol^-2 min^-1''',
['x = 1 / first order','y = 2 / second order','k[A][B]^2','6.0 L^2 mol^-2 min^-1 / 6.0 M^-2 min^-1 / 6.0'],
'Compare two experiments in which only one concentration changes. The unit of k has min^-1 because the rates are per minute.')

b.W('3.12',BB,'easy',3,'''A reaction is first order in A and zero order in B. Find the missing values P, Q and R.
| Experiment | [A] in mol L^-1 | [B] in mol L^-1 | Initial rate in mol L^-1 min^-1 |
| I | 0.1 | 0.1 | 2.0 × 10^-2 |
| II | P | 0.2 | 4.0 × 10^-2 |
| III | 0.4 | 0.4 | Q |
| IV | R | 0.2 | 2.0 × 10^-2 |''',
'''Rate = k[A]^1[B]^0 = k[A]
Experiment I: k = 2.0 × 10^-2 ÷ 0.1 = 0.2 min^-1
Experiment II: P = [A] = 4.0 × 10^-2 ÷ 0.2 = 0.2 mol L^-1
Experiment III: Q = rate = 0.2 × 0.4 = 8.0 × 10^-2 mol L^-1 min^-1
Experiment IV: R = [A] = 2.0 × 10^-2 ÷ 0.2 = 0.1 mol L^-1''',
['Rate = k[A] / k[A]','0.2 min^-1','0.2 mol L^-1','8.0 × 10^-2 / 8 × 10^-2 / 0.08','0.1 mol L^-1'],
'[B] has no effect on the rate, so look only at [A]. When the rate doubles, [A] has doubled.')

b.W('3.13',DD,'easy',3,'''Three first order reactions have these rate constants:
(i) 200 s^-1
(ii) 2 min^-1
(iii) 4 year^-1
Find the half-life of each.''',
'''First order: t½ = 0.693 ÷ k
(i) t½ = 0.693 ÷ 200 s^-1 = 3.47 × 10^-3 s
(ii) t½ = 0.693 ÷ 2 min^-1 = 0.35 min
(iii) t½ = 0.693 ÷ 4 year^-1 = 0.173 year''',
['0.693 ÷ k','3.47 × 10^-3 / 3.465 × 10^-3 / 3.46 × 10^-3','0.35 min / 0.3465 min / 0.347 min','0.173 year / 0.173'],
'The time unit of the half-life is the same as the time unit inside k.')

b.W('3.14',DD,'medium',3,'''The radioactive isotope ^14C has a half-life of 5730 years. Wood from an old object has only 80% of the ^14C that a living tree has. How old is the wood? (log 1.25 = 0.0969)''',
'''Radioactive decay is first order.
k = 0.693 ÷ t½ = 0.693 ÷ 5730 years = 1.209 × 10^-4 year^-1
t = (2.303 ÷ k) × log([R]₀/[R])
[R]₀/[R] = 100 ÷ 80 = 1.25
t = (2.303 ÷ 1.209 × 10^-4) × 0.0969
t = 1846 years (about 1845 years)''',
['first order','1.209 × 10^-4 / 1.21 × 10^-4','100 ÷ 80 / 1.25','1846 years / 1845 years / 1845'],
'80% is the amount left, not the amount decayed. The age is less than one half-life because more than half of the ^14C is still there.')

b.W('3.15',CC,'hard',5,'''At 318 K, N2O5 gas decomposes: 2N2O5 → 4NO2 + O2. Take the rate as the rate at which N2O5 disappears.
| t in s | 10^2 × [N2O5] in mol L^-1 | log[N2O5] |
| 0 | 1.63 | –1.788 |
| 400 | 1.36 | –1.866 |
| 800 | 1.14 | –1.943 |
| 1200 | 0.93 | –2.032 |
| 1600 | 0.78 | –2.108 |
| 2000 | 0.64 | –2.194 |
| 2400 | 0.53 | –2.276 |
| 2800 | 0.43 | –2.367 |
| 3200 | 0.35 | –2.456 |
(i) Plot [N2O5] against t.
(ii) Read the half-life from this graph.
(iii) Plot log[N2O5] against t.
(iv) Write the rate law.
(v) Find the rate constant.
(vi) Find the half-life from k and compare it with (ii).''',
'''(i) The graph of [N2O5] against t is a falling curve (first graph).
(ii) Half of the initial value = 1.63 × 10^-2 ÷ 2 = 0.815 × 10^-2 mol L^-1
On the curve, this value is reached at about 1500 s. So t½ ≈ 1500 s
(iii) The graph of log[N2O5] against t is a straight line that slopes down (second graph).
(iv) A straight line for log[N2O5] against t means first order. Rate = k[N2O5]
(v) Slope = –k ÷ 2.303
Slope = [–2.456 – (–1.788)] ÷ (3200 – 0) = –0.668 ÷ 3200 = –2.09 × 10^-4 s^-1
k = 2.303 × 2.09 × 10^-4 = 4.81 × 10^-4 s^-1
(vi) t½ = 0.693 ÷ k = 0.693 ÷ (4.81 × 10^-4) = 1440 s (about)
This is close to the value from the graph (about 1500 s).''',
['0.815 × 10^-2 / 0.815','straight line','Rate = k[N2O5]','4.81 × 10^-4 / 4.8 × 10^-4 / 4.82 × 10^-4','1440 s / 1441 s / 1.44 × 10^3'],
'A half-life read from a hand-drawn curve can be anywhere from about 1440 s to 1510 s. The value from the slope is better, because it uses the whole line.',aimg='c12-3-N15s')

b.W('3.16',CC,'medium',3,'A first order reaction has k = 60 s^-1. In what time will the concentration of the reactant drop to 1/16 of its starting value? (log 2 = 0.3010)',
'''t = (2.303 ÷ k) × log([R]₀/[R])
[R] = [R]₀ ÷ 16, so [R]₀/[R] = 16
log 16 = 4 × log 2 = 4 × 0.3010 = 1.204
t = (2.303 ÷ 60 s^-1) × 1.204
t = 4.6 × 10^-2 s''',
['(2.303 ÷ k) × log / 2.303 ÷ k','1.204 / log 16','4.6 × 10^-2 / 4.62 × 10^-2 / 0.046'],
'Quick check: 1/16 is left after 4 half-lives. One half-life = 0.693 ÷ 60 = 0.01155 s, and 4 × 0.01155 = 0.046 s.')

b.W('3.17',DD,'medium',4,'''A nuclear explosion produces ^90Sr, which has a half-life of 28.1 years. A newborn baby's bones take in 1 μg of ^90Sr in place of calcium. If none is lost by the body, how much ^90Sr is left after (a) 10 years and (b) 60 years?
(antilog 0.1071 = 1.280, antilog 0.6425 = 4.390)''',
'''Radioactive decay is first order.
k = 0.693 ÷ 28.1 years = 0.02466 year^-1
log([R]₀/[R]) = kt ÷ 2.303, with [R]₀ = 1 μg
(a) log(1/[R]) = 0.02466 × 10 ÷ 2.303 = 0.1071
1/[R] = 1.280, so [R] = 0.781 μg
(b) log(1/[R]) = 0.02466 × 60 ÷ 2.303 = 0.6425
1/[R] = 4.390, so [R] = 0.228 μg''',
['0.02466 / 0.0247','0.1071 / 0.107','0.781 μg / 0.7814 / 0.78','0.6425 / 0.642','0.228 μg / 0.227 / 0.23'],
'60 years is a little more than two half-lives, so a little less than one-fourth is left. Some copies of the book print mg; the amount taken in is 1 μg, so the answers are in μg.')

b.W('3.18',CC,'medium',3,'For a first order reaction, prove that 99% completion needs twice the time that 90% completion needs.',
'''t = (2.303 ÷ k) × log([R]₀/[R])
For 99% completion, 1% is left: [R]₀/[R] = 100 ÷ 1 = 100
t₉₉ = (2.303 ÷ k) × log 100 = (2.303 ÷ k) × 2
For 90% completion, 10% is left: [R]₀/[R] = 100 ÷ 10 = 10
t₉₀ = (2.303 ÷ k) × log 10 = (2.303 ÷ k) × 1
t₉₉ ÷ t₉₀ = 2, so t₉₉ = 2 × t₉₀''',
['(2.303 ÷ k) × log 100 / log 100','(2.303 ÷ k) × log 10 / log 10','t₉₉ = 2 × t₉₀ / t₉₉ ÷ t₉₀ = 2'],
'Use the amount left, not the amount reacted. Each time the reactant falls to one-tenth, the same time is needed.')

b.W('3.19',DD,'medium',3,'In a first order reaction, 30% of the reactant decomposes in 40 min. What is t½? (log 10 = 1, log 7 = 0.8451)',
'''30% has decomposed, so 70% is left.
k = (2.303 ÷ t) × log([R]₀/[R]) = (2.303 ÷ 40 min) × log(100 ÷ 70)
log(10 ÷ 7) = 1 – 0.8451 = 0.1549
k = 2.303 × 0.1549 ÷ 40 = 8.918 × 10^-3 min^-1
t½ = 0.693 ÷ k = 0.693 ÷ (8.918 × 10^-3) = 77.7 min''',
['70% is left / 100 ÷ 70 / 70','0.1549 / 0.155','8.918 × 10^-3 / 8.92 × 10^-3','77.7 min / 77.7'],
'Do not use 30 in the ratio: it is the part that reacted. The half-life must be more than 40 min, because less than half has reacted in 40 min.')

b.W('3.20',CC,'hard',4,'''Azoisopropane gas decomposes into hexane and nitrogen at 543 K: (CH3)2CHN=NCH(CH3)2(g) → C6H14(g) + N2(g). The total pressure P in a closed vessel is:
| t in s | P in mm Hg |
| 0 | 35.0 |
| 360 | 54.0 |
| 720 | 63.0 |
The reaction is first order. Find the rate constant. (log 35 = 1.5441, log 16 = 1.2041, log 7 = 0.8451)''',
'''Let the pressure of azoisopropane fall by x in time t. Then hexane and N2 each reach a pressure x.
Total pressure P_t = (P₀ – x) + x + x = P₀ + x, so x = P_t – P₀
Pressure of azoisopropane left = P₀ – x = 2P₀ – P_t
k = (2.303 ÷ t) × log[P₀ ÷ (2P₀ – P_t)]
At 360 s: pressure left = 70.0 – 54.0 = 16.0 mm
k = (2.303 ÷ 360) × log(35.0 ÷ 16.0) = (2.303 ÷ 360) × 0.3400 = 2.18 × 10^-3 s^-1
At 720 s: pressure left = 70.0 – 63.0 = 7.0 mm
k = (2.303 ÷ 720) × log(35.0 ÷ 7.0) = (2.303 ÷ 720) × 0.6990 = 2.24 × 10^-3 s^-1
Average k = 2.21 × 10^-3 s^-1''',
['2P₀ – P_t','16.0 mm / 16','7.0 mm / 7','2.18 × 10^-3 / 2.17 × 10^-3','2.24 × 10^-3 / 2.23 × 10^-3','2.21 × 10^-3 / 2.20 × 10^-3 / 2.2 × 10^-3'],
'The total pressure rises because one gas molecule gives two. The two values of k are nearly equal, which confirms first order.')

b.W('3.21',CC,'hard',4,'''SO2Cl2 decomposes by first order kinetics at constant volume: SO2Cl2(g) → SO2(g) + Cl2(g)
| Time in s | Total pressure in atm |
| 0 | 0.5 |
| 100 | 0.6 |
Find the rate of the reaction at the moment when the total pressure is 0.65 atm. (log 1.25 = 0.0969)''',
'''If x atm of SO2Cl2 decomposes, total pressure P_t = (P₀ – x) + x + x = P₀ + x
Pressure of SO2Cl2 left = 2P₀ – P_t
Step 1, find k. At 100 s: pressure left = 1.0 – 0.6 = 0.4 atm
k = (2.303 ÷ 100 s) × log(0.5 ÷ 0.4) = (2.303 ÷ 100) × 0.0969
k = 2.23 × 10^-3 s^-1
Step 2, when P_t = 0.65 atm: pressure of SO2Cl2 left = 1.0 – 0.65 = 0.35 atm
Rate = k × p(SO2Cl2) = 2.23 × 10^-3 × 0.35
Rate = 7.8 × 10^-4 atm s^-1''',
['2P₀ – P_t','0.4 atm / 0.4','2.23 × 10^-3','0.35 atm / 0.35','7.8 × 10^-4'],
'The rate depends on the pressure of SO2Cl2 that is left (0.35 atm), not on the total pressure (0.65 atm).')

b.W('3.22',EE,'hard',5,'''The rate constant for the decomposition of N2O5 was measured at five temperatures. The values for the graph are also given.
| Temperature in °C | 10^5 × k in s^-1 | 10^3 × 1/T in K^-1 | ln k |
| 0 | 0.0787 | 3.663 | –14.06 |
| 20 | 1.70 | 3.413 | –10.98 |
| 40 | 25.7 | 3.195 | –8.27 |
| 60 | 178 | 3.003 | –6.33 |
| 80 | 2140 | 2.833 | –3.84 |
(a) Draw the graph of ln k against 1/T.
(b) Use it to find E_a and A.
(c) Use your line to predict k at 30 °C and at 50 °C.
(R = 8.314 J K^-1 mol^-1)''',
'''(a) ln k = ln A – E_a ÷ (RT), so ln k against 1/T is a straight line with slope –E_a ÷ R. Draw the best straight line through the five points (see the graph).
(b) Two points on the best line: (2.90 × 10^-3, –4.81) and (3.60 × 10^-3, –13.28)
Slope = [–13.28 – (–4.81)] ÷ [(3.60 – 2.90) × 10^-3] = –8.47 ÷ (0.70 × 10^-3) = –1.21 × 10^4 K
E_a = –slope × R = 1.21 × 10^4 × 8.314 = 1.01 × 10^5 J mol^-1 = 101 kJ mol^-1
ln A = ln k – slope × 1/T = –4.81 + 1.21 × 10^4 × 2.90 × 10^-3 = 30.28
log A = 30.28 ÷ 2.303 = 13.15, so A = 1.4 × 10^13 s^-1
(c) At 30 °C (303 K): 1/T = 3.300 × 10^-3 K^-1
ln k = 30.28 – 1.21 × 10^4 × 3.300 × 10^-3 = –9.65, so k = 6.4 × 10^-5 s^-1
At 50 °C (323 K): 1/T = 3.096 × 10^-3 K^-1
ln k = 30.28 – 1.21 × 10^4 × 3.096 × 10^-3 = –7.18, so k = 7.6 × 10^-4 s^-1''',
['straight line','–E_a ÷ R','–1.21 × 10^4 / 1.21 × 10^4 / 1.2 × 10^4','101 kJ mol^-1 / 100.6 kJ mol^-1 / 101','1.4 × 10^13','6.4 × 10^-5 / 6.5 × 10^-5','7.6 × 10^-4'],
'The points do not lie exactly on one line, so answers read from a graph differ a little. A changes a lot for a small change in the slope, so any A near 10^13 s^-1 is fine.',aimg='c12-3-N22s')

b.W('3.23',EE,'medium',3,'''A hydrocarbon decomposes with k = 2.418 × 10^-5 s^-1 at 546 K. The activation energy is 179.9 kJ mol^-1. Calculate the pre-exponential factor A.
(R = 8.314 J K^-1 mol^-1, log(2.418 × 10^-5) = –4.617, antilog 12.591 = 3.9 × 10^12)''',
'''Arrhenius equation in log form: log k = log A – E_a ÷ (2.303RT)
So log A = log k + E_a ÷ (2.303RT)
E_a ÷ (2.303RT) = 179900 ÷ (2.303 × 8.314 × 546) = 17.208
log A = –4.617 + 17.208 = 12.591
A = 3.9 × 10^12 s^-1''',
['log A = log k','17.208 / 17.21','12.591 / 12.59','3.9 × 10^12'],
'A is always larger than k, because the exponential factor is less than 1. For a first order reaction A has the unit s^-1.')

b.W('3.24',CC,'medium',3,'''For the reaction A → Products, k = 2.0 × 10^-2 s^-1. The reaction starts with [A] = 1.0 mol L^-1. How much A is left after 100 s? (antilog 0.8684 = 7.386)''',
'''The unit of k is s^-1, so the reaction is first order.
log([A]₀/[A]) = kt ÷ 2.303
= (2.0 × 10^-2 × 100) ÷ 2.303 = 0.8684
[A]₀/[A] = antilog 0.8684 = 7.386
[A] = 1.0 ÷ 7.386 = 0.135 mol L^-1''',
['first order','0.8684 / 0.868','0.135 mol L^-1 / 0.135 M / 0.135'],
'The order is not given in words. Find it from the unit of k first, then choose the formula.')

b.W('3.25',DD,'medium',3,'''In acid solution, sucrose changes to glucose and fructose by a first order reaction with t½ = 3.00 hours. What fraction of the sucrose is left after 8 hours? (antilog 0.8024 = 6.345)''',
'''k = 0.693 ÷ t½ = 0.693 ÷ 3.00 h = 0.231 h^-1
log([R]₀/[R]) = kt ÷ 2.303 = (0.231 × 8) ÷ 2.303 = 0.8024
[R]₀/[R] = antilog 0.8024 = 6.345
Fraction left = [R]/[R]₀ = 1 ÷ 6.345 = 0.158''',
['0.231 h^-1 / 0.231','0.8024 / 0.802','0.158'],
'A fraction has no unit. Quick check: 8 h is between 2 and 3 half-lives, so the fraction must be between 1/4 and 1/8.')

b.W('3.26',EE,'easy',2,'''The rate constant for the decomposition of a hydrocarbon is k = (4.5 × 10^11 s^-1) × e to the power (–28000 K ÷ T). Find the activation energy. (R = 8.314 J K^-1 mol^-1)''',
'''Arrhenius equation: k = A × e to the power (–E_a ÷ RT)
Compare the powers: E_a ÷ (RT) = 28000 K ÷ T
So E_a = 28000 K × R
E_a = 28000 K × 8.314 J K^-1 mol^-1 = 232792 J mol^-1
E_a = 232.79 kJ mol^-1''',
['E_a ÷ (RT) = 28000 K ÷ T / 28000 K × R / 28000 × 8.314','232.79 kJ mol^-1 / 232.8 kJ mol^-1 / 232792 J mol^-1 / 233 kJ mol^-1'],
'Only the power of e is needed for E_a. The number 4.5 × 10^11 s^-1 is A, and it is not used here.')

b.W('3.27',EE,'hard',4,'''H2O2 decomposes by first order kinetics. Its rate constant (in s^-1) follows log k = 14.34 – (1.25 × 10^4 K) ÷ T.
(a) Find E_a.
(b) At what temperature is the half-life 256 minutes?
(R = 8.314 J K^-1 mol^-1, log(4.51 × 10^-5) = –4.346)''',
'''(a) Arrhenius equation: log k = log A – E_a ÷ (2.303RT)
Compare: E_a ÷ (2.303R) = 1.25 × 10^4 K
E_a = 1.25 × 10^4 × 2.303 × 8.314 = 239339 J mol^-1 = 239.34 kJ mol^-1
(b) t½ = 256 min = 256 × 60 = 15360 s
k = 0.693 ÷ 15360 s = 4.51 × 10^-5 s^-1
log k = –4.346
–4.346 = 14.34 – (1.25 × 10^4) ÷ T
(1.25 × 10^4) ÷ T = 18.686
T = 12500 ÷ 18.686 = 669 K''',
['1.25 × 10^4 × 2.303 × 8.314 / E_a ÷ (2.303R)','239.34 kJ mol^-1 / 239.339 / 239.3 kJ mol^-1','15360 s / 15360','4.51 × 10^-5 / 4.5 × 10^-5','669 K / 668.9 K'],
'The number 14.34 is for k in s^-1, so change 256 min to seconds first. The equation uses log, not ln, so the factor 2.303 is needed for E_a.')

b.W('3.28',EE,'medium',4,'''A decomposes with k = 4.5 × 10^3 s^-1 at 10 °C. The activation energy is 60 kJ mol^-1. At what temperature will k be 1.5 × 10^4 s^-1?
(R = 8.314 J K^-1 mol^-1, log 3.333 = 0.5229)''',
'''T₁ = 10 + 273 = 283 K, E_a = 60000 J mol^-1
k₂/k₁ = (1.5 × 10^4) ÷ (4.5 × 10^3) = 3.333
log(k₂/k₁) = [E_a ÷ (2.303R)] × [1/T₁ – 1/T₂]
0.5229 = [60000 ÷ (2.303 × 8.314)] × [1/283 – 1/T₂]
1/283 – 1/T₂ = 0.5229 × 19.147 ÷ 60000 = 1.669 × 10^-4
1/T₂ = 3.534 × 10^-3 – 0.1669 × 10^-3 = 3.367 × 10^-3 K^-1
T₂ = 297 K = 24 °C''',
['283 K','3.333 / 3.33','0.5229 / 0.523','297 K / 24 °C'],
'A rise of only 14° makes k more than 3 times larger. Work in kelvin and change to °C only at the end.')

b.W('3.29',EE,'hard',5,'''A first order reaction takes a certain time to be 10% complete at 298 K. At 308 K, the same time is enough for it to be 25% complete. The Arrhenius factor A is 4 × 10^10 s^-1. Find E_a, and then find k at 318 K.
(R = 8.314 J K^-1 mol^-1, log(100/90) = 0.04576, log(100/75) = 0.12494, log 2.730 = 0.4362, log(4 × 10^10) = 10.602, antilog(–1.988) = 1.03 × 10^-2)''',
'''Let the time be t in both cases. k = (2.303 ÷ t) × log([R]₀/[R])
At 298 K, 90% is left: k₁ = (2.303 ÷ t) × log(100/90) = (2.303 ÷ t) × 0.04576
At 308 K, 75% is left: k₂ = (2.303 ÷ t) × log(100/75) = (2.303 ÷ t) × 0.12494
k₂/k₁ = 0.12494 ÷ 0.04576 = 2.730
log(k₂/k₁) = [E_a ÷ (2.303R)] × [(T₂ – T₁) ÷ (T₁ × T₂)]
E_a = 0.4362 × 2.303 × 8.314 × (298 × 308) ÷ 10
E_a = 76658 J mol^-1 = 76.66 kJ mol^-1
At 318 K: log k = log A – E_a ÷ (2.303RT)
log k = 10.602 – 76658 ÷ (2.303 × 8.314 × 318) = 10.602 – 12.590 = –1.988
k = 1.03 × 10^-2 s^-1''',
['0.04576 / 0.0458 / log(100 ÷ 90)','0.12494 / 0.1249 / 0.125 / log(100 ÷ 75)','2.730 / 2.73 / 2.73','76.66 kJ mol^-1 / 76.7 / 76.6 / 76.75 / 76.62','1.03 × 10^-2 / 1.0 × 10^-2 / 0.9965 × 10^-2 / 1.04 × 10^-2 / 0.0103'],
'The time t cancels in the ratio, so its value is not needed. The last step is sensitive to rounding: k from 0.99 × 10^-2 to 1.04 × 10^-2 s^-1 and E_a near 76.7 kJ mol^-1 are accepted.')

b.W('3.30',EE,'medium',3,'''A reaction goes four times as fast at 313 K as at 293 K. Its activation energy is the same at both temperatures. Calculate this activation energy. (R = 8.314 J K^-1 mol^-1, log 4 = 0.6021)''',
'''k₂/k₁ = 4, T₁ = 293 K, T₂ = 313 K
log(k₂/k₁) = [E_a ÷ (2.303R)] × [(T₂ – T₁) ÷ (T₁ × T₂)]
E_a = 2.303 × R × log 4 × (T₁ × T₂) ÷ (T₂ – T₁)
E_a = 2.303 × 8.314 × 0.6021 × (293 × 313) ÷ 20
E_a = 52863 J mol^-1 = 52.86 kJ mol^-1''',
['log 4 / 0.6021','(293 × 313) ÷ 20','52.86 kJ mol^-1 / 52.8 kJ mol^-1 / 52.9 kJ mol^-1 / 52863 J mol^-1'],
'Four times for 20 K is the same as doubling twice, once for each 10 K. That is why the answer is close to the usual value of about 50 kJ mol^-1.')
