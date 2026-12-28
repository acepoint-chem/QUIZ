import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-3','exemplar')
DP,MP,EC,AR_,IE,EG,VR=range(7)

# ---------- MCQ-I ----------
b.M('1',AR_,'easy','The ions O^2-, F^-, Na^+ and Mg^2+ are isoelectronic (each has 10 electrons). Which order shows their radii from smallest to largest?',
 ['F^- < O^2- < Mg^2+ < Na^+','Mg^2+ < Na^+ < F^- < O^2-','O^2- < F^- < Na^+ < Mg^2+','O^2- < F^- < Mg^2+ < Na^+'],1,
 'All four ions have 10 electrons, so the number of protons decides the size.\nProtons: Mg 12, Na 11, F 9, O 8.\nMore protons pull the same 10 electrons closer. So Mg^2+ is the smallest and O^2- is the largest.',
 ['Here the anions are placed as the smallest ions. Tip: among isoelectronic species, anions are larger than cations.','This is the exact reverse; it goes from largest to smallest. Tip: read whether the question asks for increasing or decreasing order.','O^2- has the fewest protons, so it cannot be the smallest. Tip: write the number of protons under each ion first.'])
b.M('2',EC,'easy','Three of these elements are actinoids. Which one is not an actinoid?',
 ['Curium (Z = 96)','Californium (Z = 98)','Uranium (Z = 92)','Terbium (Z = 65)'],3,
 'The actinoids are the 14 elements after actinium: Z = 90 to 103. Curium, californium and uranium are in this range.\nTerbium has Z = 65. It lies in the range Z = 58 to 71, so it is a lanthanoid.',
 ['Z = 96 lies between 90 and 103, so curium is an actinoid. Tip: use the atomic number, not the name.','Z = 98 lies between 90 and 103, so californium is an actinoid. Tip: actinoids fill the 5f subshell.','Uranium occurs in nature, but it is still an actinoid (Z = 92). Tip: not all actinoids are man-made.'])
b.M('3',EC,'medium','Electrons in the s, p, d and f orbitals of the same shell screen the outer electrons from the nucleus. What is the order of their screening effect?',
 ['s > p > d > f','f > d > p > s','p < d < s < f','f > p > s > d'],0,
 'An electron that goes closer to the nucleus (penetrates more) is a better screen for the outer electrons.\nIn the same shell, s orbitals penetrate the most, then p, then d, then f. So the screening effect is s > p > d > f.',
 ['This is the order of energy in one shell, not of screening. Tip: more penetration means more screening.','This puts f as the best screen, but f orbitals are very spread out and screen poorly. Tip: remember s, p, d, f in decreasing order.','This places f first and mixes up the rest. Tip: the s orbital is always the best screen in a shell.'])
b.M('4',IE,'medium','What is the correct pattern of the first ionisation enthalpies of Na, Mg, Al and Si?',
 ['Na > Mg > Al > Si','Na < Mg < Al < Si','Na < Mg > Al < Si','Na > Mg > Al < Si'],2,
 'Ionisation enthalpy generally rises from left to right, but Al breaks the trend.\nMg loses an electron from a full 3s orbital. Al loses a 3p electron, which is better shielded and easier to remove.\nValues in kJ mol^-1: Na 496, Mg 737, Al 577, Si 786.',
 ['This is a steady fall, but nuclear charge increases along the period. Tip: the general trend is an increase.','This is only the general trend and misses the dip at Al. Tip: look for a dip from group 2 to group 13.','Na has the lowest value in its period, not a high one. Tip: alkali metals lose one electron very easily.'])
b.M('5',EC,'medium','Which is the ground state electronic configuration of gadolinium (Z = 64)?',
 ['[Xe] 4f^3 5d^5 6s^2','[Xe] 4f^7 5d^2 6s^1','[Xe] 4f^7 5d^1 6s^2','[Xe] 4f^8 5d^6 6s^2'],2,
 'Xe has 54 electrons, so 64 – 54 = 10 electrons are left to place.\nWe may expect 4f^8 6s^2, but a half-filled 4f^7 subshell is extra stable. So one electron goes to 5d.\nThe configuration is [Xe] 4f^7 5d^1 6s^2.',
 ['It has 10 outer electrons but fills 5d before 4f. Tip: after 6s, the lanthanoids fill mainly 4f.','It has the stable 4f^7 but takes an electron out of 6s without any gain. Tip: keep 6s^2 for the lanthanoids.','It has 16 electrons outside Xe, which would be Z = 70. Tip: add the superscripts and check the total.'])
b.M('6',EC,'easy','Which statement about the periodic classification of elements is wrong?',
 ['The properties of elements are a periodic function of their atomic numbers.','In transition elements, the 3d orbitals fill after 3p but before 4s.','There are fewer non-metals than metals.','Along a period, first ionisation enthalpy generally rises as atomic number rises.'],1,
 'By the aufbau principle, the order of filling is 3p, then 4s, then 3d. For example, K is [Ar] 4s^1 and Sc is [Ar] 3d^1 4s^2. So 3d fills after 4s, not before it.\nThe other three statements are true.',
 ['This is the modern periodic law, so it is true. Tip: the question asks for the wrong statement.','This is true: more than 78% of the known elements are metals. Tip: non-metals sit only at the top right of the table.','This is true as a general trend; the word "generally" allows small dips. Tip: exceptions such as B and O do not cancel the trend.'])
b.M('7',EG,'medium','Energy is released when a halogen atom in the gas state gains one electron. Which is the correct order of the amount of energy released?',
 ['F > Cl > Br > I','I > Br > Cl > F','Cl > Br > I > F','Cl > F > Br > I'],3,
 'Down the group the atom gets bigger, so less energy is released. F is an exception: its 2p electrons are crowded in a very small atom and repel the new electron. So Cl releases more energy than F.\nValues released in kJ mol^-1: Cl 349, F 328, Br 325, I 295.\n(The choices are written here as full orders, because the original had two choices that were the same.)',
 ['This follows only the size trend and forgets the repulsion in the tiny F atom. Tip: Cl, not F, has the most negative electron gain enthalpy.','This is upside down: the large I atom attracts a new electron least. Tip: bigger atom, less energy released.','F does release less than Cl, but still more than Br and I. Tip: F is out of order by only one place.'])
b.M('8',MP,'easy','In the long form of the periodic table, the period number of an element is equal to its',
 ['maximum principal quantum number','magnetic quantum number','atomic number','maximum azimuthal quantum number'],0,
 'Each new period starts when a new shell (new value of n) begins to fill. So the period number = highest value of n in the atom.\nExample: Na is 1s^2 2s^2 2p^6 3s^1. The highest n is 3, so Na is in period 3.',
 ['The magnetic quantum number only tells the orientation of an orbital. Tip: think of the shell, not the orbital.','Atomic number is different for every element in a period. Tip: period 3 holds Z = 11 to 18.','The azimuthal quantum number tells the type of subshell and helps to find the block. Tip: n gives the period.'])
b.M('9',EC,'easy','What do we call the elements in which the 4f orbitals are filled one electron after another?',
 ['Halogens','Lanthanoids','Actinoids','Transition elements'],1,
 'The 4f subshell fills in the 14 elements after lanthanum, from Ce (Z = 58) to Lu (Z = 71). They are called lanthanoids.',
 ['Halogens fill the p subshell and have the outer configuration ns^2 np^5. Tip: halogens are p-block elements.','Actinoids fill the 5f subshell, not 4f. Tip: 4f = lanthanoids, 5f = actinoids.','Transition elements fill the d subshell. Tip: f-block elements are called inner transition elements.'])
b.M('10',AR_,'easy','Which order of size is correct for the iodine atom and its ions?',
 ['I > I^- > I^+','I^+ > I^- > I','I^- > I > I^+','I > I^+ > I^-'],2,
 'All three have the same 53 protons, but different numbers of electrons: I^- has 54, I has 53 and I^+ has 52.\nAn extra electron increases the repulsion and the ion expands. Losing an electron lowers the repulsion and the ion shrinks.\nSo I^- > I > I^+.',
 ['I^- has one more electron than I, so it must be larger than I. Tip: an anion is always larger than its atom.','I^+ has the fewest electrons, so it is the smallest. Tip: a cation is always smaller than its atom.','This makes the anion the smallest. Tip: same protons, more electrons, bigger size.'])
b.M('11',EG,'medium','An oxide ion forms from an oxygen atom in two steps:\nO(g) + e^- → O^-(g), ΔH = –141 kJ mol^-1\nO^-(g) + e^- → O^2-(g), ΔH = +780 kJ mol^-1\nO^2- has the same number of electrons as neon, but its formation in the gas phase is still unfavourable. Why?',
 ['Oxygen has a high electronegativity.','Repulsion between the electrons is a bigger effect than the stability gained from the noble gas configuration.','Adding an electron to oxygen makes the ion larger.','The O^- ion is smaller than the oxygen atom.'],1,
 'Total enthalpy change = –141 + 780 = +639 kJ mol^-1, so energy must be supplied.\nThe second electron is added to O^-, which is already negative and repels it strongly. This repulsion outweighs the stability of the noble gas configuration.',
 ['A high electronegativity would help oxygen to attract electrons; it cannot explain the +780 kJ. Tip: look for the reason that costs energy.','It is true that the ion gets larger, but this is a result of the repulsion, not the reason for the energy cost. Tip: separate the cause from the effect.','This is false: O^- is larger than O. Tip: anions are larger than their atoms.'])
def sub(k):  # Exemplar 12 is a passage with five MCQs: (a) keeps E12, the others are E12b ... E12e
    b.L[-1]['id']+=k; b.L[-1]['qno']+=k
b.M('12',EC,'medium','The block of an element depends on the type of orbital that receives the last electron. Lanthanum (Z = 57) has the configuration [Xe] 5d^1 6s^2. To which block does it belong?',
 ['s-block','p-block','f-block','d-block'],3,
 'After Xe (54), two electrons fill 6s and the last electron goes to 5d. So lanthanum is a d-block element, in group 3.\nThe 4f orbitals begin to fill only after lanthanum, at cerium (Z = 58).',
 ['The 6s orbital is full, but the last electron is in 5d. Tip: in this chapter, only groups 1 and 2 (and He) are s-block.','There is no 6p electron in lanthanum. Tip: 6p fills from Z = 81 to 86.','The lanthanoids are named after lanthanum, but La itself has no 4f electron. Tip: check the configuration, not the name.'])
b.M('12',EC,'medium','Which outer electronic configuration belongs to the last p-block element of the 6th period?',
 ['4f^14 5d^10 6s^2 6p^6','7s^2 7p^6','5f^14 6d^10 7s^2 7p^0','4f^14 5d^10 6s^2 6p^4'],0,
 'In the 6th period the highest shell is n = 6. The last p-block element has a full p subshell, 6p^6.\nThis element is radon (Z = 86): [Xe] 4f^14 5d^10 6s^2 6p^6.',
 ['Here n = 7, so this is the last element of the 7th period. Tip: period number = highest n.','This has n = 7 and no p electron at all. Tip: a p-block element must have at least one np electron.','6p^4 is polonium (group 16), two places before the end. Tip: the last element of the p-block has np^6.']); sub('b')
b.M('12',MP,'easy','The long form of the periodic table has 7 periods and 18 groups. The seven periods hold 2, 8, 8, 18, 18, 32 and 32 elements. An element with which atomic number would not fit in this table?',
 ['107','118','126','102'],2,
 'Total places = 2 + 8 + 8 + 18 + 18 + 32 + 32 = 118.\nSo the table has room only up to Z = 118. An element with Z = 126 would need a new, 8th period.',
 ['Z = 107 (bohrium) is in the 7th period, in the d-block. Tip: the 7th period runs from Z = 87 to 118.','Z = 118 (oganesson) takes the very last place of the 7th period. Tip: add the elements of all seven periods.','Z = 102 (nobelium) is placed with the actinoids below the main table. Tip: the f-block rows are a part of the table.']); sub('c')
b.M('12',EC,'hard','Element X lies just above the element with Z = 43 in the same group. What is the electronic configuration of X?',
 ['1s^2 2s^2 2p^6 3s^2 3p^6 3d^6 4s^2','1s^2 2s^2 2p^6 3s^2 3p^6 3d^5 4s^2','1s^2 2s^2 2p^6 3s^2 3p^6 3d^5 4s^3 4p^6','1s^2 2s^2 2p^6 3s^2 3p^6 3d^7 4s^2'],1,
 'Z = 43 (technetium) is in the 5th period: [Kr] 4d^5 5s^2, group 7.\nThe 5th period has 18 elements, so the element just above it has Z = 43 – 18 = 25. This is manganese.\nMn: 1s^2 2s^2 2p^6 3s^2 3p^6 3d^5 4s^2.',
 ['This has 26 electrons, which is iron (group 8). Tip: elements in one group have the same number of outer electrons.','An s orbital can hold only 2 electrons, so 4s^3 is impossible. Tip: check the limit of each subshell.','This has 27 electrons, which is cobalt (group 9). Tip: count the electrons; you need 25.']); sub('d')
b.M('12',MP,'easy','What are the elements with atomic numbers 35, 53 and 85 called?',
 ['Halogens','Noble gases','Heavy metals','Light metals'],0,
 'Z = 35 is bromine, 53 is iodine and 85 is astatine. Each one comes just before a noble gas (36, 54, 86).\nAll have the outer configuration ns^2 np^5, so they are in group 17, the halogens.',
 ['The noble gases have Z = 36, 54 and 86, one more in each case. Tip: learn 2, 10, 18, 36, 54, 86.','They are heavy atoms, but bromine and iodine are clearly non-metals. Tip: find the group first.','They are not metals at the left of the table. Tip: one electron short of a noble gas means halogen.']); sub('e')
b.M('13',EG,'medium','Four elements have these configurations:\nA: 1s^2 2s^2 2p^6\nB: 1s^2 2s^2 2p^4\nC: 1s^2 2s^2 2p^6 3s^1\nD: 1s^2 2s^2 2p^5\nWhich order shows an increasing tendency to gain an electron?',
 ['A < B < C < D','D < B < C < A','D < A < B < C','A < C < B < D'],3,
 'A is Ne, B is O, C is Na and D is F.\nNe has a full shell, so it does not want an electron (+116 kJ mol^-1). Na gains one weakly (–53). O gains one more easily (–141). F needs only one electron to reach the neon configuration (–328).\nSo the order is A < C < B < D.',
 ['This puts Na above O, but O is a non-metal and attracts electrons more. Tip: metals have a low tendency to gain electrons.','This is the reverse, from highest to lowest. Tip: a noble gas always comes first in an increasing order.','F is given the lowest tendency, but it is a halogen and has the highest here. Tip: identify the elements from the total electrons first.'])

# ---------- MCQ-II ----------
b.MU('14',VR,'medium','Which of these elements can have a covalency greater than 4? (More than one may be correct)',
 ['Be','P','S','B'],[1,2],
 'P and S are in period 3. They have empty 3d orbitals, so they can use more than four orbitals for bonding. Examples: PCl5 (covalency 5) and SF6 (covalency 6).\nBe and B are in period 2. They have only one 2s and three 2p orbitals, so the highest covalency is 4, as in [BF4]^-.',
 ['Second period elements have only four valence orbitals: one 2s and three 2p.','Check for an example: PCl5 and SF6 exist, but no such compound of Be or B does.'])
b.MU('15',IE,'medium','Some elements give colour to a flame. Their outer electron is held loosely, so the heat of the flame can excite it, and it then gives out visible light. In which groups is this a common property of the elements? (More than one may be correct)',
 ['Group 2','Group 13','Group 1','Group 17'],[0,2],
 'Group 1 and group 2 metals have low ionisation enthalpies, so the energy of a flame is enough to excite their outer electrons. Examples: Na gives yellow, K violet, Ca brick red and Ba apple green.\nBe and Mg are exceptions in group 2, because they hold their electrons too tightly. A few elements of group 13, such as thallium, also colour a flame, but it is not a common property of that group.\nHalogens hold their electrons very tightly.',
 ['The flame excites the electron; it does not need to remove it fully from the atom.','Be and Mg do not give a flame colour, although they are in group 2.'])
b.MU('16',MP,'medium','Representative elements are the s-block and p-block elements. Which sets have the atomic numbers of representative elements only? (More than one may be correct)',
 ['3, 33, 53, 87','2, 10, 22, 36','7, 17, 25, 37, 48','9, 35, 51, 88'],[0,3],
 '3 (Li), 33 (As), 53 (I) and 87 (Fr) are all s-block or p-block.\n9 (F), 35 (Br), 51 (Sb) and 88 (Ra) are also all s-block or p-block.\n22 (Ti) is a d-block element, so the set 2, 10, 22, 36 fails.\n25 (Mn) and 48 (Cd) are d-block elements, so the set 7, 17, 25, 37, 48 fails.',
 ['One d-block element is enough to spoil the whole set, so check every number.','The d-block elements of periods 4 and 5 are Z = 21 to 30 and Z = 39 to 48.'])
b.MU('17',EG,'medium','Which of these gaseous atoms gain one electron more readily than the other elements of their own group? (More than one may be correct)',
 ['O(g)','Cl(g)','Na(g)','S(g)'],[1,3],
 'The atom that gains an electron most readily has the most negative electron gain enthalpy in its group.\nGroup 16 (kJ mol^-1): O –141, S –200, Se –195. So S is the best.\nGroup 17: F –328, Cl –349, Br –325. So Cl is the best.\nGroup 1: Li –60, Na –53, so Na is not the best. O and F are very small, and their crowded electrons repel the new electron.',
 ['Do not pick the first member of the group: O and F are less negative than S and Cl.','Compare each atom with its own group only, not with the other choices.'])
b.MU('18',IE,'medium','Which of these statements are correct? For atomic radius, compare metallic and covalent radii. (More than one may be correct)',
 ['Chlorine has a less negative electron gain enthalpy than fluorine.','Of all the elements, helium has the highest first ionisation enthalpy.','Mercury and bromine are liquids at room temperature.','The alkali metal has the largest atomic radius in its period.'],[1,2,3],
 'He is very small and has a full 1s^2 shell, so its first ionisation enthalpy (2372 kJ mol^-1) is the highest.\nHg is a liquid metal and Br2 is a liquid non-metal at room temperature.\nAn alkali metal starts each period with the lowest effective nuclear charge, so it is the largest atom there.\nThe chlorine statement is wrong: Cl (–349) is more negative than F (–328 kJ mol^-1).',
 ['F is the most electronegative element, but Cl has the most negative electron gain enthalpy.','Noble gas radii are van der Waals radii, so they are not compared with metallic or covalent radii.'])
b.MU('19',AR_,'medium','Which sets contain only ions, and all the ions are isoelectronic with each other? (Atomic numbers: Al 13, P 15, S 16, Cl 17, Ar 18, K 19, Ca 20, Sc 21, Ti 22, V 23, Cr 24, Zn 30, Ga 31. More than one may be correct)',
 ['Zn^2+, Ca^2+, Ga^3+, Al^3+','K^+, Ca^2+, Sc^3+, Cl^-','Ti^4+, Ar, Cr^3+, V^5+','P^3-, S^2-, Cl^-, K^+'],[1,3],
 'Electrons = atomic number – positive charge, or + negative charge.\nK^+, Ca^2+, Sc^3+ and Cl^- all have 18 electrons.\nP^3-, S^2-, Cl^- and K^+ all have 18 electrons.\nZn^2+ and Ga^3+ have 28, Ca^2+ has 18 and Al^3+ has 10, so this set fails.\nTi^4+ and V^5+ have 18, but Cr^3+ has 21. Also Ar is an atom, not an ion.',
 ['Subtract electrons for a positive charge and add them for a negative charge.','Check every member of the set; three matching species are not enough.'])
b.MU('20',EG,'hard','Each order below is given for the property in brackets. In which cases is the order wrong for that property? (More than one may be correct)',
 ['Al^3+ < Mg^2+ < Na^+ < F^- (increasing ionic size)','B < C < N < O (increasing first ionisation enthalpy)','I < Br < Cl < F (increasing energy released on gaining an electron)','Li < Na < K < Rb (increasing metallic radius)'],[1,2],
 'First ionisation enthalpy: N has a stable half-filled 2p^3 subshell, so N is higher than O. The correct order is B < C < O < N.\nEnergy released on gaining an electron: Cl releases more than F, because electrons in the small F atom repel strongly. The correct order is I < Br < F < Cl.\nThe ionic size order is right: all have 10 electrons and the nuclear charge falls from Al to F.\nThe metallic radius order is right: a new shell is added at each step down group 1.',
 ['The question asks for the orders that are wrong.','Two famous exceptions are used here: N is above O in ionisation enthalpy, and Cl is above F in electron gain.'],time=120)
b.MU('21',EG,'easy','Which of these have no unit? (More than one may be correct)',
 ['Electronegativity','Electron gain enthalpy','Ionisation enthalpy','Metallic character'],[0,3],
 'Electronegativity is a relative number on a scale, for example 4.0 for F on the Pauling scale. Metallic character is only a description of behaviour, so it has no unit.\nElectron gain enthalpy and ionisation enthalpy are energy changes. Their unit is kJ mol^-1.',
 ['Any quantity with the word enthalpy is an energy and has the unit kJ mol^-1.','Electronegativity is not an energy; it only compares how strongly atoms pull shared electrons.'])
b.MU('22',AR_,'medium','How do ionic radii depend on effective nuclear charge and on screening effect? (More than one may be correct)',
 ['They vary inversely with the effective nuclear charge.','They vary inversely with the square of the effective nuclear charge.','They vary directly with the square of the screening effect.','They vary directly with the screening effect.'],[0,3],
 'A larger effective nuclear charge pulls the outer electrons in, so the radius becomes smaller (inverse relation).\nA larger screening effect weakens the pull of the nucleus, so the radius becomes larger (direct relation).\nNo square is involved in either relation.',
 ['More screening means a lower effective nuclear charge, so the two effects act in opposite ways.','Do not add a square just because Coulomb law has one; the radius does not follow it here.'])
b.MU('23',MP,'easy','An element is in the 3rd period and group 13. Which descriptions fit this element? (More than one may be correct)',
 ['It is a liquid metal.','It is a good conductor of electricity.','It is a solid non-metal.','It is a solid metal.'],[1,3],
 'Period 3 means the outer shell is n = 3. Group 13 means the outer configuration is 3s^2 3p^1. The element is aluminium (Z = 13).\nAluminium is a solid metal and a good conductor of electricity; it is used in power cables.',
 ['Boron is the non-metal of group 13, but it is in period 2.','Gallium melts near 30 °C, but it is in period 4, not period 3.'])
