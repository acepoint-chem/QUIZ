import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-7','ncert')
AA,BB,CC,DD,EE,FF=range(6)
S=dict(g='solved')

# ---------- Solved examples ----------
b.W('7.1',AA,'easy',3,'For each reaction, name the substance that is oxidised and the substance that is reduced.\n(i) H2S(g) + Cl2(g) → 2HCl(g) + S(s)\n(ii) 3Fe3O4(s) + 8Al(s) → 9Fe(s) + 4Al2O3(s)\n(iii) 2Na(s) + H2(g) → 2NaH(s)',
'''(i) H2S loses hydrogen and becomes S. So H2S is oxidised.
Cl2 gains hydrogen and becomes HCl. So Cl2 is reduced.
(ii) Al gains oxygen and becomes Al2O3. So Al is oxidised.
Fe3O4 loses oxygen and becomes Fe. So Fe3O4 is reduced.
(iii) Hydrogen is more electronegative than sodium. In NaH, sodium is Na^+ and hydrogen is H^-.
Na has joined with a more electronegative element, so Na is oxidised.
H2 has joined with a more electropositive element, so H2 is reduced.''',
['H2S is oxidised','Cl2 is reduced','Al is oxidised','Fe3O4 is reduced','Na is oxidised','H2 is reduced'],
'Oxidation is gain of oxygen or loss of hydrogen; reduction is the opposite. When neither oxygen nor a clear hydrogen transfer helps, compare electronegativities, as in NaH.',**S)

b.W('7.2',AA,'easy',2,'Sodium burns in hydrogen: 2Na(s) + H2(g) → 2NaH(s).\nSplit this change into two half reactions and use them to prove that it is a redox reaction.',
'''NaH is an ionic solid made of Na^+ and H^- ions.
Oxidation half (loss of electrons):
2Na(s) → 2Na^+ + 2e^-
Reduction half (gain of electrons):
H2(g) + 2e^- → 2H^-
Sodium loses electrons, so it is oxidised.
Hydrogen gains the same electrons, so it is reduced.
Oxidation and reduction take place together, so the reaction is a redox reaction.''',
['Na^+ and H^-','2Na(s) → 2Na^+ + 2e^- / Na → Na^+ + e^-','H2(g) + 2e^- → 2H^- / H2 + 2e^- → 2H^-','Sodium loses electrons / sodium is oxidised','Hydrogen gains the same electrons / hydrogen gains electrons / hydrogen is reduced'],
'In metal hydrides hydrogen is H^-, not H^+. The electrons lost by sodium must equal the electrons gained by hydrogen.',**S)

b.W('7.3',BB,'easy',4,'Find the oxidation number of the metal in each compound and then write the compound in Stock notation (Roman number after the metal):\nHAuCl4, Tl2O, FeO, Fe2O3, CuI, CuO, MnO, MnO2',
'''Take H = +1, O = –2, Cl = –1 and I = –1. The sum in a neutral compound is zero.
HAuCl4: (+1) + x + 4(–1) = 0, x = +3, HAu(III)Cl4
Tl2O: 2x – 2 = 0, x = +1, Tl2(I)O
FeO: x – 2 = 0, x = +2, Fe(II)O
Fe2O3: 2x – 6 = 0, x = +3, Fe2(III)O3
CuI: x – 1 = 0, x = +1, Cu(I)I
CuO: x – 2 = 0, x = +2, Cu(II)O
MnO: x – 2 = 0, x = +2, Mn(II)O
MnO2: x – 4 = 0, x = +4, Mn(IV)O2''',
['HAu(III)Cl4','Tl2(I)O','Fe(II)O','Fe2(III)O3','Cu(I)I','Mn(IV)O2'],
'The Roman number is the oxidation number of one metal atom, not the total for all the metal atoms in the formula.',**S)

b.W('7.4',BB,'medium',3,'Copper can be obtained by this reaction:\n2Cu2O(s) + Cu2S(s) → 6Cu(s) + SO2(g)\nUse oxidation numbers to show that it is a redox reaction. Which species is oxidised, which is reduced, which is the oxidant and which is the reductant?',
'''Oxidation numbers before the reaction: Cu = +1 in both Cu2O and Cu2S, O = –2, S = –2.
Oxidation numbers after the reaction: Cu = 0, S = +4 and O = –2 in SO2.
Copper goes from +1 to 0. It is a decrease, so copper(I) is reduced.
Sulphur goes from –2 to +4. It is an increase, so sulphur of Cu2S is oxidised.
Both changes take place together, so it is a redox reaction.
Oxidant: Cu(I), present in Cu2O and Cu2S.
Reductant: sulphur of Cu2S.''',
['from +1 to 0','from –2 to +4','copper(I) is reduced / copper is reduced','sulphur of Cu2S is oxidised / sulphur is oxidised','Oxidant: Cu(I) / Cu(I) is the oxidant','Reductant: sulphur of Cu2S / sulphur is the reductant'],
'Check: 6 Cu atoms gain 6 electrons in all, and one S atom loses 6 electrons. Oxygen does not change its oxidation number.',**S)

b.W('7.5',CC,'medium',4,'Consider the ions ClO^-, ClO2^-, ClO3^- and ClO4^-. Which one cannot undergo disproportionation? Give the reason. Write a balanced disproportionation reaction for each of the others.',
'''In disproportionation, one element is oxidised and reduced at the same time. So it must start in a middle oxidation state.
Oxidation number of Cl: ClO^- = +1, ClO2^- = +3, ClO3^- = +5, ClO4^- = +7.
+7 is the highest oxidation state of chlorine. It can only go down. So ClO4^- does not disproportionate.
The other three ions do:
3ClO^- → 2Cl^- + ClO3^-
6ClO2^- → 4ClO3^- + 2Cl^- (in light)
4ClO3^- → Cl^- + 3ClO4^-''',
['ClO4^- does not disproportionate','+7 is the highest oxidation state / highest oxidation state','3ClO^- → 2Cl^- + ClO3^-','6ClO2^- → 4ClO3^- + 2Cl^-','4ClO3^- → Cl^- + 3ClO4^-'],
'A species with the element in its highest state can only be reduced, and one with the element in its lowest state can only be oxidised. Neither can disproportionate.',**S)

b.W('7.6',CC,'medium',4,'Name the type of redox reaction (combination, decomposition, displacement or disproportionation) in each case and give the reason.\n(a) N2(g) + O2(g) → 2NO(g)\n(b) 2Pb(NO3)2(s) → 2PbO(s) + 4NO2(g) + O2(g)\n(c) NaH(s) + H2O(l) → NaOH(aq) + H2(g)\n(d) 2NO2(g) + 2OH^-(aq) → NO2^-(aq) + NO3^-(aq) + H2O(l)',
'''(a) Combination: two elements, N2 and O2, join to form one compound, NO.
(b) Decomposition: one compound, lead nitrate, breaks into three substances. N goes from +5 to +4 and some O goes from –2 to 0.
(c) Displacement: the hydride ion of NaH displaces hydrogen of water as H2. H goes from –1 (in NaH) and from +1 (in water) to 0.
(d) Disproportionation: N is +4 in NO2. It becomes +3 in NO2^- and +5 in NO3^-, so the same element is reduced and oxidised.''',
['Combination','Decomposition','Displacement','Disproportionation','+3 in NO2^-','+5 in NO3^-'],
'To spot disproportionation, look for one element in one reactant that ends up in both a higher and a lower oxidation state.',**S)

b.W('7.7',CC,'hard',4,'Red lead, Pb3O4, behaves differently with two acids:\nPb3O4 + 8HCl → 3PbCl2 + Cl2 + 4H2O\nPb3O4 + 4HNO3 → 2Pb(NO3)2 + PbO2 + 2H2O\nExplain why chlorine is set free in the first reaction, while PbO2 is left unreacted in the second.',
'''Pb3O4 behaves as a mixture of 2 mol PbO and 1 mol PbO2.
PbO has Pb in the +2 state. It is a basic oxide, so it reacts with any acid.
PbO2 has Pb in the +4 state. The +2 state is more stable for lead, so PbO2 is an oxidising agent.
With HCl:
2PbO + 4HCl → 2PbCl2 + 2H2O (acid-base reaction)
PbO2 + 4HCl → PbCl2 + Cl2 + 2H2O (redox reaction)
Here PbO2 oxidises Cl^- to Cl2.
With HNO3:
2PbO + 4HNO3 → 2Pb(NO3)2 + 2H2O (acid-base reaction)
In HNO3 nitrogen is already in its highest state, +5. HNO3 is an oxidising agent and cannot be oxidised by PbO2. So PbO2 stays unreacted.''',
['2 mol PbO and 1 mol PbO2 / 2PbO and PbO2 / mixture of PbO and PbO2','basic oxide','PbO2 is an oxidising agent / PbO2 is an oxidant','PbO2 oxidises Cl^- to Cl2','acid-base reaction','HNO3 is an oxidising agent'],
'HCl can act both as an acid and as a reducing agent, but HNO3 acts only as an acid here.',**S)

b.W('7.8',DD,'medium',4,'Potassium dichromate(VI), K2Cr2O7, reacts with sodium sulphite, Na2SO3, in acid solution. The products contain Cr^3+ and SO4^2- ions. Use the oxidation number method to get the balanced net ionic equation.',
'''Step 1. Skeleton (not balanced): Cr2O7^2- + SO3^2- gives Cr^3+ + SO4^2-
Step 2. Oxidation numbers: Cr goes from +6 to +3. S goes from +4 to +6.
Step 3. Two Cr atoms gain 2 × 3 = 6 electrons. One S atom loses 2 electrons. So take 3 SO3^2- for each Cr2O7^2-, and balance Cr and S:
Cr2O7^2- + 3SO3^2- gives 2Cr^3+ + 3SO4^2-
Step 4. Charge on the left = –2 – 6 = –8. Charge on the right = +6 – 6 = 0. The medium is acidic, so add 8H^+ on the left.
Step 5. Balance H by adding 4H2O on the right.
Balanced equation:
Cr2O7^2-(aq) + 3SO3^2-(aq) + 8H^+(aq) → 2Cr^3+(aq) + 3SO4^2-(aq) + 4H2O(l)
Check: O = 7 + 9 = 16 on the left and 12 + 4 = 16 on the right.''',
['from +6 to +3','from +4 to +6','8H^+','4H2O','Cr2O7^2-(aq) + 3SO3^2-(aq) + 8H^+(aq) → 2Cr^3+(aq) + 3SO4^2-(aq) + 4H2O(l) / Cr2O7^2- + 3SO3^2- + 8H^+ → 2Cr^3+ + 3SO4^2- + 4H2O'],
'Count the change for the whole ion: Cr2O7^2- has two Cr atoms, so its change is 6, not 3. K^+ and Na^+ are spectator ions and are left out.',**S)

b.W('7.9',DD,'medium',4,'In basic solution, MnO4^- oxidises Br^- to BrO3^- and is itself changed to MnO2. Obtain the balanced ionic equation by the oxidation number method.',
'''Step 1. Skeleton (not balanced): MnO4^- + Br^- gives MnO2 + BrO3^-
Step 2. Oxidation numbers: Mn goes from +7 to +4 (decrease of 3). Br goes from –1 to +5 (increase of 6).
MnO4^- is the oxidant and Br^- is the reductant.
Step 3. To make decrease = increase, take 2 MnO4^- for 1 Br^-:
2MnO4^- + Br^- gives 2MnO2 + BrO3^-
Step 4. Charge on the left = –3. Charge on the right = –1. The medium is basic, so add 2OH^- on the right.
Step 5. Balance H by adding 1 H2O on the left.
Balanced equation:
2MnO4^-(aq) + Br^-(aq) + H2O(l) → 2MnO2(s) + BrO3^-(aq) + 2OH^-(aq)
Check: O = 8 + 1 = 9 on the left and 4 + 3 + 2 = 9 on the right.''',
['from +7 to +4','from –1 to +5','MnO4^- is the oxidant','2OH^-','2MnO4^-(aq) + Br^-(aq) + H2O(l) → 2MnO2(s) + BrO3^-(aq) + 2OH^-(aq) / 2MnO4^- + Br^- + H2O → 2MnO2 + BrO3^- + 2OH^-'],
'In basic medium balance the charge with OH^-, never with H^+. Then use H2O to balance hydrogen.',**S)

b.W('7.10',DD,'medium',5,'MnO4^- oxidises I^- to I2 in basic solution, and MnO2 is formed. Balance this reaction by the half reaction method.',
'''Oxidation half: balance I, then add electrons.
2I^-(aq) → I2(s) + 2e^-
Reduction half: start with MnO4^- forming MnO2. Balance O with 2H2O on the right and H with 4H^+ on the left.
The medium is basic, so add 4OH^- to both sides. 4H^+ and 4OH^- make 4H2O. Cancel 2H2O and add electrons:
MnO4^-(aq) + 2H2O(l) + 3e^- → MnO2(s) + 4OH^-(aq)
Make the electrons equal (6): multiply the oxidation half by 3 and the reduction half by 2.
6I^-(aq) → 3I2(s) + 6e^-
2MnO4^-(aq) + 4H2O(l) + 6e^- → 2MnO2(s) + 8OH^-(aq)
Add the two halves and cancel 6e^-:
6I^-(aq) + 2MnO4^-(aq) + 4H2O(l) → 3I2(s) + 2MnO2(s) + 8OH^-(aq)
Check: charge is –8 on both sides, and O is 12 on both sides.''',
['2I^-(aq) → I2(s) + 2e^- / 2I^- → I2 + 2e^-','MnO4^-(aq) + 2H2O(l) + 3e^- → MnO2(s) + 4OH^-(aq) / MnO4^- + 2H2O + 3e^- → MnO2 + 4OH^-','multiply the oxidation half by 3','6I^-(aq) + 2MnO4^-(aq) + 4H2O(l) → 3I2(s) + 2MnO2(s) + 8OH^-(aq) / 6I^- + 2MnO4^- + 4H2O → 3I2 + 2MnO2 + 8OH^-'],
'Balance each half first as if in acid, then add OH^- equal to H^+ on both sides. No H^+ should be left in a basic medium equation.',**S)

# ---------- Exercises ----------
b.W('7.1',BB,'easy',4,'Calculate the oxidation number of the element named for each species.\n(a) P in NaH2PO4\n(b) S in NaHSO4\n(c) P in H4P2O7\n(d) Mn in K2MnO4\n(e) O in CaO2\n(f) B in NaBH4\n(g) S in H2S2O7\n(h) S in KAl(SO4)2·12H2O',
'''Let the unknown oxidation number be x. The sum for a neutral compound is zero.
(a) (+1) + 2(+1) + x + 4(–2) = 0, so P = +5
(b) (+1) + (+1) + x + 4(–2) = 0, so S = +6
(c) 4(+1) + 2x + 7(–2) = 0, so P = +5
(d) 2(+1) + x + 4(–2) = 0, so Mn = +6
(e) Ca is +2: (+2) + 2x = 0, so O = –1 (CaO2 is a peroxide)
(f) H is –1 in this hydride: (+1) + x + 4(–1) = 0, so B = +3
(g) 2(+1) + 2x + 7(–2) = 0, so S = +6
(h) (+1) + (+3) + 2x + 8(–2) = 0, so S = +6 (the 12 H2O molecules add up to zero)''',
['P = +5','S = +6','Mn = +6','O = –1','B = +3','peroxide'],
'Two traps: oxygen is –1 in peroxides such as CaO2, and hydrogen is –1 in hydrides such as NaBH4.')

b.W('7.2',BB,'hard',5,'Find the average oxidation number of the element named for each species. Then use the structure to explain each value.\n(a) I in KI3\n(b) S in H2S4O6\n(c) Fe in Fe3O4\n(d) C in CH3CH2OH\n(e) C in CH3COOH',
'''(a) (+1) + 3x = 0, so average I = –1/3.
KI3 has K^+ and I3^-. In I3^-, an I2 molecule is joined to an I^- ion. So two I atoms are 0 and one is –1.
(b) 2(+1) + 4x + 6(–2) = 0, so average S = +2.5.
The structure is HO3S–S–S–SO3H. The two end S atoms are +5 each and the two middle S atoms are 0.
(c) 3x + 4(–2) = 0, so average Fe = +8/3.
Fe3O4 is FeO·Fe2O3. One Fe is +2 and two Fe are +3.
(d) C2H6O: 2x + 6(+1) + (–2) = 0, so average C = –2.
The C of CH3 is –3 and the C of CH2OH is –1.
(e) C2H4O2: 2x + 4(+1) + 2(–2) = 0, so average C = 0.
The C of CH3 is –3 and the C of COOH is +3.
A fraction is only an average. Each single atom has a whole number.''',
['–1/3','+2.5 / 2.5 / 5/2','+8/3','two end S atoms are +5 / +5','One Fe is +2 and two Fe are +3','average C = –2','average C = 0'],
'Electrons are not transferred in fractions. A fractional or unexpected value means that atoms of the same element are in different surroundings. A C–C or S–S bond adds zero to both atoms.')

b.W('7.3',BB,'medium',5,'Use oxidation numbers to show that each of these is a redox reaction.\n(a) CuO(s) + H2(g) → Cu(s) + H2O(g)\n(b) Fe2O3(s) + 3CO(g) → 2Fe(s) + 3CO2(g)\n(c) 4BCl3(g) + 3LiAlH4(s) → 2B2H6(g) + 3LiCl(s) + 3AlCl3(s)\n(d) 2K(s) + F2(g) → 2K^+F^-(s)\n(e) 4NH3(g) + 5O2(g) → 4NO(g) + 6H2O(g)\nFor (c), use the simple rule: H is –1 when bonded to a metal (LiAlH4) and +1 when bonded to a non-metal (B2H6).',
'''A reaction is redox if one oxidation number goes up and another goes down.
(a) Cu: +2 to 0, so CuO is reduced. H: 0 to +1, so H2 is oxidised.
(b) Fe: +3 to 0, so Fe2O3 is reduced. C: +2 to +4, so CO is oxidised.
(c) B: +3 to –3, so BCl3 is reduced. H: –1 to +1, so LiAlH4 is oxidised.
(d) K: 0 to +1, so K is oxidised. F: 0 to –1, so F2 is reduced.
(e) N: –3 to +2, so NH3 is oxidised. O: 0 to –2, so O2 is reduced.
In every reaction oxidation and reduction take place together, so all five are redox reactions.''',
['CuO is reduced','H2 is oxidised','CO is oxidised','BCl3 is reduced','K is oxidised','NH3 is oxidised'],
'Part (c) depends on the simple rule for hydrogen. By electronegativity, H (2.2) is slightly more negative than B (2.0), so H is really –1 and B is +3 in B2H6. Then no oxidation number changes in (c), and it is an exchange of H and Cl.')

b.W('7.4',BB,'medium',2,'Ice reacts with fluorine gas to form hydrogen fluoride and HOF:\nH2O(s) + F2(g) → HF(g) + HOF(g)\nProve with oxidation numbers that this is a redox reaction.',
'''Fluorine is the most electronegative element, so it is –1 in all its compounds.
In H2O: H = +1, O = –2. In F2: F = 0.
In HF: H = +1, F = –1.
In HOF: H = +1, F = –1, so O = 0.
F goes from 0 to –1 (in both HF and HOF). F2 is reduced and is the oxidising agent.
O goes from –2 to 0 (in HOF). H2O is oxidised and is the reducing agent.
Both changes take place together, so it is a redox reaction.''',
['F goes from 0 to –1','O goes from –2 to 0','F2 is reduced','H2O is oxidised'],
'In HOF oxygen is not –2. Fluorine takes –1 and hydrogen takes +1, which leaves 0 for oxygen.')

b.W('7.5',BB,'hard',5,'Use the usual rules to find the oxidation number of S in H2SO5, Cr in Cr2O7^2- and N in NO3^-. Draw the structure of each species. In which case do the usual rules give an impossible value, and how does the structure correct it?',
'''H2SO5 by the usual rules: 2(+1) + x + 5(–2) = 0, so x = +8.
This is impossible. Sulphur has only 6 valence electrons, so its maximum is +6.
The structure is HO–SO2–O–O–H. It has one peroxide (O–O) bond. The two peroxide O atoms are –1 each and the other three O atoms are –2.
Correct value: 2(+1) + x + 3(–2) + 2(–1) = 0, so S = +6.
Cr2O7^2-: 2x + 7(–2) = –2, so Cr = +6.
In the structure two CrO3 units share one O atom (Cr–O–Cr). There is no O–O bond, so +6 is right.
NO3^-: x + 3(–2) = –1, so N = +5.
N is bonded to three O atoms. There is no O–O bond, so +5 is right.
So the wrong value appears only for H2SO5, because of its peroxide bond.''',
['+8','maximum is +6','peroxide','S = +6','Cr = +6','N = +5'],
'If a calculated oxidation number is higher than the number of valence electrons, look for an O–O bond in the molecule.',aimg='c11-7-N05s')

b.W('7.6',BB,'easy',3,'Give the chemical formula of each compound:\n(a) mercury(II) chloride\n(b) nickel(II) sulphate\n(c) tin(IV) oxide\n(d) thallium(I) sulphate\n(e) iron(III) sulphate\n(f) chromium(III) oxide',
'''The Roman number gives the charge on the metal ion. Balance it with Cl^-, SO4^2- or O^2-.
(a) Hg^2+ and 2Cl^-: HgCl2
(b) Ni^2+ and SO4^2-: NiSO4
(c) Sn^4+ and 2O^2-: SnO2
(d) 2Tl^+ and SO4^2-: Tl2SO4
(e) 2Fe^3+ and 3SO4^2-: Fe2(SO4)3
(f) 2Cr^3+ and 3O^2-: Cr2O3''',
['HgCl2','NiSO4','SnO2','Tl2SO4','Fe2(SO4)3','Cr2O3'],
'The Roman number is a charge per metal atom. It is not the number of metal atoms in the formula.')

b.W('7.7',BB,'medium',5,'Give one substance for each oxidation state:\n(i) of carbon, from –4 to +4\n(ii) of nitrogen, from –3 to +5',
'''(i) Carbon (average value in the molecule)
–4: CH4
–3: C2H6
–2: C2H4 or CH3Cl
–1: C2H2
0: CH2Cl2 or C6H12O6
+1: C6Cl6 or OHC–CHO
+2: CO or CHCl3
+3: C2Cl6 or oxalic acid, HOOC–COOH
+4: CO2 or CCl4
(ii) Nitrogen
–3: NH3
–2: N2H4
–1: NH2OH or N2H2
0: N2
+1: N2O
+2: NO
+3: N2O3 or HNO2
+4: NO2 or N2O4
+5: N2O5 or HNO3''',
['CH4','CO2 / CCl4','CO / CHCl3','NH3','N2H4','N2O','NO2 / N2O4','HNO3 / N2O5'],
'Carbon has 4 valence electrons, so it ranges from –4 to +4. Nitrogen has 5, so it ranges from –3 (gain of 3) to +5 (loss of 5). Many other examples are also correct.')

b.W('7.8',BB,'medium',3,'SO2 and H2O2 can behave as oxidising agents and also as reducing agents. O3 and HNO3 behave only as oxidising agents. Explain the difference using oxidation numbers.',
'''A species can do both jobs only if its key element is in a middle oxidation state.
SO2: S is +4. Sulphur can range from –2 to +6. So S can go up (SO2 is a reducing agent) or go down (SO2 is an oxidising agent).
H2O2: O is –1. Oxygen can go up to 0 in O2 or go down to –2 in H2O. So H2O2 can also do both.
HNO3: N is +5, its highest oxidation state. It can only go down. So HNO3 is only an oxidising agent.
O3: O is 0. It can go down to –1 or –2. It does not go up in ordinary reactions, because oxygen is positive only with fluorine. So O3 is only an oxidising agent.''',
['S is +4','O is –1','N is +5','highest oxidation state','can only go down','middle oxidation state / intermediate oxidation state'],
'Highest state: only an oxidant. Lowest state: only a reductant. Middle state: both.')

b.W('7.9',AA,'hard',4,'Two reactions can be written in a short form:\n(a) 6CO2(g) + 6H2O(l) → C6H12O6(aq) + 6O2(g)\n(b) O3(g) + H2O2(l) → H2O(l) + 2O2(g)\nBut these longer forms describe them better:\n(a) 6CO2(g) + 12H2O(l) → C6H12O6(aq) + 6H2O(l) + 6O2(g)\n(b) O3(g) + H2O2(l) → H2O(l) + O2(g) + O2(g)\nWhy are the longer forms better? Name a technique that can be used to study the path of these reactions.',
'''(a) Photosynthesis takes place in steps. First, water is split:
12H2O → 6O2 + 24H^+ + 24e^-
Then CO2 is reduced to glucose, and new water is formed:
6CO2 + 24H^+ + 24e^- → C6H12O6 + 6H2O
So 12 H2O are used and 6 H2O are formed. The longer form shows this. It also shows that all the O2 comes from water: 6O2 needs 12 O atoms, and 6H2O has only 6.
(b) Two O2 molecules come from two different sources. One comes from O3 and the other from H2O2:
O3 → O2 + O
H2O2 + O → H2O + O2
Writing O2 + O2 shows the two sources.
Technique: the tracer technique, using an isotope such as ^18O. For (a) use water labelled with ^18O (H2^18O): the O2 formed contains ^18O. For (b) label H2O2 or O3 with ^18O and see which O2 contains it.''',
['O2 comes from water','12 H2O are used and 6 H2O are formed / water is formed','One comes from O3 and the other from H2O2','tracer technique / isotope / isotopic labelling','^18O / 18O'],
'A balanced equation in the simplest ratio does not show the path. Labelled atoms show where each atom goes.')

b.W('7.10',AA,'easy',2,'AgF2 is an unstable compound. If it is made, it acts as a very powerful oxidising agent. Explain why.',
'''In AgF2, silver is in the +2 oxidation state (Ag^2+, 4d^9).
The +2 state is very unstable for silver. The stable state is +1 (Ag^+, 4d^10, a completely filled d subshell).
So Ag^2+ easily gains one electron:
Ag^2+ + e^- → Ag^+
A species that takes electrons easily is a strong oxidising agent. So AgF2 is a very strong oxidising agent.''',
['+2 oxidation state / +2 state','The stable state is +1 / +1','gains one electron / Ag^2+ + e^- → Ag^+','completely filled / 4d^10'],
'An element in an unusually high, unstable oxidation state tries to go back to its stable state by taking electrons.')

b.W('7.11',CC,'medium',3,'When an oxidising agent reacts with a reducing agent, excess reducing agent gives a product with a lower oxidation state, and excess oxidising agent gives a product with a higher oxidation state. Support this statement with three examples.',
'''Example 1: carbon (reducing agent) and oxygen (oxidising agent)
Excess carbon: 2C + O2 → 2CO (C is +2)
Excess oxygen: C + O2 → CO2 (C is +4)
Example 2: phosphorus (reducing agent) and chlorine (oxidising agent)
Excess phosphorus: P4 + 6Cl2 → 4PCl3 (P is +3)
Excess chlorine: P4 + 10Cl2 → 4PCl5 (P is +5)
Example 3: sodium (reducing agent) and oxygen (oxidising agent)
Excess sodium: 4Na + O2 → 2Na2O (O is –2)
Excess oxygen: 2Na + O2 → Na2O2 (O is –1)
In each case the higher oxidation state forms when the oxidising agent is in excess.''',
['2C + O2 → 2CO','C + O2 → CO2','P4 + 6Cl2 → 4PCl3 / PCl3','P4 + 10Cl2 → 4PCl5 / PCl5','4Na + O2 → 2Na2O / Na2O','2Na + O2 → Na2O2 / Na2O2'],
'In the sodium example the oxidation state that changes is that of oxygen: –1 in Na2O2 is higher than –2 in Na2O. Sodium is +1 in both.')

b.W('7.12',DD,'hard',5,'Explain these observations.\n(a) Both acidic and alkaline KMnO4 can oxidise toluene, C6H5CH3. Yet KMnO4 in alcohol, without added acid or alkali, is chosen to prepare benzoic acid. Why? Write the balanced redox equation in which MnO2 is formed.\n(b) A mixture containing a chloride gives colourless, sharp-smelling HCl gas with concentrated H2SO4. A mixture containing a bromide gives red vapour of bromine. Why?',
'''(a) Reasons:
1. No acid or alkali has to be added, which saves cost. OH^- ions are formed in the reaction itself.
2. Toluene does not dissolve in water. Alcohol mixes with toluene and also dissolves some KMnO4. Reactants in the same phase (homogeneous medium) react faster.
Balanced equation:
C6H5CH3 + 2MnO4^- → C6H5COO^- + 2MnO2 + H2O + OH^-
Benzoic acid, C6H5COOH, is obtained by adding dilute acid to the benzoate.
(b) First, H2SO4 displaces the more volatile acid:
2NaCl + 2H2SO4 → 2NaHSO4 + 2HCl
2NaBr + 2H2SO4 → 2NaHSO4 + 2HBr
HCl is a weak reducing agent. It cannot reduce concentrated H2SO4, so HCl gas comes out.
HBr is a stronger reducing agent. It reduces H2SO4 to SO2 and is oxidised to Br2:
2HBr + H2SO4 → Br2 + SO2 + 2H2O
So red vapour of bromine is seen.''',
['No acid or alkali has to be added / OH^- ions are formed in the reaction itself','homogeneous medium / same phase','C6H5CH3 + 2MnO4^- → C6H5COO^- + 2MnO2 + H2O + OH^-','HCl is a weak reducing agent','HBr is a stronger reducing agent','2HBr + H2SO4 → Br2 + SO2 + 2H2O'],
'In (a) each CH3 carbon goes from –3 to +3 (loses 6 electrons), and each Mn goes from +7 to +4 (gains 3), so the ratio is 1 : 2. In (b) reducing power is HBr > HCl.')

b.W('7.13',AA,'medium',5,'For each reaction, name the substance oxidised, the substance reduced, the oxidising agent and the reducing agent.\n(a) 2AgBr(s) + C6H6O2(aq) → 2Ag(s) + 2HBr(aq) + C6H4O2(aq)\n(b) HCHO(l) + 2[Ag(NH3)2]^+(aq) + 3OH^-(aq) → 2Ag(s) + HCOO^-(aq) + 4NH3(aq) + 2H2O(l)\n(c) HCHO(l) + 2Cu^2+(aq) + 5OH^-(aq) → Cu2O(s) + HCOO^-(aq) + 3H2O(l)\n(d) N2H4(l) + 2H2O2(l) → N2(g) + 4H2O(l)\n(e) Pb(s) + PbO2(s) + 2H2SO4(aq) → 2PbSO4(s) + 2H2O(l)',
'''The substance oxidised is the reducing agent. The substance reduced is the oxidising agent.
(a) C6H6O2 loses hydrogen: oxidised, reducing agent. AgBr (Ag +1 to 0): reduced, oxidising agent.
(b) HCHO (C 0 to +2): oxidised, reducing agent. [Ag(NH3)2]^+ (Ag +1 to 0): reduced, oxidising agent.
(c) HCHO (C 0 to +2): oxidised, reducing agent. Cu^2+ (Cu +2 to +1): reduced, oxidising agent.
(d) N2H4 (N –2 to 0): oxidised, reducing agent. H2O2 (O –1 to –2): reduced, oxidising agent.
(e) Pb (0 to +2): oxidised, reducing agent. PbO2 (Pb +4 to +2): reduced, oxidising agent.''',
['C6H6O2 loses hydrogen: oxidised / C6H6O2 is oxidised','AgBr','HCHO (C 0 to +2): oxidised / HCHO is oxidised','[Ag(NH3)2]^+','Cu^2+','N2H4','H2O2','PbO2'],
'Name the whole substance as the agent, not just the atom. In (e), H2SO4 is not the oxidising agent, because S stays at +6.')

b.W('7.14',BB,'medium',3,'Thiosulphate ion gives different products with two halogens:\n2S2O3^2-(aq) + I2(s) → S4O6^2-(aq) + 2I^-(aq)\nS2O3^2-(aq) + 4Br2(l) + 5H2O(l) → 2SO4^2-(aq) + 8Br^-(aq) + 10H^+(aq)\nWhy does the same reducing agent behave differently?',
'''Find the average oxidation number of S:
S2O3^2-: 2x – 6 = –2, so S = +2
S4O6^2-: 4x – 12 = –2, so S = +2.5
SO4^2-: x – 8 = –2, so S = +6
I2 raises S only from +2 to +2.5.
Br2 raises S from +2 to +6.
Br2 is a stronger oxidising agent than I2 (Br is above I in group 17 and gains electrons more easily).
So bromine oxidises thiosulphate all the way to sulphate, but iodine, a weaker oxidising agent, stops at tetrathionate.''',
['S = +2','S = +2.5 / +2.5','S = +6 / +6','Br2 is a stronger oxidising agent than I2','sulphate','tetrathionate'],
'The product of a reducing agent depends on the strength of the oxidising agent used. Some copies of the book print 2Br2 and 4Br^-; the correct values are 4Br2 and 8Br^-, because two S atoms lose 8 electrons.')

b.W('7.15',CC,'medium',5,'Use reactions to prove these two statements.\n(i) Fluorine is the strongest oxidising agent among the halogens.\n(ii) Hydroiodic acid, HI, is the strongest reducing agent among the hydrohalic acids.',
'''(i) A stronger oxidising agent takes electrons from the ions of a weaker one. F2 displaces all the other halogens from their ions:
F2(g) + 2Cl^-(aq) → 2F^-(aq) + Cl2(g)
F2(g) + 2Br^-(aq) → 2F^-(aq) + Br2(l)
F2(g) + 2I^-(aq) → 2F^-(aq) + I2(s)
Cl2 displaces only Br2 and I2, and Br2 displaces only I2. No halogen can displace F2 from F^-. So the oxidising power is F2 > Cl2 > Br2 > I2.
(ii) HI and HBr reduce concentrated H2SO4, but HCl and HF do not:
2HI + H2SO4 → I2 + SO2 + 2H2O
2HBr + H2SO4 → Br2 + SO2 + 2H2O
I^- reduces Cu^2+ to Cu^+, but Br^- does not:
2Cu^2+(aq) + 4I^-(aq) → Cu2I2(s) + I2(s)
So HI is stronger than HBr, and the reducing power is HI > HBr > HCl > HF.''',
['F2 displaces all the other halogens / F2(g) + 2Cl^-(aq) → 2F^-(aq) + Cl2(g)','F2 > Cl2 > Br2 > I2','2HI + H2SO4 → I2 + SO2 + 2H2O','2Cu^2+(aq) + 4I^-(aq) → Cu2I2(s) + I2(s) / I^- reduces Cu^2+','HI > HBr > HCl > HF'],
'The two orders are opposite: the stronger the halogen is as an oxidant, the weaker its ion is as a reductant. F2 also attacks water, so these displacements are only written for comparison.')

b.W('7.16',BB,'medium',3,'This reaction is given for the perxenate ion:\nXeO6^4-(aq) + 2F^-(aq) + 6H^+(aq) → XeO3(g) + F2(g) + 3H2O(l)\nTaking the reaction as written, explain why it takes place. What does it tell you about the compound Na4XeO6, which contains this ion?',
'''Oxidation number of Xe: in XeO6^4-, x – 12 = –4, so Xe = +8. In XeO3, x – 6 = 0, so Xe = +6.
Xe goes from +8 to +6, so XeO6^4- is reduced.
F goes from –1 to 0, so F^- is oxidised.
The reaction takes place because XeO6^4- takes electrons from F^-. For this it must be a stronger oxidising agent than F2.
F2 itself is one of the strongest oxidising agents.
Conclusion: Na4XeO6 is a very strong oxidising agent.''',
['from +8 to +6','from –1 to 0','XeO6^4- is reduced','F^- is oxidised','stronger oxidising agent than F2','Na4XeO6 is a very strong oxidising agent / very strong oxidising agent'],
'In a redox reaction the oxidant on the left is stronger than the oxidant on the right. Measured values (about 2.4 V for perxenate in acid, 2.87 V for F2) show that perxenate is a very strong oxidant, but this reaction is not expected under standard conditions.')

b.W('7.17',CC,'medium',3,'Look at these four experiments:\n(a) H3PO2(aq) + 4AgNO3(aq) + 2H2O(l) → H3PO4(aq) + 4Ag(s) + 4HNO3(aq)\n(b) H3PO2(aq) + 2CuSO4(aq) + 2H2O(l) → H3PO4(aq) + 2Cu(s) + 2H2SO4(aq)\n(c) C6H5CHO(l) + 2[Ag(NH3)2]^+(aq) + 3OH^-(aq) → C6H5COO^-(aq) + 2Ag(s) + 4NH3(aq) + 2H2O(l)\n(d) C6H5CHO(l) with Cu^2+(aq) and OH^-(aq): no change is seen\nWhat do they tell you about Ag^+ and Cu^2+ ions?',
'''(a) and (b): H3PO2 is oxidised to H3PO4. Ag^+ is reduced to Ag and Cu^2+ is reduced to Cu. So both ions can act as oxidising agents with H3PO2, a strong reducing agent.
(c): Ag^+, as [Ag(NH3)2]^+, oxidises benzaldehyde to benzoate ion.
(d): Cu^2+ cannot oxidise benzaldehyde.
Conclusion: Ag^+ is a stronger oxidising agent than Cu^2+.''',
['H3PO2 is oxidised to H3PO4 / H3PO2 is oxidised','both ions can act as oxidising agents','oxidises benzaldehyde to benzoate ion / oxidises benzaldehyde','Cu^2+ cannot oxidise benzaldehyde','Ag^+ is a stronger oxidising agent than Cu^2+'],
'Standard electrode potentials agree: Ag^+ to Ag is +0.80 V and Cu^2+ to Cu is +0.34 V. Some copies of the book print H2SO4 without the 2 in (b); the correct value is 2H2SO4.')

b.W('7.18',DD,'hard',5,'Balance these redox reactions by the ion-electron (half reaction) method.\n(a) MnO4^- + I^- gives MnO2(s) + I2(s), in basic medium\n(b) MnO4^- + SO2(g) gives Mn^2+ + HSO4^-, in acidic medium\n(c) H2O2 + Fe^2+ gives Fe^3+ + H2O, in acidic medium\n(d) Cr2O7^2- + SO2(g) gives Cr^3+ + SO4^2-, in acidic medium',
'''(a) Oxidation: 2I^- → I2 + 2e^- (× 3)
Reduction: MnO4^- + 2H2O + 3e^- → MnO2 + 4OH^- (× 2)
Add:
2MnO4^- + 6I^- + 4H2O → 2MnO2 + 3I2 + 8OH^-
(b) Oxidation: SO2 + 2H2O → HSO4^- + 3H^+ + 2e^- (× 5)
Reduction: MnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O (× 2)
Add and cancel H^+ and H2O:
2MnO4^- + 5SO2 + 2H2O + H^+ → 2Mn^2+ + 5HSO4^-
(c) Oxidation: Fe^2+ → Fe^3+ + e^- (× 2)
Reduction: H2O2 + 2H^+ + 2e^- → 2H2O
Add:
H2O2 + 2Fe^2+ + 2H^+ → 2Fe^3+ + 2H2O
(d) Oxidation: SO2 + 2H2O → SO4^2- + 4H^+ + 2e^- (× 3)
Reduction: Cr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O
Add and cancel H^+ and H2O:
Cr2O7^2- + 3SO2 + 2H^+ → 2Cr^3+ + 3SO4^2- + H2O''',
['2MnO4^- + 6I^- + 4H2O → 2MnO2 + 3I2 + 8OH^-','2MnO4^- + 5SO2 + 2H2O + H^+ → 2Mn^2+ + 5HSO4^-','H2O2 + 2Fe^2+ + 2H^+ → 2Fe^3+ + 2H2O','Cr2O7^2- + 3SO2 + 2H^+ → 2Cr^3+ + 3SO4^2- + H2O'],
'After adding the halves, cancel H^+ and H2O that appear on both sides. Then check both atoms and charge.')

b.W('7.19',DD,'hard',5,'All these reactions take place in basic medium. Balance each one by the ion-electron method and by the oxidation number method. Also name the oxidising agent and the reducing agent.\n(a) P4(s) + OH^- gives PH3(g) + H2PO2^-\n(b) N2H4(l) + ClO3^- gives NO(g) + Cl^-\n(c) Cl2O7(g) + H2O2(aq) gives ClO2^- + O2(g)',
'''(a) Ion-electron method:
P4 + 12H2O + 12e^- → 4PH3 + 12OH^-
P4 + 8OH^- → 4H2PO2^- + 4e^- (× 3)
Add and divide by 4:
P4 + 3OH^- + 3H2O → PH3 + 3H2PO2^-
Oxidation number method: P goes from 0 to –3 (gains 3) and from 0 to +1 (loses 1). So PH3 : H2PO2^- = 1 : 3. Add 3OH^- on the left for charge, then 3H2O on the left for H. The same equation is obtained.
P4 is both the oxidising agent and the reducing agent.
(b) Ion-electron method:
N2H4 + 8OH^- → 2NO + 6H2O + 8e^- (× 3)
ClO3^- + 3H2O + 6e^- → Cl^- + 6OH^- (× 4)
Add and cancel:
3N2H4 + 4ClO3^- → 6NO + 4Cl^- + 6H2O
Oxidation number method: each N goes from –2 to +2, so N2H4 loses 8 electrons. Cl goes from +5 to –1, so ClO3^- gains 6. The ratio is 3 : 4. Add 6H2O on the right. The same equation is obtained.
Oxidising agent: ClO3^-. Reducing agent: N2H4.
(c) Ion-electron method:
Cl2O7 + 3H2O + 8e^- → 2ClO2^- + 6OH^-
H2O2 + 2OH^- → O2 + 2H2O + 2e^- (× 4)
Add and cancel:
Cl2O7 + 4H2O2 + 2OH^- → 2ClO2^- + 4O2 + 5H2O
Oxidation number method: each Cl goes from +7 to +3, so Cl2O7 gains 8 electrons. Each O of H2O2 goes from –1 to 0, so H2O2 loses 2. The ratio is 1 : 4. Add 2OH^- on the left for charge and 5H2O on the right. The same equation is obtained.
Oxidising agent: Cl2O7. Reducing agent: H2O2.''',
['P4 + 3OH^- + 3H2O → PH3 + 3H2PO2^-','P4 is both the oxidising agent and the reducing agent / P4 is both','3N2H4 + 4ClO3^- → 6NO + 4Cl^- + 6H2O','Oxidising agent: ClO3^- / ClO3^- is the oxidising agent','Cl2O7 + 4H2O2 + 2OH^- → 2ClO2^- + 4O2 + 5H2O','Reducing agent: H2O2 / H2O2 is the reducing agent'],
'Some copies of the book print HPO2^- in (a); the correct ion is H2PO2^-. They also show H^+ as a product in (c), but in basic medium H^+ joins OH^- to form water.')

b.W('7.20',CC,'medium',3,'What can you learn from this reaction of cyanogen gas?\n(CN)2(g) + 2OH^-(aq) → CN^-(aq) + CNO^-(aq) + H2O(l)',
'''Take N = –3 in all the species.
(CN)2: 2x + 2(–3) = 0, so C = +3
CN^-: x – 3 = –1, so C = +2
CNO^-: x – 3 – 2 = –1, so C = +4
Information from the reaction:
1. Carbon goes from +3 to +2 and also from +3 to +4. So cyanogen is reduced and oxidised at the same time.
2. It is a disproportionation reaction, which is a type of redox reaction.
3. It takes place in basic medium.
4. Cyanogen behaves like a halogen (it is a pseudohalogen). Compare:
Cl2 + 2OH^- → Cl^- + ClO^- + H2O''',
['C = +3','C = +2','C = +4','disproportionation','basic medium','pseudohalogen / behaves like a halogen'],
'The ion CNO^- here is cyanate, usually written OCN^-. The splitting of (CN)2 into CN^- and CNO^- is just like the splitting of Cl2 into Cl^- and ClO^-.')

b.W('7.21',DD,'medium',3,'In aqueous solution Mn^3+ is unstable. It disproportionates to Mn^2+ and MnO2, and H^+ ions are also formed. Work out the balanced ionic equation.',
'''Oxidation half (Mn +3 to +4):
Mn^3+ + 2H2O → MnO2 + 4H^+ + e^-
Reduction half (Mn +3 to +2):
Mn^3+ + e^- → Mn^2+
The electrons are equal, so add the two halves:
2Mn^3+(aq) + 2H2O(l) → MnO2(s) + Mn^2+(aq) + 4H^+(aq)
Check: charge on the left = +6; charge on the right = +2 + 4 = +6.''',
['Mn^3+ + 2H2O → MnO2 + 4H^+ + e^-','Mn^3+ + e^- → Mn^2+','2Mn^3+(aq) + 2H2O(l) → MnO2(s) + Mn^2+(aq) + 4H^+(aq) / 2Mn^3+ + 2H2O → MnO2 + Mn^2+ + 4H^+'],
'One Mn^3+ ion gives an electron to another Mn^3+ ion. The two oxygen atoms of MnO2 come from water, and this is why H^+ is formed.')

b.W('7.22',BB,'easy',2,'From the elements Cs, Ne, I and F, choose the one that shows in its compounds:\n(a) only a negative oxidation state\n(b) only a positive oxidation state\n(c) both positive and negative oxidation states\n(d) neither a positive nor a negative oxidation state',
'''(a) F. It is the most electronegative element, so it shows only –1.
(b) Cs. It is a very electropositive alkali metal and shows only +1.
(c) I. It shows –1 with metals and hydrogen, and +1, +3, +5 and +7 with oxygen and more electronegative halogens.
(d) Ne. It is a noble gas with a complete octet and forms no compounds.''',
['(a) F','(b) Cs','(c) I','(d) Ne','most electronegative element','noble gas'],
'Iodine can be positive because F, Cl, Br and O are more electronegative than it. No element is more electronegative than fluorine.')

b.W('7.23',DD,'medium',3,'Chlorine is added to drinking water to kill germs, but extra chlorine is harmful. Sulphur dioxide is used to remove the extra chlorine. Write the balanced equation for this redox change in water.',
'''Skeleton (not balanced): Cl2 + SO2 gives Cl^- + SO4^2-
Reduction half:
Cl2 + 2e^- → 2Cl^-
Oxidation half (S +4 to +6):
SO2 + 2H2O → SO4^2- + 4H^+ + 2e^-
Add the two halves:
Cl2(aq) + SO2(aq) + 2H2O(l) → 2Cl^-(aq) + SO4^2-(aq) + 4H^+(aq)
Check: charge on the right = –2 – 2 + 4 = 0, the same as on the left.''',
['Cl2 + 2e^- → 2Cl^-','SO2 + 2H2O → SO4^2- + 4H^+ + 2e^-','Cl2(aq) + SO2(aq) + 2H2O(l) → 2Cl^-(aq) + SO4^2-(aq) + 4H^+(aq) / Cl2 + SO2 + 2H2O → 2Cl^- + SO4^2- + 4H^+ / Cl2 + SO2 + 2H2O → 2HCl + H2SO4'],
'SO2 is the reducing agent. It changes harmful Cl2 into harmless Cl^- ions.')

b.W('7.24',CC,'medium',3,'Use your knowledge of the periodic table.\n(a) Which non-metals can undergo disproportionation?\n(b) Name three metals that can undergo disproportionation.\nGive an example reaction for each metal.',
'''To disproportionate, an element needs at least three oxidation states, and it must start in the middle one.
(a) Non-metals: phosphorus (P4), sulphur (S8), chlorine (Cl2), bromine (Br2) and iodine (I2). For example, in alkali:
Cl2 + 2OH^- → Cl^- + ClO^- + H2O
Fluorine cannot do so, because it has no positive oxidation state.
(b) Metals (as ions in a middle oxidation state): copper, manganese and gallium.
2Cu^+(aq) → Cu^2+(aq) + Cu(s)
2Mn^3+(aq) + 2H2O(l) → Mn^2+(aq) + MnO2(s) + 4H^+(aq)
3Ga^+(aq) → Ga^3+(aq) + 2Ga(s)''',
['phosphorus / P4','sulphur / S8','chlorine / Cl2','copper / 2Cu^+(aq) → Cu^2+(aq) + Cu(s)','manganese','gallium / indium'],
'A free metal is in its lowest state (0), so it cannot disproportionate. It is the metal ion in a middle state, such as Cu^+, that does. Indium (In^+) is another correct example.')

b.W('7.25',EE,'medium',4,'The first step in making nitric acid by the Ostwald process is the oxidation of ammonia by oxygen to nitric oxide and steam. If only 10.00 g of ammonia and 20.00 g of oxygen are taken, what is the greatest mass of nitric oxide that can form?\nMolar masses: NH3 = 17.03, O2 = 32.00, NO = 30.01 g mol^-1.',
'''Balanced equation:
4NH3(g) + 5O2(g) → 4NO(g) + 6H2O(g)
Moles of NH3 = 10.00 ÷ 17.03 = 0.5872 mol
Moles of O2 = 20.00 ÷ 32.00 = 0.6250 mol
O2 needed for all the NH3 = (5 ÷ 4) × 0.5872 = 0.7340 mol
Only 0.6250 mol O2 is present, so O2 is the limiting reagent.
Moles of NO = (4 ÷ 5) × 0.6250 = 0.5000 mol
Mass of NO = 0.5000 mol × 30.01 g mol^-1 = 15.00 g''',
['4NH3(g) + 5O2(g) → 4NO(g) + 6H2O(g) / 4NH3 + 5O2 → 4NO + 6H2O','0.5872 mol / 0.587 mol / 0.588 mol','0.6250 mol / 0.625 mol','O2 is the limiting reagent / oxygen is the limiting reagent / O2 is limiting','0.5000 mol / 0.5 mol','15.00 g / 15.0 g / 15 g'],
'There are more moles of O2 than of NH3, but 5 mol O2 is needed for every 4 mol NH3, so O2 still runs out first.')

b.W('7.26',FF,'medium',5,'Use these standard reduction potentials to predict whether each pair will react under standard conditions. If it will, write the equation.\nBr2 to Br^-: +1.09 V\nAg^+ to Ag: +0.80 V\nFe^3+ to Fe^2+: +0.77 V\nI2 to I^-: +0.54 V\nCu^2+ to Cu: +0.34 V\nPairs:\n(a) Fe^3+(aq) and I^-(aq)\n(b) Ag^+(aq) and Cu(s)\n(c) Fe^3+(aq) and Cu(s)\n(d) Ag(s) and Fe^3+(aq)\n(e) Br2(aq) and Fe^2+(aq)',
'''E°_cell = E°(species reduced) – E°(species oxidised). The reaction is feasible if E°_cell is positive.
(a) E°_cell = 0.77 – 0.54 = +0.23 V. Feasible.
2Fe^3+(aq) + 2I^-(aq) → 2Fe^2+(aq) + I2(s)
(b) E°_cell = 0.80 – 0.34 = +0.46 V. Feasible.
2Ag^+(aq) + Cu(s) → 2Ag(s) + Cu^2+(aq)
(c) E°_cell = 0.77 – 0.34 = +0.43 V. Feasible.
2Fe^3+(aq) + Cu(s) → 2Fe^2+(aq) + Cu^2+(aq)
(d) E°_cell = 0.77 – 0.80 = –0.03 V. Not feasible.
(e) E°_cell = 1.09 – 0.77 = +0.32 V. Feasible.
Br2(aq) + 2Fe^2+(aq) → 2Br^-(aq) + 2Fe^3+(aq)''',
['+0.23 V / 0.23 V','+0.46 V / 0.46 V','+0.43 V / 0.43 V','–0.03 V','Not feasible','+0.32 V / 0.32 V'],
'The oxidised form with the higher E° reacts with the reduced form of the couple with the lower E°. Do not multiply E° when you multiply an equation.')

b.W('7.27',FF,'hard',4,'Predict the products at the cathode and at the anode when each of these is electrolysed.\n(i) Aqueous AgNO3 with silver electrodes\n(ii) Aqueous AgNO3 with platinum electrodes\n(iii) Dilute H2SO4 with platinum electrodes\n(iv) Aqueous CuCl2 with platinum electrodes\nStandard reduction potentials: Ag^+ to Ag = +0.80 V, Cu^2+ to Cu = +0.34 V, H2O to H2 = –0.83 V, O2 to H2O = +1.23 V, Cl2 to Cl^- = +1.36 V. In practice, forming O2 at platinum needs an extra voltage.',
'''At the cathode, the species with the higher reduction potential is reduced. At the anode, the species that loses electrons most easily is oxidised.
(i) Cathode, silver is deposited:
Ag^+ + e^- → Ag
Anode, the silver electrode dissolves:
Ag → Ag^+ + e^-
(ii) Cathode, silver is deposited:
Ag^+ + e^- → Ag
Anode, platinum does not react and NO3^- is not oxidised. Water gives O2:
2H2O → O2 + 4H^+ + 4e^-
(iii) Cathode, H2 is formed:
2H^+ + 2e^- → H2
Anode, SO4^2- is not oxidised. Water gives O2:
2H2O → O2 + 4H^+ + 4e^-
(iv) Cathode, copper is deposited:
Cu^2+ + 2e^- → Cu
Anode, Cl^- is oxidised before water because O2 needs an extra voltage. Cl2 is formed:
2Cl^- → Cl2 + 2e^-''',
['silver is deposited','the silver electrode dissolves / Ag → Ag^+ + e^-','Water gives O2 / 2H2O → O2 + 4H^+ + 4e^-','H2 is formed','copper is deposited','Cl2 is formed / 2Cl^- → Cl2 + 2e^-'],
'A silver anode takes part in the reaction, but a platinum anode does not. If the CuCl2 solution is very dilute, some O2 also forms at the anode.')

b.W('7.28',FF,'easy',2,'Arrange Al, Cu, Fe, Mg and Zn in the order in which one metal displaces another from its salt solution, starting with the metal that displaces all the others.\nStandard reduction potentials: Mg^2+ to Mg = –2.36 V, Al^3+ to Al = –1.66 V, Zn^2+ to Zn = –0.76 V, Fe^2+ to Fe = –0.44 V, Cu^2+ to Cu = +0.34 V.',
'''A metal with a lower (more negative) reduction potential loses electrons more easily. It displaces a metal with a higher reduction potential from its salt solution.
Order of E°: –2.36 < –1.66 < –0.76 < –0.44 < +0.34 V
So the displacement order is: Mg > Al > Zn > Fe > Cu
Mg displaces all the other four metals. Cu cannot displace any of them. For example:
Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s)''',
['more negative / lower','loses electrons more easily','Mg > Al > Zn > Fe > Cu'],
'More negative E° means a stronger reducing metal. Each metal displaces the metals that come after it in the order.')

b.W('7.29',FF,'easy',2,'Standard electrode potentials are given:\nK^+ to K = –2.93 V\nAg^+ to Ag = +0.80 V\nHg^2+ to Hg = +0.79 V\nMg^2+ to Mg = –2.37 V\nCr^3+ to Cr = –0.74 V\nWrite the five metals in order of increasing reducing power.',
'''The lower the reduction potential, the more easily the metal loses electrons, and the stronger it is as a reducing agent.
Order of E° from highest to lowest: +0.80 (Ag), +0.79 (Hg), –0.74 (Cr), –2.37 (Mg), –2.93 V (K)
Increasing reducing power: Ag < Hg < Cr < Mg < K''',
['The lower the reduction potential / lower reduction potential','more easily the metal loses electrons / loses electrons','Ag < Hg < Cr < Mg < K'],
'Reducing power increases as E° decreases, so K, with the most negative value, is the strongest reducing agent.')

b.W('7.30',FF,'medium',5,'Draw a galvanic cell based on this reaction and write its cell notation:\nZn(s) + 2Ag^+(aq) → Zn^2+(aq) + 2Ag(s)\nThen state:\n(i) which electrode is negatively charged\n(ii) what carries the current in the cell\n(iii) the reaction at each electrode',
'''The cell has a Zn rod in Zn^2+ solution and an Ag rod in Ag^+ solution. A salt bridge joins the solutions and a wire joins the rods.
Cell notation: Zn(s) | Zn^2+(aq) || Ag^+(aq) | Ag(s)
(i) The zinc electrode (anode) is negatively charged, because zinc leaves its electrons on the rod.
(ii) Electrons carry the current in the outer wire. They flow from zinc to silver. (Conventional current flows from silver to zinc.) Ions carry the current in the solutions and in the salt bridge.
(iii) Anode (oxidation):
Zn(s) → Zn^2+(aq) + 2e^-
Cathode (reduction):
2Ag^+(aq) + 2e^- → 2Ag(s)''',
['Zn(s) | Zn^2+(aq) || Ag^+(aq) | Ag(s)','zinc electrode (anode) is negatively charged / zinc electrode is negative','Electrons carry the current in the outer wire / electrons','Ions carry the current in the solutions / ions','Zn(s) → Zn^2+(aq) + 2e^- / Zn → Zn^2+ + 2e^-','2Ag^+(aq) + 2e^- → 2Ag(s) / Ag^+ + e^- → Ag'],
'In a galvanic cell oxidation takes place at the anode, and the anode is the negative electrode. Electrons never flow through the solution.',aimg='c11-7-N30s')
