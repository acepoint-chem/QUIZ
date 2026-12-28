# CBSE 12 The d- and f-Block Elements: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired).
from pqlib import Chap
CF,AT,OX,EP,MC,CA,CR,LA=T=['Electronic Configuration and Transition Elements','Atomic Size, Melting Point and Atomisation','Ionisation Enthalpy and Oxidation States','Electrode Potentials and Stability of Ions','Magnetic Properties and Colour','Catalysts, Complexes, Interstitial Compounds and Alloys','Potassium Dichromate and Permanganate','Lanthanoids and Actinoids']
S=Chap('c12-4',T); W,M=S.W,S.M
HF='half-filled/half filled/3d^5/d^5'
# ---- electronic configuration, definition
W(CF,'easy',2,"2026:56/1,56/2,56/7 C,VI;2025:56/2,56/5,56/6,VI;2024:56/2,56/4;2023:56/3,56/4,56/C C,VI C;2022:56/1,56/2,56/3,56/5",
 ["MCQ: which is not a transition metal: Sc, Ag, Hg or Cu? Hg. (2026)","Assertion–Reason: Zn, Cd and Hg are not transition elements; their d-orbitals are completely filled in the ground state and in the common oxidation state. Both true, and R explains A. (2026, 2025, 2023)","Why is Cu a transition element but Zn is not? Cu^2+ is 3d^9 (partly filled); Zn and Zn^2+ are both 3d^10. (2024)","Why is Sc a transition element but Zn is not? Sc is 3d^1; Zn is 3d^10 in the atom and in Zn^2+. (2025, 2022)","MCQ: ions of Zn, Cd and Hg have completely filled d-orbitals, so they do not behave like transition metals. (2023)"],
 "Why are zinc, cadmium and mercury not regarded as transition elements?",
 "Zn, Cd and Hg have completely filled d-orbitals (d^10) in the ground state and also in their common oxidation state, +2. A transition element must have partly filled d-orbitals in the atom or in one of its ions.",
 ["completely filled d-orbitals/completely filled/fully filled/d^10","ground state/atom/atoms/elemental/metallic state/neutral","oxidation state/oxidation states/ions/ion/+2"],"Write both parts: the atom and its ion. One part alone does not get full marks.")
W(CF,'easy',3,"2026:VI,VI C;2022:56/1,56/3,56/6 C,VI C",
 ["What are transition elements? (2026)","Define transition elements. Which d-block elements may not be regarded as transition elements? Zn, Cd and Hg. (2022)"],
 "Define transition elements. Write two characteristics of transition elements.",
 "Transition elements are elements that have incompletely filled d-orbitals in the ground state or in any one of their oxidation states.\nCharacteristics (any two):\n(1) They show variable oxidation states.\n(2) They form coloured compounds.\n(3) They form complex compounds.\n(4) They and their compounds act as catalysts.",
 ["incompletely filled d-orbitals/incompletely filled/partly filled/partially filled/incomplete","any oxidation state/oxidation states/oxidation state/ions","variable oxidation states / coloured / complex / catalysts/variable/coloured/complex/complexes/catalysts/catalytic/paramagnetic"],"Do not define them as 'elements of groups 3–12': group 12 does not fit.")
W(CF,'medium',1,"2024:56/2;2023:56/2;2022:56/4,56/6 C",
 ["The same question for silver: Ag is 4d^10, but Ag^2+ is 4d^9. (2022)","Assertion–Reason: copper is a non-transition element; copper has completely filled d-orbitals in the ground state. A is false, R is true. (2023)"],
 "A copper atom has completely filled d-orbitals in its ground state. Why is copper still regarded as a transition element?",
 "In its +2 oxidation state copper has incompletely filled d-orbitals: Cu^2+ is 3d^9. So it is a transition element.",
 ["+2 oxidation state/Cu^2+/+2","3d^9/d^9/incompletely filled/partially filled"],"The definition covers the atom or any of its ions.")
W(CF,'medium',1,"2024:56/S C",[],
 "Scandium does not form coloured ions, yet it is regarded as a transition element. Why?",
 "Scandium has an incompletely filled 3d-orbital in its ground state (3d^1 4s^2), so it is a transition element. Its ion Sc^3+ is 3d^0, so the ion is colourless.",
 ["incompletely filled/partly filled/partially filled/3d^1/d^1/one electron/1 electron","ground state/atom/3d^1/3d orbital/3d"],"Colour is a property, not part of the definition.")
M(CF,'easy',"2024:56/4",[],
 "What is the general electronic configuration of the d-block elements?",
 ["(n–1)d¹⁻¹⁰ np¹⁻²","(n–1)d¹⁰ ns²⁻³","(n–1)d¹⁻¹⁰ ns¹⁻²","(n–1)d¹ ns¹⁻²"],2,
 "The inner (n–1)d-orbitals get filled from 1 to 10 electrons, while the outer ns-orbital holds 1 or 2.\nKey idea: The d-orbitals belong to the shell just inside the outermost one.",["Pd is an exception: 4d^10 5s^0."])
W(CF,'medium',2,"2026:56/2;2025:56/2,VI;2023:56/4",
 ["MCQ: configuration of chromium: [Ar] 3d^5 4s^1. (2026)","MCQ: which element has the configuration [Ar] 3d^10 4s^1? Cu. (2025)"],
 "Name two elements of the 3d series that show anomalous electronic configurations. Write the configurations.",
 "Chromium: [Ar] 3d^5 4s^1\nCopper: [Ar] 3d^10 4s^1\nHalf-filled and completely filled d-orbitals are extra stable.",
 ["chromium/Cr","copper/Cu","3d^5 4s^1","3d^10 4s^1"],"The 3d and 4s energies are close, so one 4s electron can move to 3d.")
M(CF,'easy',"2024:VI;2023:56/5",
 ["Which ion has the configuration 3d^3: Cr^3+, Mn^3+, Fe^3+ or Co^3+? Cr^3+. (2024)"],
 "Which ion has the electronic configuration 3d^6?\n(Atomic numbers: Mn = 25, Co = 27, Ni = 28)",
 ["Ni^3+","Co^3+","Mn^2+","Mn^3+"],1,
 "Co is 3d^7 4s^2. Removing two 4s electrons and one 3d electron gives Co^3+, 3d^6. Ni^3+ is 3d^7, Mn^2+ is 3d^5 and Mn^3+ is 3d^4.\nKey idea: Remove the 4s electrons first, then the 3d electrons.",["The 4s electrons leave before the 3d electrons."])
# ---- size, melting point, atomisation
W(AT,'easy',1,"2026:56/7 C;2025:56/5,56/6,56/S C;2024:56/1,56/2,VI C;2023:56/2;2022:56/1,56/4,VI C",
 ["Assertion–Reason: transition metals have high enthalpy of atomisation; more unpaired electrons result in weak metallic bonding. A is true, R is false: the bonding is strong. (2023)","Assertion–Reason: transition metals have high enthalpy of atomisation because they have low melting points. A is true, R is false. (2024)"],
 "Why do transition metals have high enthalpies of atomisation?",
 "They have a large number of unpaired electrons. Both (n–1)d and ns electrons take part in metallic bonding, so the interatomic attraction is strong and more energy is needed to separate the atoms.",
 ["unpaired electrons/(n–1)d and ns electrons/d electrons","strong metallic bonding/metallic bonding/interatomic attraction/metallic bond/metallic bonds/interatomic forces/interatomic"],"More unpaired electrons → stronger metallic bonding → higher enthalpy of atomisation.")
W(AT,'easy',1,"2026:VI,VI C;2025:56/7;2022:56/3",
 ["Assertion–Reason: transition metals have high melting points; they have incompletely filled d-orbitals. Both true, but the board's key says R does not explain A. The full reason is strong metallic bonding. (2026)"],
 "Why do transition metals have high melting points?",
 "Many electrons from the (n–1)d-orbitals, along with the ns electrons, take part in metallic bonding. The metallic bonds are strong, so a high temperature is needed to break them.",
 ["(n–1)d electrons/unpaired electrons/d-orbitals/d electrons","strong metallic bonding/metallic bonds/metallic bonding/metallic bond"],"The same reason explains the high boiling points and hardness.")
W(AT,'easy',2,"2026:56/1;2025:56/2;2024:56/2,56/3,56/5,VI;2023:56/1,56/5,VI;2022:56/1,56/4,VI,VI C",
 ["MCQ: which 3d element has the lowest enthalpy of atomisation: Sc, Cr, Cu or Zn? Zn. (2024)","MCQ: which has the lowest enthalpy of atomisation among Cr, V, Mn and Fe? Mn: its half-filled 3d^5 gives weaker metallic bonding. (2026)"],
 "Which element of the 3d series has the lowest enthalpy of atomisation, and why?",
 "Zinc. Its 3d-orbitals are completely filled (3d^10), so it has no unpaired electrons for metallic bonding. The metallic bonding is weak.",
 ["zinc/Zn","no unpaired electrons/completely filled/fully filled/3d^10/d^10/no unpaired/paired","weak metallic bonding/weak"],"If Zn is not in the list, look for Mn next.")
W(AT,'easy',1,"2025:56/2;2024:56/1,56/5;2023:56/2;2022:56/1,56/5",
 ["Why are the melting and boiling points of Zn, Cd and Hg low? The same reason. (2024)","Chromium is hard but zinc is soft: Cr has six unpaired electrons and strong metallic bonding; Zn has none. (2022)","MCQ: which has the lowest melting point: Fe, Mn, Zn or Cu? Zn. (2023)"],
 "Why are Zn, Cd and Hg soft metals with low melting points?",
 "Their d-orbitals are completely filled, so there are no unpaired d-electrons for metallic bonding. The metallic bonds are weak.",
 ["completely filled/no unpaired/fully filled/d^10/paired/3d^10","weak metallic bonding/metallic bonds are weak/weak"],"Hg is the only one of the three that is a liquid at room temperature.")
W(AT,'medium',2,"2026:56/1;2025:56/6,56/7,56/S C;2023:56/5,VI;2022:56/6 C",
 ["Which 3d element has the highest melting point, and why? Cr: it has the most unpaired electrons. (2025, 2023, 2022 Compartment)","MCQ: how does the melting point of transition metals change with atomic number along a series? It first increases, then decreases. (2025)"],
 "In a 3d-series graph of melting points, chromium has the highest value and manganese has a much lower one. Explain.",
 "Cr is 3d^5 4s^1: it has six unpaired electrons, and all of them take part in metallic bonding. So its metallic bonding is the strongest.\nMn has a stable half-filled 3d^5 configuration. Its d-electrons are held more tightly and take less part in bonding, so its metallic bonding is weaker.",
 ["unpaired electrons/six unpaired/more unpaired","strong metallic bonding/strongest/metallic bonding",HF,"weaker/weak"],"Tc in the 4d series also falls below its neighbours.")
W(AT,'medium',1,"2026:56/3,56/4",
 ["Why does iron have a higher enthalpy of atomisation than copper? The same reason. (2026)"],
 "Out of Fe and Cu, which has the higher melting point? Give the reason.",
 "Fe. It has more unpaired electrons (3d^6, four unpaired) than Cu (3d^10 4s^1, one unpaired), so its metallic bonding is stronger.",
 ["Fe/iron","more unpaired electrons/unpaired electrons"],"Count the unpaired electrons to compare the metallic bonding of two metals.")
W(AT,'medium',1,"2022:56/4",[],
 "Why do metals of the second and third transition series have greater enthalpies of atomisation than the corresponding metals of the first series?",
 "Metal–metal bonding is more frequent in the heavier transition metals (4d and 5d). Their interatomic attraction is stronger, so more energy is needed to separate the atoms.",
 ["metal–metal bonding/metal metal bonding/metal-metal/stronger/metal metal bonds/metallic bonding/metallic bonds"],"This is why W has the highest melting point of all metals.")
W(AT,'medium',1,"2026:56/7 C;2022:56/6 C",
 ["Why do atomic sizes of transition metals decrease gradually along a series? The nuclear charge increases and the d-electrons shield poorly, so the effective nuclear charge increases. (2022 Compartment)"],
 "In the middle of a transition series, the atomic radius hardly changes as the atomic number increases. Why?",
 "The nuclear charge increases, which pulls the electrons in. But each added d-electron also increases the shielding effect. The two effects balance, so the radius stays almost the same.",
 ["nuclear charge","shielding/screening","balance/cancel/balanced/compensated/balances/cancelled/cancels/compensate/counter/counterbalanced/nullify"],"At the start the nuclear charge wins (size falls); at the end electron repulsion wins (size rises slightly).")
# ---- ionisation enthalpy, oxidation states
W(OX,'easy',2,"2026:56/7 C,VI C;2025:56/6,VI;2024:56/3,VI;2023:56/3,VI;2022:VI",
 ["MCQ: which does not show variable oxidation states: Fe, Cu, Mn or Sc? Sc. (2026, 2025, 2024, 2023)","Which 3d element shows only the +3 oxidation state? Sc. (2024)"],
 "Name the transition element of the 3d series that does not show variable oxidation states. Give the reason.",
 "Scandium. It loses three electrons (3d^1 4s^2) and forms Sc^3+, which has the stable noble gas configuration of argon. So it shows only +3.",
 ["scandium/Sc","noble gas configuration/noble gas/3d^0/d^0/argon/inert gas"],"Zn also shows only one state (+2), but it is not a transition element.")
W(OX,'easy',2,"2026:56/5,56/7 C,VI C;2025:VI C;2024:56/4,VI,VI C;2023:56/1,56/4;2022:56/5,VI",
 ["MCQ: which shows the maximum number of oxidation states: Sc, Cr, Mn or Fe? Mn. (2026, 2025, 2024)","Why does manganese show the highest oxidation state of +7 in the 3d series? It can use all its 3d^5 4s^2 electrons. (2023)","Assertion–Reason: the highest oxidation state of Mn is +7 in the 3d series; transition metals show variable oxidation states. Both true, but R does not explain A. (2026, 2023)"],
 "Which element of the 3d series shows the largest number of oxidation states? Give the reason.",
 "Manganese, from +2 to +7. Its configuration is 3d^5 4s^2: it has the maximum number of unpaired d-electrons, and all seven outer electrons can take part in bonding.",
 ["manganese/Mn","3d^5 4s^2/unpaired electrons/unpaired/seven"],"Elements near the middle of the series show the most states; those at the ends show few.")
W(OX,'easy',1,"2026:56/5,56/7 C;2024:56/2;2022:56/1,56/6 C",[],
 "Why do transition metals show variable oxidation states?",
 "The energies of the (n–1)d and ns orbitals are nearly the same, so electrons of both orbitals can take part in bonding.",
 ["(n–1)d and ns/ns and (n–1)d/d and s/d electrons","similar energy/nearly the same/comparable/similar/take part in bonding/energy difference/small difference/almost same/equal energy"],"Different numbers of d-electrons can be used, so there are several states.")
W(OX,'medium',2,"2024:56/2;2022:56/1,56/3",[],
 "How is the variability in oxidation states of transition metals different from that of non-transition (p-block) elements? Illustrate with examples.",
 "(1) In transition metals the oxidation states usually differ by one unit, e.g. Fe^2+ and Fe^3+, Cu^+ and Cu^2+. In p-block elements they usually differ by two units, e.g. Pb^2+ and Pb^4+.\n(2) Down a group of the d-block the higher oxidation states become more stable. In the p-block the lower ones become more stable because of the inert pair effect.",
 ["differ by one/one unit/one/unity/1","two units/two/2"],"Mo(VI) and W(VI) are more stable than Cr(VI): this is the d-block trend down a group.")
M(OX,'easy',"2026:56/3,56/4;2025:56/S C;2024:56/S C,VI;2023:56/2;2022:VI",
 ["Which 3d metal shows the +1 oxidation state most often, and why? Cu, because losing one electron leaves a stable 3d^10 configuration. (2024, 2022)"],
 "Which transition metal shows both +1 and +2 oxidation states?",
 ["Mn","Zn","Sc","Cu"],3,
 "Cu is 3d^10 4s^1. Losing the 4s electron gives Cu^+ (3d^10); losing one more gives Cu^2+ (3d^9). Zn shows only +2 and Sc only +3.\nKey idea: Look for one lone electron outside a filled d-shell.")
M(OX,'medium',"2025:56/7;2023:56/3,56/5",
 ["An element has the configuration [Ar] 3d^3 4s^2. Predict its oxidation states. +2, +3, +4 and +5. (2023)"],
 "Which outer configuration of a transition metal can show the highest oxidation state?",
 ["3d^5 4s^2","3d^3 4s^2","3d^5 4s^1","3d^6 4s^2"],0,
 "The highest state equals the 4s electrons plus the unpaired 3d electrons: 5 + 2 = 7 for 3d^5 4s^2 (Mn). The others give 5, 6 and at most 6.\nKey idea: Add the s-electrons and the unpaired d-electrons.",["3d^6 4s^2 has more electrons, but two of its d-electrons are paired."])
W(OX,'medium',1,"2026:56/3;2025:56/7,VI C;2023:56/1,56/2,VI",
 ["Assertion–Reason: transition metals show their highest oxidation state with oxygen; oxygen can form multiple bonds to metals. Both true, and R explains A. (2026, 2023)","Why does Mn show +7 with oxygen but only +4 with fluorine? Oxygen forms multiple bonds with Mn; fluorine forms only single bonds. (2023)","Why is oxygen better than fluorine at stabilising high oxidation states? The same reason. (2025)"],
 "Why is the highest oxidation state of a transition metal shown in its oxoanions (negative ions that contain oxygen, such as MnO4^-)?",
 "Oxygen is highly electronegative and small, and it can form multiple bonds with the metal atom. This stabilises the high oxidation state, as in MnO4^- (Mn is +7).",
 ["multiple bonds/multiple bond/double bonds"],"Fluorine can form only one bond per atom: the highest fluoride of Mn is MnF4, but the highest oxide is Mn2O7.")
W(OX,'medium',1,"2024:VI C;2022:56/4",[],
 "The highest oxidation state of a metal is shown only in its oxide or fluoride. Justify the statement.",
 "Oxygen and fluorine are small in size and have very high electronegativity, so they can oxidise the metal to its highest oxidation state.",
 ["small size/small","high electronegativity/electronegativity/electronegative"],"For 'oxygen versus fluorine', the reason changes: oxygen forms multiple bonds.")
W(OX,'medium',1,"2026:56/1,56/4;2024:56/5;2023:VI C",
 ["Why are lower oxides of transition metals basic and the highest ones acidic or amphoteric? The same reason. (2024)","MCQ: which is most basic: Mn2O7, MnO2, MnO or Mn2O3? MnO. (2026)"],
 "MnO is basic while Mn2O7 is acidic. Give the reason.",
 "In MnO, manganese is in the low +2 state, so the oxide is ionic and basic. In Mn2O7 it is in the high +7 state, so the oxide is covalent and acidic. As the oxidation state increases, ionic character decreases.",
 ["+2/low oxidation state/lower oxidation state","+7/high oxidation state/higher oxidation state","ionic / covalent/ionic/covalent"],"The same change is seen in CrO (basic), Cr2O3 (amphoteric) and CrO3 (acidic).")
W(OX,'easy',1,"2025:56/6;2023:56/4",
 ["Write the formula of an oxoanion of chromium in which its oxidation state equals its group number. CrO4^2- or Cr2O7^2- (+6). (2025)"],
 "Name two oxometal anions of the 3d series in which the metal shows an oxidation state equal to its group number.",
 "(1) Permanganate, MnO4^-: Mn is +7 (group 7).\n(2) Chromate, CrO4^2-, or dichromate, Cr2O7^2-: Cr is +6 (group 6).",
 ["permanganate/MnO4^-/MnO4^-:","chromate / dichromate/chromate/dichromate/CrO4^2-/Cr2O7^2-"],"Check with the charge: in MnO4^-, x + 4(–2) = –1, so x = +7.")
W(OX,'medium',1,"2026:56/2;2025:56/7;2024:56/4",
 ["Assertion–Reason: the first ionisation enthalpy of Cr is lower than that of Zn; zinc is a non-transition element. Both true, but R does not explain A. (2025)"],
 "Why is the first ionisation enthalpy of chromium lower than that of zinc?",
 "Cr is 3d^5 4s^1: removing the single 4s electron leaves a stable half-filled 3d^5 configuration, so it is easy. In Zn (3d^10 4s^2) the electron must come from a completely filled 4s orbital, and the nuclear charge is higher.",
 ["4s^1/single 4s/one 4s/half-filled/half filled/3d^5/d^5","filled 4s/4s^2/completely filled/fully filled"],"Compare which orbital the electron leaves, and what is left behind.")
W(OX,'medium',1,"2026:56/2",[],
 "Why are the second ionisation enthalpies of chromium and copper much higher than those of their neighbours?",
 "After losing one electron, Cr^+ is 3d^5 (half-filled) and Cu^+ is 3d^10 (completely filled). Both are extra stable, so removing the second electron needs much more energy.",
 ["3d^5/half-filled/half filled/d^5","3d^10/completely filled/fully filled/d^10"],"Write the configuration of the ion first; the answer follows from it.")
W(OX,'medium',1,"2026:56/2;2024:56/1",
 ["MCQ: which is expected to have the highest third ionisation enthalpy: Fe, Mn, Cr or V? Mn. (2024)"],
 "Why is the third ionisation enthalpy of manganese very high?",
 "Mn^2+ has a stable half-filled 3d^5 configuration. The third electron must be removed from it, so a lot of energy is needed.",
 ["Mn^2+",HF],"Fe has a lower value: Fe^2+ (3d^6) becomes the stable 3d^5 on losing an electron.")
W(OX,'medium',2,"2026:56/3;2025:56/7,56/S C;2022:56/6 C",
 ["Which 3d element has the highest third ionisation enthalpy? Zn. (2022 Compartment)","Name two 3d elements with quite high third ionisation enthalpies. Any two of Cu, Ni, Zn (Mn was also accepted). (2025)","Why is it difficult to get an oxidation state above +2 for Zn? Its third ionisation enthalpy is very high. (2025 Compartment)"],
 "Out of Cr and Zn, which has the higher third ionisation enthalpy? Give the reason. What does it tell you about the oxidation states of zinc?",
 "Zn. Zn^2+ has a stable, completely filled 3d^10 configuration, so removing a third electron is very difficult.\nTherefore zinc does not show an oxidation state higher than +2.",
 ["Zn/zinc","3d^10/completely filled/fully filled/d^10","+2"],"High third ionisation enthalpies are also why Cu and Ni rarely go above +2.")
M(OX,'easy',"2024:56/1",[],
 "Which oxidation state of iron is the most stable?",
 ["–2","+3","+4","+2"],1,
 "Fe^3+ is 3d^5, a stable half-filled configuration. Fe^2+ is 3d^6 and is oxidised to Fe^3+ in air.\nKey idea: Write the d-configuration of each ion and look for a half-filled set.")
# ---- electrode potentials, stability
W(EP,'medium',1,"2026:56/1,56/4,VI;2025:56/1,56/2,56/5,56/S C;2024:56/1;2023:56/1,56/4,56/5;2022:56/1,56/2,56/5,56/6 C",
 ["Which 3d element has a positive E°(M^2+/M), and why? Cu. (2023)","Assertion–Reason: E°(Cu^2+/Cu) is +0.34 V; it is due to low ΔhydH° and high ΔaH°. Both true, and R explains A. (2026, 2023)","Why does copper not displace hydrogen from acids? Its E° is positive, so it is less reactive than hydrogen. (2022)","Assertion–Reason: Cu cannot liberate H2 from dilute mineral acids; Cu has a positive electrode potential. Both true, and R explains A. (2025)"],
 "Why is the E°(Cu^2+/Cu) value positive (+0.34 V)?",
 "Copper has a high enthalpy of atomisation (ΔaH°) and a low enthalpy of hydration (ΔhydH°). The energy needed to change Cu(s) to Cu^2+(aq) is not balanced by the hydration energy released.",
 ["high enthalpy of atomisation/enthalpy of atomisation/atomisation/atomization/sublimation","low enthalpy of hydration/enthalpy of hydration/hydration"],"Cu is the only 3d metal with a positive E°(M^2+/M).")
W(EP,'medium',1,"2026:56/1,56/4;2025:56/2,56/7,56/S C;2024:56/5;2023:56/3;2022:56/2,56/5,VI C",
 ["Assertion–Reason: E°(Mn^2+/Mn) is highly negative because Mn^2+ is very stable with a half-filled 3d^5 configuration. Both true, and R explains A. (2026)"],
 "The E°(Mn^2+/Mn) value (–1.18 V) is highly negative compared with neighbouring elements. Why?",
 "Mn loses two electrons to form Mn^2+, which has an extra stable half-filled 3d^5 configuration. So Mn is oxidised to Mn^2+ easily.",
 ["Mn^2+",HF],"Highly negative E°(M^2+/M) means M^2+ forms easily.")
W(EP,'medium',1,"2026:56/7 C;2025:56/6,56/7;2023:56/1,56/2,56/3,56/C C;2022:56/3",
 ["Why is it more positive than E°(Fe^3+/Fe^2+)? Mn^2+ (3d^5) is more stable than Mn^3+; for iron it is Fe^3+ that is 3d^5. (2026, 2023)"],
 "Why is the E° value of the Mn^3+/Mn^2+ couple (+1.57 V) much more positive than that of Cr^3+/Cr^2+?",
 "Mn^3+ (3d^4) gains an electron easily and becomes Mn^2+, which has a stable half-filled 3d^5 configuration. Cr^3+ is itself very stable (3d^3, half-filled t₂g level), so it is not reduced easily to Cr^2+.",
 ["Mn^2+",HF,"Cr^3+/3d^3"],"High positive E° means the ion on the left is easily reduced.")
W(EP,'medium',1,"2026:VI C;2025:56/1;2024:VI;2023:56/3,56/4,VI;2022:56/1,56/3,56/5,56/6 C",
 ["Why is Cr^2+ a strong reducing agent? The same reason. (2023, 2022)"],
 "Which element of the 3d series is a strong reducing agent in the +2 oxidation state, and why?",
 "Chromium. Cr^2+ (3d^4) loses one electron easily to form Cr^3+ (3d^3), which is more stable because its t₂g level is half-filled.",
 ["chromium/Cr/Cr^2+","Cr^3+","t₂g/half-filled/half filled/3d^3/more stable/t₂g^3/d^3/stable"],"t₂g is the set of three lower-energy d-orbitals of the ion in water. In Cr^3+ each of them holds one electron, so the set is half-filled.")
W(EP,'medium',2,"2025:56/2,56/4,VI C;2024:56/1,56/2;2023:56/1;2022:VI",[],
 "Cr^2+ and Mn^3+ both have the d^4 configuration, but Cr^2+ is strongly reducing while Mn^3+ is strongly oxidising. Why?",
 "Cr^2+ loses one electron: d^4 → d^3. Cr^3+ is stable because its t₂g level is half-filled, so Cr^2+ is a reducing agent.\nMn^3+ gains one electron: d^4 → d^5. Mn^2+ is stable because its 3d level is half-filled, so Mn^3+ is an oxidising agent.",
 ["Cr^3+","t₂g/d^3/3d^3/t₂g^3","Mn^2+",HF],"One goes down to d^3, the other goes up to d^5.")
W(EP,'medium',1,"2026:56/4,56/5;2025:VI;2024:VI,VI C;2023:VI C;2022:56/1",
 ["Out of Cr^3+ and Mn^3+, which is the stronger oxidising agent, and why? Mn^3+. (2026, 2024)","MCQ: which is a strong oxidising agent in water: Zn^2+, Mn^2+, Mn^3+ or Cr^2+? Mn^3+. (2023)"],
 "Out of Cr^3+, V^3+ and Mn^3+, which is the strongest oxidising agent? Give the reason.\n(Atomic numbers: V = 23, Cr = 24, Mn = 25)",
 "Mn^3+. It is 3d^4 and gains one electron easily to form Mn^2+, which has a stable half-filled 3d^5 configuration.",
 ["Mn^3+","Mn^2+/gains one electron/gain one electron",HF],"An oxidising agent is itself reduced, so ask which ion wants one more electron.")
W(EP,'medium',2,"2026:56/5;2025:VI;2024:56/1,56/S C,VI C;2023:56/1,56/3,56/4,56/5;2022:56/1",
 ["Which is more stable in water, Cu2Cl2 or CuCl2? CuCl2. (2024)","Which is the most stable oxidation state of Cu, and why? +2, because of the high hydration enthalpy of Cu^2+. (2026)"],
 "Why is the Cu^+ ion not stable in aqueous solution?",
 "Cu^+ undergoes disproportionation in water:\n2Cu^+(aq) → Cu^2+(aq) + Cu(s)\nCu^2+ is more stable because its hydration enthalpy is much more negative, and this makes up for the second ionisation enthalpy of copper.",
 ["disproportionation/disproportionates","2Cu^+/Cu^2+/2 Cu^+","hydration enthalpy/hydration/enthalpy of hydration"],"Disproportionation: the same species is both oxidised and reduced. Cu^+ is 3d^10, but in water hydration matters more than the filled d-shell.")
W(EP,'medium',1,"2026:56/1,56/4;2024:56/2;2022:56/2",[],
 "Why do the E°(M^2+/M) values not show a regular trend across the 3d series?",
 "E° depends on the sum of the first and second ionisation enthalpies (ΔiH₁ + ΔiH₂) and the sublimation (atomisation) enthalpy. These values change irregularly across the series.",
 ["ionisation enthalpies/ionisation/ionization","sublimation / atomisation enthalpy/sublimation/atomisation/atomization"],"Sublimation enthalpy is especially low for Mn; hydration enthalpy also plays a part.")
W(EP,'medium',1,"2026:56/5;2025:56/5;2022:56/4",
 ["Why is E°(Zn^2+/Zn) more negative than expected? Zn^2+ has a stable, completely filled 3d^10 configuration. (2025)"],
 "Why are the E°(M^2+/M) values of Mn and Zn more negative than expected?",
 "The ions formed are extra stable: Mn^2+ has a half-filled 3d^5 configuration and Zn^2+ has a completely filled 3d^10 configuration.",
 ["half-filled/half filled/3d^5/d^5","completely filled/fully filled/3d^10/d^10"],"For Ni, the value is more negative than expected for another reason: its very high hydration enthalpy.")
W(EP,'medium',2,"2024:56/3,56/S C",[],
 "Out of Cr^2+ and Fe^2+, which is the stronger reducing agent in water, and why?",
 "Cr^2+. When it loses an electron it changes from d^4 to d^3; when Fe^2+ loses an electron it changes from d^6 to d^5. In water d^3 (half-filled t₂g) is more stable than d^5, so Cr^2+ is oxidised more easily.",
 ["Cr^2+","d^4 to d^3/d^3","d^6 to d^5/d^5"],"E° values agree: Cr^3+/Cr^2+ is –0.41 V, Fe^3+/Fe^2+ is +0.77 V.")
W(EP,'medium',1,"2023:56/5,VI;2022:56/4",
 ["Which 3d element is most stable in the +2 state, and why? Mn, because Mn^2+ is 3d^5. (2023)"],
 "Why is Mn^2+ much more resistant than Fe^2+ to oxidation to the +3 state?",
 "Mn^2+ has a stable half-filled 3d^5 configuration and does not lose an electron easily. Fe^2+ is 3d^6; on losing one electron it becomes Fe^3+, which has the stable 3d^5 configuration.",
 ["Mn^2+",HF,"Fe^3+/3d^6/d^6/less stable"],"Mn moves away from d^5, Fe moves towards it.")
W(EP,'easy',1,"2025:VI C;2023:56/3,VI",
 ["Assertion–Reason: Fe^2+ acts as a reducing agent; Fe^3+ is stable because of its 3d^5 configuration. Both true, and R explains A. (2023)","Out of Cu^2+, Zn^2+, Fe^2+ and Co^2+, which is a strong reducing agent in water? Fe^2+: Fe^2+ → Fe^3+ + e^-. (2025 Compartment)"],
 "Why does Fe^2+ act as a reducing agent? Write the half-reaction.",
 "Fe^2+ (3d^6) loses one electron to form Fe^3+, which has a stable half-filled 3d^5 configuration.\nFe^2+ → Fe^3+ + e^-",
 ["Fe^3+",HF],"This is why FeSO4 solution turns yellow-brown when kept in air.")
W(EP,'medium',3,"2025:56/4;2022:56/1",
 ["Out of Ti^3+, Cr^3+, Fe^2+ and Ni^2+, which is the most stable ion in water? The board's answer is Cr^3+. (2025)","The same three-part question with V^3+, Cr^2+, Cu^+ and Fe^2+. Unstable in water: Cu^+ (disproportionates). Strong reducing agent: Cr^2+. Colourless: Cu^+ (3d^10). (2022)"],
 "Consider the ions Ti^4+, V^3+, Cr^3+ and Mn^3+. Identify the ion which is (a) most stable in aqueous solution, (b) a strong oxidising agent, (c) colourless in aqueous solution. Give a reason for each.\n(Atomic numbers: Ti = 22, V = 23, Cr = 24, Mn = 25)",
 "(a) Cr^3+: its 3d^3 configuration gives a half-filled t₂g level.\n(b) Mn^3+: it gains one electron to form Mn^2+, which is a stable half-filled 3d^5 ion.\n(c) Ti^4+: it is 3d^0, has no unpaired electron and shows no d–d transition.",
 ["Cr^3+","Mn^3+","Ti^4+","no unpaired/no d–d/no d-d/3d^0/d^0"],"Write the d-configuration of all the ions first; then each part takes one line.")
W(EP,'hard',3,"2022:56/1",[],
 "Consider the ions Ti^2+, Fe^2+, Cu^2+ and Zn^2+. Identify the ion which is (a) the strongest reducing agent in water, (b) more stable than its own +1 state, (c) colourless in water. Give a reason for each.\n(Atomic numbers: Ti = 22, Fe = 26, Cu = 29, Zn = 30)",
 "(a) Ti^2+: E°(Ti^3+/Ti^2+) is negative (–0.37 V), so it is oxidised easily and even liberates hydrogen from dilute acids.\n(b) Cu^2+: its hydration enthalpy is much more negative than that of Cu^+.\n(c) Zn^2+: it is 3d^10, has no unpaired electron and shows no d–d transition.",
 ["Ti^2+","Cu^2+","hydration","Zn^2+","no unpaired/no d–d/no d-d/3d^10/d^10"],"The board's key gives Fe^2+ for (a), because Fe^3+ is 3d^5. But E°(Fe^3+/Fe^2+) is +0.77 V, so Ti^2+ is the stronger reducing agent; NCERT also names Ti^2+.")
W(EP,'medium',1,"2026:56/4",
 ["Asked as an assertion–reason question: both true, and R explains A. (2026)"],
 "Why does the Sc^3+/Sc^2+ couple have a low E° value?",
 "Sc^3+ has the stable noble gas configuration of argon (3d^0), so it is not reduced easily to Sc^2+.",
 ["Sc^3+","noble gas/3d^0/d^0/argon/inert gas"],"A stable higher state means a low E° for its reduction.")
M(EP,'medium',"2024:56/2",[],
 "What is the increasing order of oxidising power of these ions?",
 ["MnO4^- < Cr2O7^2- < VO2^+","Cr2O7^2- < VO2^+ < MnO4^-","VO2^+ < MnO4^- < Cr2O7^2-","VO2^+ < Cr2O7^2- < MnO4^-"],3,
 "The metal is +5 in VO2^+, +6 in Cr2O7^2- and +7 in MnO4^-. The oxidising power increases because the lower species formed on reduction become more and more stable.\nKey idea: Find the oxidation state of the metal in each ion.")
W(EP,'medium',2,"2025:56/S C;2024:56/S C;2023:56/4",
 ["MCQ: which copper(II) halide is not known: CuBr2, CuI2, CuCl2 or CuF2? CuI2. (2023)","Assertion–Reason: Cu^2+ iodide is not known; Cu^2+ has a strong tendency to oxidise I^- to iodine. Both true, and R explains A. (2024 Compartment)","The same reason with the assertion 'Cu^2+ iodide is known'. A is false, R is true. (2024 Compartment)"],
 "Why is copper(II) iodide not known? Write the equation for the reaction of Cu^2+ ions with I^- ions.",
 "Cu^2+ oxidises I^- to I2 and is itself reduced to Cu^+, so copper(I) iodide is formed in place of copper(II) iodide.\n2Cu^2+ + 4I^- → Cu2I2 + I2",
 ["oxidises I^- to I2/oxidises/oxidise","Cu2I2/2CuI/copper(I) iodide/2 CuI","I2"],"Cu^2+ forms halides with F, Cl and Br, but not with I.")
# ---- magnetism, colour
W(MC,'easy',1,"2026:56/5,VI C;2025:56/2;2024:56/4;2022:56/1,56/3,VI",[],
 "Why do transition metals generally form coloured compounds?",
 "Their ions have unpaired electrons in d-orbitals. An electron absorbs light of a certain energy from the visible region and jumps from a lower to a higher d-orbital (d–d transition). The colour seen is complementary to the light absorbed.",
 ["unpaired electrons/unpaired/partly filled/partially filled","d–d transition/d-d transition/d d transition/d–d/d-d"],"No unpaired d-electron (d^0 or d^10) → usually colourless.")
W(MC,'easy',2,"2026:56/3,VI C;2025:56/S C;2024:VI C;2023:56/2,VI C;2022:56/3,56/4,56/5,56/6 C",
 ["Which out of Ti^4+, Cr^3+ and V^3+ is colourless, and why? Ti^4+: it is 3d^0. (2024, 2022)","[Ti(H2O)6]^4+ is colourless: Ti^4+ is 3d^0. (2023 Compartment)","Salts of Sc^3+ are white: no unpaired d-electron. (2025 Compartment)","Which 3d element is colourless in the +3 state? Sc. (2026 Compartment)"],
 "Sc^3+ is colourless in aqueous solution whereas Ti^3+ is coloured. Why?\n(Atomic numbers: Sc = 21, Ti = 22)",
 "Sc^3+ is 3d^0: it has no d-electron, so no d–d transition is possible.\nTi^3+ is 3d^1: its one unpaired electron absorbs visible light and shows a d–d transition.",
 ["3d^0/d^0/no unpaired/no d-electron","3d^1/d^1/one unpaired/unpaired electron/unpaired","d–d transition/d-d transition/d–d/d-d"],"[Ti(H2O)6]^3+ is purple.")
W(MC,'easy',2,"2026:56/7 C;2025:56/1,VI C;2024:VI;2023:56/4,56/C C,VI;2022:56/3,VI C",
 ["Cu^2+ is coloured while Cu^+ is colourless in water: Cu^2+ is 3d^9; Cu^+ is 3d^10. (2026, 2022 Compartment)","Zn^2+ salts are colourless while Ni^2+ salts are coloured: Ni^2+ is 3d^8 with two unpaired electrons. (2023)","Why is ZnSO4 white? Zn^2+ is 3d^10. (2023 Compartment)","Out of Cu^2+, Zn^2+, Fe^2+ and Co^2+, which is colourless in water? Zn^2+. (2025 Compartment)"],
 "Cu^2+ salts are coloured while Zn^2+ salts are white. Give the reason.",
 "Cu^2+ is 3d^9: it has one unpaired electron, which shows a d–d transition by absorbing visible light.\nZn^2+ is 3d^10: it has no unpaired electron, so no d–d transition is possible.",
 ["3d^9/d^9/one unpaired/unpaired electron","3d^10/d^10/no unpaired/completely filled/fully filled","d–d transition/d-d transition/d–d/d-d"],"Anhydrous CuSO4 is white; the blue colour needs water around Cu^2+.")
M(MC,'easy',"2026:56/4;2025:56/4,56/5,56/7;2024:56/1",
 ["Which out of Sc^3+, Fe^3+ and Zn^2+ is coloured, and why? Fe^3+ (3d^5). (2024)","Which is colourless: Sc^3+, Fe^3+, Cr^3+ or Co^3+? Sc^3+. (2025)","Which is not coloured: Cu^+, Ni^2+, Co^2+ or V^3+? Cu^+. (2025)","Which of Cu^+, Sc^3+, Fe^2+, Ti^3+ and Zn^2+ are coloured? Fe^2+ and Ti^3+. (2026)"],
 "In which pair are both ions coloured in aqueous solution?\n(Atomic numbers: Cu = 29, Ti = 22, Co = 27, Fe = 26)",
 ["Cu^+ and Ti^4+","Ti^4+ and Co^2+","Co^2+ and Fe^2+","Cu^+ and Fe^2+"],2,
 "Co^2+ is 3d^7 and Fe^2+ is 3d^6, so both have unpaired d-electrons. Cu^+ is 3d^10 and Ti^4+ is 3d^0; both are colourless.\nKey idea: Cross out every ion that is d^0 or d^10.")
W(MC,'medium',2,"2025:56/1;2023:56/C C;2022:56/6 C",
 ["Spin-only magnetic moment of Ce^3+ ([Xe] 4f^1): n = 1, 1.73 B.M. (2022 Compartment)","MCQ: spin-only magnetic moment of Cr^3+ (Z = 24): n = 3, 3.87 B.M. (2025)"],
 "Calculate the spin-only magnetic moment of a divalent ion M^2+ in aqueous solution. The atomic number of M is 25.",
 "M (Z = 25) is [Ar] 3d^5 4s^2, so M^2+ is 3d^5 with n = 5 unpaired electrons.\nμ = √(n(n + 2)) B.M. = √(5 × 7) = √35\nμ = 5.92 B.M.",
 ["n = 5/5 unpaired/3d^5/five","n(n + 2)/√35/35","5.92/5.9"],"B.M. = Bohr magneton, the unit of magnetic moment. Quick check: the value is always a little more than n, e.g. n = 3 gives 3.87.")
M(MC,'medium',"2026:56/5;2025:56/4;2024:56/S C;2023:56/3,56/5;2022:56/6 C",
 ["Which of the same four ions has the lowest magnetic moment? Ni^2+, n = 2. (2024 Compartment)","Highest among Ti^3+, Cr^3+, Mn^2+ and Ni^2+: Mn^2+, n = 5. (2025)","Maximum unpaired d-electrons among Fe^3+, V^3+, Ti^3+ and Sc^3+: Fe^3+, n = 5. (2023)","Which is more paramagnetic, Mn^2+ or Ti^2+? Mn^2+ (n = 5; Ti^2+ has n = 2). (2026)","Number of unpaired electrons: Cr^3+ 3 (2023); V^3+ 2 and Ti^3+ 1 (2022 Compartment)."],
 "Which ion has the highest magnetic moment?\n(Atomic numbers: Cr = 24, Fe = 26, Co = 27, Ni = 28)",
 ["Fe^2+","Co^2+","Cr^3+","Ni^2+"],0,
 "Unpaired electrons: Fe^2+ (3d^6) 4, Co^2+ (3d^7) 3, Cr^3+ (3d^3) 3, Ni^2+ (3d^8) 2. More unpaired electrons mean a higher magnetic moment.\nKey idea: Count unpaired electrons; there is no need to calculate μ.",["More d-electrons does not mean more unpaired electrons: after d^5 they pair up."])
W(MC,'easy',2,"2025:56/4;2022:56/5",
 ["Assertion–Reason: cuprous salts are diamagnetic; the cuprous ion has completely filled 3d-orbitals. Both true, and R explains A. (2025)","The same assertion with the reason '3d-orbitals are partially filled in the cuprous ion'. A is true, R is false. (2025)"],
 "Transition metals and most of their compounds are paramagnetic, but cuprous (Cu^+) salts are diamagnetic. Explain.",
 "Most transition metals and their ions have unpaired electrons in d-orbitals, and unpaired electrons make a substance paramagnetic.\nCu^+ is 3d^10: all its d-electrons are paired, so its salts are diamagnetic.",
 ["unpaired electrons/unpaired","3d^10/completely filled/paired/d^10/no unpaired"],"Each unpaired electron has its own magnetic moment; paired electrons cancel each other.")
# ---- catalysts etc.
W(CA,'easy',1,"2026:56/1,56/2;2025:56/4,56/5,56/6,VI;2024:56/1,56/3,56/4,56/S C,VI,VI C;2023:56/1,56/2,56/4,56/5;2022:56/1,56/2,56/5,VI C",
 ["MCQ: which property lets transition metals act as catalysts? Variable oxidation states. (2025, 2024, 2023)","Why does vanadium pentoxide, V₂O₅, act as a catalyst? Vanadium shows variable oxidation states (+5 and +4). (2025)"],
 "Why do transition metals and their compounds act as good catalysts?",
 "Any one:\n(1) They show variable oxidation states, so they can form intermediates and give a new path with lower activation energy.\n(2) They can form complexes.\n(3) They provide a large surface area on which reactants are adsorbed.",
 ["variable oxidation states / complexes / surface area/variable oxidation/variable/complexes/complex/surface area/multiple oxidation states"],"Examples: V₂O₅ in the Contact process, finely divided Fe in the Haber process.")
W(CA,'easy',1,"2025:VI C;2023:56/3,56/C C",[],
 "Why do transition metals form a large number of complex compounds?",
 "Their ions are small in size and have a high charge, and they have vacant d-orbitals of suitable energy to accept lone pairs from ligands.",
 ["small size/small","high charge/high ionic charge/charge","vacant d-orbitals/d-orbitals/empty d-orbitals"],"Three words to remember: small, highly charged, vacant d-orbitals.")
W(CA,'easy',1,"2026:56/4;2024:56/3;2023:56/2;2022:56/3,56/4",
 ["MCQ: which property lets transition metals form alloys? Similar atomic radii. (2026, 2024)"],
 "Why do transition metals form alloys easily?",
 "They have nearly the same atomic sizes (radii), so atoms of one metal can easily take the place of atoms of another in the crystal lattice.",
 ["similar atomic size/same atomic size/atomic sizes/similar atomic radii/radii/similar size/same size"],"Alloys form easily when the metallic radii differ by less than about 15%.")
W(CA,'easy',2,"2026:56/2;2025:56/4;2024:56/5;2023:56/4",
 ["MCQ: compared with the pure metal, interstitial compounds are harder. (2024, 2023)"],
 "Why do transition metals form a large number of interstitial compounds? How does the hardness of the metal change?",
 "Small atoms such as H, B, C and N get trapped in the empty spaces (voids) between the metal atoms in the crystal lattice.\nThe interstitial compound is harder than the pure metal.",
 ["small atoms/H, B, C and N/small","empty spaces/voids/interstitial sites/holes/spaces/vacant","harder/hard/increases"],"They also have higher melting points, but they still conduct like metals.")
# ---- dichromate
W(CR,'medium',2,"2026:56/3,56/4;2025:56/5,56/6,VI C;2024:56/1,56/5;2023:56/2,56/4",
 ["Complete: Cr2O7^2- + 2OH^- → 2CrO4^2- + H2O. (2023)","What happens when sodium chromate is acidified? It turns from yellow to orange as sodium dichromate forms. (2024)","MCQ: into what does Cr2O7^2- change in alkaline medium? CrO4^2-. (2026) And CrO4^2- in acidic medium? Cr2O7^2-. (2026)","MCQ: yellow potassium chromate turns orange in a dirty test tube. What was in the tube? HCl solution. (2025)","MCQ: in which medium does dichromate change to chromate? Basic. (2024)","Which oxoanion of chromium is stable in (a) acidic, (b) basic medium? (a) Cr2O7^2-; (b) CrO4^2-. (2026, 2025 Compartment)"],
 "What is the effect of increasing the pH of a solution of potassium dichromate? Write the ionic equation.",
 "The orange colour changes to yellow. In alkaline medium, dichromate ions change to chromate ions:\nCr2O7^2- + 2OH^- → 2CrO4^2- + H2O\nOn adding acid the change is reversed: 2CrO4^2- + 2H^+ → Cr2O7^2- + H2O",
 ["yellow","chromate/CrO4^2-/2CrO4^2-/2 CrO4^2-","2OH^-/alkaline/OH^-/2 OH^-"],"Cr stays +6 in both ions, so this is not a redox reaction.")
W(CR,'medium',2,"2026:56/2;2025:VI;2023:VI,VI C",
 ["Complete: 4FeCr2O4 + 8Na2CO3 + 7O2 → 8Na2CrO4 + 2Fe2O3 + 8CO2. (2026)"],
 "How is sodium dichromate prepared from chromite ore (FeCr2O4)? Write the equations.",
 "Chromite ore is fused with sodium carbonate in excess of air:\n4FeCr2O4 + 8Na2CO3 + 7O2 → 8Na2CrO4 + 2Fe2O3 + 8CO2\nThe yellow sodium chromate solution is filtered and acidified:\n2Na2CrO4 + 2H^+ → Na2Cr2O7 + 2Na^+ + H2O",
 ["Na2CO3/sodium carbonate/8Na2CO3/8 Na2CO3","Na2CrO4/8Na2CrO4/sodium chromate/8 Na2CrO4","acidified/H^+/2H^+/acid/2 H^+"],"Balance the first equation by oxygen: 7O2 for 4 moles of ore.")
W(CR,'medium',2,"2026:56/2,56/4;2025:56/6;2024:56/1",
 ["How do you prepare Na2Cr2O7 from Na2CrO4? By acidifying it (first step only). (2025)","Complete: 2Na2CrO4 + 2H^+ → Na2Cr2O7 + 2Na^+ + H2O (2026)","Complete: Na2Cr2O7 + 2KCl → K2Cr2O7 + 2NaCl (2026)"],
 "How is potassium dichromate prepared from sodium chromate? Write a balanced equation for each step.",
 "Step 1: sodium chromate solution is acidified with sulphuric acid.\n2Na2CrO4 + 2H^+ → Na2Cr2O7 + 2Na^+ + H2O\nStep 2: the sodium dichromate solution is treated with potassium chloride.\nNa2Cr2O7 + 2KCl → K2Cr2O7 + 2NaCl",
 ["acidified/2H^+/H^+/sulphuric acid/2 H^+","Na2Cr2O7/sodium dichromate","KCl/2KCl/potassium chloride/2 KCl"],"K2Cr2O7 is less soluble than Na2Cr2O7, so its orange crystals separate on cooling.")
W(CR,'medium',2,"2025:56/1,56/2",
 ["The same chain, but (C) in acid oxidises Na2SO3 to (D): D is Na2SO4. (2025)"],
 "FeCr2O4 is fused with Na2CO3 in air and gives a yellow solution of (A). (A) on acidification gives (B). (B) reacts with KCl to form orange (C). An acidified solution of (C) oxidises iodide to (D). Identify A, B, C and D.",
 "A = Na2CrO4 (sodium chromate)\nB = Na2Cr2O7 (sodium dichromate)\nC = K2Cr2O7 (potassium dichromate)\nD = I2 (iodine)",
 ["Na2CrO4/sodium chromate","Na2Cr2O7/sodium dichromate","K2Cr2O7/potassium dichromate","I2/iodine"],"Colours help: chromate is yellow, dichromate is orange.")
M(CR,'medium',"2023:56/5",[],
 "The dichromate ion has two tetrahedra that share one corner. What is true about its Cr–O bonds?",
 ["All the Cr–O bonds are equal in length","6 Cr–O bonds are equal in length","4 Cr–O bonds are equal in length","All the Cr–O bonds are different in length"],1,
 "Cr2O7^2- has one Cr–O–Cr bridge. The 6 terminal Cr–O bonds are equal (163 pm), and the 2 bridging bonds are longer (179 pm).\nKey idea: Separate the terminal oxygen atoms from the bridging one.",["In the chromate ion, CrO4^2-, all 4 bonds are equal."])
W(CR,'easy',1,"2024:56/4;2023:56/1",[],
 "Complete and balance the ionic equation:\nCr2O7^2- + 14H^+ + 6e^- → ?",
 "Cr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O",
 ["2Cr^3+/2 Cr^3+","7H2O/7 H2O"],"Cr goes from +6 to +3. Two Cr atoms take 3 electrons each, so 6 electrons.")
W(CR,'medium',1,"2025:56/1,56/2;2024:56/3;2023:56/3",
 ["Complete: Cr2O7^2- + 3Sn^2+ + 14H^+ → 2Cr^3+ + 3Sn^4+ + 7H2O (2025)"],
 "Complete and balance the ionic equation:\nCr2O7^2- + 14H^+ + 6Fe^2+ → ?",
 "Cr2O7^2- + 14H^+ + 6Fe^2+ → 2Cr^3+ + 6Fe^3+ + 7H2O",
 ["2Cr^3+/2 Cr^3+","6Fe^3+/6 Fe^3+","7H2O/7 H2O"],"Check the charge: +24 on both sides.")
W(CR,'medium',1,"2024:56/1;2023:VI",[],
 "Complete and balance the ionic equation:\nCr2O7^2- + 14H^+ + 6I^- → ?",
 "Cr2O7^2- + 14H^+ + 6I^- → 2Cr^3+ + 3I2 + 7H2O",
 ["2Cr^3+/2 Cr^3+","3I2/3 I2","7H2O/7 H2O"],"This reaction is used to estimate K2Cr2O7: the iodine set free is titrated.")
W(CR,'medium',1,"2025:56/2,56/S C;2023:56/5",[],
 "Complete and balance the ionic equation:\nCr2O7^2- + H2S + H^+ → ?",
 "Cr2O7^2- + 3H2S + 8H^+ → 2Cr^3+ + 3S + 7H2O",
 ["3H2S/3 H2S","8H^+/8 H^+","2Cr^3+/2 Cr^3+","3S/3 S","7H2O/7 H2O"],"H2S is oxidised to sulphur, and the 6 H atoms of 3H2S reduce the H^+ needed from 14 to 8.")
# ---- permanganate
W(CR,'medium',2,"2026:56/3,56/5,VI;2025:56/5,56/7,56/S C,VI,VI C;2024:56/2;2023:56/2,56/3,VI,VI C",
 ["MCQ: what forms when MnO2 is fused with KOH in air? K2MnO4. (2024)","How is potassium manganate prepared from pyrolusite ore? Step 1 only. (2025)","Complete: 2MnO2 + 4KOH + O2 → 2K2MnO4 + 2H2O (2026, 2023)","A black-brown solid (A) fused with KOH in air gives a dark green compound (B), which on electrolytic oxidation in alkaline medium gives a dark purple compound (C). A = MnO2, B = K2MnO4, C = KMnO4. (2026)","Pyrolusite + KOH in air gives dark green A, which gives purple B in acidic medium. A = K2MnO4, B = KMnO4. (2025)"],
 "How is potassium permanganate prepared from pyrolusite ore (MnO2)? Write the equations.",
 "Step 1: MnO2 is fused with KOH in the presence of air (or KNO3). Dark green potassium manganate is formed.\n2MnO2 + 4KOH + O2 → 2K2MnO4 + 2H2O\nStep 2: the manganate ion disproportionates in neutral or acidic solution and gives permanganate.\n3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O",
 ["KOH/4KOH/4 KOH","K2MnO4/2K2MnO4/potassium manganate/manganate/2 K2MnO4","2MnO4^-/KMnO4/permanganate/MnO4^-/2 MnO4^-"],"In industry, step 2 is electrolytic oxidation in alkaline solution: MnO4^2- → MnO4^- + e^-.")
W(CR,'medium',2,"2026:56/3;2025:56/6;2024:56/3;2023:56/5",
 ["What happens when an acidic solution of green K2MnO4 stands for some time? What is this type of reaction called? It gives purple MnO4^- and MnO2: disproportionation. (2026)"],
 "Complete the reaction and show that it is a disproportionation reaction:\n3MnO4^2- + 4H^+ → ?",
 "3MnO4^2- + 4H^+ → 2MnO4^- + MnO2 + 2H2O\nMn is +6 in MnO4^2-. It increases to +7 in MnO4^- (oxidation) and decreases to +4 in MnO2 (reduction). The same element is oxidised and reduced, so it is disproportionation.",
 ["2MnO4^-/MnO4^-/2 MnO4^-","MnO2","+7","+4"],"Out of every 3 manganate ions, 2 go up by one and 1 goes down by two.")
W(CR,'medium',2,"2026:56/1",[],
 "What happens when an acidic solution of potassium permanganate is allowed to stand for some time? Give the equation. What type of reaction is it?",
 "The purple permanganate slowly decomposes: brown MnO2 is formed and oxygen is given off.\n4MnO4^- + 4H^+ → 4MnO2 + 3O2 + 2H2O\nIt is a redox reaction: Mn is reduced from +7 to +4 and oxygen is oxidised from –2 to 0.",
 ["MnO2/4MnO2/4 MnO2","O2/3O2/oxygen/3 O2","redox/reduction"],"Light speeds up this reaction, so KMnO4 solution is kept in dark bottles.")
W(CR,'easy',1,"2026:56/2,56/4;2025:56/2,56/6;2024:56/1,56/3;2023:56/3,56/5",[],
 "What happens when KMnO4 is heated to 513 K? Write the equation.",
 "It decomposes to potassium manganate, manganese dioxide and oxygen:\n2KMnO4 → K2MnO4 + MnO2 + O2",
 ["K2MnO4/potassium manganate","MnO2/manganese dioxide","O2/oxygen"],"Heat is written over the arrow. Check: Mn goes from +7 to +6 and +4, and O goes from –2 to 0.")
W(CR,'medium',2,"2026:56/4;2025:56/7;2024:56/4",
 ["MCQ: the manganate ion is paramagnetic because it has one unpaired electron. (2026)"],
 "Out of KMnO4 and K2MnO4, which one is paramagnetic, and why?",
 "K2MnO4. In it Mn is +6 (3d^1), so there is one unpaired electron.\nIn KMnO4, Mn is +7 (3d^0); there is no unpaired electron, so it is diamagnetic.",
 ["K2MnO4/potassium manganate","one unpaired electron/one unpaired/3d^1"],"KMnO4 is still deep purple: its colour comes from charge transfer, not from d–d transition.")
W(CR,'medium',1,"2026:56/2,56/3;2025:56/5;2024:56/S C;2023:56/4,56/C C",
 ["KMnO4 is an oxidising agent in acidic medium. Write an ionic equation to support this. MnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O. (2024 Compartment)"],
 "How does acidified potassium permanganate react with Fe^2+ ions? Write the ionic equation.",
 "It oxidises Fe^2+ (green) to Fe^3+ (yellow):\nMnO4^- + 8H^+ + 5Fe^2+ → Mn^2+ + 5Fe^3+ + 4H2O",
 ["Mn^2+","5Fe^3+/Fe^3+/5 Fe^3+","4H2O/4 H2O"],"MnO4^- takes 5 electrons and each Fe^2+ gives one, so the ratio is 1 : 5.")
W(CR,'hard',2,"2026:56/1,56/3;2025:56/1,56/4,56/7;2024:56/2;2023:56/3,56/4",
 ["MCQ: to what does alkaline KMnO4 oxidise iodide? IO3^-. (2025, 2023)","Complete: 2MnO4^- + H2O + I^- → 2MnO2 + 2OH^- + IO3^- (2025, 2024)","Complete: 2MnO4^- + 10I^- + 16H^+ → 2Mn^2+ + 8H2O + 5I2 (2025)"],
 "Write the ionic equations for the reaction of permanganate ions with iodide ions (a) in acidic medium, (b) in neutral or faintly alkaline medium.",
 "(a) Acidic: iodine is formed.\n2MnO4^- + 10I^- + 16H^+ → 2Mn^2+ + 5I2 + 8H2O\n(b) Faintly alkaline: iodate is formed.\n2MnO4^- + I^- + H2O → 2MnO2 + IO3^- + 2OH^-",
 ["5I2/I2/iodine/5 I2","2Mn^2+/Mn^2+/2 Mn^2+","IO3^-/iodate","2MnO2/MnO2/2 MnO2"],"Mn^2+ forms in acid (5 electrons), MnO2 in alkaline medium (3 electrons).")
W(CR,'medium',1,"2026:56/5;2025:56/2;2024:56/3;2023:56/1",[],
 "Complete and balance the ionic equation for the reaction of permanganate with oxalate ions in acidic medium:\n2MnO4^- + 5C2O4^2- + 16H^+ → ?",
 "2MnO4^- + 5C2O4^2- + 16H^+ → 2Mn^2+ + 8H2O + 10CO2",
 ["2Mn^2+/2 Mn^2+","8H2O/8 H2O","10CO2/10 CO2"],"This reaction is carried out at 333 K; it is slow when cold.")
W(CR,'medium',1,"2025:56/1,56/7;2024:56/2,56/3",
 ["MCQ: to what does acidified KMnO4 oxidise sulphite, SO3^2-? Sulphate, SO4^2-. (2025, 2024)"],
 "Complete and balance the ionic equation:\n2MnO4^- + 5SO3^2- + 6H^+ → ?",
 "2MnO4^- + 5SO3^2- + 6H^+ → 2Mn^2+ + 5SO4^2- + 3H2O",
 ["2Mn^2+/2 Mn^2+","5SO4^2-/5 SO4^2-","3H2O/3 H2O"],"S goes from +4 to +6: 2 electrons each, so 5 sulphite ions give 10 electrons.")
W(CR,'medium',1,"2023:56/1",[],
 "Complete and balance the ionic equation:\n2MnO4^- + 5NO2^- + 6H^+ → ?",
 "2MnO4^- + 5NO2^- + 6H^+ → 2Mn^2+ + 5NO3^- + 3H2O",
 ["2Mn^2+/2 Mn^2+","5NO3^-/5 NO3^-","3H2O/3 H2O"],"Nitrite (+3) is oxidised to nitrate (+5).")
W(CR,'medium',1,"2026:56/2",[],
 "Complete and balance the ionic equation:\n2MnO4^- + 5S^2- + 16H^+ → ?",
 "2MnO4^- + 5S^2- + 16H^+ → 2Mn^2+ + 5S + 8H2O",
 ["2Mn^2+/2 Mn^2+","5S/5 S","8H2O/8 H2O"],"Sulphide is oxidised to sulphur, so the solution turns milky.")
W(CR,'hard',1,"2025:56/1,56/2",[],
 "Complete and balance the ionic equation for the reaction of permanganate with thiosulphate in faintly alkaline medium:\n8MnO4^- + 3S2O3^2- + H2O → ?",
 "8MnO4^- + 3S2O3^2- + H2O → 8MnO2 + 6SO4^2- + 2OH^-",
 ["8MnO2/8 MnO2","6SO4^2-/6 SO4^2-","2OH^-/2 OH^-"],"No acid in the equation → MnO2 forms, not Mn^2+.")
W(CR,'easy',1,"2024:56/5;2023:56/1",
 ["Why is HCl not used to acidify KMnO4 solution? The same reason. (2023)"],
 "Why are permanganate titrations not carried out in the presence of hydrochloric acid?",
 "KMnO4 is a strong oxidising agent and oxidises HCl to chlorine (Cl2). Some KMnO4 is used up in this reaction, so the titration result is wrong.",
 ["oxidises HCl/oxidised/oxidises/oxidizes/oxidized/oxidise","chlorine/Cl2"],"Dilute H2SO4 is used, because KMnO4 does not oxidise it.")
# ---- lanthanoids, actinoids
W(LA,'easy',3,"2026:56/5,VI,VI C;2025:56/2,56/5,56/7,VI,VI C;2024:56/2,56/3,56/4,VI;2023:56/1,VI C;2022:56/1,56/3,56/5,56/6 C",
 ["What causes the contraction in size of lanthanoids? The poor shielding effect of 4f-electrons. (2024)","MCQ: lanthanoid contraction is due to an increase in effective nuclear charge. (2023)"],
 "What is lanthanoid contraction? What is its cause? Write two consequences.",
 "It is the steady decrease in the atomic and ionic radii of the lanthanoids as the atomic number increases (La to Lu).\nCause: 4f-electrons shield one another poorly from the nucleus, so the effective nuclear charge increases.\nConsequences (any two):\n(1) The 4d and 5d elements of a group have almost the same radii, e.g. Zr and Hf.\n(2) Lanthanoids are difficult to separate from one another.\n(3) The hydroxides M(OH)3 become less basic from La to Lu.",
 ["decrease in atomic and ionic radii/decrease in atomic radii/decrease in size/radii","poor shielding/shield one another poorly/shielding/shield/poorly","4d and 5d/Zr and Hf/same radii/similar radii","difficult to separate/separation/separate/less basic"],"Asked almost every year. Learn the definition and two consequences by heart.")
W(LA,'easy',1,"2026:56/3,56/7 C;2025:56/4,56/5;2024:56/1,56/3,56/5;2023:56/4;2022:56/1,56/2,56/5,VI",
 ["Assertion–Reason: separation of Zr and Hf is difficult; they have almost the same radii because of lanthanoid contraction. Both true, and R explains A. (2026, 2024)","Assertion–Reason: Zr and Hf have almost identical radii; they show similar properties. Both true, but R does not explain A. (2023)","Assertion–Reason: separation of Zr and Hf is difficult because they lie in the same group. A is true, but the correct reason is lanthanoid contraction. (2026)","Assertion–Reason: separation of Zr and Hf is difficult; Zr and Hf are radioactive. A is true, R is false. (2024)","Why do the 4d and 5d series resemble each other more than they resemble the 3d series? The same reason. (2026, 2022)","How does lanthanoid contraction affect the radii of the second and third transition series? They become almost the same. (2024)"],
 "Zr and Hf have almost the same atomic radii and similar properties. Why?",
 "It is because of lanthanoid contraction. Between Zr and Hf the 4f-orbitals get filled. The 4f-electrons shield poorly, so the size decreases and this cancels the increase in size expected from the 4d to the 5d series.",
 ["lanthanoid contraction","4f/shield poorly/poor shielding"],"Radii: Zr 160 pm, Hf 159 pm.")
W(LA,'easy',1,"2026:56/2;2025:56/S C;2022:56/1",[],
 "Why is it difficult to separate lanthanoid elements from one another?",
 "Because of lanthanoid contraction, the size changes very little from one lanthanoid to the next. Their ions have nearly the same radii and the same charge (+3), so their chemical properties are very similar.",
 ["lanthanoid contraction/similar size/same radii/nearly the same","similar chemical properties/similar properties/similar"],"They are separated by ion-exchange methods, which use the tiny size difference.")
M(LA,'easy',"2025:VI C;2024:VI;2023:56/1,56/C C;2022:56/6 C",[],
 "Which oxidation state is the most common and stable for all lanthanoids?",
 ["+2","+4","+3","+6"],2,
 "All lanthanoids show +3. A few also show +2 (Eu, Yb) or +4 (Ce, Tb), but they tend to go back to +3.\nKey idea: One state is shared by every member from La to Lu.")
W(LA,'easy',1,"2026:56/1,56/4,VI C;2023:56/1,56/4",
 ["MCQ: the most common oxidation states of cerium are +3 and +4. (2026 Compartment)"],
 "Name a member of the lanthanoid series which shows (a) the +4 oxidation state, (b) the +2 oxidation state.",
 "(a) Cerium, Ce (terbium, Tb, is also correct)\n(b) Europium, Eu (ytterbium, Yb, is also correct)",
 ["cerium/Ce/terbium/Tb/praseodymium/Pr","europium/Eu/ytterbium/Yb/samarium/Sm"],"Ce^4+ is 4f^0, Tb^4+ and Eu^2+ are 4f^7, and Yb^2+ is 4f^14: empty, half-filled or full.")
W(LA,'medium',1,"2026:56/5;2025:56/5;2024:VI C;2023:56/2",[],
 "Why is Ce^4+ a strong oxidising agent in aqueous solution?",
 "+3 is the most common and stable oxidation state of the lanthanoids. Ce^4+ gains one electron easily and is reduced to Ce^3+, so it oxidises other substances.",
 ["+3/Ce^3+","gains one electron/reduced/gains an electron/reverts/gains electron/gaining/gain/accepts/accepting"],"E°(Ce^4+/Ce^3+) is +1.74 V.")
W(LA,'medium',1,"2024:56/5",[],
 "Ce(III) can be oxidised to Ce(IV). Give the reason in terms of electronic configuration.",
 "Ce^3+ is [Xe] 4f^1. It loses its one 4f electron and becomes Ce^4+, which has the stable noble gas configuration 4f^0 ([Xe]).",
 ["4f^0/noble gas/f^0/xenon/Xe/inert gas"],"In water the +3 state is still preferred, so Ce^4+ is a strong oxidising agent. Read which way the question is asked.")
W(LA,'medium',1,"2023:56/5;2022:56/1",[],
 "Why is Eu^2+ a strong reducing agent?",
 "+3 is the most common and stable oxidation state of the lanthanoids. Eu^2+ loses one electron easily to form Eu^3+, so it reduces other substances.",
 ["+3/Eu^3+","loses one electron/oxidised/loses an electron/oxidized/loses electron/losing/lose/donates"],"Eu^2+ is [Xe] 4f^7. The 2023 paper printed 4f^7 6s^2, which is the europium atom, so the board gave full marks to all who attempted it.")
W(LA,'easy',1,"2025:56/6;2023:56/3",[],
 "What is misch metal? Give one use.",
 "Misch metal is an alloy of lanthanoid metals (about 95%) with iron (about 5%) and traces of S, C, Ca and Al.\nUse: it is used in a magnesium-based alloy to make bullets, shells and lighter flints.",
 ["alloy of lanthanoid/lanthanoid metals/lanthanoid/lanthanoids","iron/Fe","bullets / shells / lighter flints/bullets/shells/flints/flint"],"The main metal in it is a lanthanoid, not iron.")
M(LA,'medium',"2025:56/4",
 ["Choose the correct statement: Zr and Hf have almost identical atomic radii. (Wrong ones: ionic radius increases from La^3+ to Lu^3+; lanthanoids are radioactive.) (2025)"],
 "Which statement is incorrect?",
 ["Lanthanoids are radioactive in nature","Lanthanum is actually an element of the transition series","Zr and Hf have almost the same radii because of lanthanoid contraction","The ionic radius decreases from La^3+ to Lu^3+"],0,
 "Lanthanoids are not radioactive, except promethium. It is the actinoids that are radioactive. The other three statements are correct.\nKey idea: Compare the nuclei of the 4f and 5f elements.")
W(LA,'easy',1,"2024:56/1",[],
 "Write the general electronic configuration of the f-block elements.",
 "(n–2)f¹⁻¹⁴ (n–1)d⁰⁻¹ ns²",
 ["(n–2)f¹⁻¹⁴/f¹⁻¹⁴/f1-14","(n–1)d⁰⁻¹/d⁰⁻¹/d0-1","ns²"],"For lanthanoids n = 6, for actinoids n = 7. Thorium (6d^2 7s^2) is an exception.")
W(LA,'medium',1,"2026:56/2;2025:56/4,56/5,56/6,VI C;2024:56/2,56/S C;2023:VI C",
 ["Assertion–Reason: actinoid contraction is greater from element to element; actinoids show a wide range of oxidation states. Both true, but R does not explain A. (2025)"],
 "Why is actinoid contraction greater from element to element than lanthanoid contraction?",
 "5f-electrons shield the nuclear charge more poorly than 4f-electrons do. So the effective nuclear charge increases more from one actinoid to the next, and the size decreases more.",
 ["5f/5f-electrons","poor shielding/more poorly/poorly/shielding/shield"],"5f-orbitals spread out further from the nucleus than 4f-orbitals, so they shield less.")
W(LA,'easy',1,"2026:56/1,56/5,VI;2025:56/6,56/7,56/S C;2023:56/2,56/5,VI C",
 ["MCQ or assertion–reason with this reason: comparable energies of 5f, 6d and 7s orbitals. Both true, and R explains A. (2026, 2025)","Assertion–Reason: actinoids show a wide range of oxidation states; actinoids are radioactive. Both true, but R does not explain A. (2026, 2025)"],
 "Why do actinoids show a wide range of oxidation states?",
 "The 5f, 6d and 7s orbitals have comparable energies, so electrons from all three can take part in bonding.",
 ["5f, 6d and 7s/5f 6d 7s/5f","comparable energies/similar energies/comparable/similar/nearly the same"],"In lanthanoids the 4f electrons are deep inside, so they mostly show only +3.")
W(LA,'easy',2,"2026:56/2,56/4;2023:56/5,56/C C",[],
 "Why is the chemistry of actinoids more complicated than that of lanthanoids?",
 "(1) Actinoids show a wide range of oxidation states.\n(2) They are radioactive, and some have very short half-lives, so they are difficult to study.",
 ["oxidation states","radioactive"],"Give both points; the board's answer has both.")
W(LA,'medium',1,"2026:56/1;2025:56/7",
 ["Assertion–Reason: actinoids show irregularities in configuration; it is due to the varying stabilities of f^0, f^7 and f^14. Both true, and R explains A. (2026, 2025)","Assertion–Reason with the reason 'actinoids are radioactive' (2025) or '5f, 6d and 7s orbitals have comparable energies' (2026). Both true, but the board's key says R does not explain A."],
 "Why do actinoids show irregularities in their electronic configurations?",
 "The irregularities are related to the extra stability of the f^0, f^7 and f^14 occupancies of the 5f orbitals.",
 ["f^0, f^7 and f^14/f^0/f^7"],"Example: Am is [Rn] 5f^7 7s^2 and Cm is [Rn] 5f^7 6d^1 7s^2.")
W(LA,'easy',2,"2026:VI C;2024:VI C;2023:56/2",
 ["Write one similarity between lanthanoids and actinoids. Both show the +3 state, or both show a contraction in size. (2024, 2023)"],
 "Write two differences and one similarity between the chemistry of lanthanoids and actinoids.",
 "Differences (any two):\n(1) Lanthanoids mostly show +3, with +2 or +4 in a few cases. Actinoids show +3 and also +4, +5, +6 and +7.\n(2) Lanthanoids are not radioactive (except Pm). All actinoids are radioactive.\n(3) Actinoid oxides and hydroxides are more basic.\nSimilarity: both show the +3 oxidation state, and both show a contraction in atomic size.",
 ["radioactive / oxidation states/radioactive/oxidation states/+7","+3/contraction"],"Write differences in pairs: one line for lanthanoids, one for actinoids.")
P=S.build()
