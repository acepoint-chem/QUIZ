# CBSE 12 Electrochemistry: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired).
from pqlib import Chap
GC,NE,GI,CO,KO,EL,BA,CR=T=['Galvanic Cells and Electrode Potential','Nernst Equation','Gibbs Energy and Equilibrium Constant','Conductance of Solutions',"Kohlrausch's Law and Degree of Dissociation","Electrolysis and Faraday's Laws",'Batteries and Fuel Cells','Corrosion']
S=Chap('c12-2',T); W,M=S.W,S.M
# ---------- Galvanic cells
W(GC,'easy',3,"2026:56/2;2025:56/5;2024:VI;2023:56/1;2022:56/5,56/6 C,VI C",
 ["Depict the cell for Mg(s) + Cu^2+(aq) → Mg^2+(aq) + Cu(s): Mg(s) | Mg^2+(aq) || Cu^2+(aq) | Cu(s). (2022)","Represent the cell for Mg(s) + 2Ag^+(0.001 M) → Mg^2+(0.100 M) + 2Ag(s): Mg(s) | Mg^2+(0.100 M) || Ag^+(0.001 M) | Ag(s). (2025)","MCQ: choose the correct cell for Zn + 2Ag^+ → Zn^2+ + 2Ag. Zn | Zn^2+ || Ag^+ | Ag. (2023)","In a zinc–silver cell, is the silver plate the anode or the cathode? Cathode. (2022)","In which direction does current flow in this cell? From silver to zinc in the outer wire, opposite to the electrons. (2026)"],
 "The reaction Zn(s) + 2Ag^+(aq) → Zn^2+(aq) + 2Ag(s) takes place in a galvanic cell.\n(a) Represent the cell.\n(b) Which electrode is negatively charged?\n(c) What carries the current in the cell?",
 "(a) Zn(s) | Zn^2+(aq) || Ag^+(aq) | Ag(s)\n(b) The zinc electrode (anode), because zinc is oxidised there and leaves electrons on it.\n(c) Electrons carry the current in the outer wire. Ions carry it in the solutions and the salt bridge.",
 ["Zn | Zn^2+ || Ag^+ | Ag/Zn Zn2+ Ag+ Ag","zinc/Zn","electrons","ions"],"Anode on the left, cathode on the right. Electrons go from zinc to silver, so current goes from silver to zinc.")
W(GC,'easy',2,"2026:56/3;2024:56/4;2022:56/5",
 ["Why is a salt bridge necessary in a galvanic cell? It completes the circuit and keeps the solutions neutral. (2026)"],
 "What is the function of a salt bridge in a galvanic cell? What happens if it is removed?",
 "(1) It completes the circuit by letting ions flow between the two solutions.\n(2) It keeps both solutions electrically neutral.\nIf it is removed, the circuit breaks, no current flows and the voltage drops to zero.",
 ["completes the circuit/circuit","neutral/electrical neutrality","no current/voltage drops to zero/stops"],"No electrons pass through the salt bridge. Only ions move in it.")
W(GC,'easy',2,"2026:56/7 C;2025:56/6,VI C;2024:56/4,VI C;2023:VI,56/C C;2022:56/3,56/5,VI,VI C",
 ["MCQ: when does a galvanic cell work like an electrolytic cell? When E(ext) > E(cell). (2026, 2025, 2023)","Assertion–Reason: in a Daniell cell (1.1 V), if the opposing voltage is more than 1.1 V, electrons flow from Cu to Zn; the cell acts like a galvanic cell. A is true, R is false: it now acts like an electrolytic cell. (2024)"],
 "When does a galvanic cell start to behave like an electrolytic cell? What change takes place in the cell then?",
 "When the external opposing voltage becomes greater than the cell potential, E(ext) > E(cell).\nThe current then flows in the opposite direction and the cell reaction is reversed, so it works as an electrolytic cell.",
 ["external voltage greater than cell potential/greater/more/higher/exceeds/larger/E(ext) > E(cell)/Eext > Ecell","opposite direction/reversed/reverse/reverses/Cu to Zn"],"If the two voltages are equal, no current flows and no reaction takes place.")
M(GC,'medium',"2025:56/1;2024:56/S C,VI C;2023:56/1,56/5",
 ["Same cell with E°(Cr^3+/Cr) = –0.73 V: +0.88 V. (2024)","Fe(s) + 2Ag^+ → Fe^2+ + 2Ag(s), E°(Ag^+/Ag) = +0.80 V, E°(Fe^2+/Fe) = –0.44 V: 1.24 V. (2023)","Couples Ni^2+/Ni (–0.25 V) and Ag^+/Ag (+0.80 V): +1.05 V. (2024)","Half-cells Sn^2+/Sn (–0.14 V) and Fe^3+/Fe^2+ (+0.77 V): Sn is oxidised and the voltage is 0.91 V. (2023)","Spontaneous reaction for these two: 2Fe^3+ + Sn → 2Fe^2+ + Sn^2+, E° = +0.91 V. (2023)","Half-cells Fe^3+/Fe^2+ (+0.77 V) and MnO4^-/Mn^2+ (+1.51 V): cell potential +0.74 V. (2024, 2023)"],
 "A cell is made from the couples Sn^4+/Sn^2+ (E° = +0.15 V) and Cr^3+/Cr (E° = –0.74 V) in their standard states. What is the cell potential?",
 ["+0.59 V","+0.89 V","–0.89 V","–0.59 V"],1,
 "The couple with the higher E° is the cathode. E°(cell) = E°(cathode) – E°(anode) = 0.15 – (–0.74) = +0.89 V.\nKey idea: A working cell must have a positive E°(cell).",["Do not multiply E° by the number of electrons."])
W(GC,'medium',2,"2026:56/7 C;2025:56/5;2023:56/C C",
 ["MCQ: a cell has Cu^2+/Cu (+0.34 V) and H^+/H2 (0.00 V) electrodes. Which is the anode? H2 is the anode and Cu is the cathode. (2026)","For Pt | H2(1 bar) | H^+(1 M) || Cu^2+(1 M) | Cu with emf +0.34 V, write the reduction half-reaction at the cathode. Cu^2+ + 2e^- → Cu. (2023)"],
 "Two half-reactions are used to make a galvanic cell:\n(I) Cr^3+ + 3e^- → Cr(s), E° = –0.74 V\n(II) Fe^2+ + 2e^- → Fe(s), E° = –0.44 V\nWhich one stays as reduction and which one is reversed to become oxidation? Give the reason.",
 "(II) stays as reduction: Fe^2+ has the higher (less negative) reduction potential, so it is reduced more easily.\n(I) is reversed and becomes oxidation: Cr(s) → Cr^3+ + 3e^-. Its reduction potential is lower.",
 ["II reduction/Fe2+ reduced/Fe reduction","I oxidation/Cr oxidation/Cr reversed","higher reduction potential/lower reduction potential/reduction potential"],"Higher E° → cathode. Lower E° → anode.")
M(GC,'easy',"2026:VI;2025:56/S C",
 ["A = +0.68 V, B = –2.54 V, C = –0.50 V: reducing power B > C > A. (2025)"],
 "The standard electrode potentials of metals A, B and C are +0.34 V, –1.18 V and –0.25 V. What is the order of their reducing power?",
 ["A > C > B","A > B > C","C > B > A","B > C > A"],3,
 "The more negative the electrode potential, the more easily the metal loses electrons. So B is the strongest reducing agent and A is the weakest.\nKey idea: A reducing agent is itself oxidised.",["A large positive E° means a strong oxidising agent, not a strong reducing agent."])
W(GC,'medium',2,"2026:56/1;2025:56/2",
 ["Assertion–Reason: Cu cannot liberate H2 from dilute mineral acids; Cu has a positive electrode potential. Both true, and R explains A. (2025)"],
 "Metals A and B have standard electrode potentials –0.24 V and +0.80 V. Which one will liberate hydrogen gas from dilute H2SO4? Give the reason.",
 "Metal A.\nIts electrode potential is negative (lower than that of hydrogen, 0.00 V), so it is oxidised and reduces H^+ to H2. Metal B has a positive electrode potential, so it cannot reduce H^+.",
 ["A","negative electrode potential/negative/lower than hydrogen"],"Copper, silver and gold have positive E° values, so they do not give H₂ with dilute acids.")
W(GC,'medium',2,"2024:56/4",[],
 "Can copper sulphate solution be stored in a zinc pot? Explain with the value of E°(cell).\n(E°(Cu^2+/Cu) = 0.34 V, E°(Zn^2+/Zn) = –0.76 V)",
 "No.\nZn + Cu^2+ → Zn^2+ + Cu\nE°(cell) = 0.34 – (–0.76) = 1.10 V\nE°(cell) is positive, so the reaction is spontaneous. Zinc dissolves and copper is deposited.",
 ["no/cannot","1.10/1.1/1.10V/1.1V","positive / spontaneous/spontaneous"],"A metal cannot store the salt solution of a metal that has a higher E°.")
W(GC,'medium',2,"2025:56/2",[],
 "Tarnished silver is coated with Ag2S. Can the tarnish be removed by keeping the silver in an aluminium pan with NaCl solution?\nAg2S(s) + 2e^- → 2Ag(s) + S^2-, E° = –0.71 V\nAl^3+ + 3e^- → Al(s), E° = –1.66 V",
 "Yes.\nAluminium has the more negative electrode potential, so it is oxidised and reduces Ag2S to silver.\nE°(cell) = –0.71 – (–1.66) = +0.95 V\nE°(cell) is positive, so the reaction is spontaneous.",
 ["yes","0.95/0.95V/+0.95/+0.95 V/+0.95V","positive / spontaneous/spontaneous"],"NaCl does not react. It only lets ions carry the current.")
W(GC,'easy',2,"2025:56/2,VI C;2024:VI C;2022:VI",
 ["What is an electrochemical cell? A device that converts chemical energy into electrical energy, or electrical energy into chemical energy, through a redox reaction. (2022)","Define a redox reaction: a reaction in which oxidation and reduction take place together. (2024)"],
 "Define: (a) galvanic cell (b) cell potential.",
 "(a) A galvanic cell is a device that converts the chemical energy of a spontaneous redox reaction into electrical energy.\n(b) Cell potential is the potential difference between the two electrodes of a galvanic cell.",
 ["chemical energy into electrical energy/chemical energy","spontaneous redox reaction/redox","potential difference"],"The cell potential when no current is drawn is called the emf of the cell.")
# ---------- Nernst
W(NE,'medium',2,"2026:56/4;2025:56/4;2024:VI C;2022:56/1",
 ["MCQ: as 2Cu^+ + Zn → 2Cu + Zn^2+ goes on, what happens to the voltage? It decreases as [Zn^2+] increases. (2025)","The same for 2Ag^+ + Mg → 2Ag + Mg^2+: the voltage decreases as [Mg^2+] increases. (2025)","MCQ: how can the emf of Mg | Mg^2+(1.0 M) || Cu^2+(1.0 M) | Cu be increased? Decrease only [Mg^2+] to 0.1 M. (2026)","Write the cell reaction and Nernst equation for Ni | Ni^2+ || Ag^+ | Ag at 25 °C. Ni + 2Ag^+ → Ni^2+ + 2Ag; E(cell) = E°(cell) – (0.059/2) log ([Ni^2+]/[Ag^+]^2). (2024)"],
 "Write the Nernst equation for Zn(s) + Cu^2+(aq) → Zn^2+(aq) + Cu(s) at 298 K. What happens to E(cell) when the concentration of (i) Cu^2+ (ii) Zn^2+ is increased?",
 "E(cell) = E°(cell) – (0.059/2) log ([Zn^2+]/[Cu^2+])\n(i) E(cell) increases.\n(ii) E(cell) decreases.",
 ["0.059/2 log [Zn2+]/[Cu2+]/0.059","increases","decreases"],"More reactant ion raises the emf; more product ion lowers it. So a working cell slowly loses voltage.")
W(NE,'medium',3,"2026:VI,VI C;2025:56/2,56/6,56/S C;2024:56/2,56/3;2023:56/1,56/C C;2022:56/4",
 ["Mg | Mg^2+(0.1 M) || Cu^2+(1.0 × 10^-3 M) | Cu, E°(cell) = 2.71 V: 2.65 V. (2023)","Mg | Mg^2+(0.001 M) || Cu^2+(0.0001 M) | Cu: 2.68 V with E°(cell) = 2.71 V (2025); 2.67 V with E°(cell) = 2.70 V (2026)","Mg + Cu^2+(0.001 M) → Mg^2+(0.01 M) + Cu, E°(cell) = 2.71 V: 2.68 V. (2026)","Zn | Zn^2+(0.1 M) || Cd^2+(0.01 M) | Cd, E° values –0.76 V and –0.40 V: 0.33 V. (2025, 2022)","Zn | Zn^2+(0.001 M) || Cd^2+(0.1 M) | Cd: 0.419 V. (2024)","Zn | Zn^2+(0.1 M) || Sn^2+(0.001 M) | Sn, E° values –0.76 V and –0.14 V: 0.561 V. (2024)","Zn + Pb^2+(0.02 M) → Zn^2+(0.1 M) + Pb, E° values –0.76 V and –0.13 V: 0.61 V. (2025)"],
 "Calculate the emf of this cell at 298 K:\nMg(s) | Mg^2+(0.1 M) || Cu^2+(0.01 M) | Cu(s)\n(E°(cell) = +2.71 V, log 10 = 1)",
 "Mg + Cu^2+ → Mg^2+ + Cu, so n = 2\nE(cell) = E°(cell) – (0.059/2) log ([Mg^2+]/[Cu^2+])\n= 2.71 – 0.0295 log (0.1/0.01)\n= 2.71 – 0.0295 × 1\n= 2.68 V",
 ["0.059/2 log/0.0295/0.059","n = 2/2","2.68/2.6805/2.68V/2.6805V"],"In one 2026 question with a similar Mg–Cu cell, the official scheme put the ions the wrong way round and got 2.74 V. The product ion always goes on top.")
W(NE,'medium',3,"2026:56/1,56/5;2025:56/5;2024:56/5;2022:56/2,VI,VI C",
 ["Zn + 2Ag^+(0.01 M) → Zn^2+(0.1 M) + 2Ag, E°(cell) = 1.56 V: 1.47 V. (2026, 2022)","Ni + 2Ag^+(0.01 M) → Ni^2+(0.1 M) + 2Ag, E°(cell) = 1.05 V: 0.96 V. (2024)","Mg + 2Ag^+(0.001 M) → Mg^2+(0.100 M) + 2Ag, E°(cell) = 3.17 V: 3.02 V. (2025)","Mg | Mg^2+(0.01 M) || Ag^+(0.001 M) | Ag, E° values –2.37 V and +0.80 V: emf = 3.05 V and ΔG = –nFE(cell) = –589 kJ mol^-1. (2026)"],
 "Calculate the emf of this cell at 298 K:\nZn(s) | Zn^2+(0.01 M) || Ag^+(0.001 M) | Ag(s)\n(E°(Zn^2+/Zn) = –0.76 V, E°(Ag^+/Ag) = +0.80 V, log 10 = 1)",
 "Zn + 2Ag^+ → Zn^2+ + 2Ag, so n = 2\nE°(cell) = 0.80 – (–0.76) = 1.56 V\nE(cell) = E°(cell) – (0.059/2) log ([Zn^2+]/[Ag^+]^2)\n= 1.56 – 0.0295 log (10^-2/10^-6)\n= 1.56 – 0.0295 × 4\n= 1.442 V",
 ["1.56","0.0295/0.059/2","1.442/1.44/1.442V/1.44V"],"Square [Ag⁺], because two Ag⁺ ions are in the balanced equation. Forgetting this is the usual mistake.")
W(NE,'medium',3,"2026:56/2;2025:56/1,56/7,VI C;2024:56/4;2023:56/3,56/5;2022:56/3,56/4",
 ["Sn | Sn^2+(0.004 M) || H^+(0.02 M) | H2(1 bar) | Pt: Sn + 2H^+ → Sn^2+ + H2, 0.1105 V. (2025)","Zn | Zn^2+(0.1 M) || H^+(0.01 M) | H2(1 bar) | Pt, E°(Zn^2+/Zn) = –0.76 V: 0.67 V. (2025, 2023)","Zn | Zn^2+(0.001 M) || H^+(0.01 M) | H2(1 bar) | Pt: 0.73 V. (2022)","Fe | Fe^2+(0.001 M) || H^+(0.01 M) | H2(1 bar) | Pt, E°(cell) = 0.44 V: 0.41 V. (2022)","Fe | Fe^2+(0.01 M) || H^+(1 M) | H2(1 bar) | Pt: 0.499 V. (2023)"],
 "Calculate the emf of this cell at 298 K:\nSn(s) | Sn^2+(0.001 M) || H^+(0.01 M) | H2(g)(1 bar) | Pt(s)\n(E°(Sn^2+/Sn) = –0.14 V, E°(H^+/H2) = 0.00 V, log 10 = 1)",
 "Sn + 2H^+ → Sn^2+ + H2, so n = 2\nE°(cell) = 0 – (–0.14) = 0.14 V\nE(cell) = E°(cell) – (0.059/2) log ([Sn^2+] × p(H2)/[H^+]^2)\n= 0.14 – 0.0295 log (10^-3/10^-4)\n= 0.14 – 0.0295 × 1\n= 0.11 V",
 ["0.14","0.0295/0.059/2","0.1105/0.11/0.1105V/0.11V"],"The gas pressure is 1 bar, so it does not change the log term. [H⁺] must be squared.")
W(NE,'hard',3,"2026:56/5;2025:56/4;2023:56/4,VI;2022:56/4",
 ["Al | Al^3+(0.1 M) || Ni^2+(0.01 M) | Ni: E°(cell) = 1.41 V, emf = 1.37 V. (2026)","Al | Al^3+(0.001 M) || Ni^2+(0.001 M) | Ni: 1.38 V. (2025)","Al | Al^3+(0.002 M) || Ni^2+(0.002 M) | Ni: 1.41 – (0.059/6) log 500 = 1.38 V. (2025)","Cr | Cr^3+(0.1 M) || Fe^2+(0.01 M) | Fe, E° values –0.74 V (or –0.75 V in 2022) and –0.44 V (or –0.45 V): E°(cell) = 0.30 V, emf = 0.26 V. (2026, 2022)","2Al + 3Cu^2+(0.01 M) → 2Al^3+(0.01 M) + 3Cu has E(cell) = 1.98 V. Find E°(cell): 1.98 + (0.059/6) × 2 = 2.0 V. (2023)"],
 "Calculate the emf of this cell at 298 K:\nAl(s) | Al^3+(0.001 M) || Ni^2+(0.1 M) | Ni(s)\n(E°(Al^3+/Al) = –1.66 V, E°(Ni^2+/Ni) = –0.25 V, log 10 = 1)",
 "2Al + 3Ni^2+ → 2Al^3+ + 3Ni, so n = 6\nE°(cell) = –0.25 – (–1.66) = 1.41 V\nE(cell) = E°(cell) – (0.059/6) log ([Al^3+]^2/[Ni^2+]^3)\n= 1.41 – (0.059/6) log (10^-6/10^-3)\n= 1.41 + (0.059/6) × 3\n= 1.44 V",
 ["n = 6/6","1.41","1.44/1.4395/1.439/1.44V/1.4395V/1.439V"],"Balance the equation first. It gives n = 6 and the powers 2 and 3.")
W(NE,'medium',2,"2026:56/3,56/4;2025:56/6;2024:56/1;2023:56/4",
 ["Zinc electrode, [Zn^2+] = 0.1 M: –0.79 V. (2023)","Iron electrode, [Fe^2+] = 0.01 M, E° = –0.45 V: –0.509 V. (2024)","Silver electrode, [Ag^+] = 0.01 M, E° = +0.80 V: n = 1, so 0.80 – 0.059 × 2 = 0.682 V. (2026)","Magnesium electrode, [Mg^2+] = 1 × 10^-4 M, E° = –2.36 V: –2.478 V. (2025; the paper printed E° as +2.36 V, and its scheme gives 2.242 V)"],
 "Calculate the electrode potential of a zinc electrode dipped in 0.01 M ZnSO4 solution at 25 °C.\n(E°(Zn^2+/Zn) = –0.76 V, log 10 = 1)",
 "Zn^2+ + 2e^- → Zn, so n = 2\nE = E° – (0.059/2) log (1/[Zn^2+])\n= –0.76 – 0.0295 log (1/0.01)\n= –0.76 – 0.0295 × 2\n= –0.819 V",
 ["0.0295/0.059/2","0.819/0.82/-0.819/-0.82/-0.819V/-0.82V/0.819V"],"Always write the electrode reaction as reduction. The metal ion then comes in the denominator.")
W(NE,'hard',3,"2025:56/1",[],
 "Calculate the potential of a half-cell with 0.01 M Cr2O7^2-, 0.01 M Cr^3+ and 1.0 × 10^-4 M H^+.\nCr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O, E° = 1.33 V\n(log 10 = 1)",
 "n = 6\nE = E° – (0.059/6) log ([Cr^3+]^2/([Cr2O7^2-][H^+]^14))\n= 1.33 – (0.059/6) log (10^-4/(10^-2 × 10^-56))\n= 1.33 – (0.059/6) × 54\n= 1.33 – 0.531\n= 0.80 V",
 ["n = 6/6","54/0.531","0.799/0.80/0.8/0.799V/0.80V/0.8V"],"[H⁺] has the power 14, so acid strength changes this potential a lot.")
W(NE,'hard',5,"2026:56/1",[],
 "For the reaction\n2AgCl(s) + H2(g)(0.4 atm) → 2Ag(s) + 2H^+(0.1 M) + 2Cl^-(0.2 M)\nΔG° = –43500 J mol^-1. Calculate the emf of the cell at 25 °C.\n(1 F = 96500 C mol^-1, log 10 = 1)",
 "n = 2\nE°(cell) = –ΔG°/(nF) = 43500/(2 × 96500) = 0.225 V\nE(cell) = E°(cell) – (0.059/2) log ([H^+]^2[Cl^-]^2/p(H2))\n= 0.225 – 0.0295 log ((0.1)^2 × (0.2)^2/0.4)\n= 0.225 – 0.0295 log 10^-3\n= 0.225 + 0.0885\n= 0.31 V",
 ["0.225/0.2254","10^-3/0.0885/0.001","0.31/0.3139/0.314/0.3135/0.31V/0.3139V/0.314V/0.3135V"],"AgCl and Ag are solids, so they do not appear in the log term.")
W(NE,'medium',2,"2026:56/1,56/3;2022:56/5",
 ["What happens to the concentrations of Zn^2+ and Ag^+ in a zinc–silver cell when E(cell) = 0? They stop changing. (2022)"],
 "(a) What is true about a cell reaction and the ion concentrations when E(cell) = 0?\n(b) Why is the equilibrium constant K_c related to E°(cell) and not to E(cell)?",
 "(a) The reaction is at equilibrium. The concentrations of the ions do not change any more.\n(b) E°(cell) has a fixed value at a given temperature, just like K_c. E(cell) changes with concentration and becomes zero at equilibrium.",
 ["equilibrium","concentrations do not change/not change/constant","E°(cell) fixed/fixed/constant value/constant","zero at equilibrium/zero"],"Put E(cell) = 0 in the Nernst equation and you get E°(cell) = (0.059/n) log K_c.")
# ---------- Gibbs
W(GI,'medium',3,"2026:VI;2025:56/1,VI;2024:56/3;2023:56/1,56/2,56/C C,VI C;2022:56/3",
 ["Find the maximum work for the same cell. Maximum work = –ΔG° = 202.65 kJ mol^-1. (2023)","2Fe^3+ + 2I^- → 2Fe^2+ + I2, E°(cell) = 0.24 V: ΔG° = –46.32 kJ mol^-1, log K_c = 8.14. (2026)","Fe^2+ + Ag^+ → Fe^3+ + Ag, E° values 0.77 V and 0.80 V: n = 1, ΔG° = –2.895 kJ mol^-1, log K_c = 0.51. (2025)","2Cr + 3Cd^2+ → 2Cr^3+ + 3Cd, E° values –0.74 V and –0.40 V: n = 6, ΔG° = –196.86 kJ mol^-1, log K_c = 34.6. (2025)","Fe + 2Ag^+ → Fe^2+ + 2Ag, E°(cell) = 1.24 V: ΔG° = –239.32 kJ mol^-1, log K_c = 42.03. (2024)","Zn + Cu^2+ → Zn^2+ + Cu, E°(cell) = 1.10 V: log K_c = 37.3. (2023)","Zn | Zn^2+ || Cd^2+ | Cd with E°(Cd^2+/Cd) printed as +0.40 V: ΔG° = –223.88 kJ mol^-1, log K_c = 39.32. With the real value, –0.40 V: –69.48 kJ mol^-1 and 12.2. (2025)"],
 "Calculate ΔG° and log K_c for this reaction at 298 K:\nNi(s) + 2Ag^+(aq) → Ni^2+(aq) + 2Ag(s)\n(E°(Ni^2+/Ni) = –0.25 V, E°(Ag^+/Ag) = +0.80 V, 1 F = 96500 C mol^-1)",
 "E°(cell) = 0.80 – (–0.25) = 1.05 V, n = 2\nΔG° = –nFE°(cell) = –2 × 96500 × 1.05\n= –202650 J mol^-1 = –202.65 kJ mol^-1\nlog K_c = nE°(cell)/0.059 = (2 × 1.05)/0.059 = 35.6",
 ["1.05","202.65/202650/202.6/-202.65/-202650/-202.6/-202.65kJ/202.65kJ","35.6/35.59/35.5"],"You can also use ΔG° = –2.303 RT log K_c. It gives almost the same value.")
W(GI,'medium',2,"2026:56/2,VI C;2025:56/7;2024:56/S C;2023:56/1;2022:VI C",
 ["MCQ: Zn + Ag2O + H2O → Zn^2+ + 2Ag + 2OH^-, E° values +0.80 V and –0.76 V as given: ΔG° = –301.08 kJ mol^-1. (2026)","Zn + 2Ag^+ → Zn^2+ + 2Ag, E°(cell) = 1.56 V: –301.08 kJ mol^-1. (2022)","Mg + Cu^2+ → Mg^2+ + Cu, E° values –2.37 V and +0.34 V: –523.03 kJ mol^-1. (2025)","Zn | Zn^2+ || Cd^2+ | Cd, E° values –0.76 V and –0.40 V: –69.48 kJ mol^-1. (2023)"],
 "Calculate ΔG° for this cell at 25 °C:\nZn(s) | Zn^2+(aq) || Cu^2+(aq) | Cu(s)\n(E°(Zn^2+/Zn) = –0.76 V, E°(Cu^2+/Cu) = +0.34 V, 1 F = 96500 C mol^-1)",
 "E°(cell) = 0.34 – (–0.76) = 1.10 V, n = 2\nΔG° = –nFE°(cell)\n= –2 × 96500 × 1.10\n= –212300 J mol^-1 = –212.3 kJ mol^-1",
 ["1.10/1.1/1.10V/1.1V","nFE/–nFE°(cell)/-nFE/-nFE°/96500","212.3/-212.3/212300/-212300/212.3kJ/-212.3kJ"],"Volt × coulomb = joule. Divide by 1000 to get kJ.")
W(GI,'hard',3,"2025:56/2",[],
 "Calculate ΔG° at 25 °C for\n2Au(s) + 3Ca^2+(1 M) → 2Au^3+(1 M) + 3Ca(s)\nIs the reaction spontaneous?\n(E°(Au^3+/Au) = +1.5 V, E°(Ca^2+/Ca) = –2.87 V, 1 F = 96500 C mol^-1)",
 "Ca^2+ is reduced (cathode) and Au is oxidised (anode).\nE°(cell) = –2.87 – 1.5 = –4.37 V, n = 6\nΔG° = –nFE°(cell) = –6 × 96500 × (–4.37)\n= +2530230 J mol^-1 = +2530.23 kJ mol^-1\nΔG° is positive, so the reaction is not spontaneous.",
 ["–4.37/-4.37/4.37/-4.37V","n = 6/6","2530.23/2530/2530230/+2530/+2530.23/+2530230/2530kJ","not spontaneous/non-spontaneous/nonspontaneous"],"Keep the reaction as it is given. Do not swap the electrodes to make E° positive.")
W(GI,'medium',2,"2022:56/1",[],
 "ΔG° for Zn(s) + 2Ag^+(aq) → Zn^2+(aq) + 2Ag(s) is –300 kJ mol^-1. Calculate E°(cell).\n(1 F = 96500 C mol^-1)",
 "ΔG° = –nFE°(cell), n = 2\nE°(cell) = –ΔG°/(nF) = 300000/(2 × 96500)\n= 1.55 V",
 ["n = 2/2","300000/96500","1.55/1.554/1.55V/1.554V"],"Change kJ into J before dividing.")
W(GI,'medium',2,"2026:56/4",[],
 "The equilibrium constant of Cu(s) + 2Ag^+(aq) ⇌ Cu^2+(aq) + 2Ag(s) is 10^15 at 298 K. Calculate E°(cell).\n(log 10 = 1)",
 "n = 2\nE°(cell) = (0.059/n) log K_c\n= (0.059/2) log 10^15\n= 0.0295 × 15\n= 0.44 V",
 ["0.0295/0.059/2","0.4425/0.44/0.442/0.443/0.4425V/0.44V/0.442V/0.443V"],"A large K_c always goes with a positive E°(cell).")
M(GI,'easy',"2025:VI;2024:VI C;2023:56/1,56/5",
 ["If E°(cell) is positive, is the reaction spontaneous? Yes. (2024)","Give the signs of E°(cell) and ΔG° for a spontaneous redox reaction in standard conditions. Positive and negative. (2023)"],
 "What are the signs of ΔG° and E°(cell) for a spontaneous reaction?",
 ["ΔG° positive, E°(cell) positive","ΔG° positive, E°(cell) negative","ΔG° negative, E°(cell) positive","ΔG° negative, E°(cell) negative"],2,
 "A spontaneous reaction has a negative ΔG°. Since ΔG° = –nFE°(cell), E°(cell) must be positive.\nKey idea: The two signs are always opposite.")
W(GI,'easy',2,"2026:56/7 C;2023:56/C C",
 ["MCQ: how are E°(cell) and ΔG° related? ΔG° = –nFE°(cell). (2026)"],
 "How is the standard Gibbs energy of a cell reaction related to (a) E°(cell) (b) the equilibrium constant?",
 "(a) ΔG° = –nFE°(cell)\n(b) ΔG° = –2.303 RT log K_c (or –RT ln K_c)",
 ["ΔG° = –nFE°(cell)/nFE/-nFE/-nFE°","2.303 RT log K_c/2.303RT log Kc/-2.303RT log Kc/RT ln Kc/-RT ln Kc/-RT ln K/RT ln K/2.303 RT log K/-2.303 RT log K"],"Put the two together at 298 K and you get E°(cell) = (0.059/n) log K_c.")
# ---------- Conductance
W(CO,'easy',2,"2026:56/5,VI,VI C;2024:VI;2022:56/2,56/3,56/6 C",
 ["Define only conductivity (2026, 2022) or only molar conductivity. (2026, 2022)"],
 "Define conductivity and molar conductivity of a solution of an electrolyte.",
 "Conductivity (κ) is the conductance of one unit volume (1 cm^3) of the solution, kept between two platinum electrodes of unit area of cross-section at unit distance.\nMolar conductivity (Λ_m) is the conductance of the volume of solution that contains one mole of the electrolyte, kept between two electrodes at unit distance.\nΛ_m = κ × 1000/C (κ in S cm^-1, C in mol L^-1)",
 ["unit volume/one unit volume/1 cm/1 cm3/reciprocal of resistivity/inverse of resistivity","one mole of electrolyte/one mole/1 mole/1 mol"],"Units: κ in S cm⁻¹, Λ_m in S cm² mol⁻¹.")
W(CO,'easy',1,"2026:56/1,VI;2025:56/1,56/6;2023:56/2,56/3,56/5,VI C;2022:56/3,56/5",
 ["Assertion–Reason: conductivity falls when the concentration falls; the number of ions per unit volume falls on dilution. Both true, and R explains A. (2023)","Why does the conductivity of CH3COOH decrease on dilution? (2025)","MCQ: how does conductivity change when the concentration is lowered? It decreases for both weak and strong electrolytes. (2026)"],
 "Why does the conductivity of a solution decrease on dilution?",
 "On dilution, the number of ions per unit volume decreases. These ions carry the current, so conductivity decreases.",
 ["number of ions per unit volume/ions per unit volume/ions in unit volume/ions per cm3/ions per mL/ions per litre/concentration of ions"],"This is true for weak electrolytes also: more ions form, but the volume grows faster.")
W(CO,'medium',2,"2025:56/5;2024:56/5,VI;2023:56/2,56/5;2022:56/2,56/6 C,VI C",
 ["MCQ: what is the effect of dilution? Conductivity decreases, molar conductivity increases. (2024)","MCQ: which KCl solution has the highest molar conductivity: 0.01 M, 0.1 M, 0.5 M or 1 M? 0.01 M. (2023)","How does molar conductivity vary with concentration? It increases as concentration decreases. (2022)"],
 "The data for KCl solutions at 298 K are:\n1.000 M: κ = 0.1113 S cm^-1, Λ_m = 111.3 S cm^2 mol^-1\n0.100 M: κ = 0.0129 S cm^-1, Λ_m = 129.0 S cm^2 mol^-1\n0.010 M: κ = 0.00141 S cm^-1, Λ_m = 141.0 S cm^2 mol^-1\nExplain how conductivity and molar conductivity change on dilution.",
 "Conductivity decreases on dilution, because the number of ions per unit volume decreases.\nMolar conductivity increases on dilution. The total volume with one mole of electrolyte increases, and the ions move more freely because the attraction between them is weaker.",
 ["conductivity decreases/decreases","ions per unit volume","molar conductivity increases/increases","attraction between ions/attraction/volume"],"For a weak electrolyte, Λ_m rises because more of it dissociates.")
M(CO,'easy',"2024:56/2;2023:56/5;2022:56/6 C",
 ["What is the unit of cell constant? cm^-1. (2024)"],
 "What is the unit of molar conductivity?",
 ["S cm^2 mol^-1","S cm^-2 mol^-1","S^-1 cm^2 mol^-1","S cm^2 mol"],0,
 "Λ_m = κ/C. Dividing S cm^-1 by mol cm^-3 gives S cm^2 mol^-1.\nKey idea: Put the units into the formula.",["Conductivity has the unit S cm^-1, and cell constant has cm^-1."])
W(CO,'easy',1,"2026:56/4,56/5;2025:56/2,56/5,56/6;2023:56/2;2022:56/6 C",
 ["Assertion–Reason: an AC source is used to measure the resistance of an ionic solution; the concentration changes if DC is used. Both true, and R explains A. (2025)","MCQ: why can DC not be used? It changes the composition of the solution. (2025)"],
 "Why is alternating current used, and not direct current, to measure the resistance of an electrolytic solution?",
 "Direct current causes electrolysis and changes the composition (concentration) of the solution. Alternating current does not.",
 ["changes the composition/composition/concentration/electrolysis"],"With DC the resistance keeps changing while you measure it.")
M(CO,'easy',"2025:56/7,56/S C",[],
 "What are the electrodes of a conductivity cell made of?",
 ["Copper","Zinc","Silver","Platinum"],3,
 "Platinum electrodes (coated with platinum black) are used because platinum is inert and does not react with the solution.\nKey idea: The electrode must not take part in any reaction.")
W(CO,'medium',3,"2026:56/7 C;2025:56/2;2024:56/S C;2023:56/1",
 ["0.05 M NaOH, cell constant 50 cm^-1, resistance 4.5 × 10^3 ohm: 90 ohm cm, 0.0111 S cm^-1, 222 S cm^2 mol^-1 (the scheme rounds to 0.011 and 220). (2024)","0.05 M KOH, cell constant 60 cm^-1, resistance 5.4 × 10^3 ohm: 90 ohm cm, 0.0111 S cm^-1, 222 S cm^2 mol^-1. (2024)","0.05 M NaOH, diameter 1 cm, length 50 cm, resistance 5.55 × 10^3 ohm: κ = 0.0115 S cm^-1. (2023)","0.05 M KOH, area 0.5 cm^2, length 50 cm, resistance 2.5 × 10^4 ohm: κ = 0.004 S cm^-1, Λ_m = 80 S cm^2 mol^-1. (2026)"],
 "A column of 0.05 M NaOH solution has area 0.8 cm^2, length 40 cm and resistance 5 × 10^3 ohm. Calculate its resistivity, conductivity and molar conductivity.",
 "Resistivity ρ = RA/l = (5 × 10^3 × 0.8)/40 = 100 ohm cm\nConductivity κ = 1/ρ = 1/100 = 0.01 S cm^-1\nMolar conductivity Λ_m = κ × 1000/C = (0.01 × 1000)/0.05 = 200 S cm^2 mol^-1",
 ["100","0.01","200"],"If the diameter is given, find the area first: A = πr².")
W(CO,'medium',3,"2026:56/2,56/7 C;2024:56/1,56/5",
 ["0.1 M KCl: 100 ohm, κ = 1.29 × 10^-2 S cm^-1. Same cell with 0.02 M KCl: 520 ohm. κ = 2.48 × 10^-3 S cm^-1, Λ_m = 124 S cm^2 mol^-1. (2026)","0.1 M KCl: 100 ohm, κ = 1.29 × 10^-2 S cm^-1. Same cell with 0.01 M KCl: 300 ohm. κ = 0.0043 S cm^-1, Λ_m = 430 S cm^2 mol^-1. (2026)","0.2 M KCl: 200 ohm, κ = 0.0248 S cm^-1. Same cell with 0.05 M KCl: 620 ohm. κ = 0.008 S cm^-1, Λ_m = 160 S cm^2 mol^-1. (2024)"],
 "A conductivity cell filled with 0.05 M KCl has a resistance of 100 ohm at 25 °C. Filled with 0.02 M AgNO3, its resistance is 90 ohm. Calculate the conductivity and molar conductivity of the AgNO3 solution.\n(Conductivity of 0.05 M KCl = 1.35 × 10^-2 S cm^-1)",
 "Cell constant = κ × R = 1.35 × 10^-2 × 100 = 1.35 cm^-1\nκ(AgNO3) = cell constant/R = 1.35/90 = 0.015 S cm^-1\nΛ_m = κ × 1000/C = (0.015 × 1000)/0.02 = 750 S cm^2 mol^-1",
 ["1.35","0.015","750"],"The cell constant belongs to the cell, so it stays the same for both solutions.")
W(CO,'easy',2,"2025:56/6;2024:56/2;2022:56/2",
 ["0.001 M KCl: resistance 1000 ohm, κ = 0.125 × 10^-3 S cm^-1. Cell constant = 0.125 cm^-1. (2025)","0.05 M CH3COOH: resistance 100 ohm, cell constant 0.0354 cm^-1. κ = 3.54 × 10^-4 S cm^-1, Λ_m = 7.08 S cm^2 mol^-1. (2024)"],
 "A conductivity cell with 0.001 M KCl solution at 298 K has a resistance of 1200 ohm. The conductivity of the solution is 1.5 × 10^-4 S cm^-1. Calculate the cell constant and the molar conductivity.",
 "Cell constant = κ × R = 1.5 × 10^-4 × 1200 = 0.18 cm^-1\nΛ_m = κ × 1000/C = (1.5 × 10^-4 × 1000)/0.001 = 150 S cm^2 mol^-1",
 ["0.18","150"],"Cell constant = l/A, so its unit is cm⁻¹.")
W(CO,'easy',2,"2022:56/5",[],
 "The molar conductivity of a 1.5 M solution of an electrolyte is 138.9 S cm^2 mol^-1. Calculate its conductivity.",
 "Λ_m = κ × 1000/C\nκ = Λ_m × C/1000 = (138.9 × 1.5)/1000\n= 0.208 S cm^-1",
 ["0.208/0.2083/0.20835"],"Check the unit: conductivity is in S cm⁻¹.")
W(CO,'easy',1,"2025:56/6;2022:56/1",
 ["Which conducts better: a copper wire at 27 °C or the same wire at 50 °C? The wire at 27 °C, because the conductance of a metal decreases as temperature increases. (2022)"],
 "What is the effect of temperature on the electrical conductance of a metallic conductor?",
 "It decreases as the temperature increases.",
 ["decreases/falls/reduces/less/lower"],"For a solution of an electrolyte it is the opposite: conductance increases with temperature.")
W(CO,'easy',1,"2026:VI C",[],
 "What is meant by ionic (electrolytic) conductance?",
 "It is the conductance of electricity by the ions present in a solution.",
 ["ions/ion"],"In a metal, electrons carry the current. In a solution, ions do.")
W(CO,'medium',2,"2023:56/5",[],
 "The molar conductivity of KCl solutions is measured at 298 K. If HCl is used in place of KCl at the same concentration, will the values be higher or lower? Justify.",
 "Higher.\nH^+ ions move much faster through water (higher mobility) than K^+ ions, so HCl has the higher molar conductivity.",
 ["higher/more","H+ moves faster/faster/mobility/λ° of H+ is higher"],"λ° of H⁺ is about 350 S cm² mol⁻¹; for K⁺ it is only about 74.")
# ---------- Kohlrausch
W(KO,'easy',2,"2026:56/3,VI;2025:56/1,56/5,VI C;2024:56/5,56/S C,VI;2023:56/1,56/3,56/C C;2022:56/2,56/4,56/6 C",
 ["State the law and give two applications: finding Λ°_m of weak electrolytes, and finding the degree of dissociation (or dissociation constant) of a weak electrolyte. (2025)","How can Λ°_m of a weak electrolyte be found, if not from a graph? With Kohlrausch's law. (2022)"],
 "State Kohlrausch's law of independent migration of ions. Use it to write an expression for the limiting molar conductivity of acetic acid.",
 "The limiting molar conductivity of an electrolyte is the sum of the individual contributions of its cation and anion.\nΛ°_m(CH3COOH) = λ°(CH3COO^-) + λ°(H^+)",
 ["sum of contributions of cation and anion/sum of individual contributions/cation and anion","λ°(H+) + λ°(CH3COO-)/H+ and CH3COO-/CH3COO- H+"],"Multiply each ion by its number in the formula, e.g. 2λ°(Cl⁻) for CaCl₂.")
W(KO,'medium',3,"2026:56/3;2023:56/4,VI C;2022:56/1,56/4",
 ["Assertion–Reason: Λ°_m of a strong electrolyte is found by extrapolating the curve of Λ_m against √C; for weak electrolytes Kohlrausch's law is used. Both true, but R does not explain A. (2023)","For the curves of a strong electrolyte X and a weak electrolyte Y, what happens on extrapolation to zero concentration? X meets the axis and gives Λ°_m; Y does not. (2022)","Explain with a diagram how Λ_m varies with concentration for strong and weak electrolytes. (2023)"],
 "Describe the graph of Λ_m against √C for a strong and a weak electrolyte. Why can Λ°_m of a weak electrolyte not be found by extrapolation, and which law is used to find it?",
 "Strong electrolyte (e.g. KCl): a straight line with a small slope. Λ_m increases slowly on dilution, and the line can be extended to C = 0 to read Λ°_m.\nWeak electrolyte (e.g. CH3COOH): a curve that is low at first and rises steeply near zero concentration.\nThe steep curve is almost parallel to the Λ_m axis and does not meet it, so Λ°_m cannot be read. It is found with Kohlrausch's law.",
 ["straight line/slowly/small slope","steeply/steep/sharply","does not meet the axis/parallel/not meet/does not intercept","Kohlrausch"],"In the exam, draw both curves: Λ_m on the y-axis and √C on the x-axis.")
W(KO,'medium',2,"2025:56/S C,VI C;2023:56/1,56/4,56/5,56/C C;2022:56/1,56/3",
 ["MCQ: X increases 25 times and Y 1.5 times on dilution. Which is stronger? Y. (2023)","A increases 28 times and B 1.8 times: B is strong. (2025)","A increases 1.6 times and B 22 times: B is weak. (2025)","Why does Λ_m of CH3COOH increase very fast on dilution, but that of CH3COONa slowly? CH3COOH is weak and dissociates more; CH3COONa is strong and is already fully dissociated. (2022)","Assertion–Reason: Λ_m of weak electrolytes falls sharply on dilution; their degree of dissociation increases on dilution. A is false, R is true. (2023)","Assertion–Reason: Λ_m of weak electrolytes rises sharply on dilution; their degree of dissociation decreases on dilution. A is true, R is false: it increases. (2023)","Which has the greater molar conductivity: 1 M or 0.1 M CH3COOH? 0.1 M, because the degree of dissociation increases on dilution. The paper asked only about 'greater conduction', and its scheme also gives 0.1 M; the conductivity κ itself is lower for 0.1 M. (2022)","One similarity and one difference when CH3COOH is used in place of KCl: Λ_m increases on dilution in both; the rise is steep for CH3COOH and slow for KCl. (2023)"],
 "On dilution, Λ_m of electrolyte A increases 25 times and Λ_m of electrolyte B increases 1.5 times. Which one is the strong electrolyte? Justify.",
 "B is the strong electrolyte.\nA strong electrolyte is already completely dissociated. On dilution the ions only move a little more freely, so Λ_m increases slightly.\nA is weak. Its degree of dissociation increases on dilution, many more ions form, and Λ_m increases sharply.",
 ["B","completely dissociated/fully dissociated/dissociated","degree of dissociation increases/more ions/number of ions"],"The big jump belongs to the weak electrolyte. Do not take it as a sign of strength.")
M(KO,'easy',"2026:56/5,VI C;2025:56/7,VI;2024:56/5;2023:56/2,56/3",
 ["Define limiting molar conductivity: the molar conductivity of a solution when its concentration approaches zero. (2026, 2024)","Assertion–Reason: molar conductivity decreases with increase in concentration; at concentration near zero it is called limiting molar conductivity. Both true, but R does not explain A. (2023)"],
 "For a strong electrolyte, Λ_m = Λ°_m – A√C. When does Λ_m become equal to Λ°_m?",
 ["When C approaches A","When C approaches 1","When C approaches 0","When C approaches infinity"],2,
 "At C = 0 the term A√C becomes zero, so Λ_m = Λ°_m. This is why Λ°_m is called the limiting molar conductivity.\nKey idea: Ask when the second term vanishes.")
M(KO,'easy',"2024:56/4;2022:56/1",
 ["Al2(SO4)3, with λ°(Al^3+) = 189 and λ°(SO4^2-) = 160: 2 × 189 + 3 × 160 = 858 S cm^2 mol^-1. (2024)","MgCl2, with λ°(Mg^2+) = 106 and λ°(Cl^-) = 76.3: 258.6 S cm^2 mol^-1. (2022)","MgSO4, with λ°(Mg^2+) = 106 and λ°(SO4^2-) = 160: 266 S cm^2 mol^-1. (2024)"],
 "λ° for Ca^2+ and Cl^- are 119.0 and 76.3 S cm^2 mol^-1. What is the limiting molar conductivity of CaCl2?",
 ["271.6 S cm^2 mol^-1","195.3 S cm^2 mol^-1","314.3 S cm^2 mol^-1","43.3 S cm^2 mol^-1"],0,
 "Λ°_m(CaCl2) = λ°(Ca^2+) + 2λ°(Cl^-) = 119.0 + 2 × 76.3 = 271.6 S cm^2 mol^-1.\nKey idea: Count how many of each ion one formula unit gives.",["195.3 comes from forgetting that there are two Cl^- ions."])
W(KO,'medium',3,"2026:56/2,56/3,56/7 C;2025:56/7,VI C;2024:56/3;2023:56/4,VI",
 ["2.5 × 10^-4 M HCOOH, κ = 5.25 × 10^-5, λ°(H^+) = 349.5, λ°(HCOO^-) = 50.5: Λ_m = 210, α = 0.525. (2026)","0.1 M NaCl, κ = 1.06 × 10^-2, λ° values 50.1 and 76.5: Λ_m = 106, α = 0.837. (2026)","0.2 M KCl, κ = 2.48 × 10^-2, λ° values 73.5 and 76.5: Λ_m = 124, α = 0.827. (2025, 2024)","0.1 M NH4Cl, κ = 1.29 × 10^-2, λ° values 73.8 and 76.2: Λ_m = 129, α = 0.86. (2023)"],
 "The conductivity of 0.001 M CH3COOH is 3.905 × 10^-5 S cm^-1. Calculate its molar conductivity and degree of dissociation.\n(λ°(H^+) = 349.6 and λ°(CH3COO^-) = 40.9 S cm^2 mol^-1)",
 "Λ_m = κ × 1000/C = (3.905 × 10^-5 × 1000)/0.001 = 39.05 S cm^2 mol^-1\nΛ°_m = 349.6 + 40.9 = 390.5 S cm^2 mol^-1\nα = Λ_m/Λ°_m = 39.05/390.5 = 0.1",
 ["39.05","390.5","0.1/10"],"Three steps every time: Λ_m from κ, Λ°_m from the ions, then divide.")
W(KO,'medium',3,"2026:56/4;2025:VI;2024:56/2,VI C;2023:56/2,56/5;2022:56/2,56/3,56/6 C",
 ["0.0024 M CH3COOH, κ = 7.2 × 10^-5, Λ°_m = 390.5: Λ_m = 30, α = 0.077. (2026)","Λ_m = 50 and Λ°_m = 400 (2025): α = 0.125. Λ_m = 48 and Λ°_m = 400 (2022): α = 0.12.","0.0025 M CH3COOH, κ = 5.25 × 10^-5, Λ°_m = 390: Λ_m = 21, α = 0.054. (2024)","0.01 M KCl, Λ_m = 141.0, Λ°_m = 150.0: α = 0.94. (2023)","0.001 M CH3COOH, κ = 7.8 × 10^-5, Λ°_m = 390: Λ_m = 78, α = 0.2. (2022)","0.001 M CH3COOH, κ = 3.905 × 10^-5, Λ°_m = 390.5: Λ_m = 39.05, α = 0.1. (2022)","2.5 × 10^-4 M HCOOH, κ = 5.25 × 10^-5, Λ°_m = 400: Λ_m = 210, α = 0.525. (2022)"],
 "The conductivity of 2 × 10^-3 M methanoic acid is 8 × 10^-5 S cm^-1. Calculate its molar conductivity and degree of dissociation.\n(Λ°_m = 404 S cm^2 mol^-1)",
 "Λ_m = κ × 1000/C = (8 × 10^-5 × 1000)/(2 × 10^-3) = 40 S cm^2 mol^-1\nα = Λ_m/Λ°_m = 40/404 = 0.099 (about 9.9%)",
 ["40","0.099/0.0990/9.9"],"α must be less than 1. If it is not, check the powers of ten.")
W(KO,'hard',3,"2025:56/2,56/5;2024:56/S C",
 ["Λ°_m values NH4Cl 110, NaOH 100, NaCl 105: Λ°_m(NH4OH) = 105 S cm^2 mol^-1. (2024)","Λ°_m values HCl 426, NaCl 126, CH3COONa 91; Λ_m of acetic acid = 48.1: Λ°_m(CH3COOH) = 391, α = 0.123. (2025)"],
 "Λ°_m for NH4Cl, NaOH and NaCl are 129.8, 217.4 and 108.9 S cm^2 mol^-1. The molar conductivity of 1 × 10^-2 M NH4OH is 9.33 S cm^2 mol^-1. Calculate the degree of dissociation of NH4OH.",
 "Λ°_m(NH4OH) = Λ°_m(NH4Cl) + Λ°_m(NaOH) – Λ°_m(NaCl)\n= 129.8 + 217.4 – 108.9 = 238.3 S cm^2 mol^-1\nα = Λ_m/Λ°_m = 9.33/238.3 = 0.039",
 ["238.3","0.039/0.0391/0.0392/3.9"],"Add the salts that give the ions you need, then subtract the one that gives the extra ions.")
# ---------- Electrolysis
W(EL,'easy',1,"2026:VI;2025:56/1,56/6;2024:56/2,56/5,VI;2023:56/1,56/5,VI C",[],
 "State Faraday's first law of electrolysis.",
 "The amount of a substance deposited or liberated at an electrode is directly proportional to the quantity of electricity passed through the electrolyte (melt or solution).",
 ["directly proportional/proportional","quantity of electricity/charge/amount of electricity"],"In symbols: m = ZIt, where Q = It.")
W(EL,'easy',1,"2026:56/5;2025:56/7;2024:56/3,56/5;2023:VI",[],
 "State Faraday's second law of electrolysis.",
 "When the same quantity of electricity is passed through different electrolytic solutions, the amounts of the substances liberated are proportional to their chemical equivalent weights.",
 ["same quantity of electricity/same amount of electricity/same","proportional","equivalent weights/equivalent/equivalent masses"],"Equivalent weight = atomic mass ÷ electrons needed. (The 2023 scheme printed the first law here by mistake.)")
W(EL,'easy',2,"2026:56/1,56/5,56/7 C,VI C;2025:56/6,56/7;2024:56/2,56/4;2023:56/1,56/4,VI",
 ["1 mol of Cu^2+ to Cu: 2 F. (2023)","1 mol of Sn^4+ to Sn^2+: 2 F. (2026, 2023)","1 mol of Ag^+ to Ag: 1 F. (2026)"],
 "How many faradays are needed to reduce\n(a) 1 mol of MnO4^- to Mn^2+\n(b) 1 mol of Cr2O7^2- to Cr^3+?",
 "(a) Mn goes from +7 to +2: MnO4^- + 8H^+ + 5e^- → Mn^2+ + 4H2O. So 5 F.\n(b) Two Cr atoms go from +6 to +3: Cr2O7^2- + 14H^+ + 6e^- → 2Cr^3+ + 7H2O. So 6 F.",
 ["5 F/5/5F/five","6 F/6/6F/six"],"Number of moles of electrons = number of faradays. Count both Cr atoms in Cr₂O₇²⁻.")
W(EL,'medium',2,"2024:56/3,56/4;2023:56/4",
 ["MCQ: how many faradays passed through CuSO4 solution give 1 mol of Cu? 2 F. The 2023 option asked for '1 mol of Cu and O2' and the official answer is 2 F, but 2 F gives only 0.5 mol of O2. (2023)"],
 "How many faradays are needed to oxidise 1 mol of H2O to O2?",
 "2H2O → O2 + 4H^+ + 4e^-\n2 mol of H2O gives 4 mol of electrons, so 1 mol of H2O needs 2 F.",
 ["2H2O → O2 + 4H+ + 4e-/4e/2H2O","2 F/2/2F/two"],"4 F is needed for 1 mol of O₂, but only 2 F for 1 mol of H₂O. Read which one is asked.")
W(EL,'medium',1,"2023:56/C C",[],
 "How many faradays are needed to produce 40 g of Al from molten Al2O3?\n(Atomic mass of Al = 27 u)",
 "Al^3+ + 3e^- → Al\n27 g of Al needs 3 F\n40 g of Al needs (3 × 40)/27 = 4.44 F",
 ["3 F/3","4.44 F/4.44/4.4/4.44F"],"The number 3 comes from the charge on Al³⁺, not from Al₂O₃.")
W(EL,'medium',1,"2026:56/4",[],
 "How many coulombs are needed to oxidise 1 mol of FeO to Fe2O3?",
 "Fe^2+ → Fe^3+ + e^-\n1 mol of FeO loses 1 mol of electrons, so the charge = 1 F = 96500 C.",
 ["Fe2+ → Fe3+/1 mol of electrons/1 F","96500/96500C/96487"],"Fe goes from +2 in FeO to +3 in Fe₂O₃: one electron for each Fe.")
W(EL,'medium',2,"2024:56/S C",[],
 "Calculate the time needed to deposit 1.5 g of silver at the cathode when a current of 1.5 A is passed through AgNO3 solution.\n(Molar mass of Ag = 108 g mol^-1, 1 F = 96500 C mol^-1)",
 "Ag^+ + e^- → Ag, so 108 g of Ag needs 96500 C\nCharge for 1.5 g = (96500 × 1.5)/108 = 1340.3 C\nt = Q/I = 1340.3/1.5 = 893.5 s",
 ["1340/1340.3/1340.28","893.5/893.52/893"],"893.5 s is about 14.9 minutes.")
W(EL,'medium',3,"2026:56/3,56/5;2025:56/1,56/4,56/7;2024:56/2,56/3;2023:56/3,56/5,VI C",
 ["MCQ: products of electrolysis of aqueous NaCl? H2, Cl2 and NaOH. (2023)","MCQ: which half-reactions take place when concentrated brine is electrolysed? 2Cl^- → Cl2 + 2e^- and 2H^+ + 2e^- → H2. (2023)","MCQ: what is the cathode reaction? Reduction of H2O. (2024)","Assertion–Reason: Cl2 forms at the anode in place of O2; formation of O2 needs overpotential. Both true, and R explains A. (2023)","Assertion–Reason: electrolysis of aqueous NaCl gives H2 at the cathode and Cl2 at the anode; chlorine has a higher oxidation potential than H2O. A is true, R is false. (2025)","Two anode reactions are possible: Cl^- to Cl2 (E° = 1.36 V) and H2O to O2 (E° = 1.23 V). Which one takes place? Cl^- to Cl2, because O2 needs an overpotential. (2026)","MCQ: very dilute NaCl solution with platinum electrodes: H2 is evolved at the cathode (official answer). With very few Cl^- ions, O2 also forms at the anode, so the option 'O2 at the anode' is correct too. (2026)"],
 "Explain why the electrolysis of aqueous NaCl gives H2 at the cathode and Cl2 at the anode. Write the overall reaction.\n(E°(Na^+/Na) = –2.71 V, E°(H2O/H2) = –0.83 V, E°(Cl2/Cl^-) = +1.36 V, E°(O2/H2O) = +1.23 V)",
 "Cathode: water has the higher reduction potential, so water is reduced and not Na^+.\n2H2O + 2e^- → H2 + 2OH^-\nAnode: from E° values water should be oxidised to O2, but this needs an overpotential. So Cl^- is oxidised.\n2Cl^- → Cl2 + 2e^-\nOverall: 2NaCl + 2H2O → 2NaOH + H2 + Cl2",
 ["water reduced / higher reduction potential/higher reduction potential/water is reduced","overpotential","2NaCl + 2H2O → 2NaOH + H2 + Cl2/NaOH H2 Cl2"],"Overpotential is the extra voltage needed because a reaction is slow at the electrode.")
W(EL,'medium',1,"2025:56/6;2024:56/3",[],
 "How does the pH of aqueous NaCl solution change when it is electrolysed? Give the reason.",
 "The pH increases. Water is reduced at the cathode and gives OH^- ions, so NaOH forms in the solution and makes it basic.",
 ["increases/rises/more than 7/basic","OH- / NaOH/OH-/hydroxide/NaOH"],"H⁺ is used up as H₂, and Cl⁻ leaves as Cl₂. Only Na⁺ and OH⁻ remain.")
W(EL,'medium',2,"2026:56/5;2025:56/7,56/S C",
 ["MCQ: which gas forms at the anode when dilute H2SO4 is electrolysed with platinum electrodes? O2. (2025)"],
 "Predict the products when H2SO4 solution is electrolysed with platinum electrodes, if the solution is (a) dilute (b) concentrated.",
 "In both cases H2 forms at the cathode.\n(a) Dilute: O2 forms at the anode.\n2H2O → O2 + 4H^+ + 4e^-\n(b) Concentrated: peroxodisulphate ion, S2O8^2-, forms at the anode.\n2SO4^2- → S2O8^2- + 2e^-",
 ["H2 at cathode/H2","O2 at anode/O2","S2O8/peroxodisulphate"],"With more SO₄²⁻ and less water, the sulphate ion is oxidised in place of water.")
M(EL,'easy',"2026:56/1,56/5;2025:56/S C;2024:56/2",
 ["MCQ: what is true when aqueous CuCl2 is electrolysed? Cu is formed at the cathode. (2024)","Write the products at both electrodes: Cu at the cathode, Cl2 at the anode. (2026, 2025)"],
 "What happens when aqueous CuCl2 is electrolysed with platinum electrodes?",
 ["Cu is deposited at the anode","H2 gas is released at the cathode","O2 gas is released at the anode","Cl2 gas is released at the anode"],3,
 "At the cathode Cu^2+ is reduced to Cu, because Cu^2+ has a higher reduction potential than water. At the anode Cl^- is oxidised to Cl2, because O2 needs overpotential.\nKey idea: Metals are deposited at the cathode, never at the anode.")
W(EL,'medium',1,"2026:56/4",[],
 "Electrolysis of aqueous AgNO3 gives different products with silver electrodes and with platinum electrodes. Why?",
 "Silver is a reactive electrode and takes part in the reaction: the silver anode dissolves, Ag → Ag^+ + e^-.\nPlatinum is inert and only gives or takes electrons, so water is oxidised at the anode and O2 forms.\nSilver is deposited at the cathode in both cases.",
 ["silver takes part/reactive/dissolves","platinum is inert/inert"],"The same difference is seen with CuSO₄ and copper or platinum electrodes.")
# ---------- Batteries
W(BA,'easy',2,"2026:56/2,VI,VI C;2025:56/2,56/4,VI C,56/S C;2024:56/1,56/3,56/5,VI;2023:56/2,56/3,56/C C,VI",
 ["Define a fuel cell with an example. H2–O2 fuel cell. (2026, 2023)","Why are fuel cells preferred to thermal plants for making electricity? They are more efficient (about 70%, against about 40%) and do not cause pollution. (2025)","Name and define the cell used in the Apollo space programme, with one advantage. Fuel cell. (2025)"],
 "What is a fuel cell? Write its two advantages over other galvanic cells.",
 "A fuel cell is a galvanic cell that converts the energy of combustion of a fuel (such as H2, CH4 or CH3OH) directly into electrical energy.\nAdvantages:\n(1) High efficiency\n(2) Pollution free: the H2–O2 cell gives only water.",
 ["energy of combustion/combustion","electrical energy","efficiency/efficient/continuous supply/as long as fuel is supplied","pollution free/pollution/no pollutants/only water"],"It also runs as long as the fuel is supplied. It does not need recharging.")
M(BA,'easy',"2026:56/5;2025:56/4,56/5,56/6,56/7;2024:56/3,56/5,VI C;2023:56/4,56/5",
 ["Which cell was used in the Apollo space programme? H2–O2 fuel cell. (2026, 2025, 2024, 2023)","Which cell is used in hearing aids and watches? Mercury cell. (2026, 2024, 2023)","Which cell is used in inverters? Lead storage cell. (2025, 2024, 2023)","Which cell does not give a steady potential and is used in transistors? Dry cell. (2023)","Which cell converts the energy of combustion of a fuel into electrical energy? Fuel cell. (2025)"],
 "Match each cell with its use.\nList-I\nA. Lead storage cell\nB. Mercury cell\nC. Dry cell\nD. Fuel cell\nList-II\nI. Wall clock\nII. Apollo space programme\nIII. Wrist watch\nIV. Inverter",
 ["A-I, B-II, C-III, D-IV","A-IV, B-III, C-I, D-II","A-III, B-IV, C-II, D-I","A-II, B-I, C-IV, D-III"],1,
 "Lead storage cells are rechargeable and run inverters and cars. Small mercury cells fit watches and hearing aids. Dry cells run clocks. The H2–O2 fuel cell gave power in the Apollo spacecraft.\nKey idea: Start with the cell that must be recharged.")
W(BA,'easy',1,"2026:56/5;2024:VI;2023:56/C C",
 ["Name two materials other than hydrogen that are used as fuels in fuel cells. Methane and methanol. (2026)"],
 "Name any two fuels that can be used in fuel cells.",
 "Any two: hydrogen, methane, methanol.",
 ["hydrogen / methane / methanol/hydrogen/methane/methanol"],"Oxygen is the oxidising agent in the cell. It is not the fuel.")
W(BA,'medium',2,"2023:VI C",[],
 "Write the anode, cathode and overall reactions of the H2–O2 fuel cell.",
 "Anode: 2H2(g) + 4OH^-(aq) → 4H2O(l) + 4e^-\nCathode: O2(g) + 2H2O(l) + 4e^- → 4OH^-(aq)\nOverall: 2H2(g) + O2(g) → 2H2O(l)",
 ["2H2 + 4OH- → 4H2O + 4e-/2H2 4OH","O2 + 2H2O + 4e- → 4OH-/O2 + 2H2O/O2 2H2O 4e","2H2 + O2 → 2H2O/2H2 O2"],"The electrolyte is concentrated aqueous NaOH or KOH, so OH⁻ appears in the reactions.")
W(BA,'medium',3,"2026:56/4,56/7 C;2025:56/1,56/7;2024:56/2,56/S C;2023:VI",
 ["What type of battery is the lead storage battery? Secondary (rechargeable). (2024)","Name the cell used in inverters and write its electrode reactions when it is in use. Lead storage battery. (2025)"],
 "Write the anode, cathode and overall reactions of a lead storage battery when it is in use.",
 "Anode: Pb(s) + SO4^2-(aq) → PbSO4(s) + 2e^-\nCathode: PbO2(s) + SO4^2-(aq) + 4H^+(aq) + 2e^- → PbSO4(s) + 2H2O(l)\nOverall: Pb(s) + PbO2(s) + 2H2SO4(aq) → 2PbSO4(s) + 2H2O(l)",
 ["Pb + SO4^2- → PbSO4 + 2e-/Pb PbSO4","PbO2 + SO4^2- + 4H+ + 2e-/PbO2 4H+","2PbSO4 + 2H2O/2PbSO4"],"PbSO₄ forms at both electrodes, and H₂SO₄ is used up as the battery runs.")
W(BA,'medium',2,"2026:56/1;2024:56/1;2023:56/3",
 ["What happens at the cathode during charging? PbSO4 is reduced to Pb. The 2023 MCQ had no correct option, so the mark was given to all. (2023)"],
 "Write the reactions that take place when a lead storage battery is recharged.",
 "PbSO4 changes back to Pb at one electrode and to PbO2 at the other.\nPbSO4 + 2e^- → Pb + SO4^2-\nPbSO4 + 2H2O → PbO2 + SO4^2- + 4H^+ + 2e^-\nOverall: 2PbSO4(s) + 2H2O(l) → Pb(s) + PbO2(s) + 2H2SO4(aq)",
 ["2PbSO4 + 2H2O → Pb + PbO2 + 2H2SO4/2PbSO4 PbO2 H2SO4"],"It is the discharge reaction written backwards.")
W(BA,'easy',1,"2026:56/2,56/3;2025:56/6,VI,VI C;2024:56/1;2023:56/2,56/C C,VI",
 ["MCQ: which cell has a constant voltage throughout its life: dry, mercury, Daniell or electrolytic cell? Mercury cell. (2025, 2023)"],
 "Why does a mercury cell give a constant potential throughout its life?",
 "The overall reaction does not involve any ion in solution whose concentration can change during its life.",
 ["no ion in solution/not involve any ion/ion/ions/ionic"],"Overall: Zn(Hg) + HgO(s) → ZnO(s) + Hg(l). Its potential is about 1.35 V.")
W(BA,'medium',3,"2026:56/1,56/7 C;2025:56/7;2023:56/C C",
 ["Write the anode and cathode reactions of a mercury cell. Anode: Zn(Hg) + 2OH^- → ZnO + H2O + 2e^-. Cathode: HgO + H2O + 2e^- → Hg + 2OH^-. (2026)","Why is a mercury cell better than a dry cell? It gives a constant potential. (2023)"],
 "What type of battery is a mercury cell? Why is it better than a dry cell? Write its overall reaction.",
 "It is a primary battery.\nIt gives a constant potential throughout its life, while the potential of a dry cell falls with use.\nOverall: Zn(Hg) + HgO(s) → ZnO(s) + Hg(l)",
 ["primary","constant potential/constant voltage/constant","Zn(Hg) + HgO → ZnO + Hg/HgO ZnO"],"The electrolyte is a paste of KOH and ZnO.")
W(BA,'medium',2,"2026:56/3,56/7 C",[],
 "Write the anode, cathode and overall reactions in a dry cell.",
 "Anode: Zn(s) → Zn^2+ + 2e^-\nCathode: MnO2 + NH4^+ + e^- → MnO(OH) + NH3\nOverall: Zn + 2MnO2 + 2NH4^+ → Zn^2+ + 2MnO(OH) + 2NH3",
 ["Zn → Zn2+ + 2e-/Zn Zn2+","MnO2 + NH4+ + e- → MnO(OH) + NH3/MnO2 NH4+"],"Mn goes from +4 to +3. The NH₃ formed combines with Zn²⁺ as [Zn(NH₃)₄]²⁺.")
W(BA,'easy',2,"2026:56/2,VI C;2024:56/1,56/3,56/S C,VI;2023:56/C C,VI C",
 ["Why is a lead storage cell called a secondary cell? It can be recharged by passing current in the opposite direction and used again. (2023)","MCQ: which of these is a secondary cell: dry, lead storage, mercury or Daniell cell? Lead storage cell. (2024)","MCQ: which cell is not rechargeable: dry cell, lead storage battery, Ni–Cd battery or fuel cell? Dry cell. (2023)"],
 "How do primary batteries differ from secondary batteries? Give one example of each.",
 "Primary battery: the reaction takes place only once. It cannot be recharged or used again. Example: dry cell or mercury cell.\nSecondary battery: it can be recharged by passing current in the opposite direction and used again. Example: lead storage battery or Ni–Cd cell.",
 ["cannot be recharged/not rechargeable/only once","can be recharged/rechargeable/recharged","dry cell/mercury cell/mercury","lead storage/Ni–Cd/Ni-Cd"],"Recharging works only when the products stay on the electrodes and the reaction can be reversed.")
W(BA,'easy',1,"2026:56/4",[],
 "Name the electrolyte used in (a) a dry cell (b) the H2–O2 fuel cell.",
 "(a) A moist paste of NH4Cl and ZnCl2\n(b) Concentrated aqueous KOH (or NaOH) solution",
 ["NH4Cl/ammonium chloride","KOH/NaOH/potassium hydroxide/sodium hydroxide"],"The dry cell is acidic (NH₄⁺ ions), while the fuel cell is basic.")
# ---------- Corrosion
W(CR,'medium',2,"2025:56/1,VI;2023:56/3,VI",
 ["The same with metals A and B (–2.37 V and –0.14 V): A is better. (2023)","The same with metals P and Q (–2.37 V and –0.14 V): P is better. (2025)"],
 "Which metal is better for coating the surface of iron to prevent corrosion, X or Y? Give the reason.\n(E°(X^2+/X) = –2.36 V, E°(Y^2+/Y) = –0.14 V, E°(Fe^2+/Fe) = –0.44 V)",
 "X is better.\nIts electrode potential is more negative than that of iron, so X is oxidised in place of iron and protects it.\nY has a higher electrode potential than iron. If its coating breaks, iron is oxidised first.",
 ["X","more negative/lower","oxidised in place of iron/X is oxidised/oxidised"],"X behaves like magnesium or zinc, and Y like tin.")
W(CR,'medium',2,"2025:56/2;2023:56/C C",
 ["Why are iron pipes usually coated with zinc? To prevent rusting: zinc is oxidised in preference to iron. (2023)"],
 "Why are iron pipes coated with zinc? Why does the iron not rust even when the zinc coating is broken?",
 "The zinc coating keeps air and moisture away from iron and prevents rusting.\nZinc has a more negative electrode potential than iron. If the coating breaks, zinc is oxidised in preference to iron and acts as the anode, so iron is still protected.",
 ["prevents rusting/rusting/corrosion","more negative electrode potential/more negative","zinc is oxidised/oxidised"],"Coating iron with zinc is called galvanisation.")
W(CR,'medium',1,"2026:56/4",[],
 "Why are magnesium blocks fixed to iron pipelines that carry water?",
 "Magnesium has a more negative electrode potential than iron, so it is oxidised more easily. It corrodes in place of iron and prevents the pipe from rusting.",
 ["oxidised more easily/magnesium is oxidised/oxidised","prevents rusting/rusting/corrosion"],"The iron acts as the cathode, so this is called sacrificial (cathodic) protection. The blocks are replaced when used up.")
W(CR,'easy',1,"2026:VI C;2024:56/5,VI;2023:56/4",
 ["MCQ: what kind of process is the corrosion of iron? An electrochemical process. (2023)"],
 "What is corrosion? What type of process is the corrosion of iron?",
 "Corrosion is the slow oxidation of a metal by air and moisture, which coats its surface with oxides or other salts.\nThe corrosion of iron (rusting) is an electrochemical process.",
 ["oxidation of metal/oxidation","air and moisture/moisture/water","electrochemical"],"On the iron surface: the anode spot gives Fe²⁺, and O₂ is reduced at the cathode spot with H⁺.")
P=S.build()
