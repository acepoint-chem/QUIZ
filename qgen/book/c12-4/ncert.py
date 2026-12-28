import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-4','ncert')
AA,BB,CC,DD,EE,FF,GG,HH=range(8)
S=dict(g='solved'); T=dict(g='intext')

# ---------- Solved examples ----------
b.W('4.1',AA,'easy',2,'Scandium (Z = 21) is counted as a transition element, but zinc (Z = 30) is not. Justify this with the help of their electronic configurations.',
'''A transition element has a partly filled d subshell, either in its atom or in one of its common ions.
Sc: [Ar] 3d^1 4s^2. The 3d subshell has only one electron, so it is incompletely filled in the atom. Sc is a transition element.
Zn: [Ar] 3d^10 4s^2. The 3d subshell is full.
Zn^2+: [Ar] 3d^10. Zinc loses only its 4s electrons, so 3d stays full in the ion too.
Zinc has no partly filled d subshell in either form, so it is not a transition element.''',
['partly filled / incompletely filled / incomplete','3d^1 4s^2 / 3d^1','3d^10 4s^2 / 3d^10','Zn^2+ / ion'],
'Check both the atom and its common ion. Sc^3+ is 3d^0, but the scandium atom itself has a partly filled 3d subshell, and that is enough.',**S)

b.W('4.2',BB,'easy',2,'Transition metals need a lot of energy to be broken up into separate gaseous atoms. Give the reason for their high enthalpies of atomisation.',
'''Atoms of transition metals have many unpaired electrons.
Both the (n – 1)d and the ns electrons take part in metallic bonding.
So the attraction between neighbouring atoms is strong, and strong metallic bonds are formed.
More energy is needed to separate the atoms, so the enthalpy of atomisation is high.''',
['unpaired electrons','(n – 1)d and the ns electrons / d electrons / d and s electrons','strong metallic bonds / strong bonding / metallic bonding'],
'More unpaired d electrons usually mean stronger metallic bonds. This is why the values are highest near the middle of a series.',**S)

b.W('4.3',CC,'easy',1,'Which transition element of the 3d series has only one oxidation state in its compounds? State it and give the reason.',
'''The element is scandium, Sc (Z = 21).
Its configuration is [Ar] 3d^1 4s^2.
It loses all three outer electrons to reach the stable noble gas configuration of argon.
So it shows only the +3 oxidation state.''',
['scandium / Sc','noble gas configuration / argon / [Ar]','+3'],
'Zinc also shows only one state (+2), but zinc is not a transition element.',**S)

b.W('4.4',CC,'medium',2,'Both Cr^2+ and Mn^3+ have the 3d^4 configuration. In water, Cr^2+ acts as a reducing agent while Mn^3+ acts as an oxidising agent. Explain the difference.',
'''Cr^2+ (3d^4) loses one electron and becomes Cr^3+ (3d^3).
In water, 3d^3 has a half-filled t_2g level (t_2g^3), which is very stable. So Cr^2+ gives away an electron easily: it is reducing.
Mn^3+ (3d^4) gains one electron and becomes Mn^2+ (3d^5).
3d^5 is a half-filled d subshell, which is extra stable. So Mn^3+ takes an electron easily: it is oxidising.''',
['Cr^3+ / 3d^3','half-filled t_2g / t_2g^3 / t2g','Mn^2+ / 3d^5','half-filled d subshell / half-filled / half filled'],
'Compare the products, not the starting ions. Each ion moves towards the more stable configuration that it can reach.',**S)

b.W('4.5',CC,'medium',2,'The oxidising power of these ions in acid solution rises in the order VO2^+ < Cr2O7^2- < MnO4^-.\nE° values:\nVO2^+/VO^2+: +1.00 V\nCr2O7^2-/Cr^3+: +1.33 V\nMnO4^-/Mn^2+: +1.52 V\nWhat is the reason for this order?',
'''An oxidising agent is itself reduced to a species of lower oxidation state.
The more stable this lower species is, the more easily the ion is reduced.
The products of reduction are VO^2+, Cr^3+ and Mn^2+.
The stability of the lower species increases in the order V < Cr < Mn. Mn^2+ is especially stable because it is 3d^5 (half-filled).
E° also rises from +1.00 V to +1.52 V, so the oxidising power increases from VO2^+ to MnO4^-.''',
['reduced','lower species / lower oxidation state','stability / more stable','Mn^2+ / 3d^5'],
'Oxidising power depends on how stable the reduced product is. A more positive E° means a stronger oxidising agent.',**S)

b.W('4.6',CC,'hard',3,'The M^2+/M electrode potentials of the first transition series do not change smoothly. Use the data to explain why.\nEach row gives: E° in V | enthalpy of atomisation | sum of first and second ionisation enthalpies | enthalpy of hydration of M^2+ (last three in kJ mol^-1)\nV: –1.18 | 515 | 2064 | –1895\nCr: –0.90 | 398 | 2245 | –1925\nMn: –1.18 | 279 | 2226 | –1862\nFe: –0.44 | 418 | 2323 | –1998\nCo: –0.28 | 427 | 2402 | –2079\nNi: –0.25 | 431 | 2488 | –2121\nCu: +0.34 | 339 | 2703 | –2121',
'''The change M(s) → M^2+(aq) + 2e^- takes place in three steps: atomisation, ionisation (first + second) and hydration.
Total enthalpy change = enthalpy of atomisation + sum of ionisation enthalpies + enthalpy of hydration
V: 515 + 2064 – 1895 = 684 kJ mol^-1
Cr: 398 + 2245 – 1925 = 718 kJ mol^-1
Mn: 279 + 2226 – 1862 = 643 kJ mol^-1
Fe: 418 + 2323 – 1998 = 743 kJ mol^-1
Co: 427 + 2402 – 2079 = 750 kJ mol^-1
Ni: 431 + 2488 – 2121 = 798 kJ mol^-1
Cu: 339 + 2703 – 2121 = 921 kJ mol^-1
A smaller total means M^2+ forms more easily, so E° is more negative.
The ionisation enthalpies and the atomisation (sublimation) enthalpies vary irregularly along the series, so the total and E° are also irregular.
Mn has a very low atomisation enthalpy and V has a low ionisation enthalpy sum, so both have very negative E°. Cu has the highest total, so its E° is positive.''',
['ionisation enthalpies / ionization enthalpies / ionisation enthalpy','atomisation / sublimation','hydration','irregular / irregularly / not regular'],
'E° depends on the sum of three enthalpy terms, not on one term. For vanadium the low ionisation enthalpy matters; its atomisation enthalpy is in fact high.',**S)

b.W('4.7',CC,'medium',2,'Compare the data given below and explain why E° of the Mn^3+/Mn^2+ couple is far more positive than that of the other two couples.\nE° (M^3+/M^2+): Cr –0.41 V, Mn +1.57 V, Fe +0.77 V\nThird ionisation enthalpy (kJ mol^-1): Cr 2990, Mn 3260, Fe 2962',
'''The third ionisation enthalpy is the energy for M^2+ → M^3+ + e^-.
Mn has the largest value, 3260 kJ mol^-1, because the change is 3d^5 → 3d^4. The stable half-filled subshell is broken.
For Fe the change is 3d^6 → 3d^5, and for Cr it is 3d^4 → 3d^3. Both give stable configurations, so less energy is needed.
So Mn^3+ is unstable compared with Mn^2+ and takes back an electron readily. This makes E° (Mn^3+/Mn^2+) highly positive.
It also explains why the +3 state is not important for Mn.''',
['third ionisation enthalpy / third ionisation energy / third ionization enthalpy','3d^5 → 3d^4 / d^5 to d^4','half-filled / half filled','3d^6 → 3d^5 / d^6 to d^5'],
'A large positive E° for M^3+/M^2+ means that M^3+ is a strong oxidising agent and M^2+ is the stable ion.',**S)

b.W('4.8',DD,'easy',2,'An element of atomic number 25 forms a divalent ion in water. Find the spin-only magnetic moment of this ion.',
'''Z = 25 is manganese: [Ar] 3d^5 4s^2
The M^2+ ion loses the two 4s electrons: [Ar] 3d^5
Number of unpaired electrons, n = 5
Spin-only formula: μ = √[n(n + 2)] BM
μ = √[5(5 + 2)] = √35
μ = 5.92 BM''',
['3d^5','n = 5 / 5 unpaired electrons / five unpaired electrons','√[n(n + 2)] / √35 / n(n + 2)','5.92 BM / 5.92'],
'The 4s electrons are removed before the 3d electrons. BM is the Bohr magneton, the unit of magnetic moment.',**S)

b.W('4.9',CC,'easy',2,'Define disproportionation in terms of oxidation states and support your definition with one reaction of a manganese species.',
'''In disproportionation, an element in one oxidation state changes into two species, one with a higher and one with a lower oxidation state.
The same element is both oxidised and reduced. It happens when the starting state is less stable than the other two.
Example: manganate ion, Mn(VI), in acidic solution
3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O
Mn(VI) → Mn(VII) in MnO4^- (oxidation)
Mn(VI) → Mn(IV) in MnO2 (reduction)''',
['higher','lower','oxidised and reduced / oxidation and reduction','3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O / 2MnO4^- + MnO2'],
'One element must go both up and down in oxidation state. Here 2 Mn atoms go up by 1 each and 1 Mn atom goes down by 2.',**S)

b.W('4.10',GG,'easy',1,'Give one lanthanoid that is well known for showing the +4 oxidation state, and explain why this state is possible.',
'''The element is cerium, Ce (Z = 58).
Its configuration is [Xe] 4f^1 5d^1 6s^2.
By losing four electrons it forms Ce^4+, which has the stable noble gas configuration [Xe] (4f^0).''',
['cerium / Ce','Ce^4+ / four electrons','noble gas configuration / 4f^0 / [Xe]'],
'Ce^4+ is stable enough to exist in solution, but it is a strong oxidising agent because it changes easily to Ce^3+, the common state.',**S)

# ---------- Intext ----------
b.W('4.1',AA,'easy',2,'The silver atom has a full 4d subshell (4d^10 5s^1). Why is silver still placed among the transition elements?',
'''An element is also a transition element if one of its common ions has a partly filled d subshell.
Silver can show the +2 oxidation state as well as +1.
Ag^2+ has the configuration [Kr] 4d^9, which is an incompletely filled d subshell.
So silver (Z = 47) is a transition element.''',
['+2 oxidation state / +2','4d^9','incompletely filled / partly filled / incomplete'],
'The definition covers both the atom and its ions. Compare zinc, whose only ion, Zn^2+, is still d^10.',**T)

b.W('4.2',BB,'easy',2,'Of all the metals from Sc (Z = 21) to Zn (Z = 30), zinc has the lowest enthalpy of atomisation, 126 kJ mol^-1. Account for this.',
'''Zinc has the configuration [Ar] 3d^10 4s^2.
All its 3d electrons are paired, so they do not take part in metallic bonding. Only the 4s electrons are used.
In the other metals of the series, 3d electrons also take part in the bonding.
So the metallic bonds in zinc are the weakest and its atoms are separated most easily.''',
['3d^10','paired / no unpaired electrons','metallic bonding / metallic bonds','weakest / weak'],
'No unpaired d electrons means weak metallic bonding. This is also why Zn, Cd and Hg have low melting points.',**T)

b.W('4.3',CC,'easy',2,'Name the 3d transition metal that shows the greatest number of oxidation states. What feature of its atom makes this possible?',
'''The metal is manganese, Mn (Z = 25).
Its configuration is [Ar] 3d^5 4s^2. It has the maximum number of unpaired electrons in its 3d subshell (five), and two 4s electrons.
The 3d and 4s electrons have similar energies, so any number from 2 to 7 of them can take part in bonding.
So Mn shows all the states from +2 to +7.''',
['manganese / Mn','3d^5 4s^2 / 3d^5','unpaired electrons','+2 to +7'],
'The number of oxidation states is greatest near the middle of the series, where there are many unpaired electrons to share.',**T)

b.W('4.4',CC,'medium',3,'Copper is the only 3d metal with a positive E° (M^2+/M), +0.34 V. Compare it with zinc (–0.76 V) by using these enthalpies in kJ mol^-1 and suggest the reason.\nCu: atomisation 339, first ionisation 745, second ionisation 1958, hydration of M^2+ –2121\nZn: atomisation 130, first ionisation 906, second ionisation 1734, hydration of M^2+ –2059',
'''The change M(s) → M^2+(aq) needs energy for atomisation and ionisation. Hydration gives energy back.
Cu: energy needed = 339 + 745 + 1958 = 3042 kJ mol^-1
Net change = 3042 – 2121 = 921 kJ mol^-1
Zn: energy needed = 130 + 906 + 1734 = 2770 kJ mol^-1
Net change = 2770 – 2059 = 711 kJ mol^-1
For copper, the high enthalpy of atomisation and high ionisation enthalpy (mainly the second) are not balanced by the hydration enthalpy.
So Cu does not change easily into Cu^2+(aq), and its E° is positive.''',
['atomisation','ionisation enthalpy / ionisation / ionization enthalpy','hydration enthalpy / hydration','not balanced / not compensated / 921'],
'The second electron of copper comes from the stable 3d^10 subshell of Cu^+, so the second ionisation enthalpy is very high. This is why copper does not liberate H2 from dilute acids.',**T)

b.W('4.5',BB,'medium',3,'The first and second ionisation enthalpies (kJ mol^-1) of the 3d metals do not rise smoothly:\nSc: 631, 1235\nTi: 656, 1309\nV: 650, 1414\nCr: 653, 1592\nMn: 717, 1509\nFe: 762, 1561\nCo: 758, 1644\nNi: 736, 1752\nCu: 745, 1958\nZn: 906, 1734\nHow is this irregularity explained?',
'''The general rise is due to the increasing nuclear charge.
The irregular values come from the different stabilities of the 3d configurations. d^0, d^5 and d^10 are extra stable.
Removing an electron from a stable configuration needs more energy. Reaching a stable configuration needs less energy.
Cr: the second electron leaves Cr^+ (3d^5), so the value is high (1592).
Cu: the second electron leaves Cu^+ (3d^10), so the value is very high (1958).
Mn and Zn: the second electron is a 4s electron, and stable Mn^2+ (3d^5) and Zn^2+ (3d^10) are formed. So their values (1509 and 1734) are lower than those of Cr and Cu.
The first ionisation enthalpy of Zn is high (906) because an electron leaves the stable 3d^10 4s^2 configuration.''',
['stability / stabilities / stable','d^0, d^5 and d^10 / d^5 and d^10 / half-filled and completely filled','Cr^+ / 3d^5','Cu^+ / 3d^10'],
'Write the configuration of the ion before and after the electron is lost. A jump shows that a d^5 or d^10 set is broken.',**T)

b.W('4.6',CC,'easy',2,'A transition metal usually reaches its highest oxidation state only when it is combined with oxygen or fluorine. Why?',
'''Oxygen and fluorine have very small atoms and very high electronegativity.
So they are strong enough oxidising agents to take the metal to its highest oxidation state.
Fluorine forms strong bonds and gives high lattice energy, for example in CoF3 and VF5.
Oxygen can also form multiple bonds with the metal, for example in Mn2O7, where Mn is +7.''',
['small / small size','electronegativity / electronegative','oxidising agents / oxidise','multiple bonds / multiple bond / double bonds'],
'Oxygen can do better than fluorine here: the highest fluoride of Mn is MnF4 (+4), but the highest oxide is Mn2O7 (+7).',**T)

b.W('4.7',CC,'medium',2,'Decide which ion is the stronger reducing agent in water, Cr^2+ or Fe^2+, and give the reason.\nE°: Cr^3+/Cr^2+ = –0.41 V, Fe^3+/Fe^2+ = +0.77 V',
'''Cr^2+ is the stronger reducing agent.
Cr^2+ (3d^4) → Cr^3+ (3d^3): in water, 3d^3 has a stable half-filled t_2g level (t_2g^3).
Fe^2+ (3d^6) → Fe^3+ (3d^5): 3d^5 is also stable, but in water the gain is smaller than for t_2g^3.
The E° values agree. The value for Cr^3+/Cr^2+ is negative, so Cr^2+ loses an electron easily. The value for Fe^3+/Fe^2+ is positive, so Fe^2+ holds its electron more firmly.''',
['Cr^2+','3d^3 / d^4 to d^3','half-filled t_2g / t_2g^3 / t2g','3d^5 / d^6 to d^5'],
'A more negative E° (M^3+/M^2+) means that M^2+ is a stronger reducing agent. In water, compare the t_2g filling and not only the full d subshell.',**T)

b.W('4.8',DD,'easy',2,'The metal ion M^2+ in an aqueous solution comes from the element with Z = 27. What is its spin-only magnetic moment?',
'''Z = 27 is cobalt: [Ar] 3d^7 4s^2
Co^2+: [Ar] 3d^7
Seven electrons in five d orbitals give two pairs and three single electrons, so n = 3.
μ = √[n(n + 2)] = √[3(3 + 2)] = √15
μ = 3.87 BM''',
['3d^7','n = 3 / three unpaired electrons / 3 unpaired electrons','√15 / √[n(n + 2)] / n(n + 2)','3.87 BM / 3.87'],
'Real Co^2+ salts show a larger value (4.4 to 5.2 BM) because the orbital motion of the electrons also adds a little. The spin-only formula ignores it.',**T)

b.W('4.9',CC,'medium',2,'Why can Cu^+ ions not survive in water? Support your answer with an equation and the E° of the reaction.\nE°: Cu^+/Cu = +0.52 V, Cu^2+/Cu^+ = +0.16 V',
'''Cu^+ disproportionates in water:
2Cu^+(aq) → Cu^2+(aq) + Cu(s)
One Cu^+ is reduced to Cu and the other is oxidised to Cu^2+.
E° = 0.52 – 0.16 = +0.36 V
E° is positive, so the reaction takes place on its own.
The reason is that Cu^2+(aq) has a much more negative hydration enthalpy than Cu^+(aq). This more than makes up for the second ionisation enthalpy of copper.''',
['disproportionates / disproportionation','2Cu^+(aq) → Cu^2+(aq) + Cu(s) / 2Cu^+ → Cu^2+ + Cu','+0.36 V / positive','hydration enthalpy / hydration'],
'Cu^+ is 3d^10, yet Cu^2+ (3d^9) is more stable in water. The small, doubly charged ion is hydrated much more strongly.',**T)

b.W('4.10',HH,'medium',2,'Going from one element to the next, the size falls more in the actinoid series than in the lanthanoid series. Give the reason.',
'''In the actinoids the new electrons enter 5f orbitals. In the lanthanoids they enter 4f orbitals.
5f electrons shield one another from the nuclear charge even more poorly than 4f electrons do.
So at each step the effective nuclear charge on the outer electrons rises more in the actinoids.
The outer electrons are pulled in more strongly, and the contraction from element to element is greater.''',
['5f','4f','poor shielding / shield poorly / poorly','effective nuclear charge / nuclear charge'],
'Both contractions have the same cause, poor shielding by f electrons. The effect is only stronger for 5f, because 5f orbitals are more spread out.',**T)

# ---------- Exercises ----------
b.W('4.1',AA,'medium',4,'Give the electronic configuration of each ion:\n(i) Cr^3+ (Z = 24)\n(ii) Pm^3+ (Z = 61)\n(iii) Cu^+ (Z = 29)\n(iv) Ce^4+ (Z = 58)\n(v) Co^2+ (Z = 27)\n(vi) Lu^2+ (Z = 71)\n(vii) Mn^2+ (Z = 25)\n(viii) Th^4+ (Z = 90)',
'''Write the atom first. Then remove the outer s electrons, and after that the d or f electrons.
(i) Cr: [Ar] 3d^5 4s^1, so Cr^3+: [Ar] 3d^3
(ii) Pm: [Xe] 4f^5 6s^2, so Pm^3+: [Xe] 4f^4
(iii) Cu: [Ar] 3d^10 4s^1, so Cu^+: [Ar] 3d^10
(iv) Ce: [Xe] 4f^1 5d^1 6s^2, so Ce^4+: [Xe]
(v) Co: [Ar] 3d^7 4s^2, so Co^2+: [Ar] 3d^7
(vi) Lu: [Xe] 4f^14 5d^1 6s^2, so Lu^2+: [Xe] 4f^14 5d^1
(vii) Mn: [Ar] 3d^5 4s^2, so Mn^2+: [Ar] 3d^5
(viii) Th: [Rn] 6d^2 7s^2, so Th^4+: [Rn]''',
['[Ar] 3d^3','[Xe] 4f^4','[Ar] 3d^10','[Ar] 3d^7','[Xe] 4f^14 5d^1','[Ar] 3d^5'],
'Electrons leave the shell with the highest n first. So 4s goes before 3d, and 6s goes before 4f.')

b.W('4.2',CC,'easy',2,'Fe^2+ compounds are oxidised to the +3 state quite easily, but Mn^2+ compounds resist this change. Explain with configurations.',
'''Mn^2+ is [Ar] 3d^5. This half-filled subshell is extra stable.
Oxidation to Mn^3+ (3d^4) would break this stable arrangement, so it is difficult.
Fe^2+ is [Ar] 3d^6. By losing one electron it becomes Fe^3+ (3d^5), which is half-filled and stable. So its oxidation is easy.
Hence Mn^2+ compounds are more stable towards oxidation than Fe^2+ compounds.''',
['3d^5','half-filled / half filled','3d^4 / Mn^3+','3d^6'],
'E° supports this: +1.57 V for Mn^3+/Mn^2+ and only +0.77 V for Fe^3+/Fe^2+.')

b.W('4.3',CC,'medium',3,'From Sc to Mn, the +2 state is harder and harder to oxidise to +3. Use the third ionisation enthalpies (kJ mol^-1) to explain this trend.\nSc 2393, Ti 2657, V 2833, Cr 2990, Mn 3260',
'''The M^2+ ions are formed by loss of the two 4s electrons (one 4s and one 3d for Cr).
Their configurations are Sc^2+ 3d^1, Ti^2+ 3d^2, V^2+ 3d^3, Cr^2+ 3d^4 and Mn^2+ 3d^5.
To go to +3, a 3d electron must be removed. The nuclear charge increases along the series and the 3d electrons shield each other poorly, so they are held more tightly.
This is seen in the third ionisation enthalpy, which rises from 2393 to 3260 kJ mol^-1.
Also, the 3d orbitals fill one by one and reach the half-filled 3d^5 arrangement at Mn^2+.
So the +2 state becomes steadily more stable and is most stable at Mn^2+.''',
['3d electron / 3d electrons','nuclear charge','third ionisation enthalpy / third ionization enthalpy','half-filled / 3d^5','Mn^2+'],
'Stable +2 state means that the third electron is hard to remove. In water, Cr^2+ is still easily oxidised, because t_2g^3 of Cr^3+ is very stable there.')

b.W('4.4',CC,'medium',3,'How far can electronic configuration explain which oxidation states of the 3d metals are stable? Give suitable examples.',
'''Configuration explains many, but not all, of the stable oxidation states.
Empty, half-filled and completely filled d subshells (d^0, d^5, d^10) are extra stable.
d^0: Sc^3+ and Ti^4+ are the stable states of Sc and Ti.
d^5: Mn^2+ is very stable, and Fe^3+ is more stable than Fe^2+ towards oxidation.
d^10: Zn shows only the +2 state, Zn^2+.
From Ti to Mn, the highest state equals the total number of 3d and 4s electrons, for example +7 in MnO4^- (5 + 2).
But other factors are also important: ionisation, lattice and hydration enthalpies.
Example: Cu^+ is 3d^10, yet in water Cu^2+ (3d^9) is more stable because its hydration enthalpy is much more negative.''',
['d^0, d^5, d^10 / half-filled and completely filled','Sc^3+ / Ti^4+','Mn^2+ / Fe^3+','Zn^2+','hydration enthalpy / hydration / lattice'],
'Configuration is a good first guide. The case of Cu^+ and Cu^2+ in water shows its limit.')

b.W('4.5',CC,'medium',3,'The atoms of some 3d transition elements have these d configurations in the ground state: 3d^3, 3d^5, 3d^8 and 3d^4. Identify the element in each case and give its stable oxidation states.',
'''3d^3 4s^2 is vanadium. States: +2, +3, +4 and +5. The +5 state uses all five outer electrons.
3d^5 4s^1 is chromium. Stable states: +3 and +6 (+4 is also known).
3d^5 4s^2 is manganese. Stable states: +2, +4 and +7 (+6 is also known).
3d^8 4s^2 is nickel. Stable state: +2 (+3 is found in some complexes).
3d^4: no atom has this configuration in its ground state. The expected 3d^4 4s^2 of chromium changes to 3d^5 4s^1, because the half-filled 3d subshell is more stable.''',
['vanadium / V','chromium / Cr','manganese / Mn','nickel / Ni','no atom / no element / does not exist / 3d^5 4s^1'],
'Two elements have 3d^5: Cr (4s^1) and Mn (4s^2). The highest state of each is found by adding its 3d and 4s electrons.')

b.W('4.6',CC,'easy',2,'In some oxoanions of the 3d metals, the oxidation number of the metal is the same as its group number. List these anions and show the oxidation number in each.',
'''Vanadate, VO3^-: x + 3(–2) = –1, so x = +5. V is in group 5.
Chromate, CrO4^2-: x + 4(–2) = –2, so x = +6. Cr is in group 6.
Dichromate, Cr2O7^2-: 2x + 7(–2) = –2, so x = +6. Cr is in group 6.
Permanganate, MnO4^-: x + 4(–2) = –1, so x = +7. Mn is in group 7.''',
['VO3^- / vanadate','CrO4^2- / chromate','Cr2O7^2- / dichromate','MnO4^- / permanganate'],
'Group number = number of 3d + 4s electrons for these metals. Beyond Mn, no common oxoanion has this property: in FeO4^2-, Fe is only +6, not +8.')

b.W('4.7',GG,'medium',5,'Explain the term lanthanoid contraction and its cause. Then describe the effects that it has on the properties of elements.',
'''Meaning: the atomic and ionic radii decrease steadily from lanthanum to lutetium as the atomic number increases. This is the lanthanoid contraction.
Cause: each new electron enters a 4f orbital, and 4f electrons shield one another poorly from the nucleus. So the effective nuclear charge on the outer electrons rises, and the size decreases.
Effects:
1. The 4d and 5d elements of the same group have almost the same radii, for example Zr 160 pm and Hf 159 pm.
2. Such pairs have very similar chemical properties. They occur together in nature and are difficult to separate.
3. The lanthanoids themselves have close ionic sizes and similar properties, so it is hard to separate them from each other.
4. The basic strength of the hydroxides decreases from La(OH)3 to Lu(OH)3. The smaller M^3+ ion makes the M–OH bond more covalent.
5. The 5d elements are very dense, because their mass is much higher but their size is not.''',
['radii decrease / decrease steadily / decrease in atomic and ionic radii','4f','shield one another poorly / poor shielding / poorly','Zr 160 pm and Hf 159 pm / Zr and Hf','difficult to separate / hard to separate','basic strength / basic character'],
'Contraction from one lanthanoid to the next is small. The total over 14 elements is large enough to cancel the usual increase in size from 4d to 5d.')

b.W('4.8',AA,'medium',4,'Answer these questions on transition elements.\n(i) Why were they given this name?\n(ii) What are their main characteristics?\n(iii) Which d-block elements are usually not counted among them?',
'''(i) They lie between the s-block and the p-block in the periodic table, and their properties are in between (transitional) those of the reactive s-block metals and the p-block elements.
A transition element has an incompletely filled d subshell in its atom or in one of its common ions.
(ii) Main characteristics:
They are hard metals with high melting points, high tensile strength and good conductivity.
They show variable oxidation states.
Many of their ions are paramagnetic and coloured.
They form many complexes, interstitial compounds and alloys.
The metals and their compounds act as catalysts.
(iii) Zn, Cd and Hg (group 12) are not regarded as transition elements. Their d subshell is full (d^10) in the atom and in the common ion, M^2+.''',
['between the s-block and the p-block / between s and p block','incompletely filled d / partly filled d / incomplete d','variable oxidation states','coloured / paramagnetic','Zn, Cd and Hg / zinc, cadmium and mercury'],
'All transition elements of groups 3 to 11 are d-block elements, but the group 12 metals of the d-block are not transition elements.')

b.W('4.9',AA,'easy',2,'Compare the general outer electronic configuration of transition elements with that of non-transition (s- and p-block) elements.',
'''Transition elements: the last electron enters the d subshell of the shell before the outermost one, (n – 1)d.
General configuration: (n – 1)d with 1 to 10 electrons, and ns with 1 or 2 electrons (palladium, 4d^10 5s^0, is an exception).
Both the ns and the (n – 1)d electrons can take part in bonding.
Non-transition elements: the last electron enters the ns or np subshell of the outermost shell. The inner d subshell is either absent or completely filled.
General configuration: ns^1 or ns^2 for the s-block, and ns^2 np^1 to ns^2 np^6 for the p-block.''',
['(n – 1)d / inner d subshell / penultimate','outermost shell / valence shell','ns^2 np^1 to ns^2 np^6 / ns^2 np^6','completely filled / absent'],
'The difference is the place of the last electron: an inner d subshell for transition elements, and the outermost shell for the others.')

b.W('4.10',GG,'easy',2,'State the common oxidation state of the lanthanoids and the other states that some of them show, with one or two examples of each.',
'''The common and most stable oxidation state of all the lanthanoids is +3.
Some of them also show +2, for example Eu^2+, Yb^2+ and Sm^2+.
Some of them also show +4, for example Ce^4+ and Tb^4+.
The +2 and +4 states are linked mainly with the stability of empty (4f^0), half-filled (4f^7) and filled (4f^14) subshells.''',
['+3','+2','+4','Eu^2+ / Yb^2+ / Sm^2+','Ce^4+ / Tb^4+'],
'The less common states tend to return to +3. So Eu^2+ is a reducing agent and Ce^4+ is an oxidising agent.')

b.W('4.11',DD,'medium',4,'Give the reason for each statement about transition metals.\n(i) The metals and many of their compounds are paramagnetic.\n(ii) Their enthalpies of atomisation are high.\n(iii) Most of their compounds are coloured.\n(iv) The metals and their compounds are often good catalysts.',
'''(i) Their atoms and ions have unpaired d electrons. Each unpaired electron has a magnetic moment, so the substance is attracted by a magnetic field.
(ii) Many unpaired (n – 1)d electrons and the ns electrons take part in metallic bonding. The bonds are strong, so a lot of energy is needed to separate the atoms.
(iii) In a compound, the d orbitals have slightly different energies. An electron jumps from a lower d orbital to a higher one by absorbing visible light (d–d transition). The complementary colour is seen.
(iv) They have variable oxidation states, so they can form unstable intermediates and give a path of lower activation energy. They also offer a surface on which reactant molecules are held close together and their bonds are weakened. Examples: V2O5 in the Contact process and Fe in the Haber process.''',
['unpaired d electrons / unpaired electrons','metallic bonding / metallic bonds','d–d transition / d-d transition','complementary colour','variable oxidation states / multiple oxidation states','lower activation energy / surface'],
'Most of these properties come from one source: a partly filled d subshell with unpaired electrons.')

b.W('4.12',EE,'easy',3,'Explain what interstitial compounds are, with examples. Why do transition metals form them so readily?',
'''Interstitial compounds are formed when small atoms such as H, C or N are trapped in the empty spaces (interstitial sites) of a metal lattice.
Examples: TiC, Mn4N and Fe3H
They are usually non-stoichiometric, and they are neither typically ionic nor covalent.
The atoms of transition metals are packed in close-packed lattices with empty spaces of suitable size. Small atoms fit into these spaces and bond with the metal.
So transition metals form these compounds easily. The products are very hard, have higher melting points than the pure metal, still conduct electricity and are chemically inert.''',
['small atoms / H, C or N','trapped / interstitial sites / empty spaces','TiC / Mn4N / Fe3H','non-stoichiometric','empty spaces of suitable size / fit into these spaces / spaces'],
'The trapped atoms lock the layers of metal atoms in place, so steel (carbon in iron) is much harder than pure iron.')

b.W('4.13',CC,'medium',3,'Both transition and non-transition elements can show more than one oxidation state. In what way is the pattern different? Use examples.',
'''Transition metals: the oxidation states usually differ by one unit.
Examples: Mn shows +2, +3, +4, +5, +6 and +7; V shows +2, +3, +4 and +5; Fe shows +2 and +3.
Reason: the ns and (n – 1)d electrons have similar energies, so the d electrons can be used one at a time.
Non-transition elements: the oxidation states usually differ by two units.
Examples: Sn shows +2 and +4; P shows +3 and +5; Tl shows +1 and +3.
Reason: a pair of ns electrons is either used or not used in bonding (inert pair effect in heavy elements).
Also, down a p-block group the lower state becomes more stable, but down a d-block group the higher state becomes more stable. For example, Mo(VI) and W(VI) are more stable than Cr(VI).''',
['differ by one unit / differ by one / differ by 1','Mn / V / Fe','differ by two units / differ by two / differ by 2','Sn / P / Tl','inert pair effect / similar energies'],
'Remember the step size: one for the d-block, and two for the p-block.')

b.W('4.14',FF,'medium',4,'How is potassium dichromate made from chromite ore, FeCr2O4? What happens when the pH of its solution is raised?',
'''Step 1: Chromite ore is fused with sodium carbonate in excess air. Yellow sodium chromate is formed.
4FeCr2O4 + 8Na2CO3 + 7O2 → 8Na2CrO4 + 2Fe2O3 + 8CO2
Step 2: The mass is extracted with water and filtered to remove Fe2O3. The yellow solution is acidified with sulphuric acid to give orange sodium dichromate.
2Na2CrO4 + H2SO4 → Na2Cr2O7 + Na2SO4 + H2O
Step 3: Potassium chloride is added to the sodium dichromate solution. Potassium dichromate is less soluble, so its orange crystals separate.
Na2Cr2O7 + 2KCl → K2Cr2O7 + 2NaCl
Effect of increasing pH: OH^- ions change orange dichromate into yellow chromate.
Cr2O7^2- + 2OH^- → 2CrO4^2- + H2O''',
['sodium carbonate / Na2CO3','sodium chromate / Na2CrO4','acidified / sulphuric acid / H2SO4','potassium chloride / KCl','yellow chromate / CrO4^2-'],
'Cr is +6 in both CrO4^2- and Cr2O7^2-, so the colour change with pH is not a redox reaction. Acid turns the solution orange again.')

b.W('4.15',FF,'medium',4,'Acidified potassium dichromate is a strong oxidising agent. Write its reduction half-reaction and the balanced ionic equations for its reaction with\n(i) iodide ions\n(ii) iron(II) ions\n(iii) hydrogen sulphide',
'''In acid solution, dichromate gains 6 electrons and orange Cr2O7^2- changes to green Cr^3+:
Cr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O (E° = +1.33 V)
(i) Iodide is oxidised to iodine: 6I^- → 3I2 + 6e^-
Cr2O7^2- + 14H^+ + 6I^- → 2Cr^3+ + 3I2 + 7H2O
(ii) Iron(II) is oxidised to iron(III): 6Fe^2+ → 6Fe^3+ + 6e^-
Cr2O7^2- + 14H^+ + 6Fe^2+ → 2Cr^3+ + 6Fe^3+ + 7H2O
(iii) H2S is oxidised to sulphur: 3H2S → 3S + 6H^+ + 6e^-
Cr2O7^2- + 8H^+ + 3H2S → 2Cr^3+ + 3S + 7H2O''',
['Cr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O','3I2 / iodine','6Fe^3+ / iron(III) / Fe^3+','3S / sulphur'],
'Multiply each half-reaction so that 6 electrons cancel. With H2S only 8H^+ remain on the left, because H2S itself supplies 6 of the 14.')

b.W('4.16',FF,'hard',5,'(a) How is potassium permanganate prepared from MnO2?\n(b) Give balanced ionic equations for the reaction of acidified permanganate with (i) iron(II) ions, (ii) SO2 and (iii) oxalic acid.',
'''(a) Step 1: MnO2 is fused with KOH in air (or with an oxidising agent such as KNO3). Dark green potassium manganate is formed.
2MnO2 + 4KOH + O2 → 2K2MnO4 + 2H2O
Step 2: Manganate is changed to purple permanganate. In a neutral or acidic solution it disproportionates:
3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O
On a large scale it is oxidised by electrolysis in alkaline solution:
MnO4^2- → MnO4^- + e^-
(b) In acid, permanganate gains 5 electrons:
MnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O
(i) Fe^2+ is oxidised to Fe^3+:
MnO4^- + 5Fe^2+ + 8H^+ → Mn^2+ + 5Fe^3+ + 4H2O
(ii) SO2 is oxidised to sulphate:
2MnO4^- + 5SO2 + 2H2O → 2Mn^2+ + 5SO4^2- + 4H^+
(iii) Oxalic acid is oxidised to CO2 (warm to about 333 K):
2MnO4^- + 5H2C2O4 + 6H^+ → 2Mn^2+ + 10CO2 + 8H2O''',
['potassium manganate / K2MnO4','electrolysis / electrolytic / disproportionates','5Fe^3+ / Fe^3+','5SO4^2- / sulphate','10CO2 / CO2'],
'Mn goes from +7 to +2 in acid, so each MnO4^- takes 5 electrons. If oxalate ions are used in place of the acid, 16H^+ are needed on the left.')

b.W('4.17',CC,'medium',3,'The table lists some electrode potentials (E°).\nCr^2+/Cr: –0.9 V; Cr^3+/Cr^2+: –0.4 V\nMn^2+/Mn: –1.2 V; Mn^3+/Mn^2+: +1.5 V\nFe^2+/Fe: –0.4 V; Fe^3+/Fe^2+: +0.8 V\nUse it to compare\n(i) the stability of Fe^3+ in acid solution with that of Cr^3+ and Mn^3+\n(ii) the ease of oxidation of iron metal with that of chromium and manganese',
'''(i) A higher E° (M^3+/M^2+) means that M^3+ is reduced to M^2+ more easily, so M^3+ is less stable.
E° increases in the order Cr (–0.4 V) < Fe (+0.8 V) < Mn (+1.5 V).
So the stability of the +3 ion is Cr^3+ > Fe^3+ > Mn^3+.
Fe^3+ is more stable than Mn^3+ but less stable than Cr^3+.
(ii) A more negative E° (M^2+/M) means that the metal is oxidised to M^2+ more easily.
The oxidation potentials (sign reversed) are Mn +1.2 V, Cr +0.9 V and Fe +0.4 V.
So the ease of oxidation is Mn > Cr > Fe. Iron is oxidised less easily than the other two metals.''',
['Cr^3+ > Fe^3+ > Mn^3+','reduced / reduced to M^2+ more easily','more negative','Mn > Cr > Fe'],
'Use the M^3+/M^2+ couple for part (i) and the M^2+/M couple for part (ii). Mixing the two is the common mistake.')

b.W('4.18',DD,'medium',3,'Which of these ions give coloured aqueous solutions, and which are colourless? Give the reason in each case.\nTi^3+, V^3+, Cu^+, Sc^3+, Mn^2+, Fe^3+, Co^2+',
'''An ion is coloured if its 3d subshell is partly filled, because d–d transitions can then absorb visible light.
Ti^3+: 3d^1, coloured (purple)
V^3+: 3d^2, coloured (green)
Mn^2+: 3d^5, coloured (pale pink)
Fe^3+: 3d^5, coloured (yellow)
Co^2+: 3d^7, coloured (pink)
Sc^3+: 3d^0, colourless. There is no d electron to be excited.
Cu^+: 3d^10, colourless. All d orbitals are full, so there is no space for a d–d transition.''',
['d–d transitions / d-d transition / d–d transition','partly filled / incompletely filled','Ti^3+','3d^0 / no d electron','3d^10 / d orbitals are full','colourless'],
'Some answer lists name only Sc^3+ as colourless; Cu^+ is colourless too, because d^10 also allows no d–d transition. Cu^+ is unstable in water, but its stable compounds such as CuCl are white.')

b.W('4.19',CC,'hard',3,'Use the E° (M^3+/M^2+) values below to discuss how the stability of the +2 state changes across the first transition series.\nTi –0.37 V, V –0.26 V, Cr –0.41 V, Mn +1.57 V, Fe +0.77 V, Co +1.97 V',
'''A negative E° (M^3+/M^2+) means that M^2+ is easily oxidised to M^3+. A large positive value means that M^2+ is stable.
Sc: the +2 state is virtually unknown, because Sc^3+ has the noble gas configuration.
Ti, V, Cr: E° is negative, so Ti^2+, V^2+ and Cr^2+ are not stable in water. They are strong reducing agents.
Mn: E° is highly positive. Mn^2+ is very stable because it is 3d^5 (half-filled).
Fe: E° is lower than for Mn. Fe^2+ (3d^6) is oxidised more easily because it gives 3d^5.
Co: Co^2+ is stable in water, since E° is highly positive.
Ni, Cu, Zn: +2 is the usual state, because the third ionisation enthalpy is very high. Zn^2+ (3d^10) is the only state of zinc.
So the stability of +2 generally increases from left to right, with an extra high value at Mn^2+ and a dip at Fe^2+.''',
['Ti^2+, V^2+ and Cr^2+ / reducing agents / easily oxidised','Mn^2+ / 3d^5','Fe^2+ / 3d^6','third ionisation enthalpy / third ionization enthalpy','increases from left to right / increases across'],
'Stability of +2 is judged here by how hard it is to lose a third electron. Breaks in the trend come at d^5.')

b.W('4.20',HH,'medium',4,'Compare lanthanoids and actinoids on these points:\n(i) electronic configuration\n(ii) oxidation states\n(iii) sizes of atoms and ions\n(iv) chemical reactivity',
'''(i) Configuration: lanthanoids fill the 4f subshell and have [Xe] 4f^1–^14 5d^0–^1 6s^2. Actinoids fill the 5f subshell and have [Rn] 5f^0–^14 6d^0–^2 7s^2.
(ii) Oxidation states: +3 is the common state in both. Lanthanoids show only a few other states (+2 and +4). Actinoids show a much wider range, up to +7 in Np and Pu, because the 5f, 6d and 7s levels have similar energies.
(iii) Sizes: atoms and M^3+ ions become smaller along both series (lanthanoid contraction and actinoid contraction). The decrease from element to element is greater in the actinoids, because 5f electrons shield poorly.
(iv) Reactivity: both are reactive metals. Early lanthanoids behave like calcium and later ones more like aluminium. Actinoids are highly reactive, especially when finely divided. With boiling water they give a mixture of oxide and hydride, and they combine with most non-metals at moderate temperatures. They are also radioactive.''',
['4f','5f','+3','wider range / greater range','similar energies / comparable energies','actinoid contraction / contraction','radioactive / finely divided'],
'Most differences come from the 5f orbitals. They are less deeply buried than 4f, so 5f electrons take part in bonding more easily.')

b.W('4.21',CC,'hard',3,'Give reasons for these facts.\n(i) Cr^2+ and Mn^3+ are both d^4 ions, but the first is a strong reducing agent and the second is a strong oxidising agent.\n(ii) Co^2+ is stable in water but is easily oxidised when strong complexing agents are present.\n(iii) Ions with the d^1 configuration are very unstable.',
'''(i) Cr^2+ (d^4) loses an electron to give Cr^3+ (d^3), which has a stable half-filled t_2g level in water. So it is reducing.
Mn^3+ (d^4) gains an electron to give Mn^2+ (d^5), which is a stable half-filled subshell. So it is oxidising.
(ii) In water, the third ionisation enthalpy of Co is too high, so Co^2+ is not oxidised.
A strong ligand such as CN^- or NH3 splits the d orbitals widely. Co^3+ (d^6) then has all six electrons in the t_2g level (t_2g^6) and gains a large crystal field stabilisation energy. This more than makes up for the third ionisation enthalpy, so Co^2+ is oxidised to Co^3+.
(iii) A d^1 ion loses its single d electron and reaches the stable d^0 configuration. The hydration or lattice enthalpy released more than makes up for the energy needed to remove this electron.''',
['Cr^3+ / d^3','Mn^2+ / d^5','crystal field stabilisation energy / CFSE / crystal field','third ionisation enthalpy / third ionization enthalpy','d^0','hydration or lattice enthalpy / hydration / lattice'],
'In each part, compare the energy spent on ionisation with the energy gained by the product. For example, Ti^3+ (d^1) is easily oxidised to Ti(IV), which is d^0.')

b.W('4.22',CC,'medium',3,'What is a disproportionation reaction? Write two such reactions that take place in aqueous solution and show the change in oxidation states.',
'''In disproportionation, the same element in one oxidation state is oxidised and reduced at the same time. It forms one species with a higher and one with a lower oxidation state.
Example 1: copper(I) ion in water
2Cu^+(aq) → Cu^2+(aq) + Cu(s)
Cu changes from +1 to +2 and 0.
Example 2: manganate ion in acidic solution
3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O
Mn changes from +6 to +7 and +4.''',
['oxidised and reduced','higher','lower','2Cu^+(aq) → Cu^2+(aq) + Cu(s) / Cu^2+ + Cu','2MnO4^- + MnO2 / 3MnO4^2-'],
'Only an intermediate oxidation state can disproportionate. MnO4^- cannot, because Mn is already in its highest state, +7.')

b.W('4.23',CC,'easy',2,'One metal of the 3d series forms +1 compounds much more often than the others. Name it and account for this.',
'''The metal is copper, Cu (Z = 29).
Its configuration is [Ar] 3d^10 4s^1.
It loses its single 4s electron to form Cu^+, [Ar] 3d^10.
The completely filled 3d subshell is extra stable, so the +1 state is common for copper, for example in Cu2O and CuCl.''',
['copper / Cu','3d^10 4s^1','completely filled / fully filled / 3d^10'],
'Cr also has one 4s electron, but Cr^+ (3d^5) is rare because Cr^3+ is far more stable. Cu^+ is found in solids and complexes; in water it disproportionates.')

b.W('4.24',DD,'medium',3,'Find how many unpaired electrons each of these gaseous ions has: Mn^3+, Cr^3+, V^3+, Ti^3+ (Z = 25, 24, 23 and 22). Which of them is the most stable in water, and why?',
'''Write each configuration and place the d electrons singly as far as possible (Hund's rule).
Mn^3+: 3d^4, 4 unpaired electrons
Cr^3+: 3d^3, 3 unpaired electrons
V^3+: 3d^2, 2 unpaired electrons
Ti^3+: 3d^1, 1 unpaired electron
Cr^3+ is the most stable in aqueous solution. Water molecules split the d orbitals into t_2g and e_g levels, and the three d electrons of Cr^3+ give a half-filled t_2g level (t_2g^3).''',
['3d^4, 4 unpaired / Mn^3+: 3d^4','3d^3, 3 unpaired / Cr^3+: 3d^3','3d^2, 2 unpaired / V^3+: 3d^2','3d^1, 1 unpaired / Ti^3+: 3d^1','Cr^3+ is the most stable / Cr^3+','half-filled t_2g / t_2g^3 / t2g'],
'More unpaired electrons does not mean more stable. In water the t_2g^3 arrangement of Cr^3+ is the best one here.')

b.W('4.25',CC,'hard',5,'Explain each feature of transition metal chemistry with an example.\n(i) The oxide in the lowest oxidation state is basic, but the oxide in the highest state is acidic or amphoteric.\n(ii) The highest oxidation states are seen in oxides and fluorides.\n(iii) Oxoanions show the highest oxidation state of a metal.',
'''(i) In a low oxidation state the metal keeps most of its valence electrons. The oxide is ionic, contains O^2- ions and is basic.
In a high oxidation state the small, highly charged metal centre pulls electrons strongly from oxygen. The oxide is covalent and accepts electron pairs, so it is acidic.
Examples: MnO is basic and Mn2O7 is acidic. CrO is basic, Cr2O3 is amphoteric and CrO3 is acidic. V2O5 is amphoteric but mainly acidic.
(ii) Oxygen and fluorine have small atoms and very high electronegativity, so they can oxidise the metal to its highest state.
Examples: Mn is +7 in Mn2O7 and V is +5 in VF5.
(iii) In oxoanions the metal is bonded to several oxygen atoms. Oxygen is highly electronegative and also forms multiple bonds (d orbitals of the metal overlap with p orbitals of oxygen). This stabilises the high state.
Examples: Cr is +6 in Cr2O7^2- and Mn is +7 in MnO4^-.''',
['ionic','covalent','MnO is basic and Mn2O7 is acidic / Mn2O7 / CrO3','electronegativity / electronegative','multiple bonds / multiple bond','MnO4^- / Cr2O7^2-'],
'As the oxidation state rises, the M–O bond becomes more covalent and the oxide becomes more acidic.')

b.W('4.26',FF,'medium',4,'Outline, with equations, the steps used to make\n(i) K2Cr2O7 starting from chromite ore\n(ii) KMnO4 starting from pyrolusite ore',
'''(i) K2Cr2O7 from chromite (FeCr2O4)
Step 1, fusion with Na2CO3 in air: 4FeCr2O4 + 8Na2CO3 + 7O2 → 8Na2CrO4 + 2Fe2O3 + 8CO2
Step 2, filtration and acidification: 2Na2CrO4 + 2H^+ → Na2Cr2O7 + 2Na^+ + H2O
Step 3, treatment with KCl: Na2Cr2O7 + 2KCl → K2Cr2O7 + 2NaCl
Orange crystals of K2Cr2O7 separate because it is less soluble than the sodium salt.
(ii) KMnO4 from pyrolusite (MnO2)
Step 1, fusion with KOH in air or with KNO3: 2MnO2 + 4KOH + O2 → 2K2MnO4 + 2H2O
Step 2, electrolytic oxidation of the green manganate in alkaline solution: MnO4^2- → MnO4^- + e^-
Purple-black crystals of KMnO4 are obtained on concentrating the solution.''',
['Na2CrO4 / sodium chromate','Na2Cr2O7 / sodium dichromate','KCl','K2MnO4 / manganate / potassium manganate','electrolytic oxidation / electrolysis / MnO4^2- → MnO4^- + e^-'],
'In both methods the ore is first fused with an alkaline substance and oxygen to raise the oxidation state of the metal: Cr from +3 to +6 and Mn from +4 to +6.')

b.W('4.27',EE,'easy',3,'Define an alloy. Which well-known alloy is made mainly of lanthanoid metals? Give its composition and uses.',
'''An alloy is a homogeneous blend of a metal with one or more other elements, made by mixing the molten components.
Mischmetall is an important alloy of the lanthanoids.
Composition: about 95% lanthanoid metals, about 5% iron, and traces of S, C, Ca and Al
Uses: it is used in magnesium-based alloys to make bullets, shells and lighter flints.''',
['blend / mixture / mixing','mischmetall / misch metal / mischmetal','95%','iron','bullets / shells / lighter flints'],
'Transition and inner transition metals form alloys easily because their metallic radii are close to each other (within about 15%).')

b.W('4.28',AA,'easy',2,'What is meant by inner transition elements? Pick them out from these atomic numbers: 29, 59, 74, 95, 102, 104.',
'''Inner transition elements are the f-block elements. Their last electron enters an f subshell that lies inside the outer two shells, (n – 2)f.
They are the lanthanoids (Z = 58 to 71, 4f series) and the actinoids (Z = 90 to 103, 5f series).
59 (Pr) is a lanthanoid. 95 (Am) and 102 (No) are actinoids.
29 (Cu), 74 (W) and 104 (Rf) are d-block elements.
Inner transition elements: 59, 95 and 102''',
['f-block / f subshell / f orbitals','lanthanoids','actinoids','59, 95 and 102 / 59, 95, 102'],
'Learn the two ranges, 58–71 and 90–103. Element 104 comes just after the actinoids, so it is back in the d-block.')

b.W('4.29',HH,'medium',3,'Lanthanoid chemistry is simple and regular, but actinoid chemistry is not. Support this statement with the oxidation states of some actinoids.',
'''The lanthanoids have one main oxidation state, +3. Only a few of them also show +2 or +4. So their chemistry is regular.
The actinoids show many oxidation states, because the 5f, 6d and 7s levels have similar energies.
The highest state rises in the first part of the series: Th +4, Pa +5, U +6, Np +7 and Pu +7.
It then falls: Am +6 and Cm +4. The later elements show mainly +3.
Uranium alone shows +3, +4, +5 and +6, and neptunium shows +3 to +7.
Such an uneven distribution makes the chemistry of the actinoids complicated. Their radioactivity makes their study even more difficult.''',
['+3','similar energies / comparable energies','Th +4 / U +6 / Pa +5 / Np +7','uneven / many oxidation states / irregular','radioactivity / radioactive'],
'Early actinoids can use their 5f electrons in bonding, so high states appear. In later ones the 5f electrons are held more tightly and +3 becomes the main state.')

b.W('4.30',HH,'easy',2,'Identify the element that ends the actinoid series. Write its configuration and predict its oxidation state.',
'''The last actinoid is lawrencium, Lr (Z = 103).
Configuration: [Rn] 5f^14 6d^1 7s^2
It can lose the three electrons outside the filled 5f subshell (6d^1 and 7s^2).
The Lr^3+ ion is [Rn] 5f^14, with a completely filled 5f subshell, which is stable.
So its oxidation state is +3.''',
['lawrencium / Lr','[Rn] 5f^14 6d^1 7s^2 / 5f^14 6d^1 7s^2','+3','completely filled / filled 5f'],
'Lawrencium is like lutetium, the last lanthanoid: [Xe] 4f^14 5d^1 6s^2, which also shows only +3.')

b.W('4.31',DD,'medium',2,"Work out the configuration of the Ce^3+ ion (Z = 58) with the help of Hund's rule. Then find its magnetic moment from the spin-only formula.",
'''Ce atom: [Xe] 4f^1 5d^1 6s^2
Ce^3+ is formed by losing the two 6s electrons and the 5d electron: [Xe] 4f^1
By Hund's rule, the f orbitals are filled singly first. There is only one 4f electron, so it is unpaired and n = 1.
μ = √[n(n + 2)] = √[1(1 + 2)] = √3
μ = 1.73 BM''',
['[Xe] 4f^1 / 4f^1','n = 1 / one unpaired / unpaired','√3 / √[n(n + 2)] / n(n + 2)','1.73 BM / 1.73'],
'Measured moments of lanthanoid ions differ from the spin-only value, because the orbital motion of 4f electrons also counts. Here only the spin-only formula was asked.')

b.W('4.32',GG,'medium',3,'List the lanthanoids that can show +4 and those that can show +2 as an oxidation state. Link this behaviour to their electronic configurations.',
'''+4 state: Ce, Pr, Nd, Tb and Dy (Pr, Nd, Tb and Dy show it only in oxides such as PrO2)
+2 state: Eu, Yb and Sm
Empty (4f^0), half-filled (4f^7) and completely filled (4f^14) subshells are extra stable.
Ce^4+: 4f^0 (noble gas configuration)
Tb^4+: 4f^7 (half-filled)
Eu^2+: 4f^7 (half-filled)
Yb^2+: 4f^14 (completely filled)
Other ions such as Sm^2+ (4f^6), Pr^4+ (4f^1) and Dy^4+ (4f^8) are only close to these stable arrangements, so they are less stable.
All these ions tend to go back to the common +3 state.''',
['Ce','Tb','Eu','Yb','4f^0','4f^7','4f^14'],
'Configuration explains Ce, Tb, Eu and Yb fully. For Pr, Nd, Dy and Sm, other energy terms such as lattice enthalpy also matter.')

b.W('4.33',HH,'medium',3,'In what ways do the actinoids differ from the lanthanoids? Discuss\n(i) electronic configuration\n(ii) oxidation states\n(iii) chemical reactivity',
'''(i) Electronic configuration
Lanthanoids: 4f is filled over a [Xe] core, with 6s^2 common to all.
Actinoids: 5f is filled over a [Rn] core, with 7s^2 common to all. 6d is also used by several of them, for example Th is 6d^2 7s^2.
The 4f orbitals are deeply buried. The 5f orbitals extend further out, so 5f electrons can take part in bonding.
(ii) Oxidation states
Lanthanoids: mainly +3, with +2 or +4 in a few cases.
Actinoids: +3 is common, but +4, +5, +6 and +7 are also found, because 5f, 6d and 7s have similar energies.
(iii) Chemical reactivity
Lanthanoids: reactive metals that burn in halogens and liberate hydrogen from dilute acids. Reactivity falls along the series.
Actinoids: more reactive, especially as fine powder. They react with boiling water to give oxide and hydride, and with most non-metals at moderate temperatures. HCl attacks all of them. Nitric acid has only a slight effect on most of them, because a protective oxide layer forms.''',
['4f','5f','+3','+4, +5, +6 and +7 / +7','similar energies / comparable energies','oxide and hydride / protective oxide layer / finely divided / fine powder'],
'Lanthanoids are nearly uniform; actinoids are varied, and they are all radioactive.')

b.W('4.34',AA,'medium',2,'Four elements have atomic numbers 61, 91, 101 and 109. Name them and write their electronic configurations.',
'''Z = 61, promethium (Pm): 61 – 54 = 7 electrons outside [Xe]
[Xe] 4f^5 6s^2
Z = 91, protactinium (Pa): 91 – 86 = 5 electrons outside [Rn]
[Rn] 5f^2 6d^1 7s^2
Z = 101, mendelevium (Md): 101 – 86 = 15 electrons outside [Rn]
[Rn] 5f^13 7s^2
Z = 109, meitnerium (Mt): 109 – 86 = 23 electrons outside [Rn]
[Rn] 5f^14 6d^7 7s^2''',
['4f^5 6s^2','5f^2 6d^1 7s^2','5f^13 7s^2','5f^14 6d^7 7s^2'],
'Always check that the electrons outside the core add up. Meitnerium is in group 9, below iridium, so it is a d-block element.')

b.W('4.35',BB,'hard',5,'How do the metals of the first transition series compare with those of the second and third series in the same group? Discuss\n(i) electronic configurations\n(ii) oxidation states\n(iii) ionisation enthalpies\n(iv) atomic sizes',
'''(i) Electronic configurations: the 3d, 4d and 5d subshells are filled in the first, second and third series. Members of a group usually have similar outer configurations, but exceptions are more common in the heavier series. First series: Cr (3d^5 4s^1) and Cu (3d^10 4s^1). Second series: Nb, Mo, Ru, Rh, Pd and Ag. Third series: Pt and Au.
(ii) Oxidation states: in the first series, +2 and +3 are common. In the heavier series, higher states are more stable. For example, Mo(VI) and W(VI) are stable, but Cr(VI) is a strong oxidising agent. Os and Ru even reach +8, as in OsO4.
(iii) Ionisation enthalpies: in each series they increase slowly from left to right. The first ionisation enthalpies of the third series are generally higher than those of the first and second. The 4f electrons shield the outer electrons poorly, so the nucleus holds them more tightly.
(iv) Atomic sizes: in each series the size decreases slowly and then increases slightly at the end. The second series is larger than the first. The third series is almost equal to the second because of the lanthanoid contraction, for example Zr 160 pm and Hf 159 pm.''',
['3d, 4d and 5d','higher states are more stable / higher oxidation states','Mo(VI) and W(VI) / OsO4','4f electrons shield / poor shielding / shield the outer electrons poorly','lanthanoid contraction','Zr 160 pm and Hf 159 pm / almost equal'],
'The 14 lanthanoids come before Hf. Their contraction explains both the small size and the high ionisation enthalpy of the 5d metals.')

b.W('4.36',DD,'hard',5,'How many 3d electrons are present in each of these ions: Ti^2+, V^2+, Cr^3+, Mn^2+, Fe^2+, Fe^3+, Co^2+, Ni^2+ and Cu^2+? Show how they are arranged in the t_2g and e_g orbitals of the octahedral hydrated ions.',
'''In an octahedral field, the five 3d orbitals split into three t_2g orbitals (lower energy) and two e_g orbitals (higher energy).
Water is a weak ligand, so electrons first occupy all five orbitals singly (high spin) and then pair up.
Ti^2+: 3d^2, t_2g^2 e_g^0
V^2+: 3d^3, t_2g^3 e_g^0
Cr^3+: 3d^3, t_2g^3 e_g^0
Mn^2+: 3d^5, t_2g^3 e_g^2
Fe^2+: 3d^6, t_2g^4 e_g^2
Fe^3+: 3d^5, t_2g^3 e_g^2
Co^2+: 3d^7, t_2g^5 e_g^2
Ni^2+: 3d^8, t_2g^6 e_g^2
Cu^2+: 3d^9, t_2g^6 e_g^3''',
['Ti^2+: 3d^2','Cr^3+: 3d^3','Fe^2+: 3d^6','Ni^2+: 3d^8','Cu^2+: 3d^9','t_2g^4 e_g^2 / t2g4 eg2','weak ligand / high spin / singly'],
'Remove the 4s electrons first to get the 3d count. Check each line: the t_2g and e_g electrons must add up to the d count.')

b.W('4.37',BB,'hard',3,'"The 3d metals differ in many ways from the heavier transition metals of the 4d and 5d series." Discuss this statement with at least four points.',
'''The statement is correct. The main differences are:
1. Size: atoms of the 3d metals are smaller. The 4d and 5d metals are larger and almost equal to each other in size because of the lanthanoid contraction.
2. Oxidation states: +2 and +3 are common for the 3d metals. The heavier metals prefer higher states, for example WO3 is stable but CrO3 is a strong oxidising agent.
3. Enthalpy of atomisation: it is lower for the 3d metals. The heavier metals have stronger metallic bonds and higher melting points.
4. Metal–metal bonds: they are rare in compounds of the 3d metals but common in compounds of the heavier metals.
5. Complexes: 3d metals form both high spin and low spin complexes. The heavier metals mostly form low spin complexes, because their d orbitals are split more widely.''',
['smaller / size','lanthanoid contraction','+2 and +3 / higher states / higher oxidation states','enthalpy of atomisation / atomisation / melting points','metal–metal bonds / metal-metal bonds / metal metal bonds','low spin'],
'4d and 5d metals of one group resemble each other closely, and the 3d metal is the odd one out.')

b.W('4.38',DD,'hard',4,'The measured magnetic moments of three complexes are:\nK4[Mn(CN)6]: 2.2 BM\n[Fe(H2O)6]^2+: 5.3 BM\nK2[MnCl4]: 5.9 BM\nFind the number of unpaired electrons in each. What do the values tell you about the ligand and the hybridisation of the metal?',
'''Spin-only formula: μ = √[n(n + 2)] BM. It gives 1.73 for n = 1, 2.83 for n = 2, 3.87 for n = 3, 4.90 for n = 4 and 5.92 for n = 5.
K4[Mn(CN)6]: Mn is +2, 3d^5. The value 2.2 BM is closest to n = 1.
The five d electrons are paired as far as possible (t_2g^5). So CN^- is a strong field ligand. It is a low spin, inner orbital complex with d2sp3 hybridisation.
[Fe(H2O)6]^2+: Fe is +2, 3d^6. The value 5.3 BM is closest to n = 4 (4.90 BM); the extra part comes from orbital motion.
The electrons are not forced to pair (t_2g^4 e_g^2). So H2O is a weak field ligand. It is a high spin, outer orbital complex with sp3d2 hybridisation.
K2[MnCl4]: Mn is +2, 3d^5. The value 5.9 BM matches n = 5.
All five d electrons are unpaired. So Cl^- is a weak field ligand. The complex is tetrahedral with sp3 hybridisation.''',
['n = 1','n = 4','n = 5','strong field ligand / strong ligand','weak field ligand / weak ligand','d2sp3','sp3d2','sp3'],
'A magnetic moment tells you the number of unpaired electrons. From that you can decide whether the ligand forced the d electrons to pair.')
