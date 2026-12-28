import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-4','exemplar')
EC,PH,OX,MG,CA,KK,LN,AC=range(8)
LA='Long answer'

# ---------- MCQ-I ----------
b.M('1',EC,'easy','A transition element X forms an ion X^3+ with the configuration [Ar] 3d^5. Find the atomic number of X.',
 ['24','25','27','26'],3,
 'Argon has 18 electrons, so X^3+ has 18 + 5 = 23 electrons.\nThe atom X lost 3 electrons to form this ion, so X has 23 + 3 = 26 electrons.\nAtomic number = 26. X is iron: Fe is [Ar] 3d^6 4s^2 and Fe^3+ is [Ar] 3d^5.',
 ['Z = 24 is Cr, and Cr^3+ is 3d^3. Tip: write the ion of each choice and count its d electrons.','Z = 25 is Mn. Mn^2+ is 3d^5, but Mn^3+ is 3d^4. Tip: use the charge given in the question, +3.','Z = 27 is Co, and Co^3+ is 3d^6. Tip: total electrons in the ion + charge = atomic number.'])
b.M('2',OX,'medium','In compounds, Cu(II) has the configuration 3d^9 and Cu(I) has 3d^10. Which statement about their stability in water is right?',
 ['Cu(I) is more stable than Cu(II).','Cu(II) is more stable than Cu(I).','Cu(I) and Cu(II) have the same stability.','No comparison is possible, because only the anion decides the stability.'],1,
 'From the configuration alone, 3d^10 looks better. But the small Cu^2+ ion with its higher charge has a much more negative hydration enthalpy than Cu^+.\nThis energy more than pays for the second ionisation enthalpy of copper. So Cu(II) is more stable in water, and Cu^+ changes into Cu^2+ and Cu.',
 ['This uses only the full 3d^10 subshell and forgets hydration. Tip: for ions in water, always think of the hydration enthalpy.','If they were equally stable, Cu^+ would not disproportionate in water, but it does. Tip: remember 2Cu^+ → Cu^2+ + Cu.','The anion has some effect in solids, but in water the hydration of the metal ion decides. Tip: Cu^2+ is the common ion in copper solutions.'])
b.M('3',PH,'medium','The table gives the metallic radius and the molar mass of four metals.\nFe: 126 pm, 55.8 g mol^-1\nCo: 125 pm, 58.9 g mol^-1\nNi: 125 pm, 58.7 g mol^-1\nCu: 128 pm, 63.5 g mol^-1\nWhich metal is expected to have the highest density?',
 ['Cu','Fe','Co','Ni'],0,
 'Density = mass ÷ volume, and the volume of an atom depends on r^3. So compare molar mass ÷ r^3.\nTaking Fe as 1.00, the values are: Co 1.08, Ni 1.08 and Cu 1.09.\nThe radii are nearly equal, but Cu has clearly the heaviest atoms. So Cu has the highest density (about 8.9 g cm^-3).',
 ['Fe has the lightest atoms here and almost the same radius as the others. Tip: nearly equal sizes means that the mass decides.','Co has a small radius, but its atoms are lighter than Cu atoms. Tip: compare mass ÷ r^3, not only r.','Ni comes very close, but its mass is lower than that of Cu. Tip: from Ti to Cu, the density generally rises.'],time=120)
b.M('4',MG,'easy','Many salts of transition metals are coloured because the metal ion has unpaired d electrons. Use this idea to predict which solid is coloured.',
 ['ZnF2','Ag2SO4','CuF2','Cu2Cl2'],2,
 'Count the d electrons of each metal ion.\nZn^2+ is 3d^10, Ag^+ is 4d^10 and Cu^+ is 3d^10. They have no unpaired electron, so d–d transitions are not possible.\nCu^2+ is 3d^9 with one unpaired electron, so its salts can absorb visible light. The hydrated salt CuF2·2H2O is blue. (Fully dry CuF2 looks almost white, because it absorbs very little visible light.)',
 ['Zn^2+ has a full 3d^10 subshell, so zinc salts are white. Tip: d^0 and d^10 ions are usually colourless.','Ag^+ is 4d^10 with all electrons paired. Tip: write the ion before you decide.','This is copper in the +1 state, 3d^10, so it is white. Tip: Cu2Cl2 has Cu^+, not Cu^2+.'])
b.M('5',KK,'medium','A little KMnO4 is added to concentrated H2SO4. A green oily liquid forms, which explodes easily. What is this compound?',
 ['MnO2','Mn2O7','Mn2O3','MnSO4'],1,
 'Concentrated H2SO4 removes water from the permanganate and gives manganese(VII) oxide:\n2KMnO4 + H2SO4 → Mn2O7 + K2SO4 + H2O\nMn2O7 is a covalent green oil, and it is highly explosive.',
 ['MnO2 is a brown-black solid, not an oil. Tip: it forms when permanganate is reduced in neutral solution.','Mn2O3 is a solid with Mn in the +3 state; no reducing agent is present here. Tip: H2SO4 only takes out water, so Mn stays +7.','MnSO4 is a pale pink solid and is not explosive. Tip: Mn^2+ forms only when a reducing agent is present.'])
b.M('6',MG,'easy','Magnetic moment depends on the number of unpaired electrons. Which d configuration of a transition metal ion gives the highest magnetic moment?',
 ['3d^2','3d^8','3d^7','3d^5'],3,
 'Fill five d orbitals singly first, then pair (Hund rule).\nUnpaired electrons: 3d^2 has 2, 3d^5 has 5, 3d^7 has 3 and 3d^8 has 2.\nWith n = 5, μ = √(5 × 7) = 5.92 BM, which is the highest.',
 ['3d^2 has only 2 unpaired electrons (2.83 BM). Tip: μ = √(n(n + 2)) grows with n.','3d^8 has more electrons, but only 2 are unpaired. Tip: count unpaired electrons, not all the electrons.','3d^7 has two pairs and only 3 unpaired electrons (3.87 BM). Tip: after d^5, each new electron makes a pair.'])
b.M('7',LN,'easy','Every lanthanoid shows one particular oxidation state in its compounds. Which one is it?',
 ['+4','+2','+3','+5'],2,
 'All the lanthanoids form stable Ln^3+ ions. Each atom loses three electrons, usually the two 6s electrons and one 4f or 5d electron.\nSome of them also show +2 (such as Eu, Yb) or +4 (such as Ce, Tb), but these states are not common to all.',
 ['Only a few, such as Ce and Tb, show +4. Tip: +4 appears when it leads to 4f^0 or 4f^7.','Only a few, such as Eu and Yb, show +2. Tip: +2 appears when it leads to 4f^7 or 4f^14.','The +5 state is seen in actinoids such as Pa, not in the lanthanoid series as a common state. Tip: keep the lanthanoid and actinoid lists apart.'])
b.M('8',KK,'medium','Look at these four reactions.\n(a) 2Cu^+ → Cu^2+ + Cu\n(b) 3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O\n(c) 2KMnO4 → K2MnO4 + MnO2 + O2\n(d) 2MnO4^- + 3Mn^2+ + 2H2O → 5MnO2 + 4H^+\nWhich of them are disproportionation reactions?',
 ['a and b only','a, b and c only','b, c and d only','a and d only'],0,
 'In disproportionation, one oxidation state of an element goes both up and down.\n(a) Cu: +1 goes to +2 and 0. Yes.\n(b) Mn: +6 goes to +7 and +4. Yes.\n(c) Mn: +7 goes only down, to +6 and +4; oxygen is oxidised. No.\n(d) Mn +7 and Mn +2 both become +4. This is the reverse process (comproportionation). No.\n(Some copies of the book print MnO4^- on the left in (b); the correct ion is MnO4^2-.)',
 ['In (c) manganese is only reduced; it is oxygen that is oxidised. Tip: the same element in the same state must go up and also down.','This leaves out (a) and adds two reactions that do not fit. Tip: write the oxidation states above every atom.','In (d) two different states meet at one middle state. Tip: two states → one state is the reverse of disproportionation.'],fixed=True,time=90)
b.M('9',KK,'medium','KMnO4 solution is added drop by drop to warm acidified oxalic acid. The first drops lose their colour slowly, but later drops lose it at once. What is the reason?',
 ['The CO2 formed speeds up the reaction.','The heat given out by the reaction makes it fast.','The MnO4^- ion works as a catalyst.','The Mn^2+ ion formed works as an autocatalyst.'],3,
 'The reaction is 2MnO4^- + 5C2O4^2- + 16H^+ → 2Mn^2+ + 10CO2 + 8H2O.\nIt is slow at first. The product Mn^2+ is a catalyst for this same reaction, so the rate jumps as soon as some Mn^2+ has formed. A product that catalyses its own reaction is an autocatalyst.',
 ['CO2 simply escapes as a gas and does not take part again. Tip: look for a product that can change its oxidation state.','A little heat cannot explain such a sudden change. Tip: a slow start and a fast finish is the sign of autocatalysis.','MnO4^- is a reactant that is used up, and it is present from the start. Tip: a catalyst that appears later must be a product.'])
b.M('10',AC,'easy','The actinoid series has 14 elements. Which of these elements is not a member of it?',
 ['Fm','Tm','U','Np'],1,
 'The actinoids are Th (Z = 90) to Lr (Z = 103).\nU is 92, Np is 93 and Fm is 100, so they are actinoids. Tm (thulium) has Z = 69, so it is a lanthanoid.',
 ['Fm is fermium, Z = 100, an actinoid. Tip: the elements after uranium up to Z = 103 are all actinoids.','U is uranium, Z = 92, an actinoid. Tip: being found in nature does not remove it from the series.','Np is neptunium, Z = 93, an actinoid. Tip: remember the order U, Np, Pu, Am.'])
b.M('11',KK,'medium','Acidified KMnO4 oxidises sulphide ions to sulphur. How many moles of KMnO4 react with 1 mol of S^2-?',
 ['3/5','1/5','2/5','4/5'],2,
 'MnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O (gains 5 electrons)\nS^2- → S + 2e^- (loses 2 electrons)\nFull equation: 2MnO4^- + 5S^2- + 16H^+ → 2Mn^2+ + 5S + 8H2O.\n5 mol of S^2- needs 2 mol of KMnO4, so 1 mol needs 2/5 mol.',
 ['This would be right if each S^2- lost 3 electrons. Tip: S^2- to S is a change of 2.','This would be right if each S^2- lost 1 electron. Tip: moles of KMnO4 = electrons lost ÷ 5.','This would need 4 electrons lost per S^2-. Tip: the product is sulphur, not SO2.'],time=90)
b.M('12',OX,'medium','From the oxides Mn2O7, CrO3, Cr2O3, CrO, V2O5 and V2O4, choose the pair in which both oxides are amphoteric.',
 ['V2O5 and Cr2O3','Mn2O7 and CrO3','CrO and V2O5','V2O5 and V2O4'],0,
 'An amphoteric oxide reacts with acids and also with alkalis.\nCr2O3 is amphoteric. V2O5 is mainly acidic, but it also dissolves in acids to give VO2^+ salts, so it is amphoteric.\nMn2O7 and CrO3 are acidic. CrO is basic. V2O4 is less basic than V2O3 and dissolves in acids to give VO^2+ salts.',
 ['Here the metals are in very high states (+7 and +6), so both oxides are acidic. Tip: higher oxidation state means more acidic oxide.','V2O5 is amphoteric but CrO, with Cr in the +2 state, is basic. Tip: check both members of the pair.','V2O5 is amphoteric, but V2O4 is taken as a basic oxide. Tip: for vanadium, basic character falls from V2O3 to V2O5.'])
b.M('13',LN,'easy','Gadolinium (Z = 64) is an element of the 4f series. What is its correct electronic configuration?',
 ['[Xe] 4f^6 5d^2 6s^2','[Xe] 4f^8 6d^2','[Xe] 4f^9 5s^1','[Xe] 4f^7 5d^1 6s^2'],3,
 'Xe has 54 electrons, so 10 electrons remain.\nTwo go to 6s. Seven electrons half-fill the 4f subshell, and this 4f^7 arrangement is extra stable. The last electron goes to 5d instead of 4f.\nSo Gd is [Xe] 4f^7 5d^1 6s^2.',
 ['The total is right, but 4f^6 loses the stable half-filled subshell. Tip: look for 4f^7 at gadolinium.','The 6d orbital is much too high in energy, and 6s is left empty. Tip: lanthanoids keep 6s^2.','The 5s orbital is already full inside the Xe core. Tip: only 4f, 5d and 6s are written after [Xe].'])
b.M('14',CA,'easy','Small atoms such as H, C or N can sit in the holes of a metal lattice and form interstitial compounds. Which statement does not describe these compounds?',
 ['They are very hard.','They react very easily with other chemicals.','They melt at higher temperatures than the pure metals.','They conduct electricity like metals.'],1,
 'The trapped atoms make strong bonds with the metal atoms, so interstitial compounds are hard and high melting. The free electrons remain, so they still conduct.\nChemically they are inert, that is, they react with difficulty. So the statement about easy reaction is the wrong one.',
 ['This is a true property; some borides are almost as hard as diamond. Tip: the question asks for the statement that does not fit.','This is true, because extra bonds hold the lattice more strongly. Tip: stronger lattice, higher melting point.','This is true, because the metal keeps its mobile electrons. Tip: four points to remember: high melting, hard, conducting, inert.'])
b.M('15',MG,'easy','What is the spin-only magnetic moment of the Cr^3+ ion (Z of Cr = 24)?',
 ['2.87 BM','3.57 BM','3.87 BM','3.47 BM'],2,
 'Cr is [Ar] 3d^5 4s^1, so Cr^3+ is [Ar] 3d^3 with n = 3 unpaired electrons.\nμ = √(n(n + 2)) = √(3 × 5) = √15 = 3.87 BM.',
 ['This is close to the value for 2 unpaired electrons (2.83 BM). Tip: Cr^3+ has lost the 4s electron and two 3d electrons, so 3 remain.','No whole number of unpaired electrons gives this value. Tip: learn the set 1.73, 2.83, 3.87, 4.90, 5.92.','This comes from a slip in the square root; √15 is 3.87. Tip: √16 is 4, so √15 must be just below 4.'])
b.M('16',KK,'medium','Potassium iodide is treated with KMnO4 in alkaline solution. Into what is the iodide ion oxidised?',
 ['IO3^-','I2','IO4^-','IO^-'],0,
 'In neutral or faintly alkaline solution:\n2MnO4^- + I^- + H2O → 2MnO2 + IO3^- + 2OH^-\nIodine goes from –1 to +5 (loses 6 electrons), and each Mn goes from +7 to +4 (gains 3 electrons).',
 ['I2 forms when the KMnO4 solution is acidic. Tip: acid gives iodine, alkali gives iodate.','In periodate iodine is +7; permanganate does not take it that far here. Tip: check that the electrons balance: 6 lost, 2 × 3 gained.','In IO^- iodine is only +1; the oxidation goes further, to +5. Tip: learn the pair iodide → iodate for alkaline KMnO4.'])
b.M('17',OX,'medium','Three of these statements are true. Pick the one that is not correct.',
 ['Mn^3+ and Co^3+ oxidise other substances in aqueous solution.','Ti^2+ and Cr^2+ are reducing agents in aqueous solution.','Manganese in high oxidation states forms stable compounds with oxygen and fluorine.','Copper sets hydrogen gas free from acids.'],3,
 'E°(Cu^2+/Cu) = +0.34 V. Copper lies below hydrogen in the electrochemical series, so it cannot reduce H^+ to H2.\nOnly oxidising acids such as HNO3 or hot concentrated H2SO4 attack copper, and then the acid itself is reduced (to NO2, NO or SO2), not to H2.',
 ['This is true: Mn^3+ and Co^3+ easily go to the +2 state. Tip: E° for Co^3+/Co^2+ is +1.97 V and for Mn^3+/Mn^2+ is +1.57 V.','This is true: both ions easily lose an electron and can even set H2 free from dilute acid. Tip: low oxidation states on the left of the series are reducing.','This is true: O and F bring out the high states, as in KMnO4 and MnF4. Tip: small, very electronegative atoms support high oxidation states.'])
b.M('18',KK,'easy','A tin(II) salt is mixed with acidified K2Cr2O7 solution. What does Sn^2+ change into?',
 ['Sn^3+','Sn^4+','Sn','Sn^+'],1,
 'Acidified dichromate is a strong oxidising agent, so Sn^2+ loses electrons. The stable higher state of tin is +4.\nCr2O7^2- + 14H^+ + 3Sn^2+ → 2Cr^3+ + 3Sn^4+ + 7H2O',
 ['Tin has no stable +3 state. Tip: p-block oxidation states usually differ by 2.','Tin metal would form by reduction, but dichromate oxidises. Tip: K2Cr2O7 takes electrons from the other substance.','Going from +2 to +1 is also reduction. Tip: an oxidising agent makes the charge go up.'])
b.M('19',OX,'medium','In its fluorides manganese reaches only +4 (MnF4), but in its oxides it reaches +7 (Mn2O7). Why?',
 ['Fluorine stabilises only low oxidation states.','Fluorine has a higher electronegativity than oxygen.','Fluorine can form only a single bond with the metal, but oxygen can also form double bonds.','Fluorine has no d orbitals.'],2,
 'To reach +7 with fluorine, Mn would need seven Mn–F single bonds, and there is no room for so many F atoms around one small Mn atom.\nOxygen can form Mn=O multiple bonds, so only four oxygen atoms around each Mn are enough for the +7 state.',
 ['Fluorine does stabilise high states, for example in VF5 and CrF6. Tip: compare the kind of bond, not only the electronegativity.','This is a true fact, but it would favour a higher state in the fluoride, not a lower one. Tip: a true statement need not be the reason.','Oxygen has no d orbitals either, so this cannot explain the difference. Tip: look for a point where O and F differ.'])
b.M('20',LN,'medium','Zirconium is a 4d element and hafnium is a 5d element, but their physical and chemical properties are almost the same. What is the main reason?',
 ['Their atomic radii are almost equal.','They have the same number of electrons.','They are both d-block elements.','They are both in group 4.'],0,
 'The 14 elements between La and Hf fill the 4f subshell, and 4f electrons shield poorly. This lanthanoid contraction cancels the size increase expected from the 4d to the 5d series.\nSo Zr (160 pm) and Hf (159 pm) have nearly the same size and very similar properties.',
 ['Zr has 40 electrons and Hf has 72. Tip: similar outer configuration is not the same number of electrons.','All d-block metals share this, but most of them are not so alike. Tip: ask what is special about this pair.','They are in the same group, but so is Ti, and Ti differs much more. Tip: it is the equal size that makes Zr and Hf special.'])
b.M('21',KK,'medium','Dilute H2SO4, not HCl, is used to acidify KMnO4 in oxidation reactions. Why is HCl avoided?',
 ['HCl and KMnO4 both work only as oxidising agents.','KMnO4 becomes a reducing agent when HCl is present.','KMnO4 is a weaker oxidising agent than HCl.','KMnO4 oxidises HCl to Cl2, which is itself an oxidising agent.'],3,
 '2MnO4^- + 16H^+ + 10Cl^- → 2Mn^2+ + 5Cl2 + 8H2O\nPart of the KMnO4 is used up in oxidising chloride ions, and the Cl2 formed also oxidises the substance under test. So the volume of KMnO4 used in a titration is wrong.',
 ['HCl acts as a reducing agent here: Cl^- goes from –1 to 0. Tip: chloride is already in its lowest state, so it can only be oxidised.','Mn is +7 in KMnO4, its highest state, so it can only be reduced. Tip: highest oxidation state means only oxidising agent.','If this were so, KMnO4 could not oxidise HCl, but it does. Tip: E° for MnO4^-/Mn^2+ (1.52 V) is above that of Cl2/Cl^- (1.36 V).'])

# ---------- MCQ-II ----------
b.MU('22',MG,'medium','Unpaired d electrons are one cause of colour, but not the only one. Which of these compounds are coloured? (More than one may be correct)',
 ['KMnO4','TiCl4','Ce(SO4)2','Cu2Cl2'],[0,2],
 'KMnO4 is purple. Mn(VII) is 3d^0, so its colour comes from charge transfer: an electron moves from oxygen to manganese.\nCe(SO4)2 is yellow. Ce^4+ is 4f^0, and its colour also comes from charge transfer.\nTiCl4 (Ti^4+, 3d^0) is a colourless liquid. Cu2Cl2 (Cu^+, 3d^10) is a white solid.',
 ['No unpaired electron does not always mean no colour; KMnO4 and Ce(SO4)2 are coloured by charge transfer.','Cu2Cl2 contains Cu^+ (3d^10), not the coloured Cu^2+ ion.'])
b.MU('23',MG,'medium','Which two of these ions have the same spin-only magnetic moment? (Z: Cr 24, Mn 25, Co 27. Take the ions as high spin.)',
 ['Mn^2+','Co^2+','Cr^2+','Cr^3+'],[1,3],
 'Find the number of unpaired electrons n in each ion.\nCo^2+ is 3d^7: n = 3. Cr^3+ is 3d^3: n = 3. Both give μ = √15 = 3.87 BM.\nCr^2+ is 3d^4: n = 4, μ = 4.90 BM. Mn^2+ is 3d^5: n = 5, μ = 5.92 BM.',
 ['The spin-only moment depends only on the number of unpaired electrons, not on the total number of d electrons.','Cr^2+ and Cr^3+ are the same element, but they do not have the same number of unpaired electrons.'])
b.MU('24',OX,'medium','Dichromate, which contains Cr(VI), is a strong oxidising agent in acidic medium. MoO3 and WO3, which contain Mo(VI) and W(VI), are not. Which statements explain this? (More than one may be correct)',
 ['Cr(VI) is more stable than Mo(VI) and W(VI).','In group 6, the heavier metals are more stable in their higher oxidation states.','In group 6, the heavier metals are more stable in their lower oxidation states.','Mo(VI) and W(VI) are more stable than Cr(VI).'],[1,3],
 'An oxidising agent must itself be reduced easily. Down group 6 the +6 state becomes more stable.\nCr(VI) is less stable, so it easily takes electrons and becomes Cr(III). Mo(VI) and W(VI) are stable, so they have little tendency to be reduced.',
 ['The rule for d-block groups is the opposite of the inert pair effect in the p-block.','A more stable high state means a weaker oxidising agent.'])
b.MU('25',AC,'medium','Among the common, well-known oxidation states of the actinoids, which of these elements reach +7? (More than one may be correct)',
 ['U','Np','Am','Pu'],[1,3],
 'The highest state rises from Th (+4) to Pa (+5), U (+6) and Np (+7), and then starts to fall.\nNp and Pu are listed with states up to +7. U and Am are listed with states up to +6.',
 ['Uranium has 6 outer electrons (5f^3 6d^1 7s^2), so it cannot go above +6.','After Pu the 5f electrons are held more tightly, so the highest common state falls again.'])
b.MU('26',AC,'medium','The actinoids have the outer configuration 7s^2 with 1 to 14 electrons in 5f and 0 to 2 electrons in 6d. Which of these atoms have exactly one electron in the 6d subshell? (More than one may be correct)',
 ['U (Z = 92)','Pu (Z = 94)','Am (Z = 95)','Np (Z = 93)'],[0,3],
 'The configurations outside the [Rn] core (86 electrons) are:\nU: 5f^3 6d^1 7s^2\nNp: 5f^4 6d^1 7s^2\nPu: 5f^6 7s^2\nAm: 5f^7 7s^2\nSo only U and Np have one 6d electron.',
 ['In Am the half-filled 5f^7 subshell is extra stable, so 6d is empty.','Pu is 5f^6 7s^2; do not write 5f^5 6d^1 by simply continuing the pattern of U and Np.'])
b.MU('27',LN,'easy','Which of these lanthanoids show the +2 oxidation state as well as the usual +3 state? (More than one may be correct)',
 ['Eu','Ce','Ho','Yb'],[0,3],
 'Eu is [Xe] 4f^7 6s^2. When it loses two electrons, Eu^2+ has the stable half-filled 4f^7.\nYb is [Xe] 4f^14 6s^2. Yb^2+ has the stable full 4f^14.\nCe shows +4 (it becomes 4f^0) and Ho shows only +3.',
 ['Ce is the exception on the other side: its extra state is +4, not +2.','Look for the ions that end at 4f^7 or 4f^14 after loss of the two 6s electrons.'])
b.MU('28',MG,'hard','Think of these ions in aqueous solution. The ion Co^3+(aq) is low spin, so all its 3d electrons are paired. The other three ions are high spin. Which ions have a spin-only magnetic moment above 4 BM? (Z: Ti 22, Mn 25, Fe 26, Co 27. More than one may be correct)',
 ['Fe^2+','Ti^3+','Co^3+','Mn^2+'],[0,3],
 'Fe^2+ is 3d^6 with 4 unpaired electrons: μ = √24 = 4.90 BM.\nMn^2+ is 3d^5 with 5 unpaired electrons: μ = √35 = 5.92 BM.\nTi^3+ is 3d^1: μ = √3 = 1.73 BM. Co^3+(aq) is low spin 3d^6 with no unpaired electron: μ = 0.\nNote: a free Co^3+ ion in the gas phase, with no water around it, would have 4 unpaired electrons like Fe^2+.',
 ['Fe^2+ and Co^3+ are both 3d^6, but water splits the d orbitals of Co^3+ much more, so its electrons pair up.','A higher charge on the ion does not mean a higher magnetic moment.'])
b.MU('29',OX,'medium','Transition metals form halides. Which of these metals form a stable simple trifluoride, MF3? (More than one may be correct)',
 ['Ni','Cr','Co','Cu'],[1,2],
 'Chromium forms all its trihalides, CrX3, including CrF3.\nCobalt(III) is stable only with fluoride: CoF3 exists because of its high lattice energy.\nNi and Cu stay at +2 in their stable fluorides (NiF2 and CuF2), because their third ionisation enthalpies are very high.',
 ['After Mn, the only stable trihalides of the 3d series are the FeX3 compounds and CoF3.','Ni and Cu can reach +3 in a few special complexes, but not as stable simple MF3 compounds.'])
b.MU('30',OX,'medium','Which of these species do not behave as oxidising agents in acidic medium? (More than one may be correct)',
 ['CrO3','WO3','MoO3','CrO4^2-'],[1,2],
 'All four have the metal in the +6 state. Down group 6 the +6 state becomes more stable, so Mo(VI) and W(VI) are not easily reduced. MoO3 and WO3 do not act as oxidising agents.\nCr(VI) is easily reduced to Cr(III). So CrO3 oxidises, and CrO4^2- changes to Cr2O7^2- in acid and also oxidises.',
 ['Having the metal in its highest state is not enough; that state must also be unstable.','Chromate and dichromate both contain Cr(VI); acid only changes one into the other.'])
b.MU('31',LN,'medium','The usual oxidation state of the lanthanoids is +3, but cerium also shows +4. Which reasons are correct? (More than one may be correct)',
 ['Cerium tends to reach a noble gas configuration.','Cerium behaves like Pb^4+.','Cerium has a variable ionisation enthalpy.','Cerium tends to reach the 4f^0 configuration.'],[0,3],
 'Ce is [Xe] 4f^1 5d^1 6s^2. When it loses four electrons, Ce^4+ is left with only the [Xe] core.\nSo the +4 state has an empty 4f subshell (4f^0), which is the same as a noble gas configuration. Both statements describe the same extra stability.',
 ['The ionisation enthalpies of an element are fixed values; they do not vary.','Pb^4+ is a p-block ion; a resemblance would not be a reason for stability.'])

# ---------- Short answer ----------
b.W('32',OX,'easy',2,'Zinc and iron give hydrogen gas with dilute acids, but copper does not. Why can copper not displace hydrogen from acids?',
 'The standard electrode potential of copper is positive: E°(Cu^2+/Cu) = +0.34 V.\nFor hydrogen, E°(H^+/H2) = 0.00 V.\nThe metal with a positive value holds its electrons more strongly than hydrogen does. So copper cannot give electrons to H^+ ions, and no H2 gas forms.\nThe cell potential for Cu + 2H^+ → Cu^2+ + H2 would be 0.00 – 0.34 = –0.34 V. It is negative, so the reaction is not spontaneous.',
 ['positive electrode potential / positive / +0.34 V','cannot give electrons to H^+ / not spontaneous'],
 'A metal must have a negative E° to push hydrogen out of a dilute acid. Copper does react with HNO3 and hot concentrated H2SO4, but these acids oxidise it and no H2 forms.')
b.W('33',OX,'medium',3,'Across the 3d series, E°(M^2+/M) slowly becomes less negative. But the values for Mn, Ni and Zn are more negative than this trend predicts. Explain the reason for each metal.',
 'A more negative E° means that the metal forms its M^2+(aq) ion more easily than expected.\nMn (–1.18 V): Mn^2+ has the half-filled 3d^5 configuration, which is extra stable.\nZn (–0.76 V): Zn^2+ has the completely filled 3d^10 configuration, which is also extra stable.\nNi (–0.25 V): here the reason is the hydration enthalpy. Ni^2+ releases a very large amount of energy when water molecules surround it (–2121 kJ mol^-1), and this helps the ion to form.',
 ['half-filled / 3d^5','completely filled / fully filled / 3d^10','hydration enthalpy'],
 'Do not use the configuration reason for nickel: Ni^2+ is 3d^8, which has no special stability. For Ni, talk about hydration.')
b.W('34',PH,'medium',2,'The first ionisation enthalpy of chromium (653 kJ mol^-1) is lower than that of zinc (906 kJ mol^-1). Give the reason.',
 'Cr is [Ar] 3d^5 4s^1. It loses its single 4s electron and is left with the stable half-filled 3d^5 configuration. So this electron comes out easily.\nZn is [Ar] 3d^10 4s^2. Its electron must come from a completely filled 4s orbital, and the whole configuration is stable.\nZn also has a higher nuclear charge (30 against 24), which holds the 4s electrons more tightly.\nSo the first ionisation enthalpy of Cr is lower than that of Zn.',
 ['3d^5 / half-filled','completely filled / fully filled / 3d^10 4s^2','higher nuclear charge / nuclear charge'],
 'In both atoms the first electron leaves from 4s. The difference is what stays behind and how strongly the nucleus pulls.')
b.W('35',PH,'easy',2,'Most transition metals melt only at very high temperatures. Explain why.',
 'In a transition metal, the electrons of the (n – 1)d orbitals take part in metallic bonding together with the ns electrons.\nMore bonding electrons, especially unpaired d electrons, give stronger metallic bonds between the atoms.\nA lot of energy is needed to break these strong bonds, so the melting points are high.',
 ['d orbitals / d electrons','ns electrons','strong metallic bonds / stronger metallic bonds'],
 'Zn, Cd and Hg have full d subshells, so their d electrons do not join in the bonding and their melting points are low.')
b.W('36',OX,'medium',3,'When KI solution is added to a solution that contains Cu^2+ ions, a white precipitate appears and the liquid turns brown. Explain what happens and write the equation.',
 'Cu^2+ is reduced by iodide ions to Cu^+. At the same time, I^- is oxidised to iodine.\nThe Cu^+ ions join with I^- to form copper(I) iodide, which does not dissolve in water.\n2Cu^2+ + 4I^- → Cu2I2 + I2\nThe white precipitate is Cu2I2. The brown colour of the liquid comes from the iodine set free.',
 ['reduced','oxidised to iodine / iodine','Cu2I2 / copper(I) iodide','2Cu^2+ + 4I^-'],
 'Two of the four iodide ions act as the reducing agent, and the other two stay as I^- in the precipitate. This is also why copper(II) iodide does not exist.')
b.W('37',OX,'medium',2,'Between Cu2Cl2 and CuCl2, which one is more stable in aqueous solution? Give the reason.',
 'CuCl2 is more stable.\nCuCl2 has the Cu^2+ ion and Cu2Cl2 has the Cu^+ ion. In water, the hydration enthalpy of Cu^2+ is much more negative than that of Cu^+, because Cu^2+ is smaller and has a higher charge.\nThis released energy more than pays for the second ionisation enthalpy of copper.\nCu^+ is unstable in water and disproportionates:\n2Cu^+ → Cu^2+ + Cu',
 ['CuCl2 is more stable','hydration enthalpy','second ionisation enthalpy / disproportionates'],
 'Cu^+ has the full 3d^10 subshell, but in water the hydration energy matters more than the configuration.')
b.W('38',KK,'medium',3,'A brown compound of manganese, A, gives a gas B when it is heated with concentrated HCl. An excess of gas B reacts with ammonia to give an explosive compound C. Name A, B and C, and write the equations.',
 'A is MnO2 (manganese dioxide). It oxidises HCl to chlorine:\nMnO2 + 4HCl → MnCl2 + Cl2 + 2H2O\nSo B is Cl2 (chlorine).\nWith an excess of chlorine, ammonia gives nitrogen trichloride:\nNH3 + 3Cl2 → NCl3 + 3HCl\nSo C is NCl3, which is explosive.',
 ['MnO2 / manganese dioxide','Cl2 / chlorine','NCl3 / nitrogen trichloride'],
 'The word "excess" for chlorine matters. If ammonia is in excess, the products are N2 and NH4Cl instead.')
b.W('39',OX,'medium',2,'Fluorine attracts electrons more strongly than oxygen. Still, oxygen is better at bringing out the highest oxidation states of transition metals. Why?',
 'Fluorine can form only one single bond with a metal atom.\nOxygen can form multiple bonds (M=O) with the metal.\nSo a few oxygen atoms are enough to satisfy a very high oxidation state. With fluorine, a large number of F atoms would have to fit around one small metal atom.\nExample: the highest fluoride of manganese is MnF4 (+4), but the highest oxide is Mn2O7 (+7).',
 ['multiple bonds / double bonds','single bond','Mn2O7','MnF4'],
 'High electronegativity helps both F and O to support high states. The multiple bond is the extra advantage that only oxygen has.')
b.W('40',MG,'hard',3,'Cr^3+ and Co^2+ both have three unpaired electrons. The measured magnetic moment of Cr^3+ is 3.87 BM, but that of Co^2+ is 4.87 BM. Explain the difference.',
 'With n = 3, the spin-only value is μ = √(3 × 5) = 3.87 BM for both ions.\nCr^3+ is 3d^3. Its three electrons are spread evenly, one in each of the three lower d orbitals. This arrangement is symmetrical, so the orbital motion adds nothing. The measured value is equal to the spin-only value.\nCo^2+ is 3d^7. Its electrons are not spread evenly in the lower d orbitals. So the orbital motion of the electrons also adds to the magnetic moment (orbital contribution).\nThe measured value of Co^2+ is therefore higher than 3.87 BM.',
 ['spin-only','symmetrical','orbital contribution / orbital motion','3d^7'],
 'The formula √(n(n + 2)) counts only the spin of the electrons. A measured value above it is a sign of orbital contribution.')
b.W('41',AC,'medium',3,'The ionisation enthalpies of the early lanthanoids Ce, Pr and Nd are higher than those of the early actinoids Th, Pa and U. Explain why.',
 'In Ce, Pr and Nd the 4f orbitals are being filled. In the early actinoids the 5f (and 6d) orbitals are being filled.\nWhen the 5f orbitals begin to be occupied, they penetrate less into the inner core of electrons than 4f orbitals do.\nSo the 5f electrons are better shielded from the nuclear charge.\nThe outer electrons of the early actinoids are held less firmly and can be removed more easily.\nHence Th, Pa and U have lower ionisation enthalpies than Ce, Pr and Nd.',
 ['5f','penetrate less / less penetration','shielded','held less firmly / less firmly / removed more easily'],
 'The loosely held outer electrons also explain why the early actinoids show many oxidation states, such as +4, +5 and +6.')
b.W('42',LN,'easy',2,'Zr is in the 4d series and Hf is in the 5d series. Even so, chemists find it very hard to separate one from the other. Why?',
 'Between La and Hf, 14 electrons enter the 4f orbitals. These 4f electrons shield the nuclear charge poorly, so the size falls steadily. This is the lanthanoid contraction.\nThe contraction cancels the increase in size expected from the 4d to the 5d series.\nSo the two atoms have almost the same size: Zr 160 pm and Hf 159 pm.\nWith equal size and the same type of outer configuration, their chemical properties are nearly the same. This makes separation difficult.',
 ['lanthanoid contraction','almost the same size / same size / 160 pm','properties are nearly the same / nearly the same'],
 'The same effect gives other pairs of twins, such as Nb and Ta, and Mo and W.')
b.W('43',LN,'easy',2,'Lanthanoids usually show the +3 oxidation state. Why does cerium (Z = 58) also show +4?',
 'The configuration of cerium is [Xe] 4f^1 5d^1 6s^2.\nIn the +3 state, Ce^3+ is [Xe] 4f^1.\nIf it loses this one 4f electron too, it becomes Ce^4+, which is [Xe] 4f^0.\nThis empty 4f configuration is the same as that of the noble gas xenon, so it has extra stability. So cerium can also show +4.',
 ['4f^1','4f^0 / empty 4f','noble gas / xenon'],
 'Ce^4+ is still a strong oxidising agent, because +3 remains the most stable state of the lanthanoids.')
b.W('44',KK,'medium',3,'Oxalic acid is added to a warm KMnO4 solution that contains dilute H2SO4. The purple colour fades away. Explain this with an equation.',
 'KMnO4 is a strong oxidising agent in acidic medium. It oxidises oxalate ions to carbon dioxide.\nThe purple MnO4^- ion is itself reduced to Mn^2+, which is almost colourless in dilute solution.\n2MnO4^- + 5C2O4^2- + 16H^+ → 2Mn^2+ + 10CO2 + 8H2O\nWhen all the MnO4^- ions are used up, the purple colour disappears.',
 ['oxidises oxalate / oxidising agent','CO2 / carbon dioxide','Mn^2+','colourless'],
 'Mn goes from +7 to +2 (gains 5 electrons) and each C goes from +3 to +4. So 2 MnO4^- ions need 5 oxalate ions.')
b.W('45',KK,'easy',3,'An orange solution of dichromate ions turns yellow when an alkali is added. The yellow solution turns orange again when acid is added. Explain these colour changes with equations.',
 'Dichromate ions (orange) and chromate ions (yellow) change into each other when the pH changes.\nIn alkali, OH^- ions change dichromate into chromate, so the solution becomes yellow:\nCr2O7^2- + 2OH^- → 2CrO4^2- + H2O\nIn acid, H^+ ions change chromate back into dichromate, so the solution becomes orange:\n2CrO4^2- + 2H^+ → Cr2O7^2- + H2O',
 ['chromate','dichromate','Cr2O7^2- + 2OH^-','2CrO4^2- + 2H^+'],
 'This is not a redox reaction: chromium is +6 in both ions. Low pH favours dichromate and high pH favours chromate.')
b.W('46',KK,'hard',5,'When KMnO4 solution is reduced, the result may be a colourless solution, a brown precipitate or a green solution. It depends on the pH. Name the manganese product in each case, and give the medium and the half-equation.',
 '1. Colourless solution: Mn^2+ (Mn is +2). The reduction is done in acidic medium (pH below 7), with dilute H2SO4.\nMnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O\n2. Brown precipitate: MnO2 (Mn is +4). The reduction is done in neutral or faintly alkaline medium (pH about 7).\nMnO4^- + 2H2O + 3e^- → MnO2 + 4OH^-\n3. Green solution: manganate ion, MnO4^2- (Mn is +6). The reduction is done in strongly alkaline medium, with KOH.\nMnO4^- + e^- → MnO4^2-\nSo Mn(VII) gains 5, 3 or 1 electrons, depending on the pH.',
 ['Mn^2+','acidic medium','MnO2','neutral','MnO4^2- / manganate','alkaline medium / strongly alkaline'],
 'More H^+ ions help to remove oxygen from MnO4^- as water, so the reduction goes furthest in acid.')
b.W('47',LN,'medium',2,'The metals of the 4d and 5d series are much more like each other than like the metals of the 3d series. Explain.',
 'From the 3d to the 4d series the atomic radius increases, as expected.\nBefore the 5d series, the 4f orbitals are filled. The poor shielding by 4f electrons causes the lanthanoid contraction.\nThis contraction cancels the expected increase in size from 4d to 5d.\nSo the 4d and 5d metals of the same group have almost the same radii, and hence similar properties. The 3d metals are clearly smaller, so they differ from both.',
 ['lanthanoid contraction','almost the same radii / same radii','4f'],
 'Compare one group: Ti 147 pm, Zr 160 pm and Hf 159 pm. The big step is from 3d to 4d only.')
b.W('48',OX,'hard',3,'E°(Cu^2+/Cu) is +0.34 V, but E°(Zn^2+/Zn) is –0.76 V. Explain the difference with the help of these values (kJ mol^-1):\nCu: atomisation 339, first ionisation 745, second ionisation 1958, hydration of Cu^2+ –2121\nZn: atomisation 130, first ionisation 906, second ionisation 1734, hydration of Zn^2+ –2059',
 'M(s) changes to M^2+(aq) in three steps: atomisation, loss of two electrons and hydration. Add the enthalpies.\nCu: 339 + 745 + 1958 – 2121 = +921 kJ mol^-1\nZn: 130 + 906 + 1734 – 2059 = +711 kJ mol^-1\nCopper needs 210 kJ mol^-1 more than zinc. Its high atomisation and ionisation enthalpies are not balanced by its hydration enthalpy. So Cu^2+ does not form easily, and E° is positive.\nZinc has a low atomisation enthalpy. Also, the loss of its two 4s electrons leaves the stable 3d^10 configuration. So Zn^2+ forms easily, and E° is negative.',
 ['+921 / 921','+711 / 711','hydration enthalpy','3d^10'],
 'E° depends on the total of all the steps, not on the ionisation enthalpy alone. The second ionisation of Cu is very high because it breaks into a full 3d^10 subshell.')
b.W('49',OX,'medium',2,'Why do the halides of a transition metal become more covalent when the oxidation state of the metal increases?',
 'When the oxidation state increases, the metal ion loses more electrons. It becomes smaller and has a higher positive charge.\nBy Fajans rule, a small ion with a high charge has a strong polarising power. It pulls the electron cloud of the halide ion towards itself.\nThe electrons are then shared more, so the bond becomes more covalent.\nExample: TiCl2 is an ionic solid, but TiCl4 is a covalent liquid.',
 ['smaller','higher positive charge / high charge','Fajans rule / polarising power','covalent'],
 'Polarising power depends on charge ÷ size. Both change in the same direction when the oxidation state goes up.')
b.W('50',EC,'medium',3,'The 4s orbital receives electrons before 3d when an atom is built up. But when the atom forms an ion, 4s loses its electrons first. Explain both facts.',
 'Filling: electrons enter the orbital with the lower (n + l) value first.\nFor 4s, n + l = 4 + 0 = 4. For 3d, n + l = 3 + 2 = 5. So 4s is filled before 3d.\nIonisation: once the 3d orbitals contain electrons, they lie closer to the nucleus and shield the 4s electrons. The 4s electrons are in the outermost shell (n = 4) and are held loosely.\nSo less energy is needed to remove the 4s electrons, and they leave before the 3d electrons.\nExample: Fe is [Ar] 3d^6 4s^2 and Fe^2+ is [Ar] 3d^6.',
 ['n + l','n + l = 4','outermost shell / outermost','held loosely / loosely'],
 'Electrons are always lost first from the shell with the highest n, whatever the order of filling was.')
b.W('51',PH,'easy',2,'From Sc to Cu, the chemical reactivity of the 3d metals falls almost steadily. Give the reason.',
 'A metal reacts by losing electrons.\nFrom Sc to Cu the nuclear charge increases, and the added 3d electrons shield it only partly. So the ionisation enthalpy increases almost regularly.\nThe metals lose electrons less and less easily, so they become less reactive.\nThis also shows in the E°(M^2+/M) values: they become less negative, from –1.63 V for Ti to +0.34 V for Cu.',
 ['ionisation enthalpy increases','nuclear charge','lose electrons less / less easily'],
 'The change is not perfectly regular: Mn, for example, is more reactive than Cr because Mn^2+ has the stable 3d^5 configuration.')

# ---------- Matching ----------
b.MT('52',CA,'medium','Match each catalyst with the process in which it is used.',
 ['Nickel, with hydrogen gas','Cu2Cl2','V2O5','Finely divided iron','TiCl4 + Al(CH3)3'],
 ['Ziegler–Natta polymerisation','Contact process','Vegetable oil to vanaspati ghee','Sandmeyer reaction','Haber process','Decomposition of KClO3'],
 ['P-3, Q-6, R-2, S-5, T-1','P-5, Q-4, R-2, S-3, T-1','P-3, Q-4, R-2, S-5, T-1','P-3, Q-4, R-5, S-2, T-6'],2,
 'Nickel helps hydrogen to add to the C=C bonds of oils and gives solid fat.\nCu2Cl2 is used in the Sandmeyer reaction, which changes a diazonium salt into chlorobenzene.\nV2O5 changes SO2 to SO3 in the contact process.\nIron is the catalyst for N2 + 3H2 → 2NH3 (Haber process).\nTiCl4 with Al(CH3)3 is a Ziegler–Natta catalyst for making polythene. KClO3 is decomposed with MnO2, which is not in List-I.',
 ['KClO3 is decomposed with MnO2, not with Cu2Cl2. Tip: List-II has one extra item, so do not force a match.','Nickel and iron are exchanged here. Tip: nickel – hydrogenation of oils, iron – ammonia.','V2O5 and iron are exchanged, and Ti is matched with KClO3. Tip: contact process makes H2SO4 and needs V2O5.'])
b.MT('53',AC,'medium','Match each lanthanoid material with its use or composition.',
 ['Lanthanoid oxide','Lanthanoid metal','Misch metal','Magnesium-based alloy with misch metal','Mixed oxides of lanthanoids'],
 ['Making iron alloys (alloy steels)','Television screens','Petroleum cracking','Lanthanoid metal + iron','Bullets','X-ray screens'],
 ['P-2, Q-1, R-4, S-5, T-3','P-3, Q-1, R-5, S-4, T-2','P-2, Q-4, R-1, S-5, T-3','P-1, Q-2, R-4, S-3, T-5'],0,
 'Some lanthanoid oxides glow and are used as phosphors in television screens.\nMost of the lanthanoid metals are used to make alloy steels for plates and pipes.\nMisch metal is about 95% lanthanoid metal and 5% iron.\nIt is added to magnesium alloys for bullets, shells and lighter flints.\nMixed lanthanoid oxides are catalysts for petroleum cracking.',
 ['The two oxide uses are exchanged, and misch metal is matched with bullets directly. Tip: single oxide – screen, mixed oxides – cracking.','Misch metal is itself a mixture of lanthanoid metal and iron. Tip: match the composition with misch metal first.','An oxide is not used for making steel; the metal is. Tip: petroleum cracking needs the mixed oxides, not a magnesium alloy.'])
b.MT('54',OX,'easy','Match each property with the correct metal.',
 ['Can reach the +8 oxidation state','3d metal that can reach the +7 oxidation state','3d metal with the highest melting point'],
 ['Mn','Cr','Os','Fe'],
 ['P-4, Q-1, R-2','P-3, Q-2, R-1','P-1, Q-3, R-4','P-3, Q-1, R-2'],3,
 'Osmium, a 5d metal of group 8, shows +8 in OsO4.\nManganese ([Ar] 3d^5 4s^2) can use all its 7 outer electrons, so it reaches +7, as in KMnO4.\nChromium has the highest melting point in the 3d series. Its atom has 6 unpaired electrons, which make strong metallic bonds.',
 ['Iron is in the same group as osmium, but it does not reach +8. Tip: heavier d-block metals are more stable in high states.','Cr has only 6 outer electrons, so its highest state is +6. Tip: Mn has a low melting point for its position.','Mn has only 7 outer electrons, so +8 is not possible. Tip: highest state cannot be more than the s and d electrons together.'])
b.MT('55',OX,'medium','Match each description with the correct oxidation state.',
 ['State of Mn in MnO2','Most stable state of Mn (as a simple ion)','Highest state of Mn in its oxides','Characteristic state of the lanthanoids'],
 ['+2','+3','+4','+5','+7'],
 ['P-3, Q-5, R-1, S-2','P-3, Q-1, R-5, S-2','P-1, Q-3, R-5, S-4','P-3, Q-1, R-4, S-2'],1,
 'MnO2: x + 2(–2) = 0, so x = +4.\nMn^2+ has the half-filled 3d^5 configuration, so +2 is the most stable state of Mn.\nIn Mn2O7: 2x + 7(–2) = 0, so x = +7. This is the highest state of Mn in an oxide.\nLanthanoids typically form Ln^3+ ions, so their state is +3.\n(Some copies of the book call +7 the "most stable" state in oxides. It is the highest state; Mn2O7 is in fact explosive.)',
 ['The +2 and +7 states are exchanged. Tip: half-filled 3d^5 goes with the most stable state, +2.','MnO2 contains two O^2- ions, so Mn is +4, not +2. Tip: work out the state from the formula.','Manganese goes up to +7 in Mn2O7, not only +5. Tip: Mn has 7 outer electrons (3d^5 4s^2).'])
b.MT('56',MG,'medium','Match each salt with the colour of its solution. (Cu2Cl2 does not dissolve in water, so it is dissolved in concentrated HCl. The others are dissolved in water.)',
 ['FeSO4·7H2O','NiCl2·4H2O','MnCl2·4H2O','CoCl2·6H2O','Cu2Cl2'],
 ['Green','Light pink','Blue','Pale green','Pink','Colourless'],
 ['P-4, Q-1, R-5, S-2, T-3','P-1, Q-3, R-2, S-5, T-6','P-4, Q-1, R-2, S-5, T-6','P-4, Q-6, R-2, S-3, T-1'],2,
 'Fe^2+(aq) is pale green and Ni^2+(aq) is green.\nMn^2+(aq) is 3d^5 and has only a very light pink colour. Co^2+(aq) is clearly pink.\nCu2Cl2 contains Cu^+, which is 3d^10. It has no d–d transition, so the solution is colourless.',
 ['Blue belongs to Cu^2+(aq), but Cu2Cl2 has Cu^+. Tip: find the oxidation state before you choose the colour of copper.','Ni^2+(aq) is green, not blue. Tip: hydrated Ni salts are bright green and Fe(II) salts are pale green.','Ni^2+ is 3d^8 with unpaired electrons, so it is coloured. Tip: only d^0 and d^10 ions are expected to be colourless.'])
b.MT('57',LN,'medium','Match each description with the correct lanthanoid.',
 ['Shows the +4 state','Can show the +2 state','Is radioactive','Its +3 ion is 4f^7','Its +3 ion is 4f^14'],
 ['Pm','Ce','Lu','Eu','Gd','Dy'],
 ['P-2, Q-4, R-1, S-5, T-3','P-2, Q-5, R-1, S-4, T-3','P-4, Q-2, R-6, S-5, T-3','P-2, Q-4, R-6, S-3, T-5'],0,
 'Ce loses four electrons to reach 4f^0, so it shows +4.\nEu loses two electrons to reach 4f^7, so it shows +2.\nPm (Z = 61) is the radioactive lanthanoid.\nGd is 4f^7 5d^1 6s^2, so Gd^3+ is 4f^7.\nLu is 4f^14 5d^1 6s^2, so Lu^3+ is 4f^14.',
 ['Eu^3+ is 4f^6 and Gd^3+ is 4f^7, so these two are exchanged. Tip: Eu reaches 4f^7 at +2, Gd reaches it at +3.','Ce shows +4 and Eu shows +2, not the other way round. Tip: early in the series 4f^0 is near; in the middle 4f^7 is near.','Dy is not the radioactive one, and Lu is the last element with a full 4f subshell. Tip: Z = 61, promethium, is made in reactors.'])
b.MT('58',PH,'hard','Match each property with the correct metal from List-II. Compare only the metals of List-II.\nEnthalpy of atomisation (kJ mol^-1): Co 425, Cr 397, Cu 339, Zn 126, Ni 430.',
 ['Highest second ionisation enthalpy','Highest third ionisation enthalpy','M in the carbonyl M(CO)6','Highest enthalpy of atomisation'],
 ['Co','Cr','Cu','Zn','Ni'],
 ['P-4, Q-3, R-2, S-5','P-3, Q-4, R-5, S-2','P-2, Q-4, R-1, S-5','P-3, Q-4, R-2, S-5'],3,
 'Cu^+ is 3d^10, so the second electron must leave a full subshell. Cu has the highest second ionisation enthalpy (1958 kJ mol^-1).\nZn^2+ is 3d^10, so Zn has the highest third ionisation enthalpy (3837 kJ mol^-1).\nCr has 24 electrons. Six CO molecules give 12 more, and 24 + 12 = 36, the number in krypton. So the carbonyl is Cr(CO)6.\nFrom the values given, Ni has the highest enthalpy of atomisation, just above Co.\n(Some answer keys print Co for the last one, but the data show Ni.)',
 ['Cu and Zn are exchanged. Tip: for the second ionisation look at M^+, for the third look at M^2+.','Nickel forms Ni(CO)4, because 28 + 8 = 36. Tip: add 2 electrons for each CO and aim for 36.','Cr^+ is 3d^5, which is stable, but the full 3d^10 of Cu^+ is still harder to break. Tip: cobalt has an odd number of electrons, so it cannot reach 36 with CO alone.'])

# ---------- Assertion–Reason ----------
b.AR('59',OX,'medium','Copper(II) iodide does not exist as a stable compound.','The Cu^2+ ion oxidises I^- to I2.',0,
 'When Cu^2+ meets I^-, it takes an electron from iodide:\n2Cu^2+ + 4I^- → Cu2I2 + I2\nSo copper(I) iodide forms in place of copper(II) iodide. The reason explains the assertion.',
 ['The link is direct: because Cu^2+ oxidises I^-, the two ions cannot stay together. Tip: ask "is A true because of R?"','The reason is true: it is the basis of the iodometric estimation of copper. Tip: the brown I2 is the proof.','The assertion is true: CuF2, CuCl2 and CuBr2 are known, but CuI2 is not. Tip: only iodide is easy enough to oxidise.'])
b.AR('60',LN,'medium','It is difficult to separate zirconium from hafnium.','Zirconium and hafnium are in the same group of the periodic table.',1,
 'Both statements are true. But being in the same group is not the reason; titanium is in the same group and is easy to separate.\nThe real reason is the lanthanoid contraction. It makes the radii of Zr (160 pm) and Hf (159 pm) almost equal, so their properties are nearly the same.',
 ['Members of one group usually differ enough in size to be separated. Tip: the correct reason must mention equal size.','The reason is a true fact: both are in group 4. Tip: check the truth of R before its link with A.','The assertion is true; the two metals even occur together in nature. Tip: Zr and Hf are the best example of the lanthanoid contraction.'])
b.AR('61',AC,'medium','The complexes of actinoids are less stable than those of lanthanoids.','Actinoids can use their 5f orbitals as well as 6d orbitals in bonding, but lanthanoids do not use their 4f orbitals in bonding.',3,
 'The 5f orbitals reach further out than the 4f orbitals, so actinoids can use 5f along with 6d for bonding. The reason is correct.\nBecause of this extra bonding, and their higher charges, actinoids form more stable complexes than lanthanoids. So the assertion is incorrect.',
 ['The reason would lead to more stable complexes, the opposite of the assertion. Tip: more orbitals for bonding means stronger complexes.','The assertion itself is false. Tip: read words such as "less" and "more" carefully.','It is the other way round: the reason is the true statement. Tip: 4f orbitals are buried deep, 5f are not.'])
b.AR('62',OX,'easy','Copper does not liberate hydrogen from dilute acids.','Copper has a positive standard electrode potential.',0,
 'E°(Cu^2+/Cu) = +0.34 V, which is above the hydrogen value of 0.00 V. So copper cannot reduce H^+ ions to H2.\nThe positive electrode potential is exactly why no hydrogen forms.',
 ['The positive E° is the direct cause. Tip: metals with negative E° can give H2, metals with positive E° cannot.','The reason is correct: copper is the only 3d metal with a positive E°(M^2+/M). Tip: remember +0.34 V.','The assertion is correct for dilute acids. Tip: with HNO3 copper does react, but the gas is an oxide of nitrogen.'])
b.AR('63',OX,'easy','Osmium shows a highest oxidation state of +8.','Osmium is an element of the 5d series.',1,
 'Both statements are true. Osmium is [Xe] 4f^14 5d^6 6s^2 and shows +8 in OsO4.\nBut being a 5d element is not enough to explain +8; many 5d elements, such as Hf (+4) and W (+6), never reach it. Osmium can do so because it has 8 outer electrons (5d^6 6s^2) and all of them can take part in bonding.',
 ['Most 5d elements do not show +8, so the reason does not explain the assertion. Tip: test R with another element of the same series.','The reason is correct: Os (Z = 76) lies in the 5d series. Tip: the 5d series is La, then Hf (72) to Hg (80).','The assertion is correct: OsO4 is a well-known compound. Tip: the +8 state is seen in Os and Ru.'])

# ---------- Long answer ----------
b.W('64',OX,'hard',5,'The flow chart starts with copper(II) carbonate. Heating it gives black CuO and a gas D. Identify A, B, C, D and E, and write the equation for each reaction.',
 'Heating copper(II) carbonate:\nCuCO3 → CuO + CO2. So D is CO2.\nLeft side:\nCuO heated with CuS gives copper metal: 2CuO + CuS → 3Cu + SO2. So A is Cu.\nCopper dissolves in concentrated nitric acid: Cu + 4HNO3 → Cu(NO3)2 + 2NO2 + 2H2O. So B is Cu(NO3)2.\nExcess ammonia solution gives a deep blue solution: Cu^2+ + 4NH3 → [Cu(NH3)4]^2+. So C contains the complex ion [Cu(NH3)4]^2+.\nRight side:\nCO2 turns lime water milky: Ca(OH)2 + CO2 → CaCO3 + H2O. So E is CaCO3.\nMore CO2 makes the solution clear again: CaCO3 + CO2 + H2O → Ca(HCO3)2.',
 ['3Cu + SO2 / A is Cu','Cu(NO3)2','[Cu(NH3)4]^2+','D is CO2 / CO2','CaCO3'],
 'Two tests give the start: a gas that turns lime water milky is CO2, and a deep blue solution with ammonia shows Cu^2+. Concentrated HNO3 gives brown NO2, while dilute HNO3 gives NO.',g=LA,img='c12-4-E64')
b.W('65',KK,'hard',5,'Chromite ore (A) is fused with sodium carbonate in plenty of air. The product is dissolved in water to give a yellow solution of B. When sulphuric acid is added to this solution, C can be crystallised from it. With KCl, C gives orange crystals of D. Identify A, B, C and D and write the reactions.',
 'A is FeCr2O4 (chromite). Air oxidises its chromium from +3 to +6:\n4FeCr2O4 + 8Na2CO3 + 7O2 → 8Na2CrO4 + 2Fe2O3 + 8CO2\nB is Na2CrO4 (sodium chromate), which dissolves in water to give a yellow solution. Fe2O3 does not dissolve and is filtered off.\nAcid changes chromate into dichromate:\n2Na2CrO4 + 2H^+ → Na2Cr2O7 + 2Na^+ + H2O\nC is sodium dichromate, which crystallises as Na2Cr2O7·2H2O.\nWith KCl:\nNa2Cr2O7 + 2KCl → K2Cr2O7 + 2NaCl\nD is K2Cr2O7 (potassium dichromate). It is less soluble in water than sodium dichromate, so its orange crystals separate out.',
 ['FeCr2O4','Na2CrO4 / sodium chromate','Na2Cr2O7','K2Cr2O7','less soluble'],
 'Only the first step is a redox reaction. From B to D, chromium stays in the +6 state.',g=LA)
b.W('66',KK,'hard',5,'An oxide of manganese (A) is fused with KOH and an oxidising agent. The product dissolves in water to give a dark green solution of B. In neutral or acidic solution, B disproportionates to a purple compound C. An alkaline solution of C oxidises potassium iodide to D, and A is formed again. Identify A to D and explain the reactions.',
 'A is MnO2 (manganese dioxide).\nFusion with KOH in the presence of oxygen (or KNO3) gives green potassium manganate:\n2MnO2 + 4KOH + O2 → 2K2MnO4 + 2H2O\nB is K2MnO4, with Mn in the +6 state.\nIn acidic or neutral solution, Mn(VI) goes to Mn(VII) and Mn(IV) at the same time:\n3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O\nC is KMnO4, which is purple.\nIn alkaline solution, KMnO4 oxidises iodide to iodate:\n2MnO4^- + H2O + KI → 2MnO2 + 2OH^- + KIO3\nD is KIO3 (potassium iodate), and MnO2 (A) forms again.',
 ['MnO2','K2MnO4','KMnO4','KIO3 / potassium iodate','disproportion / Mn(VII) and Mn(IV)'],
 'Remember the colours: manganate MnO4^2- is green and permanganate MnO4^- is purple. In acid, iodide would give I2 instead of iodate.',g=LA)
b.W('67',LN,'hard',5,'Use the lanthanoid contraction to explain each point.\n(i) The type of bonding in La2O3 and Lu2O3\n(ii) How the stability of the oxo salts changes from La to Lu\n(iii) How the stability of lanthanoid complexes changes\n(iv) The radii of the 4d and 5d block elements\n(v) How the acidic character of the lanthanoid oxides changes',
 'Lanthanoid contraction means that the size of the atoms and Ln^3+ ions falls steadily from La to Lu.\n(i) La^3+ is large and has a low polarising power, so La2O3 is more ionic. Lu^3+ is small and polarises the oxide ion more, so Lu2O3 is more covalent.\n(ii) A smaller Ln^3+ ion pulls the electrons of the oxo anion (such as CO3^2- or SO4^2-) more strongly, so the anion breaks up more easily on heating. The stability of oxo salts decreases from La to Lu.\n(iii) A smaller ion with the same +3 charge attracts ligands more strongly. The stability of complexes increases from La to Lu.\n(iv) The contraction cancels the increase in size expected from 4d to 5d. So the 4d and 5d elements of the same group have almost the same radii, for example Zr 160 pm and Hf 159 pm.\n(v) As the ion becomes smaller, the bond between Ln and O becomes more covalent and the oxide becomes less basic. So the acidic character of the oxides increases from La to Lu.',
 ['more ionic','more covalent','stability of oxo salts decreases','stability of complexes increases','almost the same radii','acidic character of the oxides increases'],
 'One idea answers all five parts: same charge, smaller size, so stronger pull on the electrons of the neighbouring atoms.',g=LA)
b.W('68',PH,'medium',5,'(a) In the first transition series (Sc to Zn), name the element with\n(i) the highest second ionisation enthalpy\n(ii) the highest third ionisation enthalpy\n(iii) the lowest enthalpy of atomisation.\n(b) Identify the metal M (a 3d metal) and give your reason.\n(i) the carbonyl M(CO)5\n(ii) the oxofluoride MO3F',
 '(a) (i) Copper. Cu^+ is 3d^10, so the second electron must come out of a completely filled subshell.\n(ii) Zinc. Zn^2+ is 3d^10, so the third electron must come out of a completely filled subshell.\n(iii) Zinc. It has no unpaired d electrons for metallic bonding, so its atoms are held weakly.\n(b) (i) Iron, in Fe(CO)5. Each CO gives 2 electrons to the metal. Fe has 26 electrons, and 26 + 5 × 2 = 36, the number of electrons in krypton.\n(ii) Manganese, in MnO3F. Oxidation state of M: x + 3(–2) + (–1) = 0, so x = +7. In the 3d series, only Mn reaches +7.',
 ['Copper','Zinc','Iron / Fe(CO)5','Manganese / MnO3F','+7','36'],
 'For M(CO)_n type carbonyls, count to 36 electrons for a 3d metal: Cr(CO)6, Fe(CO)5 and Ni(CO)4 all fit.',g=LA)
b.W('69',CA,'easy',5,'Small atoms like H, C and N can be trapped between the atoms in the crystal lattice of a transition metal. What are the compounds formed called? Describe their physical and chemical properties.',
 'They are called interstitial compounds. The small atoms sit in the empty spaces (interstitial holes) of the metal lattice.\nExamples: TiC, Mn4N, Fe3H. They usually have no fixed simple ratio of atoms (non-stoichiometric), for example a vanadium hydride with only 0.56 H atom for each V atom.\nPhysical properties:\n1. They have high melting points, higher than those of the pure metals.\n2. They are very hard. Some borides are nearly as hard as diamond.\n3. They conduct electricity like metals (metallic conductivity).\nChemical property:\n4. They are chemically inert.',
 ['interstitial compounds','high melting points','very hard','metallic conductivity / conduct electricity','chemically inert / inert'],
 'The trapped atoms bond with the metal atoms and stop the layers from sliding. This makes the solid harder, but the metal keeps its free electrons.',g=LA)
b.W('70',CA,'medium',5,'(a) Transition metals often work as catalysts because their oxidation state can change. Show how Fe^3+ ions catalyse the reaction between iodide ions and persulphate ions (S2O8^2-).\n(b) Name three processes that use a transition metal or its compound as a catalyst.',
 '(a) The overall reaction is:\n2I^- + S2O8^2- → I2 + 2SO4^2-\nBoth reactants are negative ions and repel each other, so the direct reaction is slow.\nFe^3+ gives an easier path in two steps.\nStep 1: Fe^3+ oxidises iodide and is reduced to Fe^2+.\n2Fe^3+ + 2I^- → 2Fe^2+ + I2\nStep 2: persulphate oxidises Fe^2+ back to Fe^3+.\n2Fe^2+ + S2O8^2- → 2Fe^3+ + 2SO4^2-\nIn both steps a positive ion meets a negative ion, so the steps are fast. Fe^3+ is formed again at the end, so it is a catalyst.\n(b) 1. Contact process: V2O5 for 2SO2 + O2 → 2SO3.\n2. Haber process: finely divided iron for N2 + 3H2 → 2NH3.\n3. Catalytic hydrogenation of vegetable oils: nickel.',
 ['2Fe^3+ + 2I^-','2Fe^2+ + S2O8^2-','V2O5','finely divided iron / Haber process','nickel'],
 'A catalyst must come back unchanged. Add the two steps: Fe^3+ and Fe^2+ cancel and the overall equation remains. MnO2, used to get oxygen from KClO3, is another good example for part (b).',g=LA)
b.W('71',KK,'hard',5,'A violet compound of manganese (A) breaks down on heating. It gives oxygen and two manganese compounds, B and C. When C is heated with KOH and potassium nitrate, B is formed. When C is heated with concentrated H2SO4 and NaCl, chlorine gas comes out and a manganese compound D is formed with other products. Identify A to D and write the reactions.',
 'A is KMnO4 (potassium permanganate). On heating:\n2KMnO4 → K2MnO4 + MnO2 + O2\nB is K2MnO4 (potassium manganate, green) and C is MnO2 (brown-black).\nC changes into B when it is fused with KOH and the oxidising agent KNO3:\nMnO2 + 2KOH + KNO3 → K2MnO4 + KNO2 + H2O\n(With oxygen of the air: 2MnO2 + 4KOH + O2 → 2K2MnO4 + 2H2O)\nC oxidises the HCl that forms from NaCl and concentrated H2SO4:\nMnO2 + 4NaCl + 4H2SO4 → MnCl2 + 4NaHSO4 + 2H2O + Cl2\nD is MnCl2 (manganese(II) chloride).',
 ['KMnO4','K2MnO4','MnO2','MnCl2','Cl2'],
 'Find C first: a manganese compound that gives chlorine with NaCl and concentrated H2SO4 is MnO2. Then A must be the violet KMnO4, which gives MnO2 on heating.',g=LA)
