import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-4','ncert')
LW,IO,BP,DM,VS,VB,MO,HB=range(8)
S=dict(g='solved')
P=lambda n: 'c11-4-'+n

# ---------- Solved examples ----------
b.W('4.1',LW,'medium',3,'Work out the Lewis dot structure of carbon monoxide, CO. Show how you count the electrons and complete the octets.',
'''Valence electrons: C (2s^2 2p^2) has 4 and O (2s^2 2p^4) has 6.
Total = 4 + 6 = 10 electrons
Skeleton: C O
Join C and O by one shared pair. Complete the octet of O with 3 lone pairs. The last 2 electrons are a lone pair on C.
Now O has 8 electrons, but C has only 4. So C needs 4 more.
Move two lone pairs of O into the bond. C and O now share 3 pairs, which is a triple bond.
Lewis structure: :C≡O:
Check: C has 2 + 6 = 8 electrons and O has 2 + 6 = 8 electrons. Total used = 2 + 6 + 2 = 10.''',
['10 electrons / total = 10','triple bond / 3 pairs / three shared pairs','lone pair on C','octet'],
'If single bonds do not give every atom an octet, change lone pairs into shared pairs. Never add extra electrons.',aimg=P('S01s'),**S)

b.W('4.2',LW,'medium',3,'Draw the Lewis structure of the nitrite ion, NO2^-. Nitrogen is the central atom. Explain why one double bond is needed.',
'''Valence electrons: N has 5, two O atoms have 2 × 6 = 12, and the negative charge adds 1.
Total = 5 + 12 + 1 = 18 electrons
Skeleton: O N O
Put one shared pair between N and each O (4 electrons). Give each O three lone pairs (12 electrons). The last 2 electrons are a lone pair on N.
Now each O has an octet, but N has only 6 electrons.
So one O atom changes one lone pair into a bonding pair. This makes one N=O double bond.
Lewis structure: [O=N–O]^- with 2 lone pairs on the double-bonded O, 1 lone pair on N and 3 lone pairs on the single-bonded O.
The double bond can be drawn to either O atom, so two equivalent structures are possible.''',
['18 electrons / total = 18','N has only 6 electrons / only 6 electrons','double bond','lone pair on N'],
'For an anion, add one electron for each negative charge when you count the valence electrons.',aimg=P('S02s'),**S)

b.W('4.3',BP,'medium',3,'All the carbon–oxygen bonds in the carbonate ion, CO3^2-, have the same length. Use the idea of resonance to explain its structure.',
'''One Lewis structure of CO3^2- has one C=O double bond and two C–O single bonds.
This structure predicts one short bond and two long bonds.
Experiments show that all three C–O bonds are equal. So one Lewis structure is not enough.
The double bond can be placed on any one of the three O atoms. This gives three equivalent canonical forms, I, II and III.
The real ion is a resonance hybrid of these three forms.
Each bond is between a single and a double bond. Average bond order = (2 + 1 + 1) ÷ 3 = 1.33''',
['three bonds are equal / all three C–O bonds are equal','three equivalent canonical forms / three canonical forms','resonance hybrid','1.33 / between a single and a double bond'],
'The ion does not flip between the three forms. It has one fixed structure, the hybrid.',aimg=P('S03s'),**S)

b.W('4.4',BP,'medium',3,'The carbon–oxygen bond length in CO2 is 115 pm. A normal C=O bond is 121 pm long and a normal C≡O bond is 110 pm long. What do these values tell you about the structure of CO2?',
'''If CO2 were only O=C=O, each bond would be about 121 pm long.
The measured length is 115 pm. It lies between a C=O bond (121 pm) and a C≡O bond (110 pm).
So one Lewis structure cannot describe CO2.
Three canonical forms are written:
I: O=C=O
II: one C–O single bond and one C≡O triple bond, with – on the single-bonded O and + on the triple-bonded O
III: the same as II, with the two O atoms exchanged
CO2 is a resonance hybrid of I, II and III.''',
['between a C=O bond (121 pm) and a C≡O bond / lies between','three canonical forms','O=C=O','resonance hybrid'],
'A bond length that lies between two standard values is evidence for resonance.',aimg=P('S04s'),**S)

# ---------- Exercises ----------
b.W('4.1',LW,'easy',2,'How and why does a chemical bond form between two atoms?',
'''A chemical bond is the attractive force that holds atoms or ions together in a chemical species.
Why it forms: the bonded atoms have lower energy than the separate atoms, so they are more stable.
When atoms come close, there is attraction between the nucleus of one atom and the electrons of the other. There is also repulsion between the two nuclei and between the two electron clouds.
A bond forms if attraction is greater than repulsion, because the energy then falls.
How it forms: atoms usually reach a stable noble gas configuration (an octet, or a duplet for H).
- By transfer of electrons: an ionic bond, as in NaCl
- By sharing of electrons: a covalent bond, as in Cl2''',
['attractive force','lower energy / energy falls','attraction is greater than repulsion','transfer of electrons','sharing of electrons'],
'Falling energy is the real reason for bonding. The octet is a useful guide to how many electrons are transferred or shared.')

b.W('4.2',LW,'easy',3,'Give the Lewis dot symbols of these atoms: Mg, Na, B, O, N and Br.',
'''A Lewis symbol shows the element symbol with one dot for each valence electron.
Mg (2, 8, 2): 2 valence electrons, 2 dots
Na (2, 8, 1): 1 valence electron, 1 dot
B (2, 3): 3 valence electrons, 3 dots
O (2, 6): 6 valence electrons, 6 dots (2 pairs and 2 single dots)
N (2, 5): 5 valence electrons, 5 dots (1 pair and 3 single dots)
Br (2, 8, 18, 7): 7 valence electrons, 7 dots (3 pairs and 1 single dot)
The picture shows the symbols.''',
['one dot for each valence electron','2 dots','1 dot','3 dots','6 dots','5 dots','7 dots'][:6],
'For main group elements, dots = valence electrons. Inner electrons are never shown.',aimg=P('N02s'))

b.W('4.3',LW,'easy',3,'Draw Lewis symbols for each pair: (a) S and S^2-, (b) Al and Al^3+, (c) H and H^-.',
'''(a) S has 6 valence electrons, so 6 dots.
S^2- has gained 2 electrons: 6 + 2 = 8 dots, written in brackets with the charge 2–.
(b) Al has 3 valence electrons, so 3 dots.
Al^3+ has lost 3 electrons: 3 – 3 = 0 dots. It is written as [Al]^3+.
(c) H has 1 valence electron, so 1 dot.
H^- has gained 1 electron: 1 + 1 = 2 dots, written in brackets with the charge –.''',
['6 dots','8 dots','3 dots','0 dots','1 dot','2 dots'],
'An anion has more dots than its atom. A simple cation of a main group metal has no dots left. Always write the charge.',aimg=P('N03s'))

b.W('4.4',LW,'medium',5,'Work out the Lewis structure of each species: H2S, SiCl4, BeF2, CO3^2- and HCOOH. State the total number of valence electrons in each.',
'''H2S: 2 × 1 + 6 = 8 electrons. Two S–H bonds and 2 lone pairs on S.
SiCl4: 4 + 4 × 7 = 32 electrons. Four Si–Cl bonds and 3 lone pairs on each Cl.
BeF2: 2 + 2 × 7 = 16 electrons. Two Be–F bonds and 3 lone pairs on each F. Be has only 4 electrons, so its octet is incomplete.
CO3^2-: 4 + 3 × 6 + 2 = 24 electrons. One C=O bond and two C–O bonds. The double-bonded O has 2 lone pairs. Each single-bonded O has 3 lone pairs.
HCOOH: 2 × 1 + 4 + 2 × 6 = 18 electrons. C is joined to H by a single bond, to one O by a double bond and to the O of the OH group by a single bond. Each O has 2 lone pairs.
The picture shows all five structures.''',
['8 electrons','32 electrons','16 electrons','24 electrons','18 electrons','incomplete / only 4 electrons'],
'Check each structure: count all the dots and lines. The total must equal the valence electrons. BeF2 is an exception to the octet rule.',aimg=P('N04s'))

b.W('4.5',LW,'medium',5,'State the octet rule. Why is it useful, and where does it fail?',
'''Octet rule: atoms combine by transferring or sharing valence electrons so that each atom has 8 electrons in its outermost shell. Hydrogen needs only 2 (a duplet).
Significance:
1. It explains why atoms combine and in what ratio.
2. It helps us draw Lewis structures of most molecules, mainly organic compounds and compounds of second period elements.
Limitations:
1. Incomplete octet: the central atom has fewer than 8 electrons, as in LiCl, BeH2 and BCl3.
2. Odd-electron molecules: not every atom can get an octet, as in NO and NO2.
3. Expanded octet: elements of the third period and beyond can have more than 8 electrons, as in PF5, SF6 and H2SO4.
4. Noble gases should not react by this rule, but Xe and Kr form compounds such as XeF2 and KrF2.
5. It does not tell the shape of a molecule.
6. It does not explain the relative stability (energy) of molecules.''',
['8 electrons in its outermost shell / eight electrons','transferring or sharing','incomplete octet','odd-electron / odd electron','expanded octet','shape'],
'Learn one example for each failure: BCl3 (too few), NO (odd), SF6 (too many), XeF2 (noble gas).')

b.W('4.6',IO,'easy',3,'Which conditions help two elements to form an ionic bond?',
'''1. Low ionization enthalpy of the metal atom, so that it loses electrons easily to form a cation.
2. High negative electron gain enthalpy of the non-metal atom, so that it accepts electrons easily to form an anion.
3. High lattice enthalpy, so that a lot of energy is released when the gaseous ions pack into a crystal. Small ions with high charge give a high lattice enthalpy.
Overall, the energy released must be more than the energy absorbed.''',
['low ionization enthalpy / low ionisation enthalpy','high negative electron gain enthalpy / negative electron gain enthalpy','high lattice enthalpy / lattice enthalpy'],
'Electron transfer alone usually absorbs energy. The lattice enthalpy is what makes the ionic solid stable.')

b.W('4.7',VS,'medium',5,'Use VSEPR theory to find the shape of each molecule: BeCl2, BCl3, SiCl4, AsF5, H2S and PH3.',
'''Count bond pairs (bp) and lone pairs (lp) on the central atom. The pairs stay as far apart as possible.
BeCl2: 2 bp, 0 lp. Linear, 180°
BCl3: 3 bp, 0 lp. Trigonal planar, 120°
SiCl4: 4 bp, 0 lp. Tetrahedral, 109.5°
AsF5: 5 bp, 0 lp. Trigonal bipyramidal, 120° and 90°
H2S: 2 bp, 2 lp. The four pairs are arranged roughly in a tetrahedron, but the molecule is bent (V-shaped). The angle is less than 109.5° (about 92°).
PH3: 3 bp, 1 lp. The four pairs are arranged roughly in a tetrahedron, but the molecule is trigonal pyramidal. The angle is less than 109.5° (about 93.5°).''',
['linear','trigonal planar','tetrahedral','trigonal bipyramidal','bent / V-shaped / angular','trigonal pyramidal / pyramidal'],
'Lone pairs decide the arrangement of pairs, but the shape is named only from the positions of the atoms.',aimg=P('N07s'))

b.W('4.8',VS,'easy',3,'NH3 and H2O both have four electron pairs around the central atom. Even so, the bond angle in water (104.5°) is smaller than in ammonia (107°). Give the reason.',
'''In both molecules, four electron pairs are arranged roughly in a tetrahedron.
Order of repulsion: lp–lp > lp–bp > bp–bp (lp = lone pair, bp = bond pair)
N in NH3 has 3 bond pairs and 1 lone pair. Only lp–bp repulsion pushes the N–H bonds together, so the angle falls from 109.5° to 107°.
O in H2O has 2 bond pairs and 2 lone pairs. There is lp–lp repulsion as well as more lp–bp repulsion.
The O–H bonds are pushed closer together, so the angle falls to 104.5°.''',
['lp–lp > lp–bp > bp–bp / lone pair–lone pair repulsion is the strongest','1 lone pair','2 lone pairs','closer together / pushed closer'],
'A lone pair is held by only one nucleus, so it spreads out more and repels more than a bond pair.',aimg=P('N08s'))

b.W('4.9',BP,'easy',2,'What is the relation between the bond order and the strength of a bond? Give examples.',
'''Bond order is the number of bonds (shared electron pairs) between two atoms in a molecule.
Bond strength is measured by bond enthalpy.
As bond order increases, bond enthalpy increases, so the bond becomes stronger. The bond also becomes shorter.
Examples:
H–H in H2: bond order 1, 435.8 kJ mol^-1
O=O in O2: bond order 2, 498 kJ mol^-1
N≡N in N2: bond order 3, 946 kJ mol^-1''',
['bond enthalpy increases / bond enthalpy','stronger','shorter','bond order 3'],
'Higher bond order means more shared electrons between the nuclei, so more energy is needed to break the bond.')

b.W('4.10',BP,'easy',1,'What is meant by the bond length of a covalent bond?',
'''Bond length is the equilibrium distance between the nuclei of two bonded atoms in a molecule.
Each atom contributes its covalent radius: bond length of A–B = r_A + r_B
It is given in picometres (pm) and is measured by spectroscopic, X-ray diffraction and electron diffraction methods.
Example: the H–H bond length is 74 pm.''',
['equilibrium distance','nuclei of two bonded atoms / between the nuclei'],
'"Equilibrium" matters because the bonded atoms vibrate. The bond length is the distance at which the energy is lowest.')

b.W('4.11',BP,'medium',3,'Take the carbonate ion, CO3^2-, as an example and explain the main features of resonance.',
'''1. When one Lewis structure cannot explain all the properties of a species, we write two or more structures called canonical forms.
2. Canonical forms have the same positions of nuclei and the same number of bond pairs and lone pairs. Only the positions of electrons differ. CO3^2- has three such forms, with C=O at a different O atom in each.
3. The real ion is a resonance hybrid of the three forms. The canonical forms do not really exist, and the ion does not change from one to another.
4. Resonance averages the bond properties. All three C–O bonds are equal, with bond order (2 + 1 + 1) ÷ 3 = 1.33
5. The hybrid has lower energy than any single canonical form. So resonance makes the ion more stable.''',
['canonical forms','same positions of nuclei / same position of atoms','resonance hybrid','three C–O bonds are equal / all bonds are equal','lower energy / more stable'],
'Use the double-headed arrow ↔ between canonical forms. The arrows ⇌ mean an equilibrium and are wrong here.',aimg=P('N11s'))

b.W('4.12',BP,'medium',2,'The picture shows two structures, (1) and (2), drawn for H3PO3. Are they canonical forms of one resonance hybrid? Give reasons.',
'''No, they are not canonical forms.
In canonical forms the atoms must stay in the same positions. Only the electrons may move.
In structure (1), one H atom is bonded to P.
In structure (2), this H atom is bonded to O, and P has a lone pair instead.
The position of an H atom has changed. The number of lone pairs is also different: P has no lone pair in (1) but has one in (2).
So (1) and (2) are two different compounds (isomers), not resonance forms.''',
['atoms must stay in the same positions / same position of atoms','bonded to P','bonded to O','lone pair'],
'First check: did any atom move? If yes, the structures cannot be resonance forms.',img=P('N12'))

b.W('4.13',BP,'medium',4,'Draw the resonance structures of SO3, NO2 and NO3^-.',
'''SO3: 6 + 3 × 6 = 24 valence electrons.
Three equivalent forms, each with one S=O bond and two S–O bonds. The S=O bond is at a different O atom each time.
NO2: 5 + 2 × 6 = 17 valence electrons (odd).
Two equivalent forms, O=N–O and O–N=O, with one unpaired electron on N.
NO3^-: 5 + 3 × 6 + 1 = 24 valence electrons.
Three equivalent forms, each with one N=O bond and two N–O bonds.
The picture shows all the forms with lone pairs and formal charges.''',
['24 valence electrons','17 valence electrons','three equivalent forms / three forms','two equivalent forms / two forms','unpaired electron / odd electron'],
'SO3 may also be drawn with three S=O bonds, because S can expand its octet. N cannot do this, so a structure with three N=O bonds is wrong.',aimg=P('N13s'))

b.W('4.14',IO,'medium',3,'Show with Lewis symbols how electrons are transferred when ions form from: (a) K and S, (b) Ca and O, (c) Al and N.',
'''(a) K has 1 valence electron and S has 6. S needs 2 electrons, so two K atoms give 1 electron each.
2K → 2K^+ + 2e^-; S + 2e^- → S^2-. Compound: K2S
(b) Ca has 2 valence electrons and O has 6. One Ca atom gives 2 electrons to one O atom.
Ca → Ca^2+ + 2e^-; O + 2e^- → O^2-. Compound: CaO
(c) Al has 3 valence electrons and N has 5. One Al atom gives 3 electrons to one N atom.
Al → Al^3+ + 3e^-; N + 3e^- → N^3-. Compound: AlN
In the picture, the electrons given by the metal are shown as blue dots.''',
['K2S','CaO','AlN','Ca^2+','Al^3+','two K atoms / 2 K atoms'],
'The electrons lost must equal the electrons gained. This is why two K atoms are needed for one S atom.',aimg=P('N14s'))

b.W('4.15',DM,'medium',3,'CO2 and H2O both have three atoms. CO2 is linear, but H2O is bent. How do their dipole moments prove this?',
'''The C=O and O–H bonds are both polar, so each bond has a bond dipole.
The dipole moment of a molecule is the vector sum of its bond dipoles.
CO2: the measured dipole moment is zero. This is possible only if the two equal C=O dipoles act in opposite directions and cancel. So CO2 is linear (180°).
H2O: the measured dipole moment is 1.85 D (6.17 × 10^-30 C m). If H2O were linear, the two O–H dipoles would cancel and give zero. As the value is not zero, H2O must be bent (104.5°).''',
['vector sum','dipole moment is zero / zero dipole moment','cancel','1.85 D / 6.17 × 10^-30 / not zero','bent'],
'Polar bonds do not always make a polar molecule. The shape decides whether the bond dipoles cancel.',aimg=P('N15s'))

b.W('4.16',DM,'easy',3,'List the uses of the dipole moment in chemistry.',
'''Dipole moment, μ = Q × r (Q = charge, r = distance between the charges)
1. It tells whether a molecule is polar or non-polar. μ = 0 for non-polar molecules such as H2 and CO2. μ > 0 for polar molecules such as HCl and H2O.
2. It compares the polarity of bonds. A larger bond dipole means a more polar bond.
3. It helps to find the shape of a molecule. For example, CO2 (μ = 0) is linear and H2O (μ = 1.85 D) is bent.
4. It helps to find the percentage ionic character of a bond: (observed μ ÷ μ for complete ionic bond) × 100
5. It distinguishes cis and trans isomers. For example, cis-1,2-dichloroethene has a dipole moment, but the trans isomer has zero.''',
['polar or non-polar / polar','shape','percentage ionic character / ionic character','cis and trans isomers / cis'],
'The dipole moment is a vector. So it carries information about both polarity and geometry.')

b.W('4.17',DM,'medium',3,'What is electronegativity? Give the differences between electronegativity and electron gain enthalpy.',
'''Electronegativity is the tendency of an atom in a compound to attract the shared pair of electrons towards itself.
Electron gain enthalpy is the enthalpy change when an electron is added to an isolated gaseous atom.
Differences:
1. Electronegativity is for a bonded atom. Electron gain enthalpy is for an isolated gaseous atom.
2. Electronegativity is a relative number with no unit. Electron gain enthalpy is measured in kJ mol^-1.
3. Electronegativity of an element is not constant; it changes with the atom it is bonded to and its hybridisation. Electron gain enthalpy has a definite value for an element.
4. F has the highest electronegativity, but Cl has the most negative electron gain enthalpy.''',
['attract the shared pair of electrons / attract shared electrons','isolated gaseous atom','bonded atom','no unit','kJ mol^-1'],
'Shared pair: electronegativity. Added electron: electron gain enthalpy.')

b.W('4.18',DM,'easy',2,'What is a polar covalent bond? Explain with one example.',
'''A polar covalent bond is a covalent bond between two atoms of different electronegativity. The shared pair of electrons is not shared equally.
Example: HCl. Cl is more electronegative than H.
The shared pair is pulled closer to Cl.
So Cl gets a small negative charge (δ–) and H gets a small positive charge (δ+): H(δ+)–Cl(δ–)
The bond therefore has a dipole moment.''',
['different electronegativity','not shared equally / unequal sharing','HCl','closer to Cl','δ'][:4],
'The atoms carry only partial charges. No electron is fully transferred, so the bond is still covalent.',aimg=P('N18s'))

b.W('4.19',DM,'medium',3,'Arrange the bonds in these molecules in order of increasing ionic character: LiF, K2O, N2, SO2 and ClF3.\nElectronegativity values: Li = 1.0, K = 0.8, N = 3.0, O = 3.5, F = 4.0, S = 2.5, Cl = 3.0.',
'''A larger electronegativity difference means more ionic character.
N–N in N2: 3.0 – 3.0 = 0
S–O in SO2: 3.5 – 2.5 = 1.0
Cl–F in ClF3: 4.0 – 3.0 = 1.0
K–O in K2O: 3.5 – 0.8 = 2.7
Li–F in LiF: 4.0 – 1.0 = 3.0
Order: N2 < SO2 ≈ ClF3 < K2O < LiF
SO2 and ClF3 have the same difference here. The usual answer is written as N2 < SO2 < ClF3 < K2O < LiF.''',
['electronegativity difference','3.5 – 0.8 = 2.7 / 2.7','4.0 – 1.0 = 3.0 / 3.0','N2 < SO2 < ClF3 < K2O < LiF / N2 < SO2 ≈ ClF3 < K2O < LiF'],
'Two identical atoms give a non-polar bond, so N2 comes first. A metal with a non-metal gives the most ionic bonds.')

b.W('4.20',LW,'medium',2,'The picture shows a structure of acetic acid, CH3COOH. The atoms are joined in the correct order, but some bonds and lone pairs are wrong. Find the mistakes and give the correct Lewis structure.',
'''Mistakes:
1. One H is joined to C by a double bond. H can form only one bond, so it must be H–C.
2. The upper O is joined to C by a single bond and C has a lone pair. The lone pair must be shared to make a C=O double bond.
3. The O of the O–H group shows only 1 lone pair. It must have 2 lone pairs.
Total valence electrons = 2 × 4 + 4 × 1 + 2 × 6 = 24
Correct structure: CH3–C(=O)–O–H, with 2 lone pairs on each O atom.
Check: 8 bond pairs (16 electrons) + 4 lone pairs (8 electrons) = 24 electrons.''',
['C=O double bond / C=O','H can form only one bond / H–C','2 lone pairs'],
'Carbon forms 4 bonds, oxygen forms 2 and hydrogen forms 1 in neutral organic molecules.',img=P('N20'),aimg=P('N20s'))

b.W('4.21',VS,'medium',3,'CH4 could be imagined as square planar, with C at the centre and one H at each corner of the square. Why is the real molecule tetrahedral and not square planar?',
'''By VSEPR theory: C has 4 bond pairs and no lone pair. The bond pairs repel each other and stay as far apart as possible.
In a square planar shape, the H–C–H angle is only 90°.
In a tetrahedral shape, the angle is 109.5°. The bond pairs are farther apart, so repulsion is less and the molecule is more stable.
By hybridisation: a square planar shape needs dsp2 hybrid orbitals. Carbon has no d orbitals in its valence shell (n = 2), so dsp2 is not possible.
Carbon uses one 2s and three 2p orbitals to form four sp3 orbitals, which point to the corners of a tetrahedron.
So CH4 is tetrahedral.''',
['90°','109.5°','repulsion is less / less repulsion','dsp2','no d orbitals','sp3'],
'A flat drawing of CH4 on paper is only a Lewis structure. It does not show the true three-dimensional shape.',aimg=P('N21s'))

b.W('4.22',DM,'easy',2,'Each Be–H bond in BeH2 is polar, but the molecule has no dipole moment. Explain.',
'''BeH2 has 2 bond pairs and no lone pair on Be, so the molecule is linear: H–Be–H, 180°.
The two Be–H bond dipoles are equal in size.
They act in opposite directions, so they cancel each other.
Net dipole moment = 0''',
['linear / 180°','equal in size / equal','opposite directions / opposite','cancel'],
'Add bond dipoles as vectors. Two equal vectors at 180° always give zero.',aimg=P('N22s'))

b.W('4.23',DM,'medium',3,'Compare the dipole moments of NH3 and NF3. Which is larger, and why?',
'''NH3 has the higher dipole moment: 4.90 × 10^-30 C m. For NF3 it is 0.80 × 10^-30 C m.
Both molecules are trigonal pyramidal with one lone pair on N.
In NH3, N is more electronegative than H. The N–H bond dipoles point towards N, in the same direction as the dipole of the lone pair. They add up.
In NF3, F is more electronegative than N. The N–F bond dipoles point towards F, opposite to the dipole of the lone pair. They partly cancel.
So the resultant dipole moment is large in NH3 and small in NF3.''',
['NH3 has the higher dipole moment / NH3','lone pair','same direction / add up','opposite / partly cancel'],
'Do not decide from the electronegativity difference alone. The direction of the lone pair dipole is the key point.',aimg=P('N23s'))

b.W('4.24',VB,'easy',4,'Define hybridisation of atomic orbitals. What are the shapes of sp, sp2 and sp3 hybrid orbitals?',
'''Hybridisation is the mixing of atomic orbitals of slightly different energies in the same atom to form the same number of new orbitals with equal energy and shape. The new orbitals are called hybrid orbitals.
Each hybrid orbital has one large lobe and one small lobe. The large lobe overlaps with the orbital of another atom.
sp: one s + one p → two sp orbitals, 50% s character, linear, 180°
sp2: one s + two p → three sp2 orbitals, 33.3% s character, trigonal planar, 120°
sp3: one s + three p → four sp3 orbitals, 25% s character, tetrahedral, 109.5°''',
['mixing of atomic orbitals','same number','linear','trigonal planar','tetrahedral','equal energy / equal energy and shape'],
'Number of hybrid orbitals formed = number of atomic orbitals mixed.',aimg=P('N24s'))

b.W('4.25',VB,'medium',3,'Aluminium chloride accepts a chloride ion:\nAlCl3 + Cl^- → AlCl4^-\nDoes the hybridisation of Al change? If yes, describe the change.',
'''Yes. It changes from sp2 to sp3.
In AlCl3, Al (excited state 3s^1 3p^2) forms 3 bond pairs. One 3s and two 3p orbitals mix to give sp2 hybrid orbitals. The shape is trigonal planar and one 3p orbital is empty.
In the reaction, Cl^- gives a lone pair to this empty 3p orbital. A coordinate bond forms.
In AlCl4^-, Al has 4 bond pairs. One 3s and three 3p orbitals mix to give sp3 hybrid orbitals. The shape is tetrahedral.''',
['sp2 to sp3','trigonal planar','empty 3p orbital / one 3p orbital is empty','tetrahedral'],
'Count the electron pairs around Al: 3 pairs give sp2 and 4 pairs give sp3.',aimg=P('N25s'))

b.W('4.26',VB,'medium',3,'In the reaction BF3 + NH3 → F3B·NH3, does the hybridisation of B or of N change? Explain.',
'''Boron: in BF3, B has 3 bond pairs and no lone pair. It is sp2 hybridised and has one empty 2p orbital.
In F3B·NH3, B accepts the lone pair of N and has 4 bond pairs. So B becomes sp3 hybridised.
Nitrogen: in NH3, N has 3 bond pairs and 1 lone pair, that is 4 electron pairs. It is sp3 hybridised.
In F3B·NH3, the lone pair becomes a bond pair. N still has 4 electron pairs, so it stays sp3.
Answer: B changes from sp2 to sp3. N does not change.''',
['B changes from sp2 to sp3 / sp2 to sp3','empty 2p orbital','lone pair','N does not change / stays sp3 / no change in N'],
'A lone pair already uses a hybrid orbital. So donating it does not change the hybridisation of N.',aimg=P('N26s'))

b.W('4.27',VB,'medium',5,'With the help of orbital diagrams, explain how the C=C double bond in C2H4 and the C≡C triple bond in C2H2 are formed.',
'''C2H4 (double bond):
Each C is sp2 hybridised. It has three sp2 orbitals in one plane and one unhybridised 2p orbital perpendicular to the plane.
One sp2 orbital of each C overlaps head-on to form the C–C σ bond.
The other sp2 orbitals overlap with 1s orbitals of H to form four C–H σ bonds.
The two unhybridised 2p orbitals overlap sideways to form one π bond.
So C=C = one σ bond + one π bond
C2H2 (triple bond):
Each C is sp hybridised. It has two sp orbitals along a line and two unhybridised 2p orbitals perpendicular to each other.
One sp orbital of each C overlaps head-on to form the C–C σ bond. The other sp orbital of each C overlaps with the 1s orbital of H to form a C–H σ bond.
The two pairs of 2p orbitals overlap sideways to form two π bonds.
So C≡C = one σ bond + two π bonds''',
['sp2 hybridised','sp hybridised','unhybridised 2p','overlap sideways / sideways overlap','one σ bond + one π bond','one σ bond + two π bonds'],
'Hybrid orbitals form only σ bonds here. The π bonds come from the 2p orbitals that did not mix.',aimg=P('N27s'))

b.W('4.28',VB,'easy',2,'Count the sigma (σ) and pi (π) bonds in: (a) C2H2, (b) C2H4.',
'''A single bond = 1 σ. A double bond = 1 σ + 1 π. A triple bond = 1 σ + 2 π.
(a) C2H2 is H–C≡C–H
σ bonds: 2 (C–H) + 1 (C–C) = 3
π bonds: 2
(b) C2H4 is CH2=CH2
σ bonds: 4 (C–H) + 1 (C–C) = 5
π bonds: 1''',
['2 (C–H) + 1 (C–C) = 3 / 3 σ','4 (C–H) + 1 (C–C) = 5 / 5 σ','π bonds: 2 / 2 π','π bonds: 1 / 1 π'],
'Do not forget the C–H bonds. Each of them is a σ bond.',aimg=P('N28s'))

b.W('4.29',VB,'medium',3,'Two atoms lie on the x-axis, so this is the internuclear axis. Which of these pairs of orbitals cannot form a sigma bond? Give the reason.\n(a) 1s and 1s\n(b) 1s and 2p_x\n(c) 2p_y and 2p_y\n(d) 1s and 2s',
'''The pair (c), 2p_y and 2p_y, cannot form a σ bond.
A σ bond needs head-on (end-to-end) overlap along the internuclear axis, here the x-axis.
The two 2p_y orbitals are perpendicular to the x-axis. They can overlap only sideways, so they form a π bond.
(a) and (d): s orbitals are spherical, so they overlap along any axis and form a σ bond.
(b): the 2p_x orbital lies along the x-axis, so it overlaps head-on with 1s and forms a σ bond.''',
['2p_y and 2p_y','head-on / end-to-end / along the internuclear axis','overlap only sideways / sideways overlap','π bond'],
'First find the internuclear axis. If z were the axis, 2p_x would also form only π bonds.',aimg=P('N29s'))

b.W('4.30',VB,'medium',5,'Name the hybrid orbitals used by each carbon atom in: (a) CH3–CH3, (b) CH3–CH=CH2, (c) CH3–CH2–OH, (d) CH3–CHO, (e) CH3COOH.',
'''Count the σ bonds on each C (these carbon atoms have no lone pair): 4 σ bonds means sp3 and 3 σ bonds means sp2.
(a) CH3–CH3: both C atoms are sp3.
(b) CH3–CH=CH2: C of CH3 is sp3. The two C atoms of the double bond are sp2.
(c) CH3–CH2–OH: both C atoms are sp3.
(d) CH3–CHO: C of CH3 is sp3. C of CHO is sp2 (it has a C=O bond).
(e) CH3COOH: C of CH3 is sp3. C of COOH is sp2 (it has a C=O bond).''',
['4 σ bonds','both C atoms are sp3','C atoms of the double bond are sp2 / sp2','C of CHO is sp2','C of COOH is sp2'],
'Quick check: only single bonds, sp3; one double bond, sp2; one triple bond or two double bonds, sp.',aimg=P('N30s'))

b.W('4.31',LW,'easy',2,'What are bond pairs and lone pairs of electrons? Give one example of each.',
'''Bond pair: a pair of electrons shared between two atoms. It forms a covalent bond.
Example: CH4 has 4 bond pairs around C.
Lone pair: a pair of valence electrons that is not shared and stays on one atom. It is also called a non-bonding pair.
Example: in H2O, O has 2 lone pairs and 2 bond pairs.''',
['shared between two atoms','not shared','4 bond pairs','2 lone pairs'],
'Lone pairs take no part in the bond, but they affect the shape and the polarity of the molecule.',aimg=P('N31s'))

b.W('4.32',VB,'easy',3,'Give the differences between a sigma (σ) bond and a pi (π) bond.',
'''1. Overlap: a σ bond forms by head-on overlap along the internuclear axis. A π bond forms by sideways overlap of parallel p orbitals.
2. Strength: overlap is larger in a σ bond, so it is stronger. A π bond is weaker.
3. Orbitals: s–s, s–p, p–p and hybrid orbitals can form σ bonds. Here, π bonds are formed by unhybridised p orbitals.
4. Electron cloud: in a σ bond it is symmetrical around the axis. In a π bond it lies above and below the plane of the atoms.
5. Existence: a σ bond can be present alone. A π bond is present only with a σ bond, in double and triple bonds.
6. Rotation: groups can rotate freely about a σ bond. A π bond stops free rotation.''',
['head-on overlap / head-on / end-to-end','sideways overlap / sideways','stronger','weaker','above and below','rotation / rotate freely'],
'A double bond is stronger than a single bond, but it is not twice as strong, because its π part is weaker.',aimg=P('N32s'))

b.W('4.33',VB,'medium',4,'Use valence bond theory to explain how a hydrogen molecule forms from two H atoms.',
'''Let the atoms be H_A and H_B, with nuclei N_A and N_B and electrons e_A and e_B.
When the atoms are far apart, there is no interaction and the energy is taken as zero.
As they come closer, new forces appear.
Attraction: N_A with e_B, and N_B with e_A
Repulsion: e_A with e_B, and N_A with N_B
At first attraction is greater than repulsion, so the energy falls.
At 74 pm the attraction balances the repulsion. The energy is minimum. The 1s orbitals overlap, electrons with opposite spins pair, and stable H2 forms.
Energy released = 435.8 kJ mol^-1. This is the bond enthalpy of H2.
If the atoms come still closer, repulsion becomes greater and the energy rises sharply.''',
['attraction is greater than repulsion / attraction','repulsion','74 pm','energy is minimum / minimum energy','1s orbitals overlap / overlap','435.8 kJ mol^-1 / 435.8 / 436'],
'The lowest point of the energy curve gives two values: the bond length and the bond enthalpy.',aimg=P('N33s'))

b.W('4.34',MO,'easy',3,'For atomic orbitals to combine linearly into molecular orbitals, which conditions must be satisfied?',
'''1. Same or nearly the same energy: a 1s orbital can combine with another 1s, but not with a 2s orbital of the same kind of atom, because 2s has much higher energy.
2. Same symmetry about the molecular axis: if z is the molecular axis, 2p_z of one atom can combine with 2p_z of the other, but not with 2p_x or 2p_y.
3. Maximum overlap: the greater the overlap, the greater the electron density between the nuclei and the stronger the bond.''',
['nearly the same energy / same energy / comparable energy','same symmetry','maximum overlap'],
'All three conditions are needed. By convention, the z-axis is taken as the molecular axis.')

b.W('4.35',MO,'medium',3,'Show with molecular orbital theory that Be2 is not a stable molecule.',
'''Be (Z = 4): 1s^2 2s^2. Be2 has 4 + 4 = 8 electrons.
Configuration of Be2: (σ1s)^2 (σ*1s)^2 (σ2s)^2 (σ*2s)^2
Electrons in bonding orbitals, N_b = 4
Electrons in antibonding orbitals, N_a = 4
Bond order = ½(N_b – N_a) = ½(4 – 4) = 0
A bond order of zero means there is no net bond. So Be2 does not exist.''',
['8 electrons','(σ1s)^2 (σ*1s)^2 (σ2s)^2 (σ*2s)^2','½(4 – 4) = 0 / bond order = 0 / zero','does not exist / no net bond'],
'An antibonding orbital raises the energy a little more than a bonding orbital lowers it. So equal filling gives no stability.',aimg=P('N35s'))

b.W('4.36',MO,'medium',5,'Arrange O2, O2^+, O2^- (superoxide) and O2^2- (peroxide) in order of stability. Also state whether each is paramagnetic or diamagnetic.',
'''Configuration of O2 (KK = filled 1s molecular orbitals):
KK (σ2s)^2 (σ*2s)^2 (σ2p_z)^2 (π2p_x)^2 (π2p_y)^2 (π*2p_x)^1 (π*2p_y)^1
Valence electrons in bonding orbitals = 8. Those in antibonding orbitals = 2 + electrons in π*.
O2^+: 1 electron in π*. Bond order = ½(8 – 3) = 2.5; 1 unpaired electron, paramagnetic
O2: 2 electrons in π*. Bond order = ½(8 – 4) = 2; 2 unpaired electrons, paramagnetic
O2^-: 3 electrons in π*. Bond order = ½(8 – 5) = 1.5; 1 unpaired electron, paramagnetic
O2^2-: 4 electrons in π*. Bond order = ½(8 – 6) = 1; no unpaired electron, diamagnetic
Higher bond order means higher stability.
Order of stability: O2^+ > O2 > O2^- > O2^2-''',
['2.5','1.5','O2^+ > O2 > O2^- > O2^2-','paramagnetic','diamagnetic','unpaired electron'],
'Electrons added to O2 enter antibonding π* orbitals, so they weaken the bond. Removing one makes the bond stronger.')

b.W('4.37',MO,'easy',2,'Orbital diagrams often have a plus sign on one lobe and a minus sign on another. What do these signs mean?',
'''An orbital is described by a wave function, ψ.
The plus sign shows the region where ψ is positive, and the minus sign shows the region where ψ is negative. They are the phases of the electron wave.
They are not electric charges.
When lobes of the same sign overlap, the waves add up and a bonding molecular orbital forms.
When lobes of opposite sign overlap, the waves cancel between the nuclei and an antibonding molecular orbital forms.''',
['wave function','not electric charges / not charges','same sign','bonding molecular orbital','opposite sign','antibonding molecular orbital'],
'Electron density depends on ψ^2, which is positive in both lobes. So both lobes hold electron density in the same way.',aimg=P('N37s'))

b.W('4.38',VB,'medium',4,'Explain the hybridisation of P in PCl5. Why are its axial bonds longer than its equatorial bonds?',
'''P (Z = 15), ground state: 3s^2 3p^3
Excited state: 3s^1 3p^3 3d^1, with 5 unpaired electrons
One 3s, three 3p and one 3d orbital mix to form five sp3d hybrid orbitals.
These overlap with 3p orbitals of five Cl atoms to form five P–Cl σ bonds. The shape is trigonal bipyramidal.
Three equatorial bonds lie in one plane at 120° to each other. Two axial bonds lie above and below this plane, at 90° to it.
Each axial bond pair is repelled by three equatorial bond pairs at 90°.
Each equatorial bond pair is repelled by only two axial bond pairs at 90°. The other two are far away, at 120°.
So axial bond pairs feel more repulsion. The axial bonds are longer and weaker.''',
['sp3d','trigonal bipyramidal','120°','90°','more repulsion','longer and weaker / weaker'],
'Compare the number of close (90°) neighbours: three for an axial bond, two for an equatorial bond.',aimg=P('N38s'))

b.W('4.39',HB,'easy',3,'What is a hydrogen bond? Compare its strength with that of van der Waals forces.',
'''A hydrogen bond is the attractive force between a hydrogen atom that is covalently bonded to a highly electronegative atom (F, O or N) and an electronegative atom (F, O or N) of the same or another molecule.
It is shown by a dotted line: H–F···H–F
In H–F, the shared pair lies closer to F. So H is δ+ and is attracted to the δ– F atom of the next molecule.
Strength: a hydrogen bond is stronger than van der Waals forces, but much weaker than a covalent bond.
Types: intermolecular (between molecules, as in HF and H2O) and intramolecular (within one molecule, as in o-nitrophenol).''',
['attractive force','electronegative atom / F, O or N','stronger than van der Waals forces / stronger','weaker than a covalent bond','intermolecular','intramolecular'],
'Order of strength: covalent bond > hydrogen bond > van der Waals forces.',aimg=P('N39s'))

b.W('4.40',MO,'medium',5,'Define bond order in molecular orbital theory. Then calculate it for N2, O2, O2^+ and O2^-.',
'''Bond order is half the difference between the number of electrons in bonding orbitals (N_b) and in antibonding orbitals (N_a).
Bond order = ½(N_b – N_a)
N2 (14 electrons): (σ1s)^2 (σ*1s)^2 (σ2s)^2 (σ*2s)^2 (π2p_x)^2 (π2p_y)^2 (σ2p_z)^2
Bond order = ½(10 – 4) = 3
O2 (16 electrons): (σ1s)^2 (σ*1s)^2 (σ2s)^2 (σ*2s)^2 (σ2p_z)^2 (π2p_x)^2 (π2p_y)^2 (π*2p_x)^1 (π*2p_y)^1
Bond order = ½(10 – 6) = 2
O2^+ (15 electrons): one π* electron less than O2
Bond order = ½(10 – 5) = 2.5
O2^- (17 electrons): one π* electron more than O2
Bond order = ½(10 – 7) = 1.5''',
['½(N_b – N_a) / half the difference','½(10 – 4) = 3','½(10 – 6) = 2','½(10 – 5) = 2.5 / 2.5','½(10 – 7) = 1.5 / 1.5'],
'In N2 the σ2p_z orbital lies above the π2p orbitals; in O2 it lies below them. The bond order is the same with either order.')
