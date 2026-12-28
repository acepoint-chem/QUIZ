import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-3','ncert')
AA,BB,CC,DD,EE,FF,GG=range(7)
S=dict(g='solved')

# ---------- Solved examples ----------
b.W('3.1',BB,'easy',2,'An element with atomic number 120 is made in future. Work out its temporary IUPAC name and its symbol.',
'''Each digit of the atomic number has its own root: 1 = un, 2 = bi, 0 = nil.
Write the roots in the order of the digits and add "ium" at the end.
un + bi + nil + ium = unbinilium
The symbol is made from the first letter of each root: u, b, n.
Name: unbinilium. Symbol: Ubn''',
['un, bi, nil / un bi nil / roots','unbinilium','Ubn'],
'The systematic name is only a code for the digits of the atomic number. Only the first letter of the symbol is a capital.',**S)

b.W('3.2',CC,'medium',3,'The fifth period of the periodic table has 18 elements. Explain this number with the help of the orbitals that are filled.',
'''A period starts when a new shell begins to fill. In the fifth period, filling starts with 5s (n = 5).
The subshells filled in this period, in order of increasing energy, are 5s < 4d < 5p.
Number of orbitals: one 5s + five 4d + three 5p = 9 orbitals
Each orbital can hold 2 electrons.
Maximum number of electrons = 9 × 2 = 18
Each new electron belongs to a new element, so the fifth period has 18 elements.''',
['5s < 4d < 5p / 5s, 4d, 5p / 5s 4d 5p','9 orbitals / nine orbitals','2 electrons / two electrons','18 elements / 18'],
'The 4f and 5d subshells have higher energy than 5p, so they are not filled here. They wait for the sixth period.',**S)

b.W('3.3',CC,'medium',4,'Elements with Z = 117 and Z = 120 lie beyond the naturally occurring elements. For each one, name the family (group) it belongs to and write its expected electronic configuration.',
'''Z = 117
The noble gas before it is radon (Z = 86), so 117 – 86 = 31 electrons are outside the radon core.
Fill them in order: 7s (2), 5f (14), 6d (10), 7p (5).
Configuration: [Rn] 5f^14 6d^10 7s^2 7p^5
The outer configuration is ns^2 np^5, so it belongs to the halogen family, group 17.
Z = 120
The noble gas before it is oganesson, Og (Z = 118), so 2 electrons are outside this core. They enter 8s.
Configuration: [Og] 8s^2
The outer configuration is ns^2, so it belongs to the alkaline earth metals, group 2.''',
['halogen family / group 17 / halogens','[Rn] 5f^14 6d^10 7s^2 7p^5 / 5f^14 6d^10 7s^2 7p^5','alkaline earth metals / group 2','[Og] 8s^2 / 8s^2 / [Uuo] 8s^2'],
'The outer electrons fix the group. Element 117 is now known and named tennessine (Ts); element 120 has not been made yet. Uuo is the old temporary symbol of Og.',**S)

b.W('3.4',GG,'easy',2,'Use the positions of these elements in the periodic table to arrange them in order of increasing metallic character: Si, Be, Mg, Na, P.',
'''Metallic character decreases from left to right in a period and increases down a group.
Na, Mg, Si and P are in period 3, from left to right. So P < Si < Mg < Na.
Be is just above Mg in group 2, so Be is less metallic than Mg.
Si is a metalloid and Be is a metal, so Si is less metallic than Be.
Increasing metallic character: P < Si < Be < Mg < Na''',
['decreases from left to right / decreases across a period / decreases along a period','increases down a group / increases down the group','P < Si < Be < Mg < Na'],
'Put the elements of one period in order first, then fit in the element from the other period by using its group.',**S)

b.W('3.5',DD,'easy',2,'Look at these four species: Mg, Mg^2+, Al, Al^3+. Which one is the largest and which one is the smallest? Give reasons.',
'''Mg and Al are in the same period. Atomic radius decreases across a period, so Mg is larger than Al.
A cation is smaller than its parent atom, so Mg^2+ is smaller than Mg, and Al^3+ is smaller than Al.
Mg^2+ and Al^3+ are isoelectronic: both have 10 electrons. Al^3+ has the greater nuclear charge (13 against 12), so it pulls the electrons closer and is smaller.
Largest: Mg
Smallest: Al^3+''',
['decreases across a period / radius decreases across a period','cation is smaller than its parent atom / cation is smaller','isoelectronic / 10 electrons','Largest: Mg / Mg is larger than Al','Smallest: Al^3+ / Al^3+ is the smallest'],
'Compare atoms by the period trend, and compare isoelectronic ions by nuclear charge: more protons, smaller size.',**S)

b.W('3.6',EE,'medium',2,'The first ionisation enthalpies of three elements of period 3 are:\nNa: 496 kJ mol^-1\nMg: 737 kJ mol^-1\nSi: 786 kJ mol^-1\nWill the value for Al be nearer to 575 kJ mol^-1 or to 760 kJ mol^-1? Give the reason.',
'''The value will be nearer to 575 kJ mol^-1.
Mg has the outer configuration 3s^2. Its first electron is removed from the 3s orbital.
Al has the outer configuration 3s^2 3p^1. Its first electron is removed from the 3p orbital.
A 3p electron penetrates less towards the nucleus than a 3s electron, and the 3s electrons shield it from the nucleus.
So the 3p electron of Al is held less tightly and is easier to remove.
Therefore the value for Al must be lower than that for Mg (737 kJ mol^-1). Only 575 kJ mol^-1 fits.''',
['575 kJ mol^-1 / 575','3p electron / 3p orbital','shield / shielding / shielded','lower than that for Mg / lower than Mg / less than Mg'],
'The trap is to place Al between Mg and Si because of the period trend. The first ionisation enthalpy dips when filling moves from s to p.',**S)

b.W('3.7',FF,'medium',3,'Among P, S, Cl and F, which element has the most negative electron gain enthalpy and which has the least negative? Explain.',
'''Across a period, electron gain enthalpy generally becomes more negative. So in period 3 the order is P < S < Cl in magnitude.
Down a group, it generally becomes less negative, so F might be expected to beat Cl.
But F is very small. The added electron enters the compact 2p subshell and feels strong repulsion from the electrons already there.
In Cl the added electron enters the larger 3p subshell, where the repulsion is weaker. So Cl releases more energy than F.
Most negative: Cl (chlorine)
Least negative: P (phosphorus)''',
['more negative across a period / across a period','strong repulsion / repulsion / more repulsion','larger 3p / 3p','Most negative: Cl / chlorine','Least negative: P / phosphorus'],
'Fluorine is the most electronegative element, but chlorine has the most negative electron gain enthalpy.',**S)

b.W('3.8',GG,'easy',2,'Use the positions of the elements in the periodic table to predict the formula of the compound formed by:\n(a) silicon and bromine\n(b) aluminium and sulphur',
'''(a) Silicon is in group 14, so its valence is 4.
Bromine is in group 17, so its valence is 1.
One Si combines with four Br. Formula: SiBr4
(b) Aluminium is in group 13, so its valence is 3.
Sulphur is in group 16, so its valence is 2.
Two Al (2 × 3 = 6) combine with three S (3 × 2 = 6). Formula: Al2S3''',
['valence is 4 / valency 4','valence is 1 / valency 1','SiBr4','valence is 3 / valency 3','valence is 2 / valency 2','Al2S3'],
'Total valence used by both elements must be equal. Cross the valences, then simplify if needed.',**S)

b.W('3.9',GG,'medium',2,'In the complex ion [AlCl(H2O)5]^2+, does aluminium have the same value for its oxidation state and its covalency? Show how you get each value.',
'''No, the two values are different.
Oxidation state: let it be x. Cl has charge –1 and H2O has charge 0.
x + (–1) + 5 × 0 = +2, so x = +3
Covalency: Al is bonded to one Cl and five O atoms (of the water molecules).
Number of bonds formed by Al = 1 + 5 = 6, so its covalency is 6.
Oxidation state = +3, covalency = 6''',
['No / not the same / different','x = +3 / oxidation state = +3 / +3','one Cl and five O / 1 + 5','covalency is 6 / covalency = 6'],
'Oxidation state counts charge; covalency counts the bonds (shared pairs) around the atom.',**S)

b.W('3.10',GG,'easy',2,'Write reactions with water to show that Na2O is a basic oxide while Cl2O7 is an acidic oxide. How can the two solutions be tested?',
'''Na2O reacts with water to give a strong base, sodium hydroxide:
Na2O + H2O → 2NaOH
So Na2O is a basic oxide.
Cl2O7 reacts with water to give a strong acid, perchloric acid:
Cl2O7 + H2O → 2HClO4
So Cl2O7 is an acidic oxide.
Litmus test: the NaOH solution turns red litmus blue. The HClO4 solution turns blue litmus red.''',
['Na2O + H2O → 2NaOH / 2NaOH / NaOH','strong base / base','Cl2O7 + H2O → 2HClO4 / 2HClO4 / HClO4','strong acid / acid','litmus'],
'Across a period, oxides change from basic (left) to acidic (right).',**S)

# ---------- Exercises ----------
b.W('3.1',AA,'easy',2,'What is the main idea behind the way elements are arranged in the periodic table? Why is this arrangement useful?',
'''The main idea is to put elements with similar properties together in the same group.
Elements are placed in order of increasing atomic number. Similar outer electronic configurations then repeat at regular intervals, and these elements fall in one vertical column (group).
Use: we need not study each of the more than 100 elements separately. From the position of an element we can predict its properties and those of its compounds.''',
['similar properties','same group / group','increasing atomic number / atomic number','predict its properties / predict / easy to study'],
'Same group means similar outer electrons, and so similar chemistry.')

b.W('3.2',AA,'easy',3,'On which property of the elements did Mendeleev base his periodic table? Did he follow it strictly everywhere? Support your answer with an example.',
'''Mendeleev used atomic weight (atomic mass). He arranged the elements in order of increasing atomic weight and placed elements with similar properties in the same group.
No, he did not follow this order strictly.
When the order of atomic weight did not match the properties, he gave more importance to similar properties. He thought that some atomic weights had been measured wrongly.
Example: iodine (126.9) has a lower atomic weight than tellurium (127.6). Still, he placed iodine after tellurium, in the group of fluorine, chlorine and bromine, because its properties are like theirs.
He also left gaps for elements that were not yet discovered, such as gallium and germanium.''',
['atomic weight / atomic mass','No, he did not / not strictly / did not stick','similar properties / similarity in properties','iodine after tellurium / iodine and tellurium / iodine'],
'The iodine–tellurium problem disappears when atomic number is used: Te is 52 and I is 53.')

b.W('3.3',AA,'easy',2,"How does the basis of Mendeleev's Periodic Law differ from the basis of the Modern Periodic Law?",
'''Mendeleev's Periodic Law: the properties of the elements are a periodic function of their atomic weights (atomic masses).
Modern Periodic Law: the physical and chemical properties of the elements are periodic functions of their atomic numbers.
So the basic difference is the property used for arranging elements: atomic weight in Mendeleev's law, atomic number in the modern law.''',
['atomic weights / atomic masses / atomic mass / atomic weight','atomic numbers / atomic number','periodic function / periodic functions'],
'Atomic number equals the number of electrons in a neutral atom, and electrons decide the chemistry. So it is the better basis.')

b.W('3.4',CC,'medium',3,'Use quantum numbers and the order of filling of orbitals to show that there should be 32 elements in the sixth period.',
'''The sixth period begins when the shell with principal quantum number n = 6 starts to fill.
Order of filling in this period: 6s < 4f < 5d < 6p
The number of orbitals in a subshell is 2l + 1:
6s (l = 0): 1 orbital
4f (l = 3): 7 orbitals
5d (l = 2): 5 orbitals
6p (l = 1): 3 orbitals
Total = 1 + 7 + 5 + 3 = 16 orbitals
Each orbital holds at most 2 electrons (m_s = +½ and –½).
Maximum electrons = 16 × 2 = 32, so the sixth period has 32 elements.''',
['n = 6','6s < 4f < 5d < 6p / 6s, 4f, 5d, 6p / 6s 4f 5d 6p','16 orbitals / 16','2 electrons / two electrons','32 elements / 32'],
'Count the subshells filled between one noble gas and the next, not all the subshells of n = 6.')

b.W('3.5',BB,'medium',2,'An element has atomic number 114. Find its period and its group in the periodic table.',
'''The noble gas before it is radon (Z = 86).
Electrons outside the radon core = 114 – 86 = 28
Filling order: 7s (2), 5f (14), 6d (10), 7p (2)
Configuration: [Rn] 5f^14 6d^10 7s^2 7p^2
The highest value of n is 7, so it is in period 7.
The outer configuration is ns^2 np^2. For a p-block element, group = 10 + 2 + 2 = 14.
So the element (flerovium, Fl) is in period 7 and group 14.''',
['[Rn] 5f^14 6d^10 7s^2 7p^2 / 7s^2 7p^2','period 7 / 7th period / seventh period','group 14 / 14th group'],
'Highest n gives the period. For p-block elements, group number = 10 + number of outer s and p electrons.')

b.W('3.6',BB,'easy',2,'An element lies in period 3 and group 17. What is its atomic number?',
'''Period 3 means the outermost shell has n = 3.
Group 17 means the outer configuration is ns^2 np^5, which is 3s^2 3p^5.
Full configuration: 1s^2 2s^2 2p^6 3s^2 3p^5
Number of electrons = 2 + 2 + 6 + 2 + 5 = 17
Atomic number = 17. The element is chlorine (Cl).''',
['3s^2 3p^5','atomic number = 17 / 17','chlorine / Cl'],
'Another way: period 3 ends at argon (18, group 18), so group 17 is one place before it: 17.')

b.W('3.7',BB,'easy',2,'Name an element whose name is linked with:\n(i) the Lawrence Berkeley Laboratory\n(ii) Glenn Seaborg, who led the group that made many heavy elements',
'''(i) Lawrencium, Lr (Z = 103). It is named after Ernest Lawrence, the founder of this laboratory. Berkelium, Bk (Z = 97), named after the city of Berkeley, is also correct.
(ii) Seaborgium, Sg (Z = 106). It is named after Glenn T. Seaborg.''',
['lawrencium / berkelium / Lr / Bk','seaborgium / Sg'],
'The question is usually read as "which element carries this name". The same teams made and named other heavy elements too, for example californium and americium.')

b.W('3.8',CC,'easy',2,'Members of one group of the periodic table resemble each other in their physical and chemical properties. Give the reason, with an example.',
'''The properties of an element depend mainly on its valence electrons.
Elements of the same group have the same number of valence electrons and a similar outer electronic configuration. Only the value of n changes.
So they show similar chemical reactions and similar physical properties.
Example: Li (2s^1), Na (3s^1) and K (4s^1) in group 1 all have the configuration ns^1. Each loses one electron easily to form a +1 ion.''',
['same number of valence electrons / valence electrons','similar outer electronic configuration / same outer electronic configuration / similar valence shell electronic configuration','ns^1 / example'],
'The properties are similar but not identical. They change gradually down the group because the size increases.')

b.W('3.9',DD,'easy',3,'Explain what is meant by (a) atomic radius and (b) ionic radius. Give one example of how each is found.',
'''(a) Atomic radius is a measure of the size of an atom. The electron cloud has no sharp boundary, so the radius is found from the distance between the nuclei of two bonded atoms.
Covalent radius (non-metals): half the distance between the nuclei of two like atoms joined by a single bond. Example: in Cl2 the distance is 198 pm, so the radius of Cl is 99 pm.
Metallic radius (metals): half the distance between the nuclei of two neighbouring atoms in the metal crystal. Example: in copper it is 256 pm, so the radius is 128 pm.
(b) Ionic radius is a measure of the size of an ion (cation or anion). It is found from the distance between the cation and the anion in an ionic crystal such as NaCl.''',
['size of an atom','half the distance / half the internuclear distance','covalent radius','metallic radius','size of an ion','ionic crystal / distance between the cation and the anion'],
'A cation is smaller and an anion is larger than its parent atom, so ionic radius and atomic radius are never the same for an element.')

b.W('3.10',DD,'easy',4,'State how atomic radius changes (a) from left to right in a period and (b) from top to bottom in a group. Explain each change.',
'''(a) In a period: atomic radius generally decreases from left to right.
Reason: the electrons are added to the same valence shell, while the nuclear charge increases by one at each step. The effective nuclear charge increases, so the outer electrons are pulled closer.
Example: Li 152 pm, F 64 pm.
(b) In a group: atomic radius increases from top to bottom.
Reason: a new shell is added at each step, so the principal quantum number n increases and the valence electrons are farther from the nucleus. The inner electrons also shield the outer electrons from the nucleus.
Example: Li 152 pm, Na 186 pm.''',
['decreases from left to right / decreases across a period / decreases','effective nuclear charge increases / effective nuclear charge','increases from top to bottom / increases down the group / increases','new shell / principal quantum number / n increases','shield / shielding'],
'Noble gases are left out of this trend. Their van der Waals radii are not comparable with covalent radii.')

b.W('3.11',DD,'medium',3,'What are isoelectronic species? For each of the following, name one species that has the same number of electrons:\n(i) F^-\n(ii) Ar\n(iii) Mg^2+\n(iv) Rb^+',
'''Isoelectronic species are atoms or ions that have the same number of electrons.
(i) F^- has 9 + 1 = 10 electrons. Isoelectronic species: Na^+ (or Ne, O^2-, N^3-, Mg^2+, Al^3+)
(ii) Ar has 18 electrons. Isoelectronic species: K^+ (or Cl^-, S^2-, Ca^2+)
(iii) Mg^2+ has 12 – 2 = 10 electrons. Isoelectronic species: Ne (or Na^+, F^-, O^2-, Al^3+)
(iv) Rb^+ has 37 – 1 = 36 electrons. Isoelectronic species: Kr (or Br^-, Sr^2+)''',
['same number of electrons','10 electrons','18 electrons','36 electrons','K^+ / Cl^- / S^2- / Ca^2+','Kr / Br^- / Sr^2+'],
'Any one correct species is enough for each part. Count electrons as Z minus the positive charge, or Z plus the negative charge.')

b.W('3.12',DD,'medium',3,'Six ions are given: N^3-, O^2-, F^-, Na^+, Mg^2+, Al^3+.\n(a) Which feature do they all share?\n(b) Arrange them in order of increasing ionic radius and give the reason.',
'''(a) Each ion has 10 electrons (1s^2 2s^2 2p^6). They are isoelectronic.
(b) The number of electrons is the same, so the size depends on the nuclear charge Z. A greater nuclear charge pulls the electrons closer and makes the ion smaller.
Z values: N 7, O 8, F 9, Na 11, Mg 12, Al 13
Al^3+ has the greatest nuclear charge, so it is the smallest. N^3- has the least, so it is the largest.
Increasing ionic radius: Al^3+ < Mg^2+ < Na^+ < F^- < O^2- < N^3-''',
['10 electrons','isoelectronic / same number of electrons','greater nuclear charge / nuclear charge','Al^3+ < Mg^2+ < Na^+ < F^- < O^2- < N^3-'],
'For isoelectronic ions, size falls as Z rises. The most negative ion is the largest.')

b.W('3.13',DD,'easy',3,'A cation is smaller than the atom it comes from, but an anion is larger than its atom. Explain why.',
'''Cation: it forms when an atom loses one or more electrons.
The nuclear charge stays the same but fewer electrons are left, so each electron is pulled more strongly. Often the whole outermost shell is lost.
So a cation is smaller than its parent atom. Example: Na 186 pm, Na^+ 95 pm.
Anion: it forms when an atom gains one or more electrons.
The nuclear charge stays the same but there are more electrons. Repulsion between electrons increases and the effective nuclear charge decreases, so the electron cloud spreads out.
So an anion is larger than its parent atom. Example: F 64 pm, F^- 136 pm.''',
['nuclear charge stays the same / same nuclear charge','fewer electrons / loses','pulled more strongly / effective nuclear charge','repulsion between electrons increases / repulsion','smaller than its parent atom / cation is smaller','larger than its parent atom / anion is larger'],
'The number of protons does not change when an ion forms. Only the number of electrons changes.')

b.W('3.14',EE,'medium',3,'The definitions of ionisation enthalpy and electron gain enthalpy both contain the words "isolated gaseous atom" and "ground state". Why are these words needed?',
'''Isolated gaseous atom: in a solid or a liquid, atoms attract each other. Extra energy would be needed to separate them, and this would change the measured value. In the gaseous state the atoms are far apart and there is almost no force between them. So the energy change belongs only to removing or adding the electron.
Ground state: it is the state of lowest energy of the atom. An atom in an excited state already has extra energy, so less energy would be needed to remove its electron, and the electron gain enthalpy would also be different.
These two conditions give every element the same starting point, so the values of different elements can be compared.''',
['gaseous state / gaseous','no force between them / attract each other / no interaction','lowest energy','excited state','compared / comparison'],
'Both words fix the starting conditions, so that a value depends only on the element.')

b.W('3.15',EE,'medium',2,'In its ground state, the electron of a hydrogen atom has an energy of –2.18 × 10^-18 J. Find the ionisation enthalpy of atomic hydrogen in J mol^-1. (N_A = 6.022 × 10^23 mol^-1)',
'''Ionisation means taking the electron from the ground state (n = 1) to infinity, where its energy is 0.
Energy needed for one atom = 0 – (–2.18 × 10^-18 J) = 2.18 × 10^-18 J
Energy needed for one mole of atoms = energy for one atom × N_A
= 2.18 × 10^-18 J × 6.022 × 10^23 mol^-1
= 1.31 × 10^6 J mol^-1''',
['2.18 × 10^-18 J / 2.18 × 10^-18','6.022 × 10^23','1.31 × 10^6 J mol^-1 / 1.31 × 10^6 / 1.312 × 10^6 / 1.313 × 10^6'],
'The energy of the electron is negative, but the ionisation enthalpy is positive because energy must be supplied. The answer equals about 1310 kJ mol^-1.')

b.W('3.16',EE,'medium',4,'The first ionisation enthalpies of the elements of the second period follow this order:\nLi < B < Be < C < O < N < F < Ne\nExplain why\n(i) the value for Be is higher than that for B\n(ii) the value for O is lower than the values for N and F.',
'''(i) Be is 1s^2 2s^2 and B is 1s^2 2s^2 2p^1.
In Be the electron is removed from a 2s orbital; in B it is removed from a 2p orbital.
A 2s electron penetrates closer to the nucleus than a 2p electron, so it is held more tightly. The 2p electron of B is also shielded by the inner electrons more than the 2s electrons of Be.
So more energy is needed for Be.
(ii) N is 2s^2 2p^3 and O is 2s^2 2p^4.
In N the three 2p electrons are in three different orbitals. This half-filled arrangement is stable.
In O two of the four 2p electrons are in the same orbital and repel each other. One of them is easier to remove, so O has a lower value than N.
F (2s^2 2p^5) has a greater nuclear charge and a smaller size than O. Its electrons are held more tightly, so O also has a lower value than F.''',
['2s electron penetrates / penetrates closer / penetration','2p orbital / 2p electron','half-filled / half filled','same orbital / repel each other / repulsion','greater nuclear charge / higher nuclear charge'],
'Two dips break the rise across a period: from group 2 to 13 (s to p) and from group 15 to 16 (pairing starts).')

b.W('3.17',EE,'medium',3,'Sodium has a lower first ionisation enthalpy than magnesium, but its second ionisation enthalpy is higher than that of magnesium. How do you explain this?',
'''Configurations: Na is [Ne] 3s^1, Mg is [Ne] 3s^2
First ionisation: in both atoms a 3s electron is removed. Mg has a greater nuclear charge and a smaller size, so its 3s electron is held more tightly. Na also gains the stable neon configuration when it loses one electron. So Na has the lower first value.
Second ionisation: Na^+ is 1s^2 2s^2 2p^6, a stable noble gas configuration. The second electron must come from the inner shell with n = 2, close to the nucleus. This needs very high energy.
Mg^+ is [Ne] 3s^1. Its second electron is still an outer 3s electron, and losing it gives the stable neon configuration. This needs much less energy.
So the second value is higher for Na than for Mg.''',
['[Ne] 3s^1 / 3s^1','greater nuclear charge / higher nuclear charge','noble gas configuration / neon configuration / 1s^2 2s^2 2p^6','inner shell / n = 2','Mg^+ is [Ne] 3s^1 / Mg^+'],
'Always write the configuration of the ion formed after the first loss, then decide where the next electron comes from.')

b.W('3.18',EE,'easy',3,'Down a group of main group elements, the ionisation enthalpy usually falls. List the factors responsible and explain them.',
'''1. Increase in atomic size: a new shell is added at each step, so the outermost electron is farther from the nucleus and is attracted less.
2. Increase in shielding (screening): the number of inner shells increases. The inner electrons shield the outermost electron from the nucleus more.
The nuclear charge also increases down the group, and this alone would hold the electron more tightly. But the larger size and the greater shielding outweigh it.
So the outermost electron becomes easier to remove, and ionisation enthalpy decreases down the group.''',
['atomic size / size / new shell','shielding / screening','nuclear charge','outweigh / more than','easier to remove / less energy'],
'A full answer names the opposing factor too: nuclear charge rises, but shielding and distance win.')

b.W('3.19',EE,'hard',3,'The first ionisation enthalpies (kJ mol^-1) of the elements of group 13 are:\nB: 801\nAl: 577\nGa: 579\nIn: 558\nTl: 589\nThe values do not fall steadily down the group. Explain why.',
'''General trend: ionisation enthalpy should decrease down a group because size and shielding increase. The fall from B to Al and from Ga to In follows this trend.
Ga is slightly higher than Al: Ga comes after the ten 3d elements. Its 3d^10 electrons shield the outer electron poorly. The effective nuclear charge is higher than expected, so the outer electron is held more tightly.
Tl is higher than In: Tl comes after the 4f and 5d elements. Its 4f^14 and 5d^10 electrons shield very poorly. The large increase in nuclear charge is not balanced by shielding, so the outer electron is held more tightly.''',
['decrease down a group / decreases down the group','3d^10 / 3d electrons / 3d','shield the outer electron poorly / poor shielding / shield poorly','effective nuclear charge','4f^14 / 4f'],
'Shielding power falls in the order s > p > d > f. A filled d or f subshell just inside raises the ionisation enthalpy.')

b.W('3.20',FF,'easy',3,'In each pair, which element has the more negative electron gain enthalpy? Give the reason.\n(i) O or F\n(ii) F or Cl',
'''(i) F
O and F are in the same period. F has a greater nuclear charge and a smaller size, so it attracts the added electron more. Also, F (2s^2 2p^5) reaches the stable neon configuration by gaining just one electron.
(Values: O –141, F –328 kJ mol^-1)
(ii) Cl
F is very small, so the electron added to its 2p subshell feels strong repulsion from the electrons already there. In Cl the electron enters the larger 3p subshell and the repulsion is less.
(Values: F –328, Cl –349 kJ mol^-1)''',
['(i) F / F is more negative than O / fluorine','greater nuclear charge / smaller size / noble gas configuration / neon configuration','(ii) Cl / chlorine','repulsion','larger 3p / 3p'],
'Across a period follow the trend. For the second and third members of a group remember the exception: Cl beats F, and S beats O.')

b.W('3.21',FF,'medium',3,'Compared with its first electron gain enthalpy, will the second electron gain enthalpy of oxygen be positive, more negative or less negative? Justify.',
'''The second electron gain enthalpy of O is positive.
First step: O(g) + e^- → O^-(g), –141 kJ mol^-1. The neutral atom attracts the electron, so energy is released.
Second step: O^-(g) + e^- → O^2-(g)
Here the electron is added to an ion that is already negative. The negative ion repels the incoming electron, and the ion is also small.
Energy must be supplied to overcome this repulsion. So the second step is endothermic and its enthalpy change is positive.''',
['positive','energy is released / –141','negative ion repels / repels / repulsion','energy must be supplied / energy is needed / endothermic'],
'The second electron gain enthalpy is positive for every element. O^2- exists in oxides because the lattice enthalpy pays for this energy.')

b.W('3.22',FF,'easy',2,'Electron gain enthalpy and electronegativity both describe attraction for electrons. What is the basic difference between them?',
'''Electron gain enthalpy: it is the enthalpy change when an electron is added to an isolated gaseous atom to form a negative ion. It is about an atom on its own gaining a full electron. It can be measured and has the unit kJ mol^-1.
Electronegativity: it is the tendency of an atom in a compound to attract the shared pair of electrons towards itself. It is about a bonded atom. It is a relative number without a unit and cannot be measured directly.''',
['isolated gaseous atom','enthalpy change / energy change','shared pair of electrons / shared electrons / shared pair','kJ mol^-1 / can be measured','without a unit / no unit / cannot be measured / relative number'],
'Isolated atom: electron gain enthalpy. Bonded atom: electronegativity. This is why Cl leads in the first and F in the second.')

b.W('3.23',FF,'medium',2,'A student says, "On the Pauling scale nitrogen has an electronegativity of 3.0, and this value is the same in every compound of nitrogen." Do you agree? Explain.',
'''No, the statement is not correct.
Electronegativity is not a fixed property of an atom. It depends on the element to which the atom is bonded.
It also changes with the oxidation state and the hybridisation of the atom. For example, N is in the –3 state in NH3 but in the +4 state in NO2, so its pull on the shared electrons is different in the two compounds.
The value 3.0 is only an approximate, average value for nitrogen.''',
['not correct / incorrect / wrong / do not agree','depends on the element to which / depends on the element / not constant / not fixed','oxidation state / hybridisation'],
'A higher positive oxidation state or more s character makes the same atom more electronegative.')

b.W('3.24',DD,'easy',3,'Use the idea of effective nuclear charge to explain what happens to the radius of an atom when it\n(a) gains an electron\n(b) loses an electron.',
'''(a) Gains an electron: an anion is formed.
The number of protons is unchanged but there is one more electron. Repulsion between the electrons increases, and the effective nuclear charge on each electron decreases.
The electron cloud expands, so the radius increases. Example: F 64 pm → F^- 136 pm
(b) Loses an electron: a cation is formed.
The number of protons is unchanged but there is one electron less. Repulsion decreases and the effective nuclear charge on each remaining electron increases.
The electron cloud shrinks, so the radius decreases. Example: Na 186 pm → Na^+ 95 pm''',
['anion','repulsion between the electrons increases / repulsion','radius increases','cation','effective nuclear charge','radius decreases'],
'Think of the ratio of protons to electrons. A higher ratio means a smaller species.')

b.W('3.25',EE,'medium',2,'Two isotopes of an element are compared. Should their first ionisation enthalpies be equal or different? Justify.',
'''They should be the same.
Isotopes have the same atomic number, so they have the same nuclear charge.
They also have the same number of electrons and the same electronic configuration, so the size and the shielding are the same.
Ionisation enthalpy depends on these factors. Isotopes differ only in the number of neutrons (mass number), and neutrons have no charge, so they do not affect the attraction on the electron.''',
['same','same nuclear charge / nuclear charge / same atomic number','same electronic configuration / electronic configuration','neutrons'],
'Very careful measurements do show a tiny difference between isotopes, but it is far too small to matter here.')

b.W('3.26',GG,'easy',3,'Give the main differences between metals and non-metals. Include both physical and chemical points.',
'''Metals
1. They lose electrons easily and form cations (electropositive).
2. They have low ionisation enthalpy and less negative electron gain enthalpy.
3. They have low electronegativity and act as reducing agents.
4. They usually form basic oxides, for example Na2O.
5. They are usually solids, good conductors of heat and electricity, malleable and ductile.
Non-metals
1. They tend to gain electrons and form anions (electronegative).
2. They have high ionisation enthalpy and more negative electron gain enthalpy.
3. They have high electronegativity and many act as oxidising agents.
4. They usually form acidic oxides, for example Cl2O7.
5. They are solids or gases (bromine is a liquid), poor conductors, and the solids are brittle.''',
['lose electrons / form cations / electropositive','gain electrons / form anions','low ionisation enthalpy / high ionisation enthalpy','basic oxides','acidic oxides','good conductors / malleable / ductile'],
'Metals are on the left and centre of the periodic table and non-metals are at the top right. Known exceptions: mercury is a liquid metal, and graphite conducts electricity.')

b.W('3.27',GG,'medium',4,'Answer with the help of the periodic table.\n(a) Name an element that has five electrons in its outer subshell.\n(b) Name an element that tends to lose two electrons.\n(c) Name an element that tends to gain two electrons.\n(d) Name a group that contains a metal, a non-metal, a liquid and a gas at about room temperature.',
'''(a) Five electrons in the outer subshell means np^5, so any halogen is correct. Example: fluorine, 2s^2 2p^5 (or Cl, Br, I)
(b) Outer configuration ns^2: a group 2 metal. Example: magnesium, 3s^2, which forms Mg^2+ (or Ca, Sr, Ba)
(c) Outer configuration ns^2 np^4: a group 16 element. Example: oxygen, 2s^2 2p^4, which forms O^2- (or S)
(d) Group 17: fluorine and chlorine are gases, bromine is a liquid, iodine is a solid non-metal, and the heavy member astatine is expected to be metallic.
Group 1 is also accepted: hydrogen is a gas and a non-metal, lithium to rubidium are solid metals, and caesium melts at about 28 °C, so it is a liquid on a warm day.''',
['np^5 / fluorine / chlorine','magnesium / calcium / group 2','oxygen / sulphur / group 16','group 17 / group 1 / halogens / alkali metals'],
'In (a) read "subshell", not "shell": nitrogen has five electrons in its outer shell, but only three in 2p. In (d) neither group fits perfectly, so give the reason with your choice.')

b.W('3.28',GG,'medium',4,'Reactivity increases in group 1 as Li < Na < K < Rb < Cs, but in group 17 it falls as F > Cl > Br > I. Why do the two groups show opposite trends?',
'''Group 1: alkali metals react by losing their single ns^1 electron.
Down the group the size and the shielding increase, so the ionisation enthalpy decreases. The electron is lost more easily.
So reactivity increases from Li to Cs.
Group 17: halogens (ns^2 np^5) react by gaining one electron.
Down the group the size increases, so the attraction for an incoming electron decreases. Electronegativity and oxidising power fall from F to I.
So reactivity decreases from F to I.
F is the most reactive halogen even though Cl has a more negative electron gain enthalpy, because the F–F bond is weak and F is very small and highly electronegative.''',
['losing / lose','ionisation enthalpy decreases / ionisation enthalpy','gaining one electron / gain / gaining','electronegativity / electron gain enthalpy / attraction for an incoming electron','F–F bond is weak / F-F bond / highly electronegative'],
'Losing electrons gets easier down a group and gaining electrons gets harder. The trend depends on which of the two the element does.')

b.W('3.29',CC,'easy',4,'What is the general outer electronic configuration of the elements of each block: (a) s, (b) p, (c) d, (d) f?',
'''(a) s-block: ns¹⁻² (groups 1 and 2)
(b) p-block: ns² np¹⁻⁶ (groups 13 to 18)
(c) d-block: (n – 1)d¹⁻¹⁰ ns⁰⁻² (groups 3 to 12)
(d) f-block: (n – 2)f¹⁻¹⁴ (n – 1)d⁰⁻¹ ns² (lanthanoids and actinoids)
Here n is the number of the outermost shell.''',
['ns¹⁻²','ns² np¹⁻⁶ / np¹⁻⁶','(n – 1)d¹⁻¹⁰ ns⁰⁻² / d¹⁻¹⁰ ns⁰⁻² / d¹⁻¹⁰','(n – 2)f¹⁻¹⁴ (n – 1)d⁰⁻¹ ns² / f¹⁻¹⁴'],
'The block is named after the subshell that receives the last electron. A few elements are special cases: helium (1s^2) sits in the p-block, lanthanum and thorium have no f electron, and thorium has 6d^2.')

b.W('3.30',CC,'medium',3,'The outer electronic configurations of three elements are given. Find the period and group of each element.\n(i) ns^2 np^4 with n = 3\n(ii) (n – 1)d^2 ns^2 with n = 4\n(iii) (n – 2)f^7 (n – 1)d^1 ns^2 with n = 6',
'''The highest n gives the period. The subshell being filled gives the block.
(i) 3s^2 3p^4: period 3, p-block.
Group = 10 + 2 + 4 = 16. The element is sulphur (Z = 16).
(ii) 3d^2 4s^2: period 4, d-block.
Group = 2 + 2 = 4. The element is titanium (Z = 22).
(iii) 4f^7 5d^1 6s^2: period 6, f-block.
It is a lanthanoid, and the f-block elements are placed with group 3. The element is gadolinium (Z = 64).''',
['period 3','group = 10 + 2 + 4 = 16 / group 16 / sulphur','period 4','group = 2 + 2 = 4 / group 4 / titanium','period 6','group 3 / lanthanoid / gadolinium'],
'Group number: 10 + (s + p electrons) in the p-block, and (n – 1)d + ns electrons in the d-block. Do not add f electrons for the f-block.')

b.W('3.31',GG,'hard',5,'''The table gives the first and second ionisation enthalpies (IE) and the electron gain enthalpy (EGE), all in kJ mol^-1, for six elements I to VI.
| Element | First IE | Second IE | EGE |
| I | 520 | 7300 | –60 |
| II | 419 | 3051 | –48 |
| III | 1681 | 3374 | –328 |
| IV | 1008 | 1846 | –295 |
| V | 2372 | 5251 | +48 |
| VI | 738 | 1451 | –40 |
Which element is most likely to be
(a) the least reactive element
(b) the most reactive metal
(c) the most reactive non-metal
(d) the least reactive non-metal (leave out the noble gas)
(e) the metal that forms a stable halide MX2 (X = halogen)
(f) the metal that forms a stable, mainly covalent halide MX?''',
'''(a) Element V. It has the highest first ionisation enthalpy and a positive electron gain enthalpy, so it neither loses nor gains an electron easily. It is a noble gas (He).
(b) Element II. It has the lowest first ionisation enthalpy (419), so it loses one electron most easily. It is an alkali metal (K).
(c) Element III. It has a high first ionisation enthalpy and the most negative electron gain enthalpy (–328). It is F.
(d) Element IV. Its electron gain enthalpy is quite negative (–295), so it is a non-metal, but its values are lower than those of III. It is I (iodine).
(e) Element VI. Its first and second ionisation enthalpies are both low, with no big jump between them, so it can lose two electrons and form MX2. It is Mg.
(f) Element I. Its first ionisation enthalpy is low but the second is very high, so it forms only M^+. Its first value is higher than that of II, so its atom is smaller. A small M^+ ion polarises the halide ion, and MX is mainly covalent. It is Li.''',
['(a) Element V / (a) V','(b) Element II / (b) II','(c) Element III / (c) III','(d) Element IV / (d) IV','(e) Element VI / (e) VI','(f) Element I / (f) I'],
'A big jump from the first to the second value means one valence electron. No big jump and low values mean two valence electrons. (The –40 for element VI is only a table value: the real value for Mg is zero or slightly positive. The answers do not change.)')

b.W('3.32',GG,'medium',3,'Predict the formula of the stable compound formed by each pair of elements.\n(a) lithium and oxygen\n(b) magnesium and nitrogen\n(c) aluminium and iodine\n(d) silicon and oxygen\n(e) phosphorus and fluorine\n(f) the element with Z = 71 and fluorine',
'''Find the valence of each element from its group, then balance the valences.
(a) Li 1, O 2: Li2O
(b) Mg 2, N 3: Mg3N2
(c) Al 3, I 1: AlI3
(d) Si 4, O 2: SiO2
(e) P 3 or 5, F 1: PF3 or PF5
(f) Z = 71 is lutetium, [Xe] 4f^14 5d^1 6s^2. It loses three electrons, so its valence is 3: LuF3''',
['Li2O','Mg3N2','AlI3','SiO2','PF3 / PF5','LuF3'],
'Phosphorus is in period 3 and can use its 3d orbitals, so it shows the valences 3 and 5. Nitrogen cannot form NF5.')

X=dict(g='exercise')
b.M('3.33',CC,'easy','The number of a period in the modern periodic table tells us the value of which quantity?',
['Atomic number','Atomic mass','Principal quantum number of the outermost shell','Azimuthal quantum number'],2,
'Each period begins when a new shell starts to fill. The period number is therefore equal to the highest principal quantum number n of the elements in it. For example, Na is 3s^1, so n = 3 and it is in period 3.',
['Atomic number increases by one at every element, so one period has many atomic numbers. Tip: a period is a whole row, not one element.',
'Atomic mass changes from element to element in a row. Tip: the modern table does not use atomic mass at all.',
'The azimuthal quantum number l tells the subshell, so it gives the block. Tip: n gives the period, l gives the block.'],**X)

b.M('3.34',CC,'easy','Four statements about the modern periodic table are given. Which one is wrong?',
['The p-block has 6 columns because the orbitals of a p subshell can hold at most 6 electrons.',
'The d-block has 8 columns because the orbitals of a d subshell can hold at most 8 electrons.',
'The number of columns in a block equals the number of electrons that can fill that subshell.',
'The block shows the azimuthal quantum number (l) of the subshell that received the last electron.'],1,
'A d subshell has 5 orbitals and each holds 2 electrons, so it can hold 10 electrons. The d-block therefore has 10 columns (groups 3 to 12), not 8. The other three statements are correct.',
['This is correct: 3 p orbitals × 2 = 6 electrons, and groups 13 to 18 make 6 columns. Tip: the question asks for the wrong statement.',
'This is correct: s has 2, p has 6, d has 10 and f has 14 columns. Tip: columns = 2(2l + 1).',
'This is correct: l = 0, 1, 2, 3 stand for the s, p, d and f blocks. Tip: the block is named after the last subshell filled.'],**X)

b.M('3.35',GG,'easy','The chemistry of an element changes when its valence electrons are affected. Which factor has no effect on the valence shell?',
['Principal quantum number (n) of the valence shell','Nuclear charge (Z)','Mass of the nucleus','Number of core electrons'],2,
'Valence electrons are held by electrical attraction to the nucleus. This depends on the charge of the nucleus, the distance (n) and the shielding by core electrons. The mass of the nucleus includes neutrons, which have no charge, so it does not matter. This is why isotopes have the same chemistry.',
['A larger n puts the valence electrons farther from the nucleus, so they are held less tightly. Tip: n decides the distance.',
'A greater nuclear charge pulls the valence electrons more strongly. Tip: charge attracts electrons, mass does not.',
'Core electrons shield the valence electrons from the nucleus. Tip: more core electrons mean more shielding.'],**X)

b.M('3.36',DD,'easy','F^-, Ne and Na^+ are isoelectronic. Which factor makes their sizes different?',
['Nuclear charge (Z)','Principal quantum number (n) of the valence shell','Repulsion between the electrons in the outer orbitals','No factor, because all three have the same size'],0,
'All three have 10 electrons with the configuration 1s^2 2s^2 2p^6. The outer shell (n = 2) and the number of electrons are the same. Only the nuclear charge differs: 9, 10 and 11. The size decreases as Z increases, so F^- is the largest and Na^+ is the smallest.',
['The outer shell is n = 2 in all three, so n cannot cause a difference. Tip: isoelectronic species with a common noble gas configuration have the same n.',
'All three have the same number of electrons in the same orbitals, so repulsion is not what makes them differ. Tip: look for the quantity that changes.',
'The same number of electrons does not mean the same size. Tip: more protons pull the same electrons closer.'],**X)

b.M('3.37',EE,'medium','Which statement about ionisation enthalpy is incorrect?',
['It increases for each successive electron removed from an atom.',
'It rises most sharply when an electron is removed from the noble gas core.',
'A big jump in its value shows that all the valence electrons have been removed.',
'It is easier to remove an electron from an orbital of lower n than from an orbital of higher n.'],3,
'An electron in an orbital of lower n is closer to the nucleus and is less shielded, so it is held more tightly. Removing it is harder, not easier. The other three statements are correct.',
['This is correct: after each loss the ion has a greater positive charge and holds the rest more tightly. Tip: second value > first value, always.',
'This is correct: core electrons are close to the nucleus and form a stable noble gas configuration. Tip: Na 496 but Na^+ 4562 kJ mol^-1.',
'This is correct: the next electron after the valence electrons comes from the core. Tip: the position of the jump gives the number of valence electrons.'],**X)

b.M('3.38',GG,'medium','What is the correct order of metallic character for B, Al, Mg and K?',
['B > Al > Mg > K','Al > Mg > B > K','Mg > Al > K > B','K > Mg > Al > B'],3,
'Metallic character decreases across a period, so Mg > Al in period 3. It increases down a group, so Al > B in group 13. K is in group 1 and period 4, at the lower left, so it is the most metallic. The order is K > Mg > Al > B.',
['This is the order of non-metallic character, exactly reversed. Tip: check that the alkali metal comes first in a metallic order.',
'Mg is to the left of Al in period 3, so Mg is more metallic, and K cannot be last. Tip: metals become weaker from left to right.',
'Mg > Al is right, but K is an alkali metal and must be the most metallic. Tip: the lowest ionisation enthalpy means the most metallic element.'],**X)

b.M('3.39',GG,'medium','What is the correct order of non-metallic character for B, C, N, F and Si?',
['B > C > Si > N > F','Si > C > B > N > F','F > N > C > B > Si','F > N > C > Si > B'],2,
'Non-metallic character increases across a period, so F > N > C > B in period 2. It decreases down a group, so Si is less non-metallic than C. Si also has a lower electronegativity (1.8) than B (2.0), so it comes last. The order is F > N > C > B > Si.',
['F is the most non-metallic element, so it cannot be last. Tip: non-metallic character rises towards F.',
'This puts Si first and F last, which is the wrong way round. Tip: Si is a metalloid, not a strong non-metal.',
'The first three are right, but B (2.0) is more electronegative than Si (1.8). Tip: use electronegativity when two elements are diagonal neighbours.'],**X)

b.M('3.40',GG,'medium','What is the correct order of chemical reactivity, judged by oxidising power, for F, Cl, O and N?',
['F > Cl > O > N','F > O > Cl > N','Cl > F > O > N','O > F > N > Cl'],1,
'Oxidising power is the ability to take electrons. Across period 2 it increases as N < O < F. Down group 17 it decreases, so F > Cl. By electronegativity, O (3.5) is above Cl (3.0), so O is placed before Cl. N is the least reactive because its half-filled 2p^3 subshell does not accept an electron easily. The order is F > O > Cl > N.',
['Here Cl is placed above O, but O has the higher electronegativity (3.5 against 3.0). Tip: O is second only to F.',
'Cl has the most negative electron gain enthalpy, but F is the stronger oxidising agent. Tip: do not judge oxidising power by electron gain enthalpy alone.',
'F is the strongest oxidising agent, so O cannot be above it. Tip: any such order must start with F.'],**X)
