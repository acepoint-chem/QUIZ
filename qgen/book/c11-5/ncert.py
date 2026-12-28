import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-5','ncert')
SY,WQ,EH,CA,HS,BL,EN,GB=range(8)
S=dict(g='solved')

# ---------- Solved examples ----------
b.W('5.1',WQ,'easy',3,'Use the first law to write ΔU for each case below. Also name the type of wall or the type of system.\n(i) Work w is done on a system, and no heat can enter or leave it.\n(ii) The system gives out an amount of heat q to its surroundings, and no work is done.\n(iii) The system takes in an amount of heat q and does an amount of work w on its surroundings.\nHere q and w stand for the sizes of the heat and work (positive numbers).',
'''First law: ΔU = heat added to the system + work done on the system.
(i) Heat added = 0. Work done on the system = w.
ΔU = w (adiabatic work). The wall does not let heat pass, so it is an adiabatic wall.
(ii) Heat leaves, so heat added = –q. Work = 0.
ΔU = –q. Heat can pass through the wall, so it is a thermally conducting wall.
(iii) Heat added = +q. The system does the work, so work done on the system = –w.
ΔU = q – w. Energy is exchanged as heat and work but no matter is exchanged, so it is a closed system.''',
['ΔU = w','adiabatic wall / adiabatic','ΔU = –q / –q','thermally conducting wall / conducting / diathermic','ΔU = q – w / q – w','closed system'],
'ΔU = q + w is always the starting point. The minus sign in the last case comes only because the system itself does the work.',**S)

b.W('5.2',WQ,'easy',2,'An ideal gas fills 2 L at 10 atm and 25 °C. It is allowed to expand into a vacuum at constant temperature until it fills 10 L. Find the work done and the heat absorbed.',
'''Work: w = –p_ex × ΔV, where p_ex is the external pressure.
A vacuum has no pressure, so p_ex = 0.
w = –0 × (10 – 2) = 0
The gas is ideal and the temperature is constant, so ΔU = 0.
From ΔU = q + w: q = –w = 0
No work is done and no heat is absorbed.''',
['p_ex = 0 / external pressure is zero / vacuum has no pressure','ΔU = 0','w = 0 / no work is done','q = 0 / no heat is absorbed'],
'Work depends on the external pressure, not on the pressure of the gas. In free expansion there is nothing to push against.',**S)

b.W('5.3',WQ,'easy',2,'An ideal gas at 25 °C and 10 atm expands isothermally from 2 L to 10 L. The outside pressure stays at 1 atm all the time. Find w and q in L atm.',
'''w = –p_ex × ΔV
ΔV = 10 L – 2 L = 8 L
w = –(1 atm) × (8 L) = –8 L atm
The minus sign shows that the gas does the work.
Ideal gas at constant temperature: ΔU = 0, so q = –w
q = +8 L atm
The gas does 8 L atm of work and absorbs 8 L atm of heat.''',
['w = –p_ex × ΔV / –p_ex × ΔV','w = –(1 atm) × (8 L) = –8 L atm / –8 L atm','ΔU = 0','q = +8 L atm / 8 L atm'],
'Use the constant outside pressure (1 atm), not the starting pressure of the gas (10 atm). The heat absorbed replaces the energy spent as work.',**S)

b.W('5.4',WQ,'medium',3,'One mole of an ideal gas at 25 °C (298 K) expands isothermally and reversibly from 2 L to 10 L. Calculate q and w in L atm.\nR = 0.08206 L atm K^-1 mol^-1, log 5 = 0.6990.',
'''For a reversible isothermal change of an ideal gas:
w = –2.303 nRT log(V_f ÷ V_i), where V_i and V_f are the initial and final volumes.
V_f ÷ V_i = 10 ÷ 2 = 5
w = –2.303 × 1 × 0.08206 × 298 × 0.6990
w = –39.4 L atm
ΔU = 0 at constant temperature, so q = –w
q = +39.4 L atm
The gas absorbs 39.4 L atm of heat and does the same amount of work.''',
['–2.303 nRT log(V_f ÷ V_i) / 2.303 nRT log','ΔU = 0 / q = –w','w = –39.4 L atm / 39.4 L atm / 39.366 L atm / 39.37 L atm','q = +39.4 L atm / 39.4 L atm / 39.366 L atm / 39.37 L atm'],
'For the same change in volume, reversible expansion gives the most work: 39.4 L atm here, but only 8 L atm against a constant 1 atm. The external pressure changes during a reversible path, so –p_ex × ΔV cannot be used in one step.',**S)

b.W('5.5',EH,'medium',3,'The enthalpy of vaporisation of water is 41.00 kJ mol^-1 at 100 °C and 1 bar. Find ΔU when 1 mol of water boils away under these conditions. Treat the vapour as an ideal gas. (R = 8.314 J K^-1 mol^-1)',
'''Change: H2O(l) → H2O(g)
ΔH = ΔU + Δn_g RT, where Δn_g = moles of gas formed – moles of gas used.
Δn_g = 1 – 0 = 1
T = 100 + 273 = 373 K
Δn_g RT = 1 × 8.314 × 373 = 3101 J mol^-1 = 3.10 kJ mol^-1
ΔU = ΔH – Δn_g RT = 41.00 – 3.10
ΔU = 37.90 kJ mol^-1''',
['ΔH = ΔU + Δn_g RT / ΔU = ΔH – Δn_g RT','Δn_g = 1 – 0 = 1 / Δn_g = 1','373 K','3.10 kJ mol^-1 / 3.1 kJ / 3101 J mol^-1 / 3.096 kJ','37.90 kJ mol^-1 / 37.9 kJ mol^-1 / 37.904 kJ mol^-1'],
'Part of the 41 kJ is used to push back the air as the vapour forms, so ΔU is less than ΔH. Change RT from J to kJ before you subtract.',**S)

b.W('5.6',CA,'medium',3,'In a bomb calorimeter at 298 K, 1 g of graphite is burnt completely in excess oxygen:\nC(graphite) + O2(g) → CO2(g)\nThe temperature goes up to 299 K. The heat capacity of the calorimeter is 20.7 kJ K^-1. Using these data, find ΔH for the reaction per mole of graphite. (Molar mass of C = 12.0 g mol^-1)',
'''Heat gained by the calorimeter = C_V × ΔT = 20.7 kJ K^-1 × (299 – 298) K = 20.7 kJ
The reaction loses the same heat, so q for the reaction = –20.7 kJ.
The volume of a bomb calorimeter is fixed, so q = ΔU.
ΔU for 1 g of graphite = –20.7 kJ
ΔU for 1 mol = 12.0 g mol^-1 × (–20.7 kJ g^-1) = –248 kJ mol^-1
Graphite is a solid, so Δn_g = 1 (CO2) – 1 (O2) = 0
ΔH = ΔU + Δn_g RT = ΔU
ΔH = –2.48 × 10^2 kJ mol^-1''',
['C_V × ΔT / heat capacity × rise in temperature','–20.7 kJ / 20.7 kJ','q = ΔU / fixed volume','–248 kJ mol^-1 / 248 kJ / 248.4 kJ','Δn_g = 1 (CO2) – 1 (O2) = 0 / Δn_g = 0','ΔH = –2.48 × 10^2 kJ mol^-1 / –248 kJ mol^-1 / –248.4 kJ mol^-1'],
'A bomb calorimeter measures ΔU, not ΔH. Here the two are equal because the moles of gas do not change. (The accepted value is –393.5 kJ mol^-1; the data in this question are only for practice.)',**S)

b.W('5.7',EH,'medium',3,'Drops of water with a total mass of 18 g stay on the skin after a swim. How much heat is needed to evaporate all of it at 298 K? Also find the internal energy of vaporisation at 298 K.\nΔ_vapH° of water at 298 K = 44.01 kJ mol^-1, R = 8.314 J K^-1 mol^-1, molar mass of water = 18 g mol^-1. Treat the vapour as an ideal gas.',
'''Moles of water = 18 g ÷ 18 g mol^-1 = 1 mol
Heat needed = n × Δ_vapH° = 1 mol × 44.01 kJ mol^-1 = 44.01 kJ
For H2O(l) → H2O(g), Δn_g = 1 – 0 = 1
Δn_g RT = 1 × 8.314 × 298 = 2478 J mol^-1 = 2.48 kJ mol^-1
Δ_vapU° = Δ_vapH° – Δn_g RT = 44.01 – 2.48
Δ_vapU° = 41.53 kJ mol^-1''',
['1 mol','44.01 kJ','Δn_g = 1 – 0 = 1 / Δn_g = 1','2.48 kJ mol^-1 / 2.48 kJ / 2478 J mol^-1','41.53 kJ mol^-1 / 41.53 kJ'],
'This heat comes from the body, so we feel cold after a swim. ΔU is smaller than ΔH because the vapour does work as it expands.',**S)

b.W('5.8',EH,'medium',4,'One mole of liquid water at 100 °C and 1 bar is cooled and then frozen to ice at 0 °C. Find ΔH and ΔU for the whole change.\nEnthalpy of fusion of ice = 6.00 kJ mol^-1, specific heat of liquid water = 4.2 J g^-1 °C^-1, molar mass of water = 18 g mol^-1.',
'''Do the change in two steps.
Step 1: water at 100 °C → water at 0 °C (cooling, heat is given out)
ΔH_1 = m × c × ΔT = 18 × 4.2 × (0 – 100) = –7560 J mol^-1 = –7.56 kJ mol^-1
Step 2: water at 0 °C → ice at 0 °C (freezing is the reverse of fusion)
ΔH_2 = –6.00 kJ mol^-1
Total: ΔH = ΔH_1 + ΔH_2 = –7.56 – 6.00 = –13.56 kJ mol^-1
Only a liquid and a solid are present, so the volume hardly changes and pΔV is almost 0.
ΔU = ΔH = –13.56 kJ mol^-1''',
['–7.56 kJ mol^-1 / 7.56 kJ / –7560 J mol^-1','–6.00 kJ mol^-1 / –6 kJ mol^-1','–13.56 kJ mol^-1 / 13.56 kJ','volume hardly changes / pΔV is almost 0 / no gas'],
'Both steps give out heat, so both signs are negative. With no gas in the change, ΔU and ΔH are practically equal.',**S)

b.W('5.9',HS,'medium',4,'Burning 1 mol of liquid benzene at 298 K and 1 atm gives CO2(g) and H2O(l) and releases 3267.0 kJ of heat. Find the standard enthalpy of formation of benzene.\nΔ_fH° of CO2(g) = –393.5 kJ mol^-1, Δ_fH° of H2O(l) = –285.83 kJ mol^-1.',
'''Combustion: C6H6(l) + 7½ O2(g) → 6CO2(g) + 3H2O(l); Δ_cH° = –3267.0 kJ mol^-1
Δ_cH° = [6 × Δ_fH°(CO2) + 3 × Δ_fH°(H2O)] – [Δ_fH°(C6H6) + 7½ × Δ_fH°(O2)]
Δ_fH° of O2 is 0 because it is an element in its standard state.
6 × (–393.5) = –2361.0 kJ
3 × (–285.83) = –857.49 kJ
Sum for the products = –3218.49 kJ
–3267.0 = –3218.49 – Δ_fH°(C6H6)
Δ_fH°(C6H6) = –3218.49 + 3267.0
Δ_fH°(C6H6) = +48.51 kJ mol^-1''',
['C6H6(l) + 7½ O2(g) → 6CO2(g) + 3H2O(l) / balanced equation','–2361.0 kJ / –2361 kJ','–857.49 kJ','–3218.49 kJ','+48.51 kJ mol^-1 / +48.5 kJ mol^-1'],
'Heat released means Δ_cH° is negative. Some copies of the book print –48.51 kJ mol^-1; the correct value is +48.51 kJ mol^-1, so benzene is formed with absorption of heat.',**S)

b.W('5.10',EN,'easy',4,'Does the entropy of the system go up or down in each change? Give a reason.\n(i) A liquid turns into crystals.\n(ii) A crystalline solid is warmed from 0 K to 115 K.\n(iii) 2NaHCO3(s) → Na2CO3(s) + CO2(g) + H2O(g)\n(iv) H2(g) → 2H(g)',
'''(i) Entropy decreases. In a crystal the particles are held in a fixed, ordered pattern. In the liquid they were free to move.
(ii) Entropy increases. At 0 K the particles are almost still and in perfect order. At 115 K they vibrate about their positions, so there is more disorder.
(iii) Entropy increases. The reactant is only a solid, but the products include two gases. Gases are much more disordered than solids.
(iv) Entropy increases. One molecule gives two separate atoms, so 1 mol of gas becomes 2 mol of gas. More free particles means more disorder.''',
['Entropy decreases / decreases','vibrate / more disorder on heating','two gases / gases are formed','2 mol of gas / more particles / two separate atoms','Entropy increases / increases'],
'Look for three things: change of state, rise in temperature, and change in the number of gas particles.',**S)

b.W('5.11',EN,'medium',3,'Iron is oxidised as shown:\n4Fe(s) + 3O2(g) → 2Fe2O3(s)\nAt 298 K, Δ_rS° = –549.4 J K^-1 mol^-1 and Δ_rH° = –1648 × 10^3 J mol^-1. The entropy of the system falls, yet the reaction is spontaneous. Explain this with a calculation.',
'''A change is spontaneous if the total entropy increases: ΔS_total = ΔS_sys + ΔS_surr > 0.
The heat given out by the reaction goes into the surroundings: q_surr = –Δ_rH°
ΔS_surr = –Δ_rH° ÷ T = –(–1648 × 10^3 J mol^-1) ÷ 298 K = +5530 J K^-1 mol^-1
ΔS_total = –549.4 + 5530 = +4980.6 J K^-1 mol^-1
ΔS_total is positive, so the reaction is spontaneous.
The entropy gained by the surroundings is much larger than the entropy lost by the system.''',
['ΔS_total = ΔS_sys + ΔS_surr / total entropy','–Δ_rH° ÷ T','+5530 J K^-1 mol^-1 / 5530','+4980.6 J K^-1 mol^-1 / 4980.6 / 4980.8 / 4981','ΔS_total is positive / total entropy increases'],
'The sign of ΔS of the system alone does not decide spontaneity. A strongly exothermic reaction can raise the entropy of the surroundings enough to make the total positive.',**S)

b.W('5.12',GB,'medium',3,'For 3/2 O2(g) → O3(g), K_p = 2.47 × 10^-29 at 298 K. Find Δ_rG° for this conversion of oxygen into ozone.\nR = 8.314 J K^-1 mol^-1, log(2.47 × 10^-29) = –28.607.',
'''Δ_rG° = –2.303 RT log K_p
Δ_rG° = –2.303 × 8.314 J K^-1 mol^-1 × 298 K × (–28.607)
Δ_rG° = +1.63 × 10^5 J mol^-1
Δ_rG° = +163 kJ mol^-1
The large positive value matches the very small K_p: almost no ozone is present at equilibrium.''',
['–2.303 RT log K_p','+1.63 × 10^5 J mol^-1 / 1.63 × 10^5 J mol^-1 / 163000 J mol^-1','+163 kJ mol^-1 / 163 kJ mol^-1 / 163.2 kJ mol^-1'],
'If K is less than 1, log K is negative and Δ_rG° is positive. Use R in J, then change to kJ at the end.',**S)

b.W('5.13',GB,'medium',3,'Urea is formed from ammonia and carbon dioxide:\n2NH3(g) + CO2(g) ⇌ NH2CONH2(aq) + H2O(l)\nΔ_rG° = –13.6 kJ mol^-1 at 298 K. Calculate the equilibrium constant K at this temperature. (R = 8.314 J K^-1 mol^-1, antilog 0.38 = 2.4)',
'''Δ_rG° = –2.303 RT log K
log K = –Δ_rG° ÷ (2.303 RT)
Δ_rG° = –13.6 × 10^3 J mol^-1
log K = 13.6 × 10^3 ÷ (2.303 × 8.314 × 298) = 13600 ÷ 5706 = 2.38
K = antilog 2.38 = 2.4 × 10^2''',
['log K = –Δ_rG° ÷ (2.303 RT) / Δ_rG° = –2.303 RT log K','–13.6 × 10^3 J mol^-1 / 13600','2.38','2.4 × 10^2 / 240'],
'Change kJ to J first, because R is in J. A negative Δ_rG° must give K greater than 1.',**S)

b.W('5.14',GB,'hard',5,'N2O4(g) ⇌ 2NO2(g)\nAt 60 °C (333 K) and a total pressure of 1 atm, half of the N2O4 has dissociated. Find K_p and the standard Gibbs energy change at this temperature.\nR = 8.314 J K^-1 mol^-1, log 1.333 = 0.1249.',
'''Start with 1 mol of N2O4. Half of it breaks up.
At equilibrium: N2O4 = 1 – 0.5 = 0.5 mol, NO2 = 2 × 0.5 = 1 mol
Total = 1.5 mol
Partial pressure = mole fraction × total pressure
p(N2O4) = (0.5 ÷ 1.5) × 1 atm = 0.3333 atm
p(NO2) = (1 ÷ 1.5) × 1 atm = 0.6667 atm
K_p = [p(NO2)]^2 ÷ p(N2O4) = (0.6667)^2 ÷ 0.3333 = 1.333 (pressures in atm)
Δ_rG° = –2.303 RT log K_p
Δ_rG° = –2.303 × 8.314 × 333 × 0.1249
Δ_rG° = –796 J mol^-1 = –0.796 kJ mol^-1''',
['1.5 mol / total = 1.5','0.3333 atm / 0.333 atm / 0.33 atm','0.6667 atm / 0.667 atm / 0.67 atm','1.333 / 1.33','–2.303 RT log K_p','–796 J mol^-1 / –0.796 kJ mol^-1 / –0.8 kJ mol^-1'],
'Some copies of the book print –763.8 kJ mol^-1; the correct value is about –796 J mol^-1, which is less than 1 kJ. K_p is only a little more than 1, so Δ_rG° must be small.',**S)

# ---------- Exercises ----------
X=dict(g='exercise')
b.M('5.1',SY,'easy','Which description fits every thermodynamic state function?',
['It is used only to find the heat exchanged','It is used only to find pressure–volume work','It depends on nothing except temperature','Its value does not depend on the path taken'],3,
'A state function depends only on the present state of the system (its p, V, T and amount). Its change is the same for every path between two given states. U, H, S and G are examples. Heat and work depend on the path, so they are not state functions.',
['Enthalpy change can equal heat, so this looks right. But heat itself depends on the path, and state functions have many other uses. Tip: test for "same change by any path".',
 'Volume and pressure are used in the work formula. But work depends on the path and does not define a state function. Tip: q and w are path functions.',
 'U of an ideal gas depends only on temperature, but that is a special case. Volume and entropy depend on other things too. Tip: a state is fixed by p, V, T and amount.'],**X)

b.M('5.2',WQ,'easy','A process is carried out under adiabatic conditions. Which relation must be true?',
['ΔT = 0','q = 0','Δp = 0','w = 0'],1,
'Adiabatic means no heat passes between the system and its surroundings, so q = 0. Then ΔU = w. Work done on or by the system can still change its temperature.',
['No heat flow sounds like no temperature change, but ΔT = 0 means isothermal. A gas cools when it expands adiabatically and does work. Tip: isothermal is constant T, adiabatic is zero q.',
 'Δp = 0 is the condition for an isobaric process. Pressure usually changes in an adiabatic one. Tip: isobaric means the same pressure.',
 'Work is the only way energy can be exchanged here, so it need not be zero. Tip: in an adiabatic change ΔU = w.'],**X)

b.M('5.3',HS,'easy','By convention, what is the standard enthalpy of formation of any element in its reference state (its most stable form at 1 bar)?',
['Zero','One','Less than zero','A different value for each element'],0,
'Enthalpy of formation is measured for making a substance from its elements in their reference states. For the element itself nothing has to change, so the value is taken as zero. Examples: H2(g), O2(g) and C(graphite). C(diamond) is not the reference state, so its value is not zero.',
['One is the activity of a pure solid or liquid, not its enthalpy of formation. Tip: no change means zero enthalpy change.',
 'Many compounds have negative values, but these are measured from the elements as the zero level. Tip: the elements are the starting line.',
 'Absolute enthalpies do differ, but they cannot be measured. The formation values are all set to the same number. Tip: only the most stable form gets this value.'],**X)

b.M('5.4',EH,'medium','For the combustion of methane to CO2(g) and H2O(l), ΔU° = –X kJ mol^-1. How does ΔH° compare with ΔU°?',
['ΔH° = ΔU°','ΔH° > ΔU°','ΔH° < ΔU°','ΔH° = 0'],2,
'CH4(g) + 2O2(g) → CO2(g) + 2H2O(l)\nΔn_g = 1 – (1 + 2) = –2\nΔH° = ΔU° + Δn_g RT = –X – 2RT\nSo ΔH° is more negative than ΔU°, which means ΔH° < ΔU°.',
['The two are equal only when the moles of gas do not change. Here 3 mol of gas becomes 1 mol. Tip: always find Δn_g first.',
 'This would need a positive Δn_g. It is easy to get wrong by comparing only the sizes: –900 is less than –890. Tip: a more negative number is smaller.',
 'Combustion gives out a lot of heat, so ΔH° cannot be zero. Tip: every combustion has a negative ΔH°.'],**X)

b.M('5.5',HS,'medium','At 298 K the enthalpies of combustion are:\nMethane: –890.3 kJ mol^-1\nGraphite: –393.5 kJ mol^-1\nDihydrogen: –285.8 kJ mol^-1\nWhat is the enthalpy of formation of CH4(g)?',
['+74.8 kJ mol^-1','–52.27 kJ mol^-1','+52.26 kJ mol^-1','–74.8 kJ mol^-1'],3,
'Needed: C(graphite) + 2H2(g) → CH4(g)\nΔ_fH° = Δ_cH°(C) + 2 × Δ_cH°(H2) – Δ_cH°(CH4)\n= –393.5 + 2 × (–285.8) – (–890.3)\n= –965.1 + 890.3 = –74.8 kJ mol^-1',
['The size is right but the subtraction was done the wrong way round. Tip: with combustion data use reactants minus products.',
 'This does not come from the data. Adding the three equations correctly gives 74.8, not 52.27. Tip: write the formation equation and count 2 mol of H2.',
 'This is the value for ethene, C2H4, not methane, and its sign is positive. Tip: work from the given data, not from a remembered table.'],time=120,**X)

b.M('5.6',GB,'easy','The reaction A + B → C + D + q (q is heat given out) has a positive entropy change. When is it spontaneous?',
['At any temperature','Only at high temperature','Only at low temperature','At no temperature'],0,
'Heat is on the product side, so the reaction is exothermic and ΔH is negative. ΔS is positive.\nIn ΔG = ΔH – TΔS both terms make ΔG negative. T is always positive, so ΔG < 0 at every temperature.',
['High temperature is needed only when both ΔH and ΔS are positive. Here ΔH is negative. Tip: heat written as a product means exothermic.',
 'A low temperature is needed only when both ΔH and ΔS are negative. Here ΔS is positive. Tip: check the sign of each term in ΔG = ΔH – TΔS.',
 'This is true when ΔH is positive and ΔS is negative, the exact opposite of this case. Tip: negative ΔH and positive ΔS both favour the change.'],**X)

b.W('5.7',WQ,'easy',2,'A system takes in 701 J of heat and does 394 J of work on its surroundings. By how much does its internal energy change?',
'''Heat is absorbed: q = +701 J
Work is done by the system: w = –394 J
First law: ΔU = q + w
ΔU = 701 J + (–394 J) = +307 J
The internal energy increases by 307 J.''',
['q = +701 J / 701 J','w = –394 J / –394 J','ΔU = q + w','+307 J / 307 J'],
'w means work done on the system, so work done by the system is entered with a minus sign.')

b.W('5.8',EH,'medium',3,'Solid cyanamide was burnt in a bomb calorimeter at 298 K:\nNH2CN(s) + 3/2 O2(g) → N2(g) + CO2(g) + H2O(l)\nΔU was –742.7 kJ mol^-1. What is ΔH at 298 K? (R = 8.314 J K^-1 mol^-1)',
'''ΔH = ΔU + Δn_g RT
Count only the gases.
Δn_g = (1 mol N2 + 1 mol CO2) – 3/2 mol O2 = 2 – 1.5 = +0.5
Δn_g RT = 0.5 × 8.314 × 298 = 1239 J mol^-1 = 1.24 kJ mol^-1
ΔH = –742.7 + 1.24
ΔH = –741.5 kJ mol^-1''',
['ΔH = ΔU + Δn_g RT','+0.5 / Δn_g = 0.5','1.24 kJ mol^-1 / 1.239 kJ / 1239 J mol^-1','–741.5 kJ mol^-1 / –741.46 kJ mol^-1'],
'Solids and liquids are left out of Δn_g. Some copies of the book write NH2CN(g) in the equation and give –743.9 kJ mol^-1; cyanamide is a solid here, so the correct value is –741.5 kJ mol^-1.')

b.W('5.9',EH,'easy',2,'A 60.0 g piece of aluminium is warmed from 35 °C to 55 °C. How many kJ of heat does it need?\nMolar heat capacity of Al = 24 J mol^-1 K^-1, molar mass of Al = 27 g mol^-1.',
'''q = n × C_m × ΔT, where C_m is the molar heat capacity.
n = 60.0 g ÷ 27 g mol^-1 = 2.222 mol
ΔT = 55 – 35 = 20 °C = 20 K
q = 2.222 × 24 × 20 = 1067 J
q = 1.07 kJ''',
['q = n × C_m × ΔT / n × C × ΔT','2.222 mol / 2.22 mol','20 K','1.07 kJ / 1.067 kJ / 1067 J'],
'The heat capacity is given per mole, so change grams to moles first. A difference of 20 °C is the same as 20 K; do not add 273.')

b.W('5.10',EH,'medium',4,'1.0 mol of water at 10.0 °C is changed into ice at –10.0 °C. Find the total enthalpy change.\nΔ_fusH = 6.03 kJ mol^-1 at 0 °C\nC_p of H2O(l) = 75.3 J mol^-1 K^-1\nC_p of H2O(s) = 36.8 J mol^-1 K^-1',
'''Split the change into three steps.
Step 1: cool the water from 10 °C to 0 °C
ΔH_1 = 1.0 × 75.3 × (0 – 10) = –753 J = –0.753 kJ
Step 2: freeze the water at 0 °C
ΔH_2 = –Δ_fusH = –6.03 kJ
Step 3: cool the ice from 0 °C to –10 °C
ΔH_3 = 1.0 × 36.8 × (–10 – 0) = –368 J = –0.368 kJ
Total ΔH = –0.753 – 6.03 – 0.368
ΔH = –7.151 kJ (or –7.15 kJ) for 1.0 mol''',
['–0.753 kJ / –753 J / 0.753 kJ','–6.03 kJ / 6.03 kJ','–0.368 kJ / –368 J / 0.368 kJ','–7.151 kJ / –7.15 kJ'],
'Water and ice have different heat capacities, so cool each one in its own step. Every step gives out heat, so every term is negative.')

b.W('5.11',HS,'easy',2,'Burning carbon to CO2 has ΔH = –393.5 kJ mol^-1. How much heat is given out when carbon and dioxygen form 35.2 g of CO2? (Molar mass of CO2 = 44 g mol^-1)',
'''C(s) + O2(g) → CO2(g); ΔH = –393.5 kJ for 1 mol of CO2
Moles of CO2 = 35.2 g ÷ 44 g mol^-1 = 0.800 mol
ΔH = 0.800 mol × (–393.5 kJ mol^-1) = –314.8 kJ
Heat released = 314.8 kJ (about 315 kJ)''',
['0.800 mol / 0.8 mol','0.800 mol × (–393.5 kJ mol^-1) / 0.8 × 393.5','314.8 kJ / 315 kJ'],
'Enthalpy change is proportional to the moles formed. The words "heat released" already carry the minus sign.')

b.W('5.12',HS,'medium',3,'Use the enthalpies of formation to find Δ_rH for this reaction:\nN2O4(g) + 3CO(g) → N2O(g) + 3CO2(g)\nCO(g): –110 kJ mol^-1\nCO2(g): –393 kJ mol^-1\nN2O(g): 81 kJ mol^-1\nN2O4(g): 9.7 kJ mol^-1',
'''Δ_rH = sum of Δ_fH of products – sum of Δ_fH of reactants
Products: 81 + 3 × (–393) = 81 – 1179 = –1098 kJ
Reactants: 9.7 + 3 × (–110) = 9.7 – 330 = –320.3 kJ
Δ_rH = –1098 – (–320.3)
Δ_rH = –777.7 kJ mol^-1 (about –778 kJ mol^-1)''',
['products – reactants / sum of Δ_fH of products – sum of Δ_fH of reactants','–1098 kJ / –1098','–320.3 kJ / –320.3','–777.7 kJ mol^-1 / –778 kJ mol^-1 / –777.7 kJ'],
'Multiply each value by its coefficient, and keep the signs when you subtract a negative sum.')

b.W('5.13',HS,'easy',2,'N2(g) + 3H2(g) → 2NH3(g); Δ_rH° = –92.4 kJ mol^-1\nFrom this, find the standard enthalpy of formation of ammonia gas.',
'''Enthalpy of formation is for making 1 mol of NH3 from its elements:
½ N2(g) + 3/2 H2(g) → NH3(g)
The given equation makes 2 mol of NH3, so divide by 2.
Δ_fH° = –92.4 ÷ 2
Δ_fH° = –46.2 kJ mol^-1''',
['1 mol of NH3 / one mole of NH3','divide by 2 / half','–46.2 kJ mol^-1 / –46.2 kJ'],
'An enthalpy of formation always refers to exactly 1 mol of the product. Check the coefficient before you use Δ_rH°.')

b.W('5.14',HS,'medium',3,'Three standard enthalpy changes are given:\n(1) CH3OH(l) + 3/2 O2(g) → CO2(g) + 2H2O(l); ΔH° = –726 kJ mol^-1\n(2) C(graphite) + O2(g) → CO2(g); ΔH° = –393 kJ mol^-1\n(3) H2(g) + ½ O2(g) → H2O(l); ΔH° = –286 kJ mol^-1\nUse them to find Δ_fH° of liquid methanol.',
'''Needed equation: C(graphite) + 2H2(g) + ½ O2(g) → CH3OH(l)
This equals equation (2) + 2 × equation (3) – equation (1).
Check O2: 1 + 2 × ½ – 3/2 = ½. CO2 and H2O cancel.
Δ_fH° = –393 + 2 × (–286) – (–726)
Δ_fH° = –393 – 572 + 726
Δ_fH° = –239 kJ mol^-1''',
['C(graphite) + 2H2(g) + ½ O2(g) → CH3OH(l) / needed equation','equation (2) + 2 × equation (3) – equation (1) / Hess','–572','–239 kJ mol^-1 / –239 kJ'],
'When an equation is reversed, the sign of its ΔH changes. When it is multiplied by 2, its ΔH is also multiplied by 2.')

b.W('5.15',BL,'hard',4,'Find ΔH° for CCl4(g) → C(g) + 4Cl(g), and from it the mean C–Cl bond enthalpy in CCl4(g).\nΔ_vapH° of CCl4 = 30.5 kJ mol^-1\nΔ_fH° of CCl4(l) = –135.5 kJ mol^-1\nEnthalpy of atomisation of carbon, C(s) → C(g) = 715.0 kJ mol^-1\nEnthalpy of atomisation of chlorine, Cl2(g) → 2Cl(g) = 242 kJ mol^-1',
'''First find Δ_fH° of CCl4 as a gas:
Δ_fH°(CCl4, g) = Δ_fH°(CCl4, l) + Δ_vapH° = –135.5 + 30.5 = –105.0 kJ mol^-1
Enthalpy of the separate atoms, measured from the elements:
C(g): 715.0 kJ
4Cl(g) comes from 2Cl2(g): 2 × 242 = 484 kJ
Total for the atoms = 715.0 + 484 = 1199 kJ
ΔH° = atoms – CCl4(g) = 1199 – (–105.0) = 1304 kJ mol^-1
This breaks four C–Cl bonds.
Mean C–Cl bond enthalpy = 1304 ÷ 4 = 326 kJ mol^-1''',
['–105.0 kJ mol^-1 / –105 kJ mol^-1 / –105','484 kJ / 484','1304 kJ mol^-1 / 1304 kJ','four C–Cl bonds / 1304 ÷ 4','326 kJ mol^-1 / 326 kJ'],
'The given Δ_fH° is for liquid CCl4, but bond enthalpy needs the gas, so Δ_vapH° must be included. The value 242 kJ is for one Cl2 molecule, which gives two Cl atoms.')

b.W('5.16',EN,'easy',2,'An isolated system has ΔU = 0. What can you say about ΔS for a change inside it?',
'''An isolated system exchanges neither energy nor matter with its surroundings. So q = 0, w = 0 and ΔU = 0.
Its energy cannot change, so energy cannot be what drives a change. Entropy decides.
For any spontaneous (irreversible) change in an isolated system the entropy increases: ΔS > 0.
Entropy rises until it is at its maximum. The system is then at equilibrium and ΔS = 0.''',
['ΔS > 0 / entropy increases','spontaneous','equilibrium','ΔS = 0'],
'ΔU = 0 does not mean ΔS = 0. Two gases mixing in an insulated, closed box is a good example: the energy is the same but the disorder is greater.')

b.W('5.17',GB,'easy',2,'For 2A + B → C, ΔH = 400 kJ mol^-1 and ΔS = 0.2 kJ K^-1 mol^-1 at 298 K. Suppose these values do not change with temperature. Above what temperature is the reaction spontaneous?',
'''ΔG = ΔH – TΔS
At the turning point (equilibrium) ΔG = 0, so T = ΔH ÷ ΔS
T = 400 kJ mol^-1 ÷ 0.2 kJ K^-1 mol^-1 = 2000 K
For a spontaneous reaction ΔG must be negative, so TΔS must be greater than ΔH.
The reaction is spontaneous above 2000 K (T > 2000 K).''',
['ΔG = ΔH – TΔS','ΔG = 0 / T = ΔH ÷ ΔS','2000 K','above 2000 K / T > 2000 K'],
'At exactly 2000 K the reaction is at equilibrium. When ΔH and ΔS are both positive, a high temperature is needed.')

b.W('5.18',EN,'easy',2,'Two chlorine atoms join: 2Cl(g) → Cl2(g). Give the signs of ΔH and ΔS, with reasons.',
'''ΔH is negative. A Cl–Cl bond is formed, and energy is released when a bond forms.
ΔS is negative. 2 mol of gas atoms become 1 mol of gas molecules, so there are fewer free particles and less disorder.''',
['ΔH is negative / ΔH < 0','energy is released / bond is formed / exothermic','ΔS is negative / ΔS < 0','fewer free particles / less disorder / less randomness'],
'Forming a bond always releases energy. Joining free particles together always lowers their disorder.')

b.W('5.19',GB,'hard',4,'2A(g) + B(g) → 2D(g)\nAt 298 K, ΔU° = –10.5 kJ and ΔS° = –44.1 J K^-1. Calculate ΔG° and say whether the reaction can be spontaneous. (R = 8.314 J K^-1 mol^-1)',
'''Step 1: find ΔH° from ΔU°.
Δn_g = 2 – (2 + 1) = –1
Δn_g RT = –1 × 8.314 × 298 = –2478 J = –2.478 kJ
ΔH° = ΔU° + Δn_g RT = –10.5 – 2.478 = –12.978 kJ
Step 2: find ΔG°.
TΔS° = 298 × (–44.1) = –13142 J = –13.142 kJ
ΔG° = ΔH° – TΔS° = –12.978 – (–13.142)
ΔG° = +0.164 kJ
ΔG° is positive, so the reaction is not spontaneous under standard conditions at 298 K.''',
['Δn_g = 2 – (2 + 1) = –1 / Δn_g = –1','–12.978 kJ / –12.98 kJ','–13.142 kJ / –13.14 kJ','ΔG° = ΔH° – TΔS°','+0.164 kJ / 0.164 kJ / 0.16 kJ','not spontaneous / non-spontaneous'],
'You are given ΔU°, not ΔH°, so convert it first. Using ΔU° directly gives a wrong ΔG°. Also keep ΔS° and ΔH° in the same energy unit.')

b.W('5.20',GB,'easy',2,'A reaction has an equilibrium constant of 10 at 300 K. Calculate ΔG°. (R = 8.314 J K^-1 mol^-1)',
'''ΔG° = –2.303 RT log K
log 10 = 1
ΔG° = –2.303 × 8.314 × 300 × 1 = –5744 J mol^-1
ΔG° = –5.744 kJ mol^-1''',
['–2.303 RT log K','log 10 = 1','–5744 J mol^-1 / –5.744 kJ mol^-1 / –5.74 kJ mol^-1'],
'K greater than 1 gives a negative ΔG°. At 300 K each factor of 10 in K changes ΔG° by about 5.7 kJ mol^-1.')

b.W('5.21',HS,'medium',3,'Use these data to discuss the thermodynamic stability of NO(g):\n½ N2(g) + ½ O2(g) → NO(g); Δ_rH° = 90 kJ mol^-1\nNO(g) + ½ O2(g) → NO2(g); Δ_rH° = –74 kJ mol^-1',
'''First reaction: Δ_rH° is positive, so heat is absorbed when NO forms.
NO has 90 kJ mol^-1 more enthalpy than N2 and O2. So NO(g) is unstable compared with its elements.
Second reaction: Δ_rH° is negative, so heat is released when NO changes into NO2.
NO2 has less enthalpy than NO + ½ O2. So NO2(g) is more stable, and NO tends to change into NO2 in the presence of oxygen.
Conclusion: NO(g) is thermodynamically unstable and is easily oxidised to NO2(g).''',
['heat is absorbed / endothermic / positive','NO(g) is unstable / NO is unstable','heat is released / exothermic / negative','NO2(g) is more stable / NO2 is more stable / oxidised to NO2'],
'Lower enthalpy usually means greater stability. "Unstable" here is about energy: NO can still be stored because its breakdown to N2 and O2 is very slow.')

b.W('5.22',EN,'medium',3,'1.00 mol of H2O(l) is formed from its elements under standard conditions at 298 K. Δ_fH° = –286 kJ mol^-1. By how much does the entropy of the surroundings change?',
'''The reaction gives out 286 kJ of heat, and the surroundings take it in.
q_surr = –Δ_fH° = +286 kJ = 286000 J (for 1.00 mol)
ΔS_surr = q_surr ÷ T
ΔS_surr = 286000 J ÷ 298 K
ΔS_surr = +960 J K^-1 (959.7 J K^-1)''',
['q_surr = –Δ_fH° = +286 kJ / +286 kJ / 286000 J','ΔS_surr = q_surr ÷ T / q_surr ÷ T','+960 J K^-1 / 960 J K^-1 / 959.7 J K^-1 / 959.73 J K^-1'],
'Heat lost by the system is heat gained by the surroundings, so the sign changes. Change kJ to J, because entropy is given in J K^-1.')
