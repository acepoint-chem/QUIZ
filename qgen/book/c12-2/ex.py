import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-2','exemplar')
GC,NE,GK,CO,KL,EL,BA,CR=range(8)

# ---------- MCQ-I ----------
b.M('1',GC,'medium','You want the emf of a cell to be equal to the standard electrode potential of copper, E°(Cu^2+/Cu). Which cell should you set up?',
 ['Pt(s) | H2(g, 0.1 bar) | H^+(aq, 1 M) || Cu^2+(aq, 1 M) | Cu','Pt(s) | H2(g, 1 bar) | H^+(aq, 1 M) || Cu^2+(aq, 2 M) | Cu','Pt(s) | H2(g, 1 bar) | H^+(aq, 0.1 M) || Cu^2+(aq, 1 M) | Cu','Pt(s) | H2(g, 1 bar) | H^+(aq, 1 M) || Cu^2+(aq, 1 M) | Cu'],3,
 'The left electrode must be a standard hydrogen electrode (SHE): H2 at 1 bar and H^+ at 1 M. Its potential is taken as 0 V.\nThe copper half-cell must also be in its standard state: Cu^2+ at 1 M.\nOnly then is E_cell = E°(Cu^2+/Cu) – 0 = E°(Cu^2+/Cu).',
 ['H2 is at 0.1 bar, so the left electrode is not an SHE and its potential is not 0 V. Tip: SHE needs 1 bar H2 and 1 M H^+.','Cu^2+ is 2 M, so the copper electrode is not in its standard state. Tip: standard means 1 M for every ion.','H^+ is 0.1 M, so the left electrode is not an SHE. Tip: check all three values: gas pressure and both ion concentrations.'])
b.M('2',NE,'medium','The potential E of a magnesium electrode at 298 K follows the Nernst equation:\nE = E° – (0.059/2) log (1/[Mg^2+])\nHere E° is the standard electrode potential of Mg^2+/Mg. Which graph in the picture shows how E changes with log [Mg^2+]?',
 ['Graph P','Graph Q','Graph R','Graph S'],1,
 'log (1/x) = –log x, so the equation becomes E = E° + (0.059/2) log [Mg^2+].\nCompare it with y = c + mx. The slope m = 0.059/2 = +0.0295 V, so the line goes up.\nThe intercept c = E°, so the line starts at E° on the vertical axis.\nGraph Q has both features.',
 ['The slope is right, but this line does not meet the axis at E°. Tip: when log [Mg^2+] = 0, E must be E°.','E changes linearly with log [Mg^2+], so there is no curve. Tip: a curve appears when you plot E against [Mg^2+] itself.','The minus sign in the equation belongs to log (1/[Mg^2+]). Tip: turn the fraction over first; the sign then becomes plus.'],fixed=True,img='c12-2-E02')
b.M('3',GK,'easy','An intensive property does not depend on the amount of substance; an extensive property does. Which statement about E_cell and Δ_rG of a cell reaction is right?',
 ['E_cell is intensive and Δ_rG is extensive.','Both E_cell and Δ_rG are extensive.','Both E_cell and Δ_rG are intensive.','E_cell is extensive and Δ_rG is intensive.'],0,
 'E_cell is a potential difference. It stays the same when the cell equation is multiplied by 2.\nΔ_rG = –nFE_cell contains n, the moles of electrons. If the equation is doubled, n and Δ_rG are doubled too.\nSo E_cell is intensive and Δ_rG is extensive.',
 ['A big cell and a small cell of the same type give the same voltage. Tip: E_cell is never multiplied when you balance electrons.','Δ_rG depends on n, so it changes with the amount that reacts. Tip: look for n in Δ_rG = –nFE_cell.','The two are interchanged here. Tip: voltage is like temperature (intensive); energy is extensive.'])
b.M('4',GC,'easy','No current is being drawn from a galvanic cell. What name is given to the difference between the potentials of its two electrodes in this condition?',
 ['Cell potential','Potential difference','Cell emf','Cell voltage'],2,
 'The word emf (electromotive force) is kept for the special case when no current flows. It is the greatest potential difference that the cell can give.\nWhen current flows, the measured potential difference is less than the emf.',
 ['This is a general term, used even when the cell gives current. Tip: "no current" is the key phrase for emf.','This is true for any two points of a circuit, with or without current. Tip: choose the most exact name.','This is an everyday word for the potential difference while the cell is in use. Tip: emf = no current.'])
b.M('5',GC,'medium','A platinum rod is used as an inert electrode in one half-cell of a galvanic cell. Which statement about it is wrong?',
 ['Its metal takes no part in the cell reaction.','Its surface is a place for either oxidation or reduction to happen.','Its surface lets electrons pass in or out.','The full redox reaction, oxidation as well as reduction, takes place on its surface.'],3,
 'An inert electrode such as Pt is not used up. It only gives a surface and carries electrons.\nIn a galvanic cell, oxidation happens at the anode and reduction at the cathode. So one electrode supports only one half-reaction, never the complete redox reaction.',
 ['This is true; it is the meaning of the word inert. Tip: the question asks for the wrong statement.','This is true: one half-reaction happens on it. Tip: "either … or" makes this statement correct.','This is true: Pt is a metal and conducts electrons. Tip: inert means it does not react; it still conducts.'])
b.M('6',GC,'easy','E_cell is the potential of a galvanic cell and E_ext is an opposite external potential applied to it. When does the cell start to work as an electrolytic cell?',
 ['When E_ext is greater than E_cell','When E_cell is zero','When E_cell is greater than E_ext','When E_cell is equal to E_ext'],0,
 'E_ext < E_cell: the cell still works as a galvanic cell.\nE_ext = E_cell: no current flows and no reaction takes place.\nE_ext > E_cell: current flows in the opposite direction and the reaction is reversed. The outside source now drives the reaction, so it is an electrolytic cell.',
 ['A cell with E_cell = 0 is dead, at equilibrium. Tip: an electrolytic cell needs a bigger outside voltage.','The cell can still push its own current, so it stays galvanic. Tip: the larger potential decides the direction.','The two potentials balance and the current is zero. Tip: equal means stop, greater means reverse.'])
b.M('7',CO,'easy','Which statement about the conductivity of electrolyte solutions is wrong?',
 ['It is affected by how big the ions are.','It is affected by the viscosity of the solution.','Solvation of the ions has no effect on it.','It becomes larger when the solution is heated.'],2,
 'Conductivity depends on how easily ions move. Solvation means that solvent molecules surround an ion. A strongly solvated ion is bulkier and moves more slowly, so conductivity does depend on solvation.\nIon size, viscosity and temperature also affect the movement of ions, so the other statements are true.',
 ['This is true: ions of different sizes move at different speeds. Tip: the question asks for the wrong statement.','This is true: ions move slowly in a thick (viscous) liquid. Tip: anything that slows the ions lowers conductivity.','This is true: ions move faster in a hot solution. Tip: metals are the opposite; their conductivity falls on heating.'])
D='\nStandard electrode potentials:\nMnO4^-/Mn^2+: +1.51 V\nCl2/Cl^-: +1.36 V\nCr2O7^2-/Cr^3+: +1.33 V\nCr^3+/Cr: –0.74 V'
b.M('8',GC,'easy','Which of these species is the best reducing agent?'+D,
 ['Cl^-','Cr^3+','Mn^2+','Cr'],3,
 'A reducing agent gives electrons. It is the reduced form (right side) of a couple. The lower the E° of the couple, the more easily this form loses electrons.\nCr^3+/Cr has the lowest E° (–0.74 V), so Cr is the strongest reducing agent.',
 ['Its couple has a high E° of +1.36 V, so Cl^- holds its electrons well. Tip: look for the lowest E°.','As a reducing agent it belongs to the +1.33 V couple, so it loses electrons with difficulty. Tip: find the couple in which the species is on the right.','Its couple has the highest E°, +1.51 V, so it is the weakest reducing agent here. Tip: high E° = strong oxidising agent on the left side.'])
b.M('9',GC,'easy','Which of these species is the best oxidising agent?'+D,
 ['Cl^-','MnO4^-','Mn^2+','Cr^3+'],1,
 'An oxidising agent takes electrons. It is the oxidised form (left side) of a couple. The higher the E°, the stronger it is.\nMnO4^-/Mn^2+ has the highest E° (+1.51 V), so MnO4^- is the strongest oxidising agent.',
 ['Cl^- is the reduced form; Cl2 is the oxidising agent of this couple. Tip: an oxidising agent must be able to gain electrons.','Mn^2+ is what MnO4^- becomes after gaining electrons. Tip: take the left side of the couple with the highest E°.','As an oxidising agent it belongs to the –0.74 V couple, so it is very weak. Tip: low E° = weak oxidising agent.'])
b.M('10',GC,'medium','In which sequence does the reducing power increase from left to right?'+D,
 ['Cr^3+ < Cl^- < Mn^2+ < Cr','Mn^2+ < Cr^3+ < Cl^- < Cr','Mn^2+ < Cl^- < Cr^3+ < Cr','Cr^3+ < Cl^- < Cr2O7^2- < MnO4^-'],2,
 'Reducing agents are the reduced forms: Mn^2+ (+1.51 V), Cl^- (+1.36 V), Cr^3+ (+1.33 V) and Cr (–0.74 V).\nReducing power rises as E° falls. So the order is Mn^2+ < Cl^- < Cr^3+ < Cr.',
 ['Mn^2+ has the highest E°, so it must come first, not third. Tip: write the E° under each species before you order them.','Cl^- (1.36 V) and Cr^3+ (1.33 V) are interchanged. Tip: the values are close, so read the second decimal place.','Cr2O7^2- and MnO4^- are oxidising agents; they do not act as reducing agents here. Tip: use only the right side of each couple.'])
b.M('11',GC,'medium','In each couple, the right-hand species is the reduced form. Which reduced ion is the most stable, that is, the hardest to oxidise back?'+D,
 ['Mn^2+','Cl^-','Cr^3+','Cr'],0,
 'A high E° means that the oxidised form changes easily to the reduced form, and the reduced form is stable.\nMnO4^-/Mn^2+ has the highest E° (+1.51 V), so Mn^2+ is the most stable reduced form.',
 ['Its couple is at +1.36 V, lower than +1.51 V. Tip: the reduced form of the couple with the highest E° is the most stable.','As a reduced form it belongs to the +1.33 V couple, so it is oxidised more easily than Mn^2+. Tip: compare the E° values.','Cr is a metal, not an ion, and it is oxidised very easily (–0.74 V). Tip: low E° = unstable reduced form.'])
b.M('12',GC,'medium','In each couple, the left-hand species is the oxidised form. Which oxidised species is the most stable, that is, the hardest to reduce?'+D,
 ['MnO4^-','Cr2O7^2-','Mn^2+','Cr^3+'],3,
 'A low E° means that the oxidised form does not gain electrons easily, so it is stable.\nCr^3+/Cr has the lowest E° (–0.74 V). So Cr^3+ is the most stable oxidised species.',
 ['It has the highest E° (+1.51 V), so it is reduced most easily. Tip: a strong oxidising agent is an unstable oxidised form.','Its E° is +1.33 V, so it gains electrons readily. Tip: the most stable oxidised form has the lowest E°.','In this data Mn^2+ is a reduced form, not an oxidised form. Tip: look at the left side of each couple.'])
b.M('13',EL,'easy','How much charge must be passed to get 1 mol of aluminium metal from Al2O3? (1 F = charge on 1 mol of electrons)',
 ['1 F','3 F','2 F','6 F'],1,
 'In Al2O3 aluminium is present as Al^3+.\nAl^3+ + 3e^- → Al\n1 mol of Al needs 3 mol of electrons, so the charge is 3 F.',
 ['This is enough only for an ion with a single charge, such as Na^+. Tip: write the half-reaction first.','2 F is for ions such as Mg^2+ or Cu^2+. Tip: moles of electrons = charge on the ion.','6 F gives 2 mol of Al, all the Al in 1 mol of Al2O3. Tip: read whether the question asks for 1 mol of metal or of oxide.'])
b.M('14',CO,'easy','Which statement is true for the cell constant of a given conductivity cell?',
 ['It is different for different electrolytes.','It changes when the electrolyte is diluted.','It has a fixed value for that cell.','It changes when the electrolyte is heated.'],2,
 'Cell constant G* = l/A, where l is the distance between the electrodes and A is their area.\nBoth are fixed when the cell is made. So G* does not depend on the solution kept in it.',
 ['Changing the electrolyte changes R and κ, but not l and A. Tip: G* = l/A has nothing about the solution in it.','Dilution changes κ and R together, while G* = κ × R stays the same. Tip: a fixed cell has a fixed constant.','Heating changes the conductivity of the solution, not the shape of the cell. Tip: this is why G* is found once, using KCl solution.'])
b.M('15',BA,'hard','A lead storage battery is being charged. Name its plates by the job they do during DISCHARGE: the Pb plate is the anode and the PbO2 plate is the cathode. What happens during charging?',
 ['PbSO4 on the anode plate is reduced to Pb.','PbSO4 on the cathode plate is reduced to Pb.','PbSO4 on the cathode plate is oxidised to Pb.','PbSO4 on the anode plate is oxidised to PbO2.'],0,
 'During discharge both plates get covered with PbSO4. Charging reverses both reactions.\nAnode plate: PbSO4 + 2e^- → Pb + SO4^2- (reduction)\nCathode plate: PbSO4 + 2H2O → PbO2 + SO4^2- + 4H^+ + 2e^- (oxidation)\nSo PbSO4 on the anode plate goes back to Pb.',
 ['The cathode plate was PbO2, so it must go back to PbO2. Tip: charging brings each plate back to its starting material.','PbSO4 to Pb is a gain of electrons (+2 to 0), so it cannot be called oxidation. Tip: check the oxidation number of Pb.','PbO2 forms on the other plate; the anode plate was Pb at the start. Tip: write the discharge reaction and reverse it.'],time=90)
b.M('16',KL,'medium','NH4OH is a weak base, so its limiting molar conductivity Λ°_m cannot be read from a graph. Which expression gives Λ°_m(NH4OH)?',
 ['Λ°_m(NH4OH) + Λ°_m(NH4Cl) – Λ°_m(HCl)','Λ°_m(NH4Cl) + Λ°_m(NaCl) – Λ°_m(NaOH)','Λ°_m(NaOH) + Λ°_m(NaCl) – Λ°_m(NH4Cl)','Λ°_m(NH4Cl) + Λ°_m(NaOH) – Λ°_m(NaCl)'],3,
 'By Kohlrausch’s law, Λ°_m is the sum of the values of the separate ions. We need NH4^+ and OH^-.\nNH4Cl gives NH4^+ + Cl^-; NaOH gives Na^+ + OH^-.\nAdd them and subtract NaCl (Na^+ + Cl^-). The ions left are NH4^+ and OH^-.',
 ['This uses the unknown value itself on the right side, and the ions do not cancel. Tip: use only strong electrolytes.','This leaves NH4^+ + 2Cl^- – OH^-, which is not NH4OH. Tip: cancel the ions on paper.','This leaves 2Na^+ + OH^- – NH4^+. Tip: the salt with the two unwanted ions is the one to subtract.'],time=90)
b.M('17',EL,'medium','A concentrated aqueous solution of NaCl is electrolysed with inert electrodes. Which half-reaction really takes place at the anode? (E° is the standard reduction potential of each couple.)',
 ['Na^+(aq) + e^- → Na(s); E° = –2.71 V','2H2O(l) → O2(g) + 4H^+(aq) + 4e^-; E° = 1.23 V','Cl^-(aq) → ½Cl2(g) + e^-; E° = 1.36 V','H^+(aq) + e^- → ½H2(g); E° = 0.00 V'],2,
 'Oxidation happens at the anode, so the choice is between Cl^- and H2O.\nFrom E° alone water should be oxidised first (1.23 V is less than 1.36 V). But forming O2 needs a large extra voltage, called overpotential.\nSo Cl^- is oxidised and Cl2 gas comes out at the anode. (Some answer keys print the water reaction; the correct product is Cl2.)',
 ['This is reduction, so it can never happen at an anode. Tip: anode = oxidation, electrons on the right side.','E° favours it, but the overpotential of O2 makes it slower and harder. Tip: for aqueous NaCl, remember Cl2 at the anode.','This is reduction; H2 forms at the cathode. Tip: first cross out every half-reaction with e^- on the left.'],time=90)

# ---------- MCQ-II ----------
b.MU('18',GC,'medium','E° of the Cu^2+/Cu couple is positive (+0.34 V). What does this tell us? (More than one may be correct)',
 ['Compared with H^+/H2, this couple is the stronger reducing agent.','Compared with H^+/H2, this couple is the stronger oxidising agent.','Copper metal pushes H2 out of dilute acids.','Copper metal cannot push H2 out of dilute acids.'],[1,3],
 'E° of H^+/H2 is 0 V. A positive E° means Cu^2+ gains electrons more easily than H^+ does. So Cu^2+/Cu is the stronger oxidising couple.\nFor the same reason, Cu metal cannot give its electrons to H^+. Copper does not release H2 from acids.',
 ['Positive E° means easy reduction, so the couple oxidises others.','Only metals with negative E° (Zn, Fe, Mg) release H2 from dilute acids.'])
b.MU('19',EL,'hard','Use these standard reduction potentials to judge the electrolysis of sulphuric acid with inert electrodes.\nH^+(aq) + e^- → ½H2(g); E° = 0.00 V\nO2(g) + 4H^+(aq) + 4e^- → 2H2O(l); E° = 1.23 V\nS2O8^2-(aq) + 2e^- → 2SO4^2-(aq); E° = 1.96 V\nWhich statements are correct? (More than one may be correct)',
 ['H^+ ions are reduced at the cathode when the acid is dilute.','Water is oxidised at the anode when the acid is concentrated.','Water is oxidised at the anode when the acid is dilute.','SO4^2- ions are oxidised to S2O8^2- at the anode when the acid is dilute.'],[0,2],
 'Cathode: H^+ is reduced, 2H^+ + 2e^- → H2.\nAnode, dilute acid: the species with the lower E° is oxidised first. Water (1.23 V) is oxidised before SO4^2- (1.96 V), so O2 forms.\nAnode, concentrated acid: there is little water and a lot of sulphate, so SO4^2- is oxidised to S2O8^2- (peroxodisulphate).',
 ['At the anode, the couple with the lower reduction potential is oxidised first.','Concentration can change the product: dilute acid gives O2, concentrated acid gives S2O8^2-.'],time=120)
b.MU('20',GK,'medium','For the Daniell cell, E°_cell = 1.1 V and n = 2. Which relations are correct when the cell reaction has reached equilibrium? (298 K; K_c is the equilibrium constant. More than one may be correct)',
 ['K_c = 1.1','(2.303RT/2F) log K_c = 1.1','log K_c = 1.1','log K_c = 2.2/0.059'],[1,3],
 'At equilibrium E_cell = 0 and Q = K_c. The Nernst equation becomes E°_cell = (2.303RT/nF) log K_c.\nWith n = 2: 1.1 = (2.303RT/2F) log K_c.\nAt 298 K, 2.303RT/F = 0.059 V. So log K_c = (2 × 1.1)/0.059 = 2.2/0.059 = 37.3.',
 ['E°_cell is not equal to K_c or to log K_c; the factor 2.303RT/nF is needed.','Do not forget n = 2 for Zn + Cu^2+ → Zn^2+ + Cu.'],time=120)
b.MU('21',CO,'easy','On which of these does the conductivity of an electrolyte solution depend? (More than one may be correct)',
 ['Which electrolyte is dissolved','How concentrated the solution is','The power of the AC source used','The gap between the two electrodes'],[0,1],
 'Conductivity κ is a property of the solution. It depends on the ions present (their number, charge and size) and on their concentration.\nThe AC source and the gap between the electrodes belong to the measurement. They change the current or the resistance, not κ.',
 ['Resistance R depends on the gap between the electrodes, but κ = G*/R does not.','κ is the conductance of a unit cube of the solution, so the size of the cell does not matter.'])
b.MU('22',KL,'hard','Which expressions are equal to the limiting molar conductivity of water, Λ°_m(H2O)? (More than one may be correct)',
 ['Λ°_m(HCl) + Λ°_m(NaOH) – Λ°_m(NaCl)','Λ°_m(HNO3) + Λ°_m(NaNO3) – Λ°_m(NaOH)','Λ°_m(HNO3) + Λ°_m(NaOH) – Λ°_m(NaNO3)','Λ°_m(NH4OH) + Λ°_m(HCl) – Λ°_m(NH4Cl)'],[0,2,3],
 'Water gives H^+ and OH^-, so only these two ions must be left.\nHCl + NaOH – NaCl: H^+ + OH^- are left. Correct.\nHNO3 + NaOH – NaNO3: H^+ + OH^- are left. Correct.\nNH4OH + HCl – NH4Cl: H^+ + OH^- are left. Correct.\nHNO3 + NaNO3 – NaOH: H^+ + 2NO3^- – OH^- is left. Wrong.\n(Some answer keys leave out the HNO3 and NaOH combination, but it is also correct.)',
 ['Test each expression separately; do not stop after two correct ones.','The rule acid + base – salt always works for water.'],time=120)
b.MU('23',EL,'medium','CuSO4 solution in water is electrolysed between two platinum electrodes. What is seen? (More than one may be correct)',
 ['Copper metal forms on the cathode.','Copper metal forms on the anode.','O2 gas comes out at the anode.','Copper goes into solution from the anode.'],[0,2],
 'Cathode: Cu^2+ + 2e^- → Cu, so copper is deposited.\nAnode: Pt does not react and SO4^2- is hard to oxidise. So water is oxidised: 2H2O → O2 + 4H^+ + 4e^-. O2 gas is released.',
 ['There is no copper in a platinum anode, so no copper can dissolve from it.','Metal ions are positive; they go to the cathode, not to the anode.'])
b.MU('24',EL,'medium','CuSO4 solution in water is electrolysed between two copper electrodes. What is seen? (More than one may be correct)',
 ['O2 gas comes out at the anode.','Copper metal forms on the cathode.','Copper metal forms on the anode.','Copper goes into solution from the anode.'],[1,3],
 'Cathode: Cu^2+ + 2e^- → Cu, so copper is deposited.\nAnode: the copper metal itself is oxidised more easily than water. Cu → Cu^2+ + 2e^-, so the anode dissolves.\nThis is how impure copper is refined.',
 ['A copper anode is an active electrode; it takes part in the reaction.','O2 forms only if the anode is inert, such as Pt.'])
b.MU('25',CO,'easy','Which expressions give the conductivity κ of a solution? (R = resistance, l = distance between the electrodes, A = area of each electrode, G* = cell constant, Λ_m = molar conductivity. More than one may be correct)',
 ['(1/R) × (l/A)','Λ_m','G*/R','l/A'],[0,2],
 'R = ρ(l/A), where ρ is the resistivity, and κ = 1/ρ.\nSo κ = (1/R) × (l/A).\nSince l/A = G*, κ = G*/R as well.',
 ['l/A alone is the cell constant G*.','Λ_m is κ divided by the concentration, so it is a different quantity.'],time=60)
b.MU('26',CO,'easy','Which factors change the molar conductivity of an ionic solution? (More than one may be correct)',
 ['The temperature','The distance between the electrodes','The surface area of the electrodes','The concentration of the electrolyte'],[0,3],
 'Λ_m = κ/c. It depends on how fast the ions move and on how many ions 1 mol of electrolyte gives.\nHeating makes ions move faster. Dilution lowers the attraction between ions, and gives more ions if the electrolyte is weak.\nElectrode distance and area change only the cell constant.',
 ['l and A change the measured resistance, but they cancel out when κ is calculated.'],time=60)
b.MU('27',GC,'easy','Look at this cell: Mg | Mg^2+ || Cu^2+ | Cu. Which statements are correct? (More than one may be correct)',
 ['Magnesium works as the cathode.','Copper works as the cathode.','Cu metal is the oxidising agent.','The overall reaction is Mg + Cu^2+ → Mg^2+ + Cu.'],[1,3],
 'In a cell representation the anode is on the left and the cathode is on the right. So Mg is the anode and Cu is the cathode.\nAnode: Mg → Mg^2+ + 2e^-\nCathode: Cu^2+ + 2e^- → Cu\nAdding them gives Mg + Cu^2+ → Mg^2+ + Cu. The oxidising agent is the Cu^2+ ion, because it takes the electrons.',
 ['The oxidising agent is Cu^2+, not Cu metal.','Left = anode (oxidation), right = cathode (reduction).'],time=60)

# ---------- Short answer ----------
b.W('28',GC,'easy',2,'Is it possible to find the absolute potential of one single electrode? Give a reason.',
 'No, it is not possible.\nA half-cell cannot work alone. Oxidation can take place only if reduction takes place at the same time in another half-cell.\nA voltmeter also needs two electrodes, so it always reads the difference between two electrode potentials.\nSo we measure the potential of an electrode relative to a reference, the standard hydrogen electrode, whose potential is taken as 0 V.',
 ['not possible / No','difference between two electrode potentials / difference','standard hydrogen electrode / reference / SHE'],
 'Only a difference of potential can be measured. Every E° value in a table is a value against the SHE.')
b.W('29',GK,'medium',2,'A cell is made from two different electrodes whose standard electrode potentials are not the same. Can E°_cell or Δ_rG° of its cell reaction become zero? Explain.',
 'No.\nE°_cell = E°(cathode) – E°(anode). The two values are different, so E°_cell is not zero.\nΔ_rG° = –nFE°_cell, so Δ_rG° is not zero either.\nBoth are fixed values for the standard state (1 M, 1 bar) at a given temperature. They do not change while the cell is working.\nE_cell and Δ_rG (without the ° sign) are the ones that become zero, when the cell reaches equilibrium.',
 ['No','–nFE°_cell / -nFE°_cell / nFE','fixed / constant','equilibrium'],
 'Do not mix up E_cell with E°_cell. E°_cell is zero only in a special case: when both electrodes are the same, as in a concentration cell.')
b.W('30',GK,'easy',1,'When do E_cell and Δ_rG of a cell reaction become zero?',
 'They become zero when the cell reaction reaches equilibrium.\nThen Q = K_c, no net reaction takes place and the cell can do no more electrical work.\nSince Δ_rG = –nFE_cell, both become zero together.',
 ['equilibrium'],
 'A "dead" cell is a cell at equilibrium.')
b.W('31',GC,'easy',2,'The standard electrode potential of the Zn^2+/Zn couple is –0.76 V. What do we learn from the negative sign?',
 'The value is measured against the standard hydrogen electrode (SHE), which is taken as 0 V.\nThe negative sign shows that zinc loses electrons more easily than hydrogen, so Zn is more reactive than H2.\nWhen a zinc electrode is joined to an SHE, Zn is oxidised and H^+ is reduced:\nZn → Zn^2+ + 2e^-\n2H^+ + 2e^- → H2',
 ['more reactive / stronger reducing agent / loses electrons more easily','Zn is oxidised / zinc is oxidised','H^+ is reduced / H+ is reduced'],
 'Negative E° = the metal is a better reducing agent than H2, so it can release H2 from acids.')
b.W('32',EL,'medium',3,'Two separate electrolytic cells contain CuSO4 solution and AgNO3 solution. A current of 1 A is passed through each cell for 10 minutes. Are equal masses of copper and silver deposited on the cathodes? Explain with a calculation. (Atomic masses: Cu = 63.5 u, Ag = 108 u; 1 F = 96500 C mol^-1)',
 'The masses are different.\nCharge Q = I × t = 1 A × 600 s = 600 C (the same in both cells)\nMoles of electrons = 600 ÷ 96500 = 6.218 × 10^-3 mol\nCopper: Cu^2+ + 2e^- → Cu\nMass of Cu = (6.218 × 10^-3 ÷ 2) × 63.5 = 0.197 g\nSilver: Ag^+ + e^- → Ag\nMass of Ag = 6.218 × 10^-3 × 108 = 0.672 g\nSo more silver is deposited than copper.',
 ['different','600 C','0.197 g / 0.2 g / 0.198 g','0.672 g / 0.67 g / 0.671 g'],
 'Equal charge deposits equal equivalents, not equal masses. The mass depends on (atomic mass ÷ charge on the ion).')
b.W('33',GC,'easy',1,'Write the cell representation of a galvanic cell that works by this reaction:\nCu + 2Ag^+ → Cu^2+ + 2Ag',
 'Cu loses electrons, so the Cu electrode is the anode and is written on the left.\nAg^+ gains electrons, so the Ag electrode is the cathode and is written on the right.\nCu(s) | Cu^2+(aq) || Ag^+(aq) | Ag(s)',
 ['Cu(s) | Cu^2+(aq) || Ag^+(aq) | Ag(s) / Cu | Cu^2+ || Ag^+ | Ag / Cu Cu2+ Ag+ Ag'],
 'Order: anode | its ion || cathode ion | cathode. The double line is the salt bridge. The number 2 of 2Ag^+ is not written.')
b.W('34',EL,'medium',2,'Look at these standard electrode potentials:\nCl2/Cl^-: 1.36 V\nO2, H^+/H2O: 1.23 V\nThey suggest that water should lose electrons before Cl^- does. Yet Cl2 gas forms at the anode when aqueous NaCl is electrolysed. Why?',
 'The formation of O2 from water at the anode is a slow process. It needs an extra voltage above its E° value. This extra voltage is called overpotential.\nThe overpotential for Cl2 is small. So the total voltage needed to oxidise Cl^- is less than the voltage needed to oxidise water.\nSo Cl^- is oxidised:\n2Cl^- → Cl2 + 2e^-',
 ['overpotential / overvoltage','extra voltage / extra potential','Cl^- is oxidised / 2Cl^- → Cl2 + 2e^-'],
 'E° tells which reaction is easier in theory. Overpotential can change the product actually formed.')
b.W('35',GC,'easy',2,'Explain the term electrode potential. How does it arise?',
 'Electrode potential is the potential difference that develops between a metal electrode and the solution of its own ions.\nWhen a metal is dipped in a solution of its ions, two things tend to happen:\nMetal atoms go into the solution as ions and leave electrons behind, so the metal becomes negative.\nMetal ions take electrons and deposit on the metal, so the metal becomes positive.\nThe balance between these two tendencies separates charge between the metal and the solution, and this gives the potential.',
 ['potential difference','separates charge / charge separation / becomes negative','solution of its own ions / solution of its ions / solution'],
 'When all ions are at 1 M and gases at 1 bar, it is called the standard electrode potential, E°. By convention, reduction potentials are listed.')
b.W('36',EL,'medium',2,'The picture shows a galvanic cell (zinc and copper) joined by wires to an electrolytic cell. What is the sign (polarity) of electrode A and of electrode B? Give a reason.',
 'In the galvanic cell, zinc is oxidised: Zn → Zn^2+ + 2e^-. So the zinc plate is the negative terminal.\nAt the copper plate Cu^2+ takes electrons, so the copper plate is the positive terminal.\nElectrode A is joined to the zinc plate and receives electrons. A is negative.\nElectrode B is joined to the copper plate and gives electrons to it. B is positive.',
 ['A is negative / A negative','B is positive / B positive','zinc plate','electrons'],
 'In an electrolytic cell the negative electrode (A) is the cathode and the positive electrode (B) is the anode.',img='c12-2-E36')
b.W('37',CO,'easy',2,'The resistance of an electrolyte solution is measured with alternating current (AC), not with direct current. Give the reason.',
 'Direct current would cause electrolysis. The ions would be discharged at the electrodes.\nThis changes the concentration of the solution near the electrodes, so its resistance also changes during the measurement.\nWith AC the direction of current reverses very quickly, so no net electrolysis takes place. The concentration of ions stays constant and the reading is correct.',
 ['electrolysis','concentration of ions stays constant / concentration / constant concentration'],
 'DC also collects products on the electrodes (polarisation). AC of about 550 to 5000 Hz avoids this.')
b.W('38',GC,'easy',2,'The emf of a galvanic cell is 1.1 V. An outside voltage of exactly 1.1 V is applied to it in the opposite direction. What do you expect for the cell reaction and for the current?',
 'The two voltages are equal and opposite, so they balance each other.\nThe cell reaction stops.\nNo current flows through the cell (I = 0).',
 ['reaction stops / stops','No current / I = 0 / current is zero'],
 'Below 1.1 V the cell works normally. Above 1.1 V the current and the reaction are reversed, and it becomes an electrolytic cell.')
b.W('39',EL,'easy',2,'Brine is a solution of NaCl in water. Does its pH go up or down on electrolysis? Give the electrode reactions.',
 'The pH goes up (increases).\nAt the cathode: 2H2O + 2e^- → H2 + 2OH^-\nAt the anode: 2Cl^- → Cl2 + 2e^-\nH2 and Cl2 leave as gases. Na^+ and OH^- stay in the solution as NaOH, which is a strong base. So the solution becomes basic.',
 ['pH goes up / pH increases / increases / rises','OH^-','NaOH'],
 'Water, not Na^+, is reduced at the cathode because E° of Na^+/Na is very low (–2.71 V).')
b.W('40',BA,'medium',2,'The potential of a mercury cell stays constant for its whole life, but that of a dry cell does not. Why?',
 'The overall reaction of the mercury cell is:\nZn(Hg) + HgO(s) → ZnO(s) + Hg(l)\nAll the reactants and products are pure solids or liquids. No ion of the solution appears in the overall reaction.\nSo no ion concentration changes while the cell works, and the potential stays constant (about 1.35 V).\nIn a dry cell, ions such as Zn^2+ and NH4^+ are part of the reaction. Their concentrations change, so the potential falls slowly.',
 ['No ion / ions are not involved','Zn(Hg) + HgO(s) → ZnO(s) + Hg(l) / overall reaction','concentration'],
 'By the Nernst equation, the cell potential changes only if a concentration in Q changes.')
b.W('41',CO,'medium',2,'Two electrolyte solutions, A and B, are diluted. The molar conductivity Λ_m of A becomes 25 times its first value. That of B becomes only 1.5 times. Which electrolyte is strong? Explain.',
 'B is the strong electrolyte.\nA strong electrolyte is already fully ionised. Dilution does not make more ions; it only reduces the attraction between the ions. So Λ_m rises only a little (1.5 times).\nA is a weak electrolyte. On dilution its degree of dissociation increases, many more ions form, and Λ_m rises sharply (25 times).',
 ['B is the strong electrolyte / B is strong','attraction between the ions / interionic attraction','degree of dissociation / dissociation'],
 'A small rise of Λ_m on dilution shows a strong electrolyte. A steep rise shows a weak electrolyte.')
b.W('42',EL,'medium',2,'Water containing a little H2SO4 is electrolysed. Does the pH of the solution change? Support your answer with the electrode reactions.',
 'The pH does not change (as long as only a small amount of water is used up).\nAnode: 2H2O → O2 + 4H^+ + 4e^-\nCathode: 4H^+ + 4e^- → 2H2\nThe anode makes 4H^+ and the cathode uses 4H^+ for the same number of electrons. So the amount of H^+ in the solution stays constant.\nOverall: 2H2O → 2H2 + O2',
 ['pH does not change / no change / not affected','2H2O → O2 + 4H^+ + 4e^-','4H^+ + 4e^- → 2H2','constant'],
 'Only water is used up. After very long electrolysis the volume falls, the acid becomes more concentrated and the pH would drop slightly.')
b.W('43',CO,'easy',2,'Water is added to an aqueous solution of an electrolyte. What happens to its conductivity (specific conductance) κ, and why?',
 'The conductivity κ decreases.\nκ is the conductance of unit volume (1 cm^3) of the solution.\nOn dilution the number of ions per unit volume decreases, so 1 cm^3 of the solution carries less current.',
 ['decreases','ions per unit volume / number of ions in 1 cm^3'],
 'κ falls on dilution but molar conductivity Λ_m rises. Do not mix up the two.')
b.W('44',GC,'easy',2,'Name the reference electrode against which the potentials of other electrodes are found. What potential is given to it, and how is it used?',
 'It is the standard hydrogen electrode (SHE): Pt(s) | H2(g, 1 bar) | H^+(aq, 1 M).\nIts potential is taken as 0 V at all temperatures.\nThe electrode to be tested is joined to the SHE to make a cell. The emf of this cell gives the potential of the test electrode, because the SHE adds zero.',
 ['standard hydrogen electrode / SHE','0 V / zero'],
 'If the test electrode is the cathode, its potential is positive; if it is the anode, its potential is negative.')
b.W('45',GC,'easy',2,'A cell is written as\nCu | Cu^2+ || Cl^- | Cl2, Pt\nWhich reaction takes place at the anode and which at the cathode?',
 'The left electrode is the anode (oxidation):\nCu → Cu^2+ + 2e^-\nThe right electrode is the cathode (reduction):\nCl2 + 2e^- → 2Cl^-\nPlatinum is inert. It only carries the electrons to Cl2.',
 ['Cu → Cu^2+ + 2e^-','Cl2 + 2e^- → 2Cl^-'],
 'Left side = anode, right side = cathode. The overall reaction is Cu + Cl2 → Cu^2+ + 2Cl^-.')
b.W('46',NE,'medium',3,'Write the cell reaction of the Daniell cell and its Nernst equation at 298 K. What happens to E_cell if the concentration of Zn^2+ is increased?',
 'Cell reaction: Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s), with n = 2\nNernst equation: E_cell = E°_cell – (0.059/2) log ([Zn^2+]/[Cu^2+])\nIf [Zn^2+] is increased, the ratio [Zn^2+]/[Cu^2+] becomes larger and its log becomes larger.\nA larger quantity is subtracted from E°_cell, so E_cell decreases.',
 ['Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s)','E°_cell – (0.059/2) log ([Zn^2+]/[Cu^2+]) / 0.059/2 log','E_cell decreases / decreases'],
 'Zn^2+ is a product. More product means less push for the forward reaction, so the voltage falls. More Cu^2+ would raise it.')
b.W('47',BA,'easy',2,'In what ways is a fuel cell better than a primary battery and a secondary battery?',
 'Primary battery: it holds a limited amount of reactants. When they are used up, the battery is dead and cannot be used again.\nSecondary battery: it can be recharged, but recharging takes a long time.\nFuel cell: it works continuously, as long as the reactants (such as H2 and O2) are supplied and the products are removed. It does not need recharging.\nFuel cells also have high efficiency and cause very little pollution.',
 ['continuously','reactants are supplied / reactants','limited amount / used up','recharged / recharging'],
 'A battery stores its reactants inside; a fuel cell gets them from outside.')
b.W('48',BA,'medium',3,'Give the overall reaction when a lead storage battery supplies current. Does the density of its electrolyte rise or fall during this time? Why?',
 'Overall reaction on discharge:\nPb(s) + PbO2(s) + 2H2SO4(aq) → 2PbSO4(s) + 2H2O(l)\nThe density of the electrolyte falls (decreases).\nH2SO4, which is denser than water, is used up, and water is formed. So the acid becomes more dilute.',
 ['Pb(s) + PbO2(s) + 2H2SO4(aq) → 2PbSO4(s) + 2H2O(l)','decreases / falls','H2SO4 / sulphuric acid','water is formed / water'],
 'This is why a mechanic checks the density of the acid to know the state of charge. Charging makes the density rise again.')
b.W('49',CO,'medium',3,'When their solutions are diluted, Λ_m of CH3COOH rises very steeply but Λ_m of CH3COONa rises only slowly. Explain the difference.',
 'CH3COOH is a weak electrolyte and is only partly ionised:\nCH3COOH + H2O ⇌ CH3COO^- + H3O^+\nOn dilution its degree of dissociation increases. The number of ions rises a lot, so Λ_m rises steeply.\nCH3COONa is a strong electrolyte and is already completely ionised. Its number of ions stays the same on dilution.\nOnly the attraction between the ions becomes weaker, so the ions move a little faster and Λ_m rises slowly.',
 ['weak electrolyte','degree of dissociation / dissociation','strong electrolyte','attraction between the ions / interionic attraction'],
 'Weak electrolyte: more ions form. Strong electrolyte: the same ions move more freely.')

# ---------- Matching ----------
b.MT('50',CO,'easy','Match each quantity with its unit.',
 ['Molar conductivity, Λ_m','Cell potential, E_cell','Conductivity, κ','Cell constant, G*'],['S cm^-1','m^-1','S cm^2 mol^-1','V'],
 ['P-1, Q-4, R-3, S-2','P-3, Q-4, R-1, S-2','P-3, Q-4, R-2, S-1','P-3, Q-2, R-1, S-4'],1,
 'Λ_m = κ/c, so its unit is S cm^-1 ÷ mol cm^-3 = S cm^2 mol^-1.\nE_cell is a potential, measured in volt (V).\nκ is conductance × length ÷ area, so its unit is S cm^-1.\nG* = l/A = m ÷ m^2 = m^-1.',
 ['The units of κ and Λ_m are interchanged. Tip: "molar" means the unit must have mol^-1.','κ must have S (siemens) in its unit, and G* must not. Tip: G* is only length ÷ area.','E_cell is a voltage, so its unit is V. Tip: fill in the easiest pair first.'])
b.MT('51',CO,'medium','Match each term with its best description.',
 ['Λ_m','E°_cell','κ','Δ_rG of the cell reaction'],['Intensive property (its value is not changed when the cell equation is multiplied)','Depends on the number of ions per unit volume','Extensive property','Increases on dilution'],
 ['P-2, Q-1, R-4, S-3','P-4, Q-3, R-2, S-1','P-4, Q-1, R-2, S-3','P-1, Q-4, R-3, S-2'],2,
 'Λ_m increases when the solution is diluted.\nE°_cell does not depend on the amount of substance, so it is intensive.\nκ depends on the number of ions in unit volume, so it falls on dilution.\nΔ_rG = –nFE_cell contains n, so it is extensive.',
 ['Λ_m and κ are interchanged. Tip: on dilution Λ_m rises and κ falls.','E°_cell and Δ_rG are interchanged. Tip: the one that contains n (Δ_rG) is extensive.','E°_cell is fixed for a cell and does not increase on dilution. Tip: start with Δ_rG, which is extensive.'])
b.MT('52',BA,'easy','Match each item with the point that fits it best.',
 ['Lead storage battery','Mercury cell','Fuel cell','Rusting'],['Maximum efficiency','Prevented by galvanisation','Steady potential','Pb is the anode and PbO2 is the cathode'],
 ['P-4, Q-3, R-1, S-2','P-3, Q-4, R-1, S-2','P-4, Q-1, R-3, S-2','P-4, Q-3, R-2, S-1'],0,
 'Lead storage battery: Pb anode, PbO2 cathode, H2SO4 electrolyte.\nMercury cell: no ion appears in its overall reaction, so its potential is steady.\nFuel cell: it changes chemical energy directly into electrical energy with the highest efficiency.\nRusting of iron is prevented by a zinc coating (galvanisation).',
 ['A mercury cell has a Zn(Hg) anode and a HgO cathode, not Pb and PbO2. Tip: match the electrode names first.','The steady potential is the special point of the mercury cell; high efficiency belongs to the fuel cell. Tip: remember one key word for each cell.','Galvanisation protects iron; it has nothing to do with a fuel cell. Tip: galvanisation = zinc coating on iron.'])
b.MT('53',CO,'easy','Match each quantity with its expression. (I = current, t = time, c = concentration, R = resistance, G* = cell constant)',
 ['Conductivity, κ','Molar conductivity, Λ_m','Degree of dissociation, α','Charge, Q'],['I × t','Λ_m/Λ°_m','κ/c','G*/R'],
 ['P-3, Q-4, R-2, S-1','P-4, Q-2, R-3, S-1','P-1, Q-3, R-2, S-4','P-4, Q-3, R-2, S-1'],3,
 'κ = G*/R (cell constant ÷ resistance).\nΛ_m = κ/c (conductivity ÷ concentration).\nα = Λ_m/Λ°_m (molar conductivity at concentration c ÷ limiting molar conductivity).\nQ = I × t (current × time).',
 ['κ and Λ_m are interchanged. Tip: κ comes first, from the measured resistance; Λ_m is then found from κ.','α is a ratio of two like quantities, so it has no unit; κ/c has a unit. Tip: α = Λ_m/Λ°_m.','I × t is charge, not conductivity. Tip: 1 coulomb = 1 ampere × 1 second.'])
b.MT('54',BA,'medium','Match each cell with its description. One cell matches two descriptions.',
 ['Leclanché cell','Ni–Cd cell','Fuel cell','Mercury cell'],['Cell reaction: 2H2 + O2 → 2H2O','No ion of the solution appears in the overall reaction; used in hearing aids','Rechargeable','Anode reaction: Zn → Zn^2+ + 2e^-','Changes the energy of combustion into electrical energy'],
 ['P-3, Q-4, R-1 and 5, S-2','P-4, Q-3, R-1 and 5, S-2','P-4, Q-3, R-2 and 5, S-1','P-2, Q-3, R-1 and 5, S-4'],1,
 'Leclanché (dry) cell: the zinc container is the anode, Zn → Zn^2+ + 2e^-.\nNi–Cd cell: a secondary cell, so it can be recharged.\nFuel cell: H2 and O2 combine to give water, and the energy of this combustion becomes electricity. It takes two descriptions.\nMercury cell: Zn(Hg) + HgO → ZnO + Hg has no ions of the solution. It is used in hearing aids and watches.',
 ['A Leclanché cell is a primary cell and cannot be recharged. Tip: rechargeable = secondary = Ni–Cd or lead storage.','2H2 + O2 → 2H2O is the reaction of the H2–O2 fuel cell, not of the mercury cell. Tip: mercury cell uses Zn and HgO.','Hearing aids use the small mercury cell, not the dry cell. Tip: in the mercury cell zinc ends up as ZnO, not as free Zn^2+.'])
b.M('55',GC,'hard','Use these standard electrode potentials to match the species with the descriptions.\nF2/F^-: +2.87 V\nAu^3+/Au: +1.40 V\nBr2/Br^-: +1.09 V\nLi^+/Li: –3.05 V\n| Species | Description |\n| P. F2 | 1. Metal that is the strongest reducing agent |\n| Q. Li | 2. Metal ion that is the weakest oxidising agent |\n| R. Au^3+ | 3. Non-metal that is the best oxidising agent |\n| S. Br^- | 4. Unreactive metal |\n| T. Au | 5. Anion that Au^3+ can oxidise |\n| U. Li^+ | 6. Anion that is the weakest reducing agent |\n| V. F^- | 7. Metal ion that is an oxidising agent |\nChoose the correct matching.',
 [o.replace('-','\u2011') for o in ['P-3, Q-4, R-7, S-5, T-1, U-2, V-6','P-3, Q-1, R-2, S-5, T-4, U-7, V-6','P-3, Q-1, R-7, S-5, T-4, U-2, V-6','P-3, Q-1, R-7, S-6, T-4, U-2, V-5']],2,
 'Highest E°: F2 is the best oxidising agent, and its ion F^- is the weakest reducing agent.\nLowest E°: Li is the strongest reducing agent, and its ion Li^+ is the weakest oxidising agent.\nAu^3+/Au has a high E°, so Au^3+ is an oxidising agent and Au is an unreactive metal.\nAu^3+ (1.40 V) can oxidise Br^- (1.09 V) but not F^- (2.87 V).\n(Some copies print –3.5 V for lithium; the correct value is –3.05 V.)',
 ['Li and Au are interchanged. Lithium (–3.05 V) is very reactive, and gold is unreactive. Tip: lowest E° = strongest reducing metal.','Au^3+ and Li^+ are interchanged. Li^+ has the lowest E°, so it is the weakest oxidising agent. Tip: high E° = the ion gains electrons easily.','Br^- and F^- are interchanged. Au^3+ cannot oxidise F^-, because 2.87 V is higher than 1.40 V. Tip: an oxidising agent works only on couples with a lower E°.'],g='Matching',time=150)

# ---------- Assertion–Reason ----------
b.AR('56',GC,'easy','Copper is less reactive than hydrogen.','The standard electrode potential of Cu^2+/Cu is negative.',2,
 'A is correct: copper cannot displace H2 from dilute acids.\nR is incorrect: E°(Cu^2+/Cu) = +0.34 V, a positive value. The positive value is the real reason why copper is less reactive than hydrogen.',
 ['R is not correct; the value is +0.34 V. Tip: learn the signs: Zn negative, Cu positive.','R is a false statement, so this cannot be chosen. Tip: check each statement alone first.','A is correct, because Cu does not release H2 from acids. Tip: metals above H in the reactivity series have a negative E°.'])
b.AR('57',GC,'easy','A galvanic cell works only if E_cell is positive.','In a working galvanic cell, E_cathode is less than E_anode.',2,
 'A is correct: Δ_rG = –nFE_cell must be negative, so E_cell must be positive.\nR is incorrect: E_cell = E_cathode – E_anode. For a positive value, E_cathode must be greater than E_anode.',
 ['R is false; it would make E_cell negative. Tip: put numbers in: 0.34 – (–0.76) = +1.10 V.','R is a false statement. Tip: the cathode is the electrode with the higher reduction potential.','A is correct, since a positive E_cell gives a negative Δ_rG. Tip: spontaneous means Δ_rG < 0.'])
b.AR('58',CO,'easy','For strong as well as weak electrolytes, conductivity κ decreases on dilution.','Dilution lowers the number of ions present in unit volume of the solution.',0,
 'κ is the conductance of unit volume of a solution. On dilution the same volume holds fewer ions, so κ falls for strong and weak electrolytes. R is correct and it is the reason for A.',
 ['R tells exactly why κ falls, so it does explain A. Tip: ask "A because R?" and see if it makes sense.','R is correct: adding water spreads the ions over a larger volume. Tip: think of 1 cm^3 before and after dilution.','A is correct for all electrolytes. Tip: it is Λ_m, not κ, that rises on dilution.'])
b.AR('59',CO,'easy','Λ_m of a weak electrolyte rises sharply when its solution is diluted.','The degree of dissociation of a weak electrolyte becomes larger on dilution.',0,
 'A weak electrolyte is only partly ionised. On dilution more of its molecules split into ions, so 1 mol of electrolyte gives many more ions. This makes Λ_m rise sharply. So R explains A.',
 ['The rise in the number of ions is the direct cause of the sharp rise. Tip: more ions per mole means larger Λ_m.','R is correct; dilution shifts the ionisation equilibrium forward. Tip: recall acetic acid.','A is correct; the curve of Λ_m for acetic acid is very steep at low concentration. Tip: strong electrolytes give a slow, almost straight rise.'])
b.AR('60',BA,'medium','The potential of a mercury cell is not steady.','No ion of the solution appears in the overall reaction of a mercury cell.',3,
 'A is incorrect: a mercury cell gives a constant potential of about 1.35 V through its life.\nR is correct: Zn(Hg) + HgO(s) → ZnO(s) + Hg(l) has no dissolved ions. This is the reason why the potential is steady.',
 ['A is false, so both cannot be correct. Tip: the mercury cell is known for its constant voltage.','A is false, so this cannot be chosen. Tip: no ions in the reaction means no change in concentration.','It is the other way round: A is false and R is true. Tip: write the overall reaction and look for ions.'])
b.AR('61',EL,'medium','When a concentrated NaCl solution in water is electrolysed, the gas at the anode is Cl2 and not O2.','O2 forms at the anode only with an overvoltage (extra voltage).',0,
 'By E° values water (1.23 V) should be oxidised before Cl^- (1.36 V). But O2 formation needs a large extra voltage, the overvoltage. So oxidation of Cl^- becomes easier and Cl2 is formed. R explains A.',
 ['The overvoltage of O2 is exactly why Cl^- wins at the anode. Tip: without overvoltage O2 would be expected.','R is correct; O2 formation is slow and needs extra voltage. Tip: overvoltage is important when a gas is formed.','A is correct; this is how Cl2 is made from brine. Tip: products are H2, Cl2 and NaOH.'])
b.AR('62',CO,'easy','An AC source is used to find the resistance of an ionic solution.','With a DC source the concentration of the solution would change.',0,
 'Direct current causes electrolysis. Ions are removed at the electrodes, so the concentration and the resistance change during the measurement. AC avoids this. So R explains A.',
 ['The change in concentration is the very reason why DC is avoided. Tip: DC → electrolysis → concentration changes.','R is correct, because DC discharges the ions. Tip: electrolysis always needs DC.','A is correct; a conductivity bridge works on AC. Tip: AC reverses so fast that no net reaction takes place.'])
b.AR('63',GK,'easy','A cell gives no current once E_cell has become zero.','At this point the cell reaction has come to equilibrium.',0,
 'At equilibrium the forward and backward reactions have equal rates, so Δ_rG = 0 and E_cell = 0. There is no potential difference to push electrons, so no current flows. R explains A.',
 ['E_cell becomes zero because equilibrium is reached, so R does explain A. Tip: link them with Δ_rG = –nFE_cell.','R is correct: at equilibrium Q = K_c and E_cell = 0. Tip: a dead cell is a cell at equilibrium.','A is correct; current needs a potential difference. Tip: do not mix up E_cell with E°_cell, which stays fixed.'])
b.AR('64',NE,'medium','The electrode potential of Ag^+/Ag becomes larger when the concentration of Ag^+ is raised.','The standard electrode potential of Ag^+/Ag is positive.',1,
 'A is correct. For Ag^+ + e^- → Ag at 298 K, E = E° + 0.059 log [Ag^+]. So E rises with [Ag^+].\nR is also correct: E° = +0.80 V. But the sign of E° does not tell how E changes with concentration. The Nernst equation does. So R does not explain A.',
 ['Zn^2+/Zn has a negative E°, yet its E also rises with [Zn^2+]. So the positive sign is not the reason. Tip: use the Nernst equation for concentration effects.','R is correct: E°(Ag^+/Ag) = +0.80 V. Tip: silver is below hydrogen in reactivity.','A is correct: more Ag^+ makes reduction easier. Tip: write E = E° + 0.059 log [Ag^+].'])
b.AR('65',GC,'easy','A zinc vessel can be used to store copper sulphate solution.','Copper is more reactive than zinc.',3,
 'A is incorrect: zinc displaces copper, Zn + Cu^2+ → Zn^2+ + Cu. The vessel would slowly dissolve.\nR is incorrect: E°(Zn^2+/Zn) = –0.76 V is lower than E°(Cu^2+/Cu) = +0.34 V, so zinc is the more reactive metal.',
 ['Zinc reacts with CuSO4 solution, so A is false. Tip: find E° of the reaction: 0.34 – (–0.76) = +1.10 V, so it happens.','Both statements go against the reactivity series. Tip: Zn is above Cu.','A is false too; the zinc vessel would be eaten away. Tip: a vessel is safe only if its metal is less reactive than the metal in the solution.'],
 opts=AR4[:3]+['Both A and R are incorrect.'])

# ---------- Long answer ----------
b.W('66',EL,'hard',5,'In the picture, cell A has a zinc plate and a copper plate. Cell B has a zinc electrode (A) and a copper electrode (B) in their own ion solutions. The zinc parts are joined together and the copper parts are joined together. Take the E_cell values as given below.\n(i) Cell A has E_cell = 2 V and cell B has E_cell = 1.1 V. Which cell works as the electrolytic cell? Write the electrode reactions in it.\n(ii) Now cell A has E_cell = 0.5 V and cell B has E_cell = 1.1 V. Write the anode and cathode reactions in cell B. What happens in cell A?',
 'The cell with the higher emf works as the galvanic cell. It forces current through the other cell, which works as the electrolytic cell.\n(i) Cell B has the lower emf (1.1 V < 2 V), so cell B is the electrolytic cell.\nCell A sends electrons from its zinc plate to electrode A of cell B.\nCathode (electrode A): Zn^2+ + 2e^- → Zn\nAnode (electrode B): Cu → Cu^2+ + 2e^-\n(ii) Now cell B has the higher emf (1.1 V > 0.5 V), so cell B is the galvanic cell. It pushes electrons into cell A.\nAnode of cell B (electrode A): Zn → Zn^2+ + 2e^-\nCathode of cell B (electrode B): Cu^2+ + 2e^- → Cu\nCell A is now the electrolytic cell. Its reactions are reversed: Zn^2+ + 2e^- → Zn at the zinc plate and Cu → Cu^2+ + 2e^- at the copper plate.',
 ['cell B is the electrolytic cell','Zn^2+ + 2e^- → Zn','Cu → Cu^2+ + 2e^-','cell B is the galvanic cell','Zn → Zn^2+ + 2e^-','Cu^2+ + 2e^- → Cu'],
 'Compare the two emf values first: the higher one drives. In both types of cell, oxidation is at the anode and reduction is at the cathode.',g='Long answer',img='c12-2-E66')
b.W('67',GC,'medium',5,'The picture shows a galvanic cell made of a zinc plate in Zn^2+ solution and a silver plate in Ag^+ solution.\n(i) Draw the cell again and mark the direction in which electrons flow.\n(ii) Which electrode is the silver plate: anode or cathode?\n(iii) What happens if the salt bridge is taken out?\n(iv) When does the cell stop working?\n(v) How do the concentrations of Zn^2+ and Ag^+ change while the cell works?\n(vi) What happens to these concentrations after the cell is dead?',
 '(i) Electrons flow from zinc to silver through the outer wire (see the picture).\n(ii) The silver plate is the cathode, because Ag^+ is reduced on it: Ag^+ + e^- → Ag.\n(iii) The current stops at once and the cell stops working. Without the salt bridge the circuit is broken and charge builds up in the two solutions.\n(iv) The cell stops working when E_cell = 0, that is, when the reaction reaches equilibrium.\n(v) Zn → Zn^2+ + 2e^-, so the concentration of Zn^2+ increases. Ag^+ is used up, so the concentration of Ag^+ decreases.\n(vi) The dead cell is at equilibrium. The concentrations of Zn^2+ and Ag^+ do not change any more.',
 ['from zinc to silver / zinc to silver','silver plate is the cathode / cathode','cell stops working / current stops','E_cell = 0 / equilibrium','Zn^2+ increases','Ag^+ decreases','do not change / constant'],
 'Overall reaction: Zn + 2Ag^+ → Zn^2+ + 2Ag, with E°_cell = 0.80 – (–0.76) = 1.56 V. Electrons go from anode to cathode in the wire; the conventional current goes the opposite way.',g='Long answer',img='c12-2-E67',aimg='c12-2-E67s')
b.W('68',GK,'medium',3,'Derive the relation that links Δ_rG of the reaction in a galvanic cell with the emf of the cell. Under what condition does the cell give the maximum work?',
 'Electrical work done by a cell = charge passed × emf.\nIf n mol of electrons pass, the charge is nF (F = 96500 C mol^-1).\nMaximum electrical work done by the cell = nFE_cell.\nThis work comes from the fall in Gibbs energy of the reaction, so\nΔ_rG = –nFE_cell\nIn the standard state (all ions 1 M, gases 1 bar): Δ_rG° = –nFE°_cell\nMaximum work is obtained when the cell works reversibly. This means that the current drawn is almost zero, so the potential stays equal to the emf.',
 ['Δ_rG = –nFE_cell / Δ_rG = -nFE_cell / nFE','nF','reversibly / reversible','Gibbs energy'],
 'When a large current is drawn, the potential falls below the emf and some energy is lost as heat, so the useful work is less than the maximum.',g='Long answer')
