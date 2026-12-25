# Chemical Bonding, JEE Main practice set of 24 Dec 2026 (40 Q). Markup: NO_3^- , 10^{-30}; 2p_x stays (site shows it as a subscript)
import re, json
SUB=str.maketrans('0123456789+-','₀₁₂₃₄₅₆₇₈₉₊₋'); SUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
def c(s):
    s=re.sub(r'\^\{([0-9+\-]+)\}',lambda m:m[1].translate(SUP),s)
    s=re.sub(r'_(\d+)',lambda m:m[1].translate(SUB),s)
    return re.sub(r'\^([0-9]*[+\-]|[0-9]+)',lambda m:m[1].translate(SUP),s)
ST=["Both Statement I and Statement II are true","Both Statement I and Statement II are false","Statement I is true but Statement II is false","Statement I is false but Statement II is true"]
AR=["Both A and R are true and R is the correct explanation of A","Both A and R are true but R is NOT the correct explanation of A","A is true but R is false","A is false but R is true"]
S2="Given below are two statements.\nStatement I: %s\nStatement II: %s\nIn the light of the above statements, choose the correct answer from the options given below."
ARQ="Given below are two statements, one labelled as Assertion (A) and the other as Reason (R).\nAssertion (A): %s\nReason (R): %s\nIn the light of the above statements, choose the correct answer from the options given below."
CH="\nChoose the correct answer from the options given below."
TS="\nThe correct statements are:"
Q=[]
def s(n,lv,topic,q,opts,ans,ex,mis,trap):   # ans 1-4; mis = notes for the three wrong options, in option order
    a=ans-1; wrong=[i for i in range(4) if i!=a]; assert len(mis)==3 and len(opts)==4
    Q.append(dict(id=f"CB-M-{n:02d}",level=lv,time={'easy':60,'medium':90,'hard':120}[lv],topic=topic,q=c(q),options=[c(o) for o in opts],fixed=True,answer=a,
      mistakes={str(i):c(m) for i,m in zip(wrong,mis)},explain=c(ex),traps=[c(trap)],exam="Main"))
def num(n,lv,topic,q,ans,ex,traps):
    Q.append(dict(id=f"CB-M-{n:02d}",level=lv,time=150,topic=topic,q=c(q),type="num",answer=str(ans),range=[ans,ans],explain=c(ex),traps=[c(t) for t in traps],exam="Main"))
LE,FJ,LW,FC,OC,BP,RS,DM,VS,VB,HY,SP,MO,HB="Lattice enthalpy","Fajans' rules","Lewis structures","Formal charge","Octet rule exceptions","Bond parameters","Resonance","Dipole moment","VSEPR shapes","Valence bond theory","Hybridisation","Sigma & pi bonds","MO theory (bond order & magnetism)","Hydrogen bonding"
s(1,'hard',FJ,"In which of the following pairs does the first compound have greater covalent character than the second?\nA. ZnCl_2, MgCl_2\nB. BeCl_2, BaCl_2\nC. PbCl_2, PbCl_4\nD. AgF, AgI\nE. LiI, LiF"+CH,
 ["B and E only","A, B and E only","A, B and C only","B, D and E only"],2,
 "Use Fajans' rules.\nA: Zn^2+ and Mg^2+ have nearly the same size and the same charge, but Zn^2+ has filled d orbitals (3d^10) and polarises the anion more, so ZnCl_2 is more covalent.\nB: Be^2+ is much smaller than Ba^2+, so BeCl_2 is more covalent.\nE: I^- is larger and more polarisable than F^-, so LiI is more covalent.\nC is reversed, because Pb^4+ has the higher charge. D is reversed, because I^- is larger than F^-.",
 ["Zn^2+ was treated like Mg^2+ because the size and charge match. Tip: a cation with filled d orbitals polarises more than a noble-gas-type cation.","A higher cation charge raises covalent character, so PbCl_4 is more covalent than PbCl_2. Pair E was also missed.","AgI is more covalent than AgF because I^- is larger. Pair A was also missed."],
 "Same size and same charge do not mean the same covalent character. Check for d electrons in the cation.")
s(2,'easy',LE,S2%("Lattice enthalpy of an ionic solid is the energy released when one mole of the solid is completely separated into its gaseous constituent ions.","Lattice enthalpy of a three-dimensional ionic solid cannot be calculated from the forces of attraction and repulsion alone. Factors associated with the crystal geometry must also be included."),
 ST,4,"Statement I is false. Separating the solid into gaseous ions needs energy, so lattice enthalpy is the energy required, not released.\nStatement II is true, because the solid crystal is three-dimensional and its geometry must be included.",
 ["One word is wrong in Statement I: energy is required, not released, to separate the ions.","Statement II is true: attraction and repulsion alone are not enough for a three-dimensional crystal.","This is the wrong way round. Statement I has the word 'released' in place of 'required'."],
 "Read each word of a definition: 'released' and 'required' change the answer.")
s(3,'easy',LE,"The correct decreasing order of lattice enthalpy of the following compounds is:\nA. NaF\nB. MgO\nC. KCl\nD. CaO"+CH,["A > B > D > C","B > A > D > C","B > D > A > C","D > B > A > C"],3,
 "Lattice enthalpy rises first with the charge on the ions, then with smaller ion size. The oxides (2+ and 2− ions) are far above the halides (1+ and 1− ions). Mg^2+ is smaller than Ca^2+, so MgO > CaO. Na^+ and F^- are smaller than K^+ and Cl^-, so NaF > KCl.\nOrder: MgO > CaO > NaF > KCl, that is B > D > A > C.",
 ["Small size in NaF was put ahead of the higher charge in MgO and CaO. Tip: compare charge first, then size.","NaF was placed above CaO. The 2+ and 2− ions in CaO attract much more strongly.","Mg^2+ is smaller than Ca^2+, so MgO has the higher lattice enthalpy."],
 "Compare the charges first. Use size only when the charges are equal.")
s(4,'medium',OC,"Match List-I with List-II.\nList-I (Molecule)\nA. ClO_2\nB. AlCl_3 (monomer)\nC. H_2SO_4\nD. SCl_2\nList-II (Electrons around the central atom)\nI. Expanded octet\nII. Odd number of electrons\nIII. Complete octet\nIV. Incomplete octet"+CH,
 ["A-II, B-I, C-IV, D-III","A-II, B-IV, C-I, D-III","A-III, B-IV, C-I, D-II","A-II, B-IV, C-III, D-I"],2,
 "ClO_2 has 7 + 12 = 19 valence electrons, so it is an odd-electron molecule (II).\nIn the AlCl_3 monomer, Al has only 6 electrons (IV).\nIn H_2SO_4, S has 12 electrons around it (I).\nIn SCl_2, S has 2 bond pairs and 2 lone pairs, a normal octet (III).",
 ["AlCl_3 and H_2SO_4 were interchanged. Al has only 6 electrons, while S in H_2SO_4 has 12.","ClO_2 has 19 valence electrons, so it cannot have all electrons paired. SCl_2 has 20.","Not every sulphur compound has an expanded octet. S in SCl_2 has 8 electrons."],
 "SCl_2 obeys the octet rule, although sulphur can expand its octet in other compounds.")
s(5,'hard',FC,S2%("CO_2, N_3^- and NO_2^+ have the same number of valence electrons, and their central atoms have the same number of bond pairs and lone pairs.","The formal charge on the central atom is the same in CO_2, N_3^- and NO_2^+."),ST,3,
 "Each species has 16 valence electrons and can be drawn as X=Y=X, with 4 bond pairs and no lone pair on the central atom. So Statement I is true.\nFormal charge on the central atom = valence electrons − 4. For C it is 4 − 4 = 0. For N it is 5 − 4 = +1 in both N_3^- and NO_2^+. So Statement II is false.",
 ["Isoelectronic species need not have the same formal charges. C in CO_2 is 0, but the central N in N_3^- and NO_2^+ is +1.","Statement I is true: each species has 16 valence electrons and the central atom has 4 bond pairs and no lone pair.","This is the wrong way round. Work out the formal charge on C and on N separately."],
 "Same number of electrons does not mean the same formal charge. The central atom also matters.")
s(6,'hard',FC,"In which of the following pairs is the average formal charge on the oxygen atoms the same in both ions? (Consider all resonance structures that obey the octet rule.)",
 ["NO_3^- and NO_2^-","CO_3^2- and NO_2^-","HCOO^- and CO_3^2-","CO_3^2- and NO_3^-"],4,
 "Average formal charge on O = (charge on the ion − formal charge on the central atom) ÷ number of O atoms.\nCO_3^2-: C is 0, so (−2 − 0)/3 = −2/3.\nNO_3^-: N is +1, so (−1 − 1)/3 = −2/3.\nNO_2^-: N is 0, so −1/2.\nHCOO^-: C is 0, so −1/2.\nOnly CO_3^2- and NO_3^- match.",
 ["Both are N–O anions with a charge of −1, but N is +1 in NO_3^- and 0 in NO_2^-. The values are −2/3 and −1/2.","The values are −2/3 for CO_3^2- and −1/2 for NO_2^-.","The values are −1/2 for HCOO^- and −2/3 for CO_3^2-."],
 "Do not forget the +1 on nitrogen in NO_3^-. Without it you get −1/3 and no pair matches.")
s(7,'hard',BP,"The correct increasing order of N–O bond length in the following species is:",
 ["NO^+ < NO_2^+ < NO_2^- < NO_3^-","NO_2^+ < NO^+ < NO_2^- < NO_3^-","NO^+ < NO_2^+ < NO_3^- < NO_2^-","NO_3^- < NO_2^- < NO_2^+ < NO^+"],1,
 "N–O bond order: NO^+ = 3; NO_2^+ = 4/2 = 2; NO_2^- = 3/2 = 1.5; NO_3^- = 4/3 = 1.33. A higher bond order means a shorter bond, so the order of length is NO^+ < NO_2^+ < NO_2^- < NO_3^-.",
 ["NO^+ has a triple bond (bond order 3) and NO_2^+ has bond order 2, so NO^+ has the shorter bond.","NO_3^- has more N–O bonds, but they share fewer π bonds each. Its bond order is 1.33, less than 1.5 in NO_2^-, so its bond is longer.","This is the increasing order of bond order, not of bond length."],
 "Bond length and bond order run in opposite directions. Check which one the question asks for.")
s(8,'easy',RS,"Consider the following statements about the ozone molecule.\nA. Both oxygen–oxygen bonds have the same length, which lies between the normal O–O and O=O bond lengths.\nB. The two canonical forms are in rapid equilibrium with each other.\nC. The energy of the resonance hybrid is less than that of either canonical form.\nD. The canonical forms differ in the positions of the nuclei.\nE. Resonance averages the bond characteristics as a whole."+TS,
 ["A, C and D only","A, B and C only","A, C and E only","B, C and E only"],3,
 "A, C and E are correct.\nB is false: canonical forms have no real existence, so there is no equilibrium between them (that would be tautomerism).\nD is false: canonical forms have the same positions of nuclei and differ only in the arrangement of electrons.",
 ["D is false. In canonical forms the nuclei stay in the same positions and only electrons are arranged differently.","B is false. Canonical forms are not real molecules, so they cannot be in equilibrium. That idea belongs to tautomerism.","B is false, and A was missed. Both O–O bonds in ozone are equal."],
 "Resonance is not an equilibrium. Only tautomers are in equilibrium.")
s(9,'medium',DM,S2%("SF_4 and XeF_4 both have four bond pairs around the central atom, but only SF_4 has a net dipole moment.","PCl_5 and BrF_5 both have five bond pairs around the central atom, and the dipole moment of both is zero."),ST,3,
 "XeF_4 is square planar and its bond dipoles cancel. SF_4 is see-saw (one lone pair) and polar. So Statement I is true.\nPCl_5 is trigonal bipyramidal and non-polar, but BrF_5 is square pyramidal with one lone pair and is polar. So Statement II is false.",
 ["Not all AB_5 molecules are symmetrical. BrF_5 has a lone pair, is square pyramidal and is polar.","Statement I is true: SF_4 is see-saw and polar, while the bond dipoles cancel in square planar XeF_4.","This is the wrong way round. BrF_5 is polar, so Statement II is false."],
 "Count the lone pairs before you decide the shape. PCl_5 has none, but BrF_5 has one.")
s(10,'medium',DM,"The number of molecules with a non-zero dipole moment among the following is:\nSO_2, SO_3, CS_2, ClF_3, XeF_2, PCl_3, SiF_4, OF_2",["3","5","6","4"],4,
 "Polar: SO_2 (bent), ClF_3 (T-shaped), PCl_3 (pyramidal) and OF_2 (bent), so 4.\nNon-polar: SO_3 (trigonal planar), CS_2 (linear), XeF_2 (linear) and SiF_4 (tetrahedral).",
 ["One polar molecule was missed. ClF_3 is T-shaped, so its bond dipoles do not cancel.","XeF_2 was probably counted because Xe has lone pairs. Its three lone pairs are placed symmetrically and the molecule is linear, so it is non-polar.","Two non-polar molecules were counted. SO_3, CS_2, XeF_2 and SiF_4 are all symmetrical."],
 "Lone pairs do not always make a molecule polar. XeF_2 is linear and non-polar.")
s(11,'medium',DM,"Three molecules of the type PX_3, QY_2 and RZ_4 have dipole moments that are non-zero, zero and non-zero respectively. The molecules can be:",
 ["BF_3, SO_2, SiCl_4","NF_3, CS_2, SF_4","PCl_3, H_2O, XeF_4","ClF_3, CO_2, XeF_4"],2,
 "NF_3 is pyramidal (polar), CS_2 is linear (non-polar) and SF_4 is see-saw (polar), so this set fits.\nBF_3 is planar and non-polar. H_2O is bent and polar. XeF_4 is square planar and non-polar. So each of the other sets fails.",
 ["None of the three fits: BF_3 is non-polar, SO_2 is polar and SiCl_4 is non-polar.","H_2O is polar, but QY_2 must be non-polar. XeF_4 is also non-polar.","ClF_3 and CO_2 fit, but XeF_4 is square planar and non-polar. Check all three molecules."],
 "Do not stop after two molecules match. Check the third one too.")
s(12,'hard',DM,"Three hypothetical molecules AB_2, CB_2 and DB_2 have bond angles of 90°, 120° and 180° respectively. If all the bonds have the same bond moment and the effect of lone pairs is ignored, the ratio of the resultant dipole moments of AB_2, CB_2 and DB_2 is:",
 ["√2 : 1 : 0","1 : √2 : 2","√2 : √3 : 2","1 : 1 : 0"],1,
 "The resultant of two equal bond moments m at an angle θ is 2m cos(θ/2).\n90°: 2m cos 45° = √2 m\n120°: 2m cos 60° = m\n180°: 2m cos 90° = 0\nRatio = √2 : 1 : 0.",
 ["The dipole moment falls as the angle opens. At 180° the two bond moments cancel, so the last value is 0, not 2.","This uses 2m sin(θ/2) in place of 2m cos(θ/2). It makes the linear molecule the most polar.","The first two are not equal. At 90° the resultant is √2 m and at 120° it is m."],
 "A linear AB_2 molecule must give zero. Use this to check your formula.")
s(13,'hard',VS,"In which of the following pairs do both species have the same shape?\nA. BrO_3^- and XeO_3\nB. IF_4^+ and XeF_4\nC. ClO_2^- and BeF_2\nD. I_3^- and NO_2^+\nE. PH_4^+ and SF_4"+CH,
 ["A only","A and D only","A, B and D only","B, D and E only"],2,
 "A: both have 3 bonded atoms and 1 lone pair, so both are pyramidal.\nD: I_3^- (3 lone pairs, all equatorial) and NO_2^+ (no lone pair) are both linear.\nB: IF_4^+ is see-saw, but XeF_4 is square planar.\nC: ClO_2^- is bent, but BeF_2 is linear.\nE: PH_4^+ is tetrahedral, but SF_4 is see-saw.",
 ["D was rejected because the hybridisations differ (sp³d and sp). The shape can still be the same: both are linear.","IF_4^+ has one lone pair and is see-saw. It was treated like IF_4^-, which is square planar.","B and E do not match: IF_4^+ is see-saw but XeF_4 is square planar; PH_4^+ is tetrahedral but SF_4 is see-saw."],
 "Same shape does not need the same hybridisation. I_3^- is sp³d and NO_2^+ is sp, but both are linear.")
s(14,'hard',VS,"The correct increasing order of bond angle in the following species is:",
 ["NO_2^- < H_2O < NO_2 < NO_2^+","H_2O < NO_2 < NO_2^- < NO_2^+","H_2O < NO_2^- < NO_2 < NO_2^+","NO_2^+ < NO_2 < NO_2^- < H_2O"],3,
 "H_2O: sp³ oxygen with two lone pairs, 104.5°.\nNO_2^-: sp² nitrogen with a full lone pair, a little less than 120°.\nNO_2: only one non-bonding electron on N, which repels less than a lone pair, so the angle is more than 120°.\nNO_2^+: no non-bonding electron on N, so it is linear, 180°.",
 ["NO_2^- is sp² with an angle near 115°, larger than 104.5° in H_2O (sp³, two lone pairs).","The single electron in NO_2 repels less than the lone pair in NO_2^-, so NO_2 has the larger angle.","This is the decreasing order. NO_2^+ is linear and has the largest angle."],
 "One non-bonding electron repels less than a lone pair, so the angle in NO_2 is larger than in NO_2^-.")
s(15,'medium',VS,"Match List-I with List-II.\nList-I (Molecule)\nA. XeOF_4\nB. XeO_2F_2\nC. XeO_3\nD. XeF_2\nList-II (Shape)\nI. Trigonal pyramidal\nII. See-saw\nIII. Square pyramidal\nIV. Linear"+CH,
 ["A-II, B-III, C-I, D-IV","A-III, B-II, C-I, D-IV","A-III, B-I, C-II, D-IV","A-III, B-II, C-IV, D-I"],2,
 "XeOF_4: 5 bonded atoms + 1 lone pair, square pyramidal (III).\nXeO_2F_2: 4 bonded atoms + 1 lone pair, see-saw (II).\nXeO_3: 3 bonded atoms + 1 lone pair, trigonal pyramidal (I).\nXeF_2: 2 bonded atoms + 3 lone pairs, linear (IV).",
 ["XeOF_4 and XeO_2F_2 were interchanged. Count every atom bonded to Xe, including O: 5 in XeOF_4 and 4 in XeO_2F_2.","XeO_2F_2 and XeO_3 were interchanged. XeO_2F_2 has 4 bonded atoms and XeO_3 has 3.","XeO_3 and XeF_2 were interchanged. XeF_2 has only two bonded atoms, so it is linear."],
 "Count O atoms as well as F atoms. A double bond counts as one electron pair for the shape.")
s(16,'medium',VS,ARQ%("In SF_4, the F–S–F bond angle in the equatorial plane is greater than 120°.","The lone pair on sulphur occupies an equatorial position, and lone pair–bond pair repulsion is greater than bond pair–bond pair repulsion."),AR,4,
 "R is true: with the lone pair equatorial there are only two lone pair–bond pair repulsions at 90°.\nThis lone pair pushes the two equatorial S–F bonds closer together, so the angle becomes less than 120°. So A is false.",
 ["The lone pair closes the bond angle; it does not open it. The angle is less than 120°, so A is false.","A is false: the lone pair pushes the two equatorial S–F bonds closer, so the angle is less than 120°.","This is the wrong way round. R is a correct statement and A is false."],
 "A lone pair makes the bond angle smaller, not larger.")
s(17,'medium',VS,"The numbers of lone pairs of electrons on the central iodine atom in ICl_2^+, ICl_2^- and ICl_4^- respectively are:",["3, 3 and 2","2, 2 and 1","2, 3 and 1","2, 3 and 2"],4,
 "Lone pairs = (7 − charge − number of Cl atoms)/2.\nICl_2^+: (7 − 1 − 2)/2 = 2\nICl_2^-: (7 + 1 − 2)/2 = 3\nICl_4^-: (7 + 1 − 4)/2 = 2",
 ["The count for ICl_2^- was used for ICl_2^+. The positive ion has two electrons fewer, so it has 2 lone pairs.","ICl_2^- has 8 electrons on I before bonding, so (8 − 2)/2 = 3 lone pairs. ICl_4^- has (8 − 4)/2 = 2.","ICl_4^- has (7 + 1 − 4)/2 = 2 lone pairs. The extra electron of the negative charge was missed."],
 "Include the charge: subtract one electron for each + and add one for each −.")
s(18,'hard',HY,"The number of changes, among the following, in which the hybridisation of the central atom of the first species also changes is:\nBF_3 → BF_4^-\nPCl_5 → PCl_6^-\nCO_2 → CO_3^2-\nH_2O → H_3O^+\nSO_2 → SO_3\nNH_3 → NH_2^-",["3","2","4","5"],1,
 "Changed: BF_3 (sp²) → BF_4^- (sp³); PCl_5 (sp³d) → PCl_6^- (sp³d²); CO_2 (sp) → CO_3^2- (sp²).\nUnchanged: H_2O → H_3O^+ (sp³), SO_2 → SO_3 (sp²), NH_3 → NH_2^- (sp³).\nSo the number is 3.",
 ["One change was missed. BF_3, PCl_5 and CO_2 all change hybridisation.","SO_2 → SO_3 was probably counted because the shape changes from bent to trigonal planar. The hybridisation stays sp².","Too many were counted. In H_2O → H_3O^+, SO_2 → SO_3 and NH_3 → NH_2^- the number of electron pairs around the central atom stays the same."],
 "A change of shape is not always a change of hybridisation. Count σ bonds + lone pairs.")
s(19,'easy',HY,"Which of the following statements about hybridisation are correct?\nA. Promotion of an electron is an essential condition before hybridisation.\nB. Filled orbitals of the valence shell can also take part in hybridisation.\nC. The number of hybrid orbitals equals the number of atomic orbitals that hybridise.\nD. Hybrid orbitals form more stable bonds than pure atomic orbitals.\nE. 3p, 3d and 4s orbitals can hybridise together."+CH,
 ["A, B and C only","B, C and D only","B, C, D and E only","A, C and D only"],2,
 "B, C and D are correct.\nA is false: promotion is not essential. For example, N in NH_3 uses a filled orbital without promotion.\nE is false: the energy difference between the 3p and 4s orbitals is large, so 3p, 3d and 4s cannot mix.",
 ["A is false. N in NH_3 hybridises without promotion. D was also missed.","E is false. The 3p and 4s orbitals differ too much in energy to mix.","A is false. Promotion is seen in BeCl_2 and CH_4, but it is not a general rule. B was also missed."],
 "Promotion happens in some molecules only. It is not a condition for hybridisation.")
s(20,'medium',VB,"If the x-axis is taken as the internuclear axis, which of the following pairs of atomic orbitals gives zero overlap?",["2s and 2p_x","2p_y and 2p_y","2p_x and 2p_x","2s and 2p_y"],4,
 "The 2p_y orbital is perpendicular to the x-axis. Its positive and negative lobes overlap the 2s orbital equally, so the net overlap is zero.\n2s–2p_x and 2p_x–2p_x give σ overlap. 2p_y–2p_y gives π overlap.",
 ["This pair is zero only when z is the internuclear axis. Here x is the axis, so 2s and 2p_x overlap head-on (σ).","Two 2p_y orbitals overlap sideways and give a π bond, so the overlap is not zero.","Two 2p_x orbitals lie along the axis and overlap head-on (σ)."],
 "Read which axis is the internuclear axis. It is x here, not the usual z.")
s(21,'hard',MO,S2%("When one electron is removed from N_2 and from O_2, the bond order changes by the same magnitude but in opposite directions.","N_2^+ and O_2^+ have the same bond order and the same number of unpaired electrons."),ST,1,
 "N_2 (bond order 3) → N_2^+ (2.5): the electron leaves a bonding orbital. O_2 (2) → O_2^+ (2.5): the electron leaves an antibonding orbital. Both changes are 0.5, in opposite directions, so Statement I is true.\nN_2^+ and O_2^+ both have bond order 2.5 and one unpaired electron, so Statement II is true.",
 ["Both are true. Bond order: N_2 3 → 2.5 and O_2 2 → 2.5; both ions have one unpaired electron.","O_2 has two unpaired electrons, but O_2^+ has lost one of them and has only one, the same as N_2^+.","Statement I is true: the bond order falls by 0.5 in N_2 and rises by 0.5 in O_2."],
 "O_2 has two unpaired electrons, but O_2^+ has only one.")
s(22,'hard',MO,"If the σ2p_z molecular orbital of C_2 were lower in energy than the π2p_x and π2p_y orbitals (as in O_2), the C_2 molecule would have:",
 ["bond order 2 and be diamagnetic","bond order 1 and be paramagnetic","bond order 2 and be paramagnetic","bond order 3 and be diamagnetic"],3,
 "C_2 has 12 electrons, so four of them enter the orbitals formed from 2p. With σ2p_z lowest, the filling is (σ2p_z)^2 (π2p_x)^1 (π2p_y)^1.\nThe bond order is still (8 − 4)/2 = 2, but there are now two unpaired electrons, so the molecule would be paramagnetic.",
 ["This is the real C_2 molecule, with (π2p_x)^2 (π2p_y)^2. The question changes the order of the orbitals.","The number of bonding electrons is still 8, so the bond order stays (8 − 4)/2 = 2.","C_2 has only 8 bonding and 4 antibonding electrons, so the bond order cannot be 3."],
 "Use the condition given in the question, not the actual configuration of C_2.")
s(23,'hard',MO,"The correct increasing order of bond length in the following molecules is:",
 ["N_2 < O_2 < F_2 < C_2 < B_2","N_2 < O_2 < C_2 < F_2 < B_2","N_2 < C_2 < O_2 < B_2 < F_2","O_2 < N_2 < C_2 < F_2 < B_2"],2,
 "Bond orders: N_2 = 3; O_2 and C_2 = 2; F_2 and B_2 = 1. When the bond orders are equal, the larger atoms give the longer bond: C is larger than O, and B is larger than F.\nNCERT values (pm): N_2 110, O_2 121, C_2 131, F_2 143, B_2 159.",
 ["F_2 has bond order 1 and C_2 has bond order 2, so C_2 (131 pm) is shorter than F_2 (143 pm).","The bond orders are right, but atomic size decreases from B to F. So O_2 is shorter than C_2, and F_2 is shorter than B_2.","N_2 has bond order 3 and the shortest bond (110 pm)."],
 "First compare bond order. If it is equal, compare the size of the atoms.")
s(24,'hard',MO,"N_b and N_a are the total numbers of electrons in bonding and antibonding molecular orbitals. The ratio N_b/N_a is the same for:",["C_2 and O_2^+","C_2 and O_2","N_2 and O_2^+","N_2 and C_2"],1,
 "Including the 1s electrons:\nC_2: 8/4 = 2\nN_2: 10/4 = 2.5\nO_2: 10/6 = 1.67\nO_2^+: 10/5 = 2\nSo C_2 and O_2^+ have the same ratio, although their bond orders are 2 and 2.5.",
 ["C_2 and O_2 have the same bond order (2), but the ratios are 8/4 = 2 and 10/6 = 1.67. Equal N_b − N_a does not mean equal N_b/N_a.","Both have 10 bonding electrons, but N_2 has 4 antibonding electrons and O_2^+ has 5.","Both have 4 antibonding electrons, but N_2 has 10 bonding electrons and C_2 has 8."],
 "The question asks for the ratio, not for the bond order.")
s(25,'hard',MO,"Match List-I with List-II.\nList-I (Change)\nA. O_2^- → O_2^2-\nB. CN → CN^-\nC. N_2 → N_2^-\nD. C_2 → C_2^2-\nList-II (Effect)\nI. Bond order increases; paramagnetic to diamagnetic\nII. Bond order decreases; paramagnetic to diamagnetic\nIII. Bond order decreases; diamagnetic to paramagnetic\nIV. Bond order increases; remains diamagnetic"+CH,
 ["A-I, B-II, C-III, D-IV","A-II, B-I, C-IV, D-III","A-III, B-I, C-II, D-IV","A-II, B-I, C-III, D-IV"],4,
 "A: O_2^- (bond order 1.5, one unpaired electron) → O_2^2- (1, none), so II.\nB: CN (2.5, one unpaired) → CN^- (3, none), so I.\nC: N_2 (3, none) → N_2^- (2.5, one unpaired), so III.\nD: C_2 (2, none) → C_2^2- (3, none), because the added electrons enter the bonding σ2p_z orbital, so IV.",
 ["A and B were interchanged. The added electron enters an antibonding orbital in O_2^- but a bonding orbital in CN.","Electrons added to C_2 enter a bonding orbital and strengthen the bond. Electrons added to N_2 enter an antibonding orbital.","O_2^- is already paramagnetic, so A cannot start from diamagnetic. N_2 is diamagnetic and becomes paramagnetic."],
 "Added electrons do not always weaken a bond. In C_2 and CN they enter a bonding orbital.")
s(26,'easy',MO,"The z-axis is taken as the internuclear axis of a homonuclear diatomic molecule. Consider the following statements.\nA. The σ2p_z molecular orbital is symmetrical around the bond axis.\nB. The π*2p_x molecular orbital has a node between the nuclei.\nC. A 2p_z orbital of one atom can combine with a 2p_x orbital of the other atom because they have the same energy.\nD. In a bonding molecular orbital, most of the electron density lies away from the region between the nuclei."+TS,
 ["A, B and C only","A and D only","A and B only","B and D only"],3,
 "A and B are correct.\nC is false: 2p_z and 2p_x have the same energy but different symmetry about the molecular axis, so they do not combine.\nD describes an antibonding orbital, not a bonding one.",
 ["C is false. Equal energy is not enough; the two orbitals must also have the same symmetry about the bond axis.","D is false. In a bonding orbital the electron density is high between the nuclei. B was also missed.","D describes an antibonding orbital. A is correct and was missed."],
 "Orbitals need both similar energy and the same symmetry to combine.")
s(27,'medium',HB,ARQ%("The boiling point of H_2O is higher than that of HF, although the hydrogen bond in HF is stronger.","A water molecule can take part in more hydrogen bonds than an HF molecule."),AR,1,
 "Each H_2O molecule has two H atoms and two lone pairs, so it can take part in up to four hydrogen bonds. HF has only one H atom and forms about two per molecule. The larger number of hydrogen bonds gives water the higher boiling point (373 K against 293 K). Both are true and R explains A.",
 ["R is the reason for A. More hydrogen bonds per molecule give water the higher boiling point.","R is true. H_2O can take part in up to four hydrogen bonds, HF in about two.","The strongest hydrogen bond does not mean the highest boiling point. Water boils at 373 K and HF at 293 K, so A is true."],
 "Look at the number of hydrogen bonds per molecule, not only at the strength of one bond.")
s(28,'medium',HB,"The number of compounds among the following that show intramolecular hydrogen bonding is:\n2-nitrophenol, 4-nitrophenol, 2-hydroxybenzaldehyde, 2-hydroxybenzoic acid, 2-methylphenol, 4-hydroxybenzaldehyde",["2","3","4","5"],2,
 "An ortho group with an O atom that can accept the hydrogen bond is needed: 2-nitrophenol, 2-hydroxybenzaldehyde and 2-hydroxybenzoic acid. So the number is 3.\nIn 2-methylphenol, the ortho CH_3 group has no F, O or N atom. In the 4-substituted compounds the groups are too far apart, so the hydrogen bonding is intermolecular.",
 ["One was missed. 2-Nitrophenol, 2-hydroxybenzaldehyde and 2-hydroxybenzoic acid all have an O atom close to the OH group.","2-Methylphenol was probably counted because it is ortho-substituted. Its CH_3 group cannot accept a hydrogen bond.","The 4-substituted compounds cannot form this bond because the two groups are too far apart."],
 "An ortho position is not enough. The ortho group must have an F, O or N atom.")
s(29,'easy',HB,"Which of the following statements about hydrogen bonding is NOT correct?",
 ["Its magnitude is maximum in the solid state and minimum in the gaseous state.","In 2-nitrophenol, the hydrogen atom lies between two oxygen atoms of the same molecule.","An intermolecular hydrogen bond can form only between molecules of the same compound.","It is weaker than a covalent bond."],3,
 "An intermolecular hydrogen bond can form between molecules of the same compound or of different compounds, for example alcohol and water. So the statement with 'only between molecules of the same compound' is not correct. The other three statements are correct.",
 ["This statement is correct. Hydrogen bonding depends on the physical state: it is maximum in solids and minimum in gases.","This statement is correct. It describes the intramolecular hydrogen bond in 2-nitrophenol.","This statement is correct. A hydrogen bond is stronger than van der Waals forces but weaker than a covalent bond."],
 "The question asks for the statement that is NOT correct. Watch for the word 'only'.")
s(30,'medium',HB,"The correct increasing order of boiling point of the following compounds is:\nA. Propan-1-ol\nB. n-Butane\nC. Ethane-1,2-diol\nD. Methoxyethane"+CH,["D < B < A < C","B < D < C < A","B < A < D < C","B < D < A < C"],4,
 "The molar masses are close (58–62 g mol^{-1}), so compare the forces between the molecules.\nn-Butane has only dispersion forces. Methoxyethane is slightly polar but has no H on O. Propan-1-ol has one O–H group. Ethane-1,2-diol has two O–H groups and the most hydrogen bonding.\nOrder: B < D < A < C.",
 ["Methoxyethane is slightly polar, so it boils a little above n-butane, not below it.","Ethane-1,2-diol has two O–H groups and propan-1-ol has one, so the diol boils higher.","An ether has no H on oxygen, so its molecules cannot hydrogen bond with each other. It boils below the alcohol."],
 "An ether contains O but has no O–H group, so it cannot form hydrogen bonds with itself.")
num(31,'medium',LE,"For an ionic solid MX, the ionisation enthalpy of M(g) is 420 kJ mol^{-1}, the electron gain enthalpy of X(g) is −325 kJ mol^{-1} and the lattice enthalpy is 704 kJ mol^{-1}. What is the magnitude of the enthalpy change (in kJ mol^{-1}) for the following reaction?\nM(g) + X(g) → MX(s)",609,
 "Lattice enthalpy is the energy needed to separate the solid into ions, so forming the solid from gaseous ions releases 704 kJ mol^{-1}.\nΔH = 420 + (−325) + (−704) = −609 kJ mol^{-1}\nMagnitude = 609.",
 ["If you got 799, the lattice enthalpy was added as +704.","If you got 41, the electron gain enthalpy was taken as +325."])
num(32,'hard',FC,"How many of the following species have a formal charge of +1 on the central atom? (Use Lewis structures in which every second-period atom has an octet.)\nO_3, NO_2^-, H_3O^+, BF_4^-, N_3^-, NO_3^-, CO_2",4,
 "Formal charge = valence electrons − non-bonding electrons − number of bonds.\nO_3: 6 − 2 − 3 = +1\nNO_2^-: 5 − 2 − 3 = 0\nH_3O^+: 6 − 2 − 3 = +1\nBF_4^-: 3 − 0 − 4 = −1\nN_3^-: 5 − 0 − 4 = +1\nNO_3^-: 5 − 0 − 4 = +1\nCO_2: 4 − 0 − 4 = 0\nSo 4 species: O_3, H_3O^+, N_3^- and NO_3^-.",
 ["If you got 2, N_3^- and NO_3^- were left out. An anion can have a positive central atom."])
num(33,'medium',LW,"In XeOF_2 (oxygen joined to Xe by a double bond), x is the number of lone pairs on the Xe atom and y is the total number of lone pairs in the whole molecule, including those on Xe. Find the value of x + y.",12,
 "Valence electrons = 8 + 6 + 2(7) = 28, that is 14 pairs.\nBond pairs = 2 (Xe=O) + 2 (Xe–F) = 4, so y = 14 − 4 = 10.\nOn Xe, 8 − 4 = 4 non-bonding electrons, so x = 2.\nx + y = 12.\nCheck: lone pairs are 3 + 3 on the F atoms, 2 on O and 2 on Xe, which gives 10.",
 ["If you got 10, you gave y alone and did not add x."])
num(34,'hard',BP,"The successive bond dissociation enthalpies of the three X–H bonds in XH_3(g) are 450, 385 and 335 kJ mol^{-1}. The bond enthalpies of X≡X and H–H are 946 and 436 kJ mol^{-1} respectively. What is the magnitude of the enthalpy of formation (in kJ mol^{-1}) of XH_3(g) from X_2(g) and H_2(g)?",43,
 "½X_2(g) + (3/2)H_2(g) → XH_3(g)\nEnergy needed to break bonds = ½(946) + (3/2)(436) = 473 + 654 = 1127 kJ\nEnergy released on forming XH_3 = 450 + 385 + 335 = 1170 kJ\nΔH = 1127 − 1170 = −43 kJ mol^{-1}\nMagnitude = 43.",
 ["If you got 86, you used X_2 + 3H_2 → 2XH_3 and did not divide by 2.","If you got 223, you used 3 × 450 for the three bonds. The three values are different, so add them."])
num(35,'hard',BP,"The A–A and B–B single bond lengths in A_2 and B_2 are 150 pm and 200 pm respectively. In the trigonal planar molecule AB_3, what is the distance (in pm) between the nuclei of any two B atoms? (Nearest integer. Assume covalent radii are additive. Given: √3 = 1.732)",303,
 "Radius of A = 75 pm and radius of B = 100 pm, so the A–B bond length = 175 pm.\nThe angle B–A–B is 120°, so the B···B distance = 2 × 175 × sin 60° = 175 × 1.732 = 303.1 ≈ 303 pm.",
 ["If you got 200, you took the B···B distance as the B–B bond length. The B atoms are not bonded to each other in AB_3.","If you got 606, you added full bond lengths (350 pm) in place of radii."])
num(36,'hard',DM,"The dipole moment of HCl is 1.07 D and its bond length is 127 pm. What is the charge on each atom, as a percentage of the charge of one electron? (Nearest integer)\nGiven: 1 D = 3.336 × 10^{-30} C m; e = 1.6 × 10^{-19} C",18,
 "Dipole moment μ = charge Q × bond length r, so Q = μ/r.\nQ = (1.07 × 3.336 × 10^{-30})/(127 × 10^{-12}) = 2.81 × 10^{-20} C\nPercentage = (2.81 × 10^{-20})/(1.6 × 10^{-19}) × 100 = 17.6 ≈ 18.",
 ["If you got 22, you left out the bond length and took r as 100 pm (1 Å). Use 127 pm."])
num(37,'hard',VS,"In the most stable structures of SF_4, ClF_3 and XeF_2, what is the total number of lone pair–bond pair repulsions at 90°? (Count one for each lone pair–bond pair combination and assume ideal geometry.)",12,
 "All the lone pairs are equatorial in the trigonal bipyramidal arrangement. Each equatorial lone pair is at 90° to the two axial bond pairs only.\nSF_4: 1 × 2 = 2\nClF_3: 2 × 2 = 4\nXeF_2: 3 × 2 = 6\nTotal = 12.",
 ["If you got 13, you placed the lone pair of SF_4 in the axial position, which gives three repulsions at 90°."])
num(38,'hard',BP,"How many of the following species have all the bonds formed by the central atom of equal length?\nPCl_5, SO_4^2-, BrF_5, XeF_4, SF_4, NO_3^-, ClF_3, NH_4^+, SF_6",5,
 "Equal: SO_4^2- and NO_3^- (because of resonance), and XeF_4, NH_4^+ and SF_6 (all positions are equivalent).\nUnequal: PCl_5, SF_4 and ClF_3 (axial and equatorial bonds differ) and BrF_5 (the axial bond differs from the four basal bonds).\nSo the number is 5.",
 ["If you got 3, you left out SO_4^2- and NO_3^-. One Lewis structure shows single and double bonds, but resonance makes all the bonds equal.","If you got 6, you counted BrF_5. Its axial bond differs from the four basal bonds."])
num(39,'easy',SP,"In the molecule HC≡C–CH=CH–C≡N, x is the number of σ bonds, y is the number of π bonds and z is the number of sp hybridised carbon atoms. Find the value of x + y + z.",16,
 "σ bonds: 3 C–H + 4 between carbon atoms + 1 C–N = 8.\nπ bonds: 2 (C≡C) + 1 (C=C) + 2 (C≡N) = 5.\nsp carbon atoms: the two carbon atoms of C≡C and the carbon atom of C≡N = 3.\nSum = 8 + 5 + 3 = 16.",
 ["If you got 15, you left out the carbon atom of C≡N while counting the sp carbon atoms."])
num(40,'medium',MO,"How many of the following species have a bond order of 2.5?\nO_2^+, N_2^+, N_2^-, NO, C_2^-, CN^-, O_2^-, B_2",5,
 "Bond order 2.5: O_2^+ (15 electrons), N_2^+ (13), N_2^- (15), NO (15) and C_2^- (13), so 5.\nThe others: CN^- = 3, O_2^- = 1.5 and B_2 = 1.",
 ["If you got 4, you left out N_2^- or C_2^-. Adding an electron to N_2 lowers the bond order to 2.5, and adding one to C_2 raises it to 2.5."])
json.dump(Q,open('questions.json','w'),ensure_ascii=False,indent=1)
t=json.dumps(Q,ensure_ascii=False)
print(len(Q),re.findall(r'[A-Za-z]_\d|\^.',t)[:9],set(re.findall(r'\w+_\w+',t)))
key="2432341334 2123244124 1321431234".replace(' ','')
assert ''.join(str(q['answer']+1) for q in Q[:30])==key
