# CBSE 12 Chemical Kinetics: PYQs from the official CBSE papers 2022-2026 (main, compartment, visually impaired).
from pqlib import Chap
RR,RL,OM,ZO,FO,PF,AR,CC=T=['Rate of a Reaction','Rate Law and Order','Order and Molecularity','Zero Order Reactions','First Order Reactions and Half-life','Pseudo First Order Reactions','Temperature and Arrhenius Equation','Catalyst and Collision Theory']
S=Chap('c12-3',T); W,M=S.W,S.M
ARR='e<sup>–E_a/RT</sup>'
# ---------- Rate of a reaction
W(RR,'easy',2,"2025:VI C;2024:VI C;2023:56/1;2022:56/1,56/4",
 ["Write two factors that affect the rate of a reaction. (2025, 2023)","What is average rate of reaction? The change in concentration of a reactant or product divided by the time interval taken. (2023)","What is meant by rate of a reaction? (2022)"],
 "Define rate of reaction. Write two factors that affect it.",
 "Rate of reaction is the change in concentration of a reactant or a product per unit time.\nFactors (any two):\n(1) Concentration of the reactants (pressure for gases)\n(2) Temperature\n(3) Catalyst\n(4) Surface area of the reactants",
 ["change in concentration/concentration","per unit time/unit time","temperature / catalyst / surface area/temperature"],"Unit of rate: mol L^-1 s^-1, or atm s^-1 for gases.")
M(RR,'medium',"2026:56/1,56/3;2023:56/2,VI",
 ["For 2A → 3B, what is +d[B]/dt? –(3/2) d[A]/dt. (2026)","For 2A → 3B, what is –d[A]/dt? +(2/3) d[B]/dt. (2023)","For 3A → 2B, what is –d[A]/dt? +(3/2) d[B]/dt. (2023)","For A + 2B → 3C + D, what is d[C]/dt? –(3/2) d[B]/dt. (2023)","For N2 + 3H2 → 2NH3, write the rate of reaction using NH3: +(1/2) Δ[NH3]/Δt. (2026)"],
 "For the reaction 3A → 2B, the rate +d[B]/dt is equal to:",
 ["–(3/2) d[A]/dt","–(1/3) d[A]/dt","–(2/3) d[A]/dt","+2 d[A]/dt"],2,
 "Rate = –(1/3) d[A]/dt = +(1/2) d[B]/dt. Multiply by 2: d[B]/dt = –(2/3) d[A]/dt.\nKey idea: Divide each rate of change by its own coefficient first, then make them equal.",["The coefficient goes in the denominator: 1/3 for A, not 3."])
W(RR,'medium',2,"2023:56/3,56/5;2022:56/2",
 ["N2 + 3H2 → 2NH3, NH3 forms at 3.6 × 10^-4 mol L^-1 s^-1. Rate of reaction = 1.8 × 10^-4 and rate of disappearance of H2 = 5.4 × 10^-4 mol L^-1 s^-1. (2022)","Same N2O5 reaction: [NO2] rises by 5 × 10^-3 mol L^-1 in 10 s. NO2 forms at 5 × 10^-4 and N2O5 is used up at 2.5 × 10^-4 mol L^-1 s^-1. (2023)","Same N2O5 reaction: N2O5 disappears at 1.4 × 10^-3 M s^-1. Rate of reaction = 7 × 10^-4 M s^-1. (2023)"],
 "In the reaction 2N2O5(g) → 4NO2(g) + O2(g), the concentration of N2O5 falls from 0.5 mol L^-1 to 0.4 mol L^-1 in 10 minutes. Calculate the average rate of the reaction and the rate of production of NO2 in this period.",
 "Average rate = –(1/2) Δ[N2O5]/Δt = –(1/2) × (0.4 – 0.5)/10\n= 0.005 mol L^-1 min^-1\nRate = (1/4) Δ[NO2]/Δt\nRate of production of NO2 = 4 × 0.005 = 0.02 mol L^-1 min^-1",
 ["0.005/5 × 10-3","0.02/2 × 10-2"],"Rate of reaction and rate of change of one substance are different unless its coefficient is 1.")
# ---------- Rate law and order
W(RL,'easy',3,"2026:56/5,56/7 C;2025:56/5,VI;2024:VI;2023:56/4,56/C C;2022:56/1,56/2",
 ["Rate = k[A][B]^2 and only [B] is doubled: the rate becomes 4 times. (2026, 2023)","Same rate law, [A] doubled and [B] halved: 2 × 1/4, so the rate becomes half. (2026 Compartment)","Second order in X, first order in Y, both doubled: 8 times. (2025, 2022)","First order in both X and Y, [X] made 2 times and [Y] 3 times: the rate becomes 6 times. (2025)"],
 "A reaction is first order in A and second order in B.\n(a) Write the differential rate equation.\n(b) How is the rate affected when the concentration of B is made three times?\n(c) How is the rate affected when the concentrations of both A and B are doubled?",
 "(a) –d[R]/dt = k[A][B]^2\n(b) Rate = k[A][3B]^2 = 9 k[A][B]^2, so the rate becomes 9 times.\n(c) Rate = k[2A][2B]^2 = 8 k[A][B]^2, so the rate becomes 8 times.",
 ["k[A][B]^2","9 times/nine times","8 times/eight times"],"Raise the change in concentration to the power of the order, then multiply the factors.")
W(RL,'easy',2,"2026:56/7 C;2025:56/1,56/2;2023:56/2,VI C,56/C C;2022:56/5",
 ["A → B is second order and [A] is made three times: B forms 9 times faster. (2026, 2025, 2023, 2022)","Second order, concentration reduced to half: the rate becomes 1/4 of the original. (2026, 2023)"],
 "A reaction is second order with respect to a reactant. How is the rate affected when the concentration of the reactant is (i) doubled, (ii) reduced to half?",
 "Rate = k[R]^2\n(i) Rate = k[2R]^2 = 4 k[R]^2, so the rate becomes 4 times.\n(ii) Rate = k[R/2]^2 = (1/4) k[R]^2, so the rate becomes one-fourth.",
 ["k[R]^2/k[A]^2/k[X]^2/second power/square","4 times/four times/quadruple","one-fourth/one fourth/quarter/1 4/0.25"],"Three times the concentration gives 3^2 = 9 times the rate.")
M(RL,'easy',"2026:VI,VI C;2024:56/2,56/3,56/5,56/S C;2023:56/4",
 ["Concentration 4 times, rate 16 times: order 2. (2024, 2023)","Concentration 4 times, rate 2 times: order 1/2. (2024 Compartment)","Elementary reaction P → Q, concentration 2 times, rate 8 times: order 3. (2024)","Concentration 3 times, rate 27 times: order 3. (2024)","Concentration 2 times, rate 2 times: order 1. (2026)"],
 "The rate of a reaction becomes eight times when the concentration of the reactant is made four times. What is the order of the reaction?",
 ["2.5","1.5","2.0","0.5"],1,
 "4^n = 8, that is (2^2)^n = 2^3, so 2n = 3 and n = 1.5.\nKey idea: Write (change in concentration) to the power n = change in rate.".replace('4^n','4<sup>n</sup>').replace(')^n',')<sup>n</sup>'),["8 is not 4 × 2 here: it is a power of 4, not a multiple."])
W(RL,'medium',3,"2025:56/5,56/6,56/S C;2023:56/5",
 ["[A], [B], rate: 0.1, 0.1, 0.05; 0.2, 0.1, 0.10; 0.1, 0.2, 0.05. Order 1 in A, 0 in B, overall 1. (2025)","A + 2B → C + 2D; [A], [B], rate: 0.10, 0.10, 3.0 × 10^-4; 0.30, 0.30, 9.0 × 10^-4; 0.10, 0.30, 3.0 × 10^-4; 0.20, 0.40, 6.0 × 10^-4. Order 1 in A, 0 in B; rate = k[A]. (2025 Compartment)","MCQ: [A], [B], rate: 0.03, 0.02, 1.89 × 10^-4; 0.03, 0.04, 1.89 × 10^-4; 0.06, 0.04, 7.56 × 10^-4. Order 2 in A, 0 in B. (2023)"],
 "Initial rates of the reaction A + B → product were measured (concentrations in mol L^-1, rate in mol L^-1 min^-1).\nExperiment 1: [A] = 0.01, [B] = 0.01, rate = 5 × 10^-3\nExperiment 2: [A] = 0.02, [B] = 0.01, rate = 1 × 10^-2\nExperiment 3: [A] = 0.01, [B] = 0.02, rate = 5 × 10^-3\nFind the order with respect to A and B, and the rate constant.",
 "Let rate = k[A]<sup>p</sup>[B]<sup>q</sup>\nExperiments 1 and 2: [B] is the same, [A] is doubled and the rate doubles, so p = 1.\nExperiments 1 and 3: [A] is the same, [B] is doubled and the rate does not change, so q = 0.\nRate = k[A]\nk = 5 × 10^-3/0.01 = 0.5 min^-1",
 ["p = 1/first order in A/order 1","q = 0/zero order in B/order 0","0.5"],"Compare two experiments in which only one concentration changes.")
W(RL,'hard',3,"2025:56/S C;2024:56/1;2023:56/3",
 ["2NO2 + F2 → 2NO2F; [NO2], [F2], rate in M min^-1: 0.2, 0.05, 6 × 10^-3; 0.4, 0.05, 1.2 × 10^-2; 0.8, 0.10, 4.8 × 10^-2. Order 1 in each, overall order 2. (2023)","2A + B → C + D; [A], [B], rate: 0.1, 0.1, 6.0 × 10^-3; 0.3, 0.2, 7.2 × 10^-2; 0.3, 0.4, 2.88 × 10^-1; 0.4, 0.1, 2.40 × 10^-2. Rate = k[A][B]^2, overall order 3. The paper printed 7.2 × 10^-3 in the second line, a misprint. (2025 Compartment)"],
 "Initial rates of the reaction 2NO(g) + Br2(g) → 2NOBr(g) were measured (concentrations in mol L^-1, rate in mol L^-1 s^-1).\nExperiment 1: [NO] = 0.05, [Br2] = 0.05, rate = 1.0 × 10^-3\nExperiment 2: [NO] = 0.05, [Br2] = 0.15, rate = 3.0 × 10^-3\nExperiment 3: [NO] = 0.15, [Br2] = 0.05, rate = 9.0 × 10^-3\n(a) Find the order with respect to NO and Br2.\n(b) Calculate the rate constant.\n(c) Find the rate when [NO] = 0.4 M and [Br2] = 0.2 M.",
 "(a) Experiments 1 and 2: [Br2] is 3 times and the rate is 3 times, so the order in Br2 is 1.\nExperiments 1 and 3: [NO] is 3 times and the rate is 9 times, so the order in NO is 2.\n(b) Rate = k[NO]^2[Br2]\nk = 1.0 × 10^-3/(0.05 × 0.05 × 0.05) = 8 L^2 mol^-2 s^-1\n(c) Rate = 8 × 0.4 × 0.4 × 0.2 = 0.256 mol L^-1 s^-1",
 ["order in NO is 2/NO 2","order in Br2 is 1/Br2 1","k = 8/8","0.256/2.56 × 10-1"],"The overall order is 2 + 1 = 3, so the unit of k is L^2 mol^-2 s^-1.")
W(RL,'medium',3,"2022:VI C",[],
 "The reaction between A and B is first order in A and zero order in B. Fill in the blanks (concentrations in M, rate in M min^-1).\nExperiment I: [A] = 0.1, [B] = 0.1, rate = 2.0 × 10^-2\nExperiment II: [A] = (i), [B] = 0.2, rate = 4.0 × 10^-2\nExperiment III: [A] = 0.4, [B] = 0.4, rate = (ii)\nExperiment IV: [A] = (iii), [B] = 0.2, rate = 2.0 × 10^-2",
 "Rate = k[A][B]^0 = k[A]\nFrom experiment I: k = 2.0 × 10^-2/0.1 = 0.2 min^-1\n(i) [A] = 4.0 × 10^-2/0.2 = 0.2 M\n(ii) Rate = 0.2 × 0.4 = 8.0 × 10^-2 M min^-1\n(iii) [A] = 2.0 × 10^-2/0.2 = 0.1 M",
 ["Rate = k[A]","0.2 M/0.2","8.0 × 10-2/0.08/8 × 10-2","0.1 M/0.1"],"Zero order in B means you can ignore the [B] values completely.")
M(RL,'easy',"2026:56/2;2024:VI;2023:56/1;2022:56/3,56/4",
 ["Rate = k[A][B]<sup>1/2</sup>: order 3/2. (2024)","Rate = k[A]^2[B]<sup>1/2</sup>: order 5/2. (2022)","Rate = k[A]<sup>1/2</sup>[B]<sup>3/2</sup>: order 2. (2022)","P + 2Q → products, rate = k[P]<sup>1/2</sup>[Q]: order 3/2. (2023)"],
 "The rate law of the reaction A + 2B → products is: rate = k[A]<sup>1/2</sup>[B]. What is the order of the reaction?",
 ["1.5","3","0.5","2"],0,
 "Order = sum of the powers in the rate law = 1/2 + 1 = 1.5.\nKey idea: Use the powers in the rate law, not the coefficients in the equation.",["3 comes from adding the coefficients 1 + 2: wrong method."])
W(OM,'medium',2,"2026:56/3",[],
 "The rate law of the reaction A + B → products is: rate = k[A][B]<sup>3/2</sup>. Write the overall order. Can this be an elementary reaction? Give the reason.",
 "Overall order = 1 + 3/2 = 5/2 (2.5).\nNo, it cannot be an elementary reaction. In an elementary reaction, order and molecularity are equal, and molecularity cannot be a fraction.",
 ["2.5/5 2","No","molecularity cannot be a fraction/cannot be fractional/fraction"],"A fractional order is a sign of a complex reaction.")
W(RL,'easy',2,"2026:56/2;2025:56/2,56/5,56/7,VI;2024:56/1;2023:56/1,VI C,56/C C;2022:56/1,56/5,56/6 C",
 ["Unit of k for a zero order reaction: mol L^-1 s^-1. (2026, 2025, 2024, 2023, 2022)","Identify the order from the unit L mol^-1 s^-1: second order. (2025, 2022)","Identify the order from the unit s^-1: first order. (2025)"],
 "Write the unit of the rate constant for (i) a zero order, (ii) a first order and (iii) a second order reaction.",
 "Unit of k = (mol L^-1)<sup>1–n</sup> s^-1, where n is the order.\n(i) Zero order: mol L^-1 s^-1\n(ii) First order: s^-1\n(iii) Second order: mol^-1 L s^-1",
 ["mol L^-1 s^-1/M s^-1/mol L s","s^-1/per second/1 s","mol^-1 L s^-1/L mol^-1 s^-1/M^-1 s^-1/L mol s"],"Only for zero order is the unit of k the same as the unit of rate.")
W(RL,'easy',2,"2026:56/5;2025:56/4,56/6;2024:56/4,56/5",
 ["MCQ: what is the order of A + 2B → C + D? It cannot be predicted, because order is found by experiment. (2024)","Assertion–Reason: order can be zero or a fraction; order cannot be found from the balanced equation. Both true, but R does not explain A. (2025)"],
 "Define order of a reaction. Why can the order not be found from the balanced chemical equation?",
 "Order is the sum of the powers of the concentrations of the reactants in the rate law expression.\nThe powers in the rate law are found by experiment. They may or may not be equal to the coefficients in the balanced equation, because many reactions take place in more than one step.",
 ["sum of powers/sum of the powers","rate law","experiment/experimentally"],"Order can be 0, 1, 2, 3 or a fraction.")
W(RL,'easy',2,"2025:56/2,56/5",
 ["Define rate constant. (2025)"],
 "What is meant by the rate law and the rate constant of a reaction?",
 "Rate law: the expression that gives the rate of a reaction in terms of the molar concentrations of the reactants, each raised to a power found by experiment.\nRate constant: the rate of the reaction when the molar concentration of each reactant is unity (1 mol L^-1).",
 ["molar concentrations of reactants/concentration","raised to a power/power","unity/1 mol L^-1/one"],"Rate = k[A]<sup>x</sup>[B]<sup>y</sup>. When [A] = [B] = 1, rate = k.")
W(RL,'medium',2,"2025:56/4;2024:56/2",
 ["MCQ: for rate = k[A]^2[B2], how can the value of k be increased? Only by increasing the temperature, not the concentrations. (2024)"],
 "H2(g) and I2(g) react in a sealed container at constant temperature. The rate law is: rate = k[H2][I2]. What happens to the rate and to the rate constant when 1 mol of H2 is added?",
 "The rate increases, because the concentration of H2 increases and rate is proportional to [H2].\nThe rate constant stays the same, because k does not depend on concentration. It depends on temperature.",
 ["rate increases/increases","rate constant stays the same/remains same/no change/unchanged/constant"],"Change k by changing the temperature or by adding a catalyst.")
W(RL,'hard',2,"2026:56/1",[],
 "The reaction 2A + B → 2C takes place in one step. How will its rate change if the volume of the vessel is reduced to one-third? Will the order change?",
 "It is an elementary reaction, so rate = k[A]^2[B].\nWhen the volume becomes one-third, each concentration becomes 3 times.\nNew rate = k[3A]^2[3B] = 27 k[A]^2[B]\nThe rate becomes 27 times.\nThe order does not change; it is still 3.",
 ["k[A]^2[B]","concentration becomes 3 times/3 times","27 times/27","order does not change/remains same/no change"],"Only for a one-step reaction can you write the powers from the equation.")
# ---------- Order and molecularity
W(OM,'easy',2,"2026:VI;2025:56/5;2024:56/1,VI;2023:VI;2022:56/3,VI,56/6 C,VI C",
 ["Write one difference between order and molecularity. (2022)","How are order and molecularity different for complex reactions? Order applies to them; molecularity has no meaning for them. (2024, 2022)"],
 "Write two differences between order and molecularity of a reaction.",
 "Any two:\n(1) Order is found by experiment; molecularity is a theoretical value taken from the step.\n(2) Order can be zero or a fraction; molecularity cannot be zero or a fraction.\n(3) Order applies to elementary and complex reactions; molecularity applies only to elementary reactions.",
 ["experiment/experimental/determined experimentally","zero or a fraction/fraction/fractional","elementary"],"Both can be equal only in an elementary reaction.")
W(OM,'medium',2,"2026:56/3;2025:56/1,56/6,56/7,VI C;2024:56/3;2023:56/3,56/5;2022:56/1",
 ["Can we determine the order and molecularity of a complex reaction? Order yes; molecularity has no meaning. (2022)","For which reactions are order and molecularity the same? Elementary reactions. (2025)","Assertion–Reason: order applies to elementary and complex reactions; molecularity has no meaning for complex reactions, or order is an experimental quantity. Both true, but R does not explain A. (2026, 2023)","Assertion–Reason: order applies only to complex reactions, not to elementary ones; order is an experimental quantity. A is false, R is true. (2026)","Assertion–Reason: order and molecularity are always the same (for complex reactions); order is found by experiment, or the slowest step is rate determining. A is false, R is true. (2024, 2023)","Assertion–Reason: molecularity is found by experiment; it applies only to elementary reactions. A is false, R is true. (2025)"],
 "Why is molecularity applicable only to elementary reactions, while order is applicable to elementary as well as complex reactions?",
 "A complex reaction takes place in many steps. Each step has its own molecularity, so one molecularity for the overall reaction has no meaning.\nOrder is found by experiment and is decided by the slowest step, so it can be given for elementary and complex reactions.",
 ["many steps/more than one step/steps/series of steps","no meaning/meaningless/different molecularity","experiment/experimentally","slowest step/slowest"],"Molecularity is counted for one step at a time.")
M(OM,'easy',"2026:56/2;2025:56/2",
 ["Which statement is false: the rate of a zero order reaction does not depend on initial concentration; its half-life is inversely proportional to k; molecularity may be zero; for first order t₁/₂ = 0.693/k? 'Molecularity may be zero' is false. (2025)"],
 "Which statement about molecularity is correct?",
 ["It is an experimental quantity.","It can be zero or a fraction.","Values above three are very common.","It has no meaning for a complex reaction."],3,
 "Molecularity counts the species that collide in one step, so it is a whole number (1, 2 or rarely 3) and has meaning only for an elementary reaction.\nKey idea: Think of how many particles must collide together in one step.",["Zero and fractional values are possible for order, not for molecularity."])
W(OM,'easy',1,"2025:56/2;2024:56/1,56/4;2023:56/4",
 ["MCQ: the number of molecules that react with each other in an elementary reaction is a measure of what? Molecularity. (2025, 2023)"],
 "Define molecularity of a reaction.",
 "Molecularity is the number of reacting species (atoms, ions or molecules) taking part in an elementary reaction, which must collide simultaneously to bring about the reaction.",
 ["number of reacting species/number of molecules","elementary","collide simultaneously/collide/simultaneous collision"],"Decomposition of NH4NO2 is unimolecular; 2HI → H2 + I2 is bimolecular.")
W(OM,'easy',2,"2026:56/2;2025:56/S C;2023:56/1",
 ["Assertion–Reason: the molecularity of 2HI → H2 + I2 is 2; two molecules collide simultaneously. Both true, and R explains A. (2026)","Assertion–Reason: the molecularity of H2 + Br2 → 2HBr appears to be 2; two molecules of the reactants take part in the given elementary reaction. Both true, and R explains A. (2025, 2023)"],
 "The reaction 2HI → H2 + I2 takes place in one step. What is its molecularity? Give the reason.",
 "The molecularity is 2 (bimolecular). It is an elementary reaction in which two molecules of HI must collide simultaneously.",
 ["2/bimolecular/two","two molecules / collide/two molecules collide"],"In a one-step reaction, add the coefficients of the reactants to get the molecularity.")
W(OM,'easy',2,"2026:56/4,56/7 C;2025:56/1;2024:56/4;2023:56/3,VI C;2022:56/1",
 ["What is meant by a complex reaction? (2026, 2024, 2022)","True or false: a complex reaction is a sequence of elementary reactions, and its slowest step is rate determining. True. (2023)","Assertion–Reason: the order of a complex reaction is given by the slowest step; order is an experimental quantity. Both true, but R does not explain A. (2026)","Assertion–Reason: the order of a complex reaction is given by the fast step; order is found by experiment. A is false, R is true. (2026)","Assertion–Reason: the order of a complex reaction is given by the slowest step; order is not applicable to a complex reaction. A is true, R is false. (2026)"],
 "(a) What is a complex reaction?\n(b) What is the rate determining step?",
 "(a) A reaction that takes place in a sequence of elementary steps, not in one step, is a complex reaction.\n(b) The slowest step of a complex reaction is the rate determining step. The overall rate depends on it.",
 ["sequence of steps/series of steps/more than one step/steps","slowest step/slowest"],"The order of a complex reaction is also decided by its slowest step.")
W(OM,'medium',3,"2026:56/4;2025:56/4;2024:VI C;2023:56/C C",
 ["MCQ: molecularity of the two steps: 2 and 2. (2023)","Which step is rate determining? The slow step, step I. (2024)","Write the overall order and molecularity. Order 2; molecularity 2 (bimolecular slow step). (2025)"],
 "Decomposition of H2O2 in alkaline medium is catalysed by I^-: 2H2O2 → 2H2O + O2\nStep I: H2O2 + I^- → H2O + IO^- (slow)\nStep II: H2O2 + IO^- → H2O + I^- + O2 (fast)\n(a) Write the rate law.\n(b) What is the order with respect to H2O2 and I^-, and the overall order?\n(c) What is the molecularity of step II?",
 "(a) The slow step decides the rate: rate = k[H2O2][I^-]\n(b) Order is 1 in H2O2 and 1 in I^-. Overall order = 2.\n(c) Molecularity of step II = 2 (H2O2 and IO^- collide).",
 ["k[H2O2][I^-]","overall order = 2/overall order 2/second order","molecularity 2/bimolecular/molecularity of step II = 2"],"Do not use the overall equation: it would wrongly give rate = k[H2O2]^2.")
# ---------- Zero order
W(ZO,'easy',2,"2026:56/4;2025:56/5;2024:56/1,VI;2023:56/1",
 ["MCQ: the rate of a zero order reaction does not depend on what? The concentration of the reactant. (2024)","What happens to the rate of a zero order reaction as it goes on? It stays constant: rate = k. (2023)","Write the rate law for 2HI → H2 + I2 when the order is zero: rate = k[HI]^0 = k. (2025)"],
 "What is a zero order reaction? Give one example.",
 "A reaction whose rate does not depend on the concentration of the reactant is a zero order reaction: rate = k[R]^0 = k.\nExample: decomposition of NH3 on a hot platinum surface (or of HI on a gold surface).",
 ["does not depend on concentration/independent of concentration","NH3 on platinum / HI on gold/ammonia on platinum/platinum/gold/photochemical/H2 + Cl2/hydrogen and chlorine"],"The metal surface is full of molecules, so adding more reactant does not change the rate.")
M(ZO,'easy',"2023:56/1",[],
 "The reaction H2(g) + Cl2(g) → 2HCl(g) takes place in the presence of light (hν). What is its order?",
 ["0","1","2","3"],0,
 "This photochemical reaction is a zero order reaction: its rate does not depend on the concentrations of H2 and Cl2. The marking scheme gave the mark for any option.\nKey idea: Light, not concentration, controls the rate.",["Adding the coefficients 1 + 1 = 2 is wrong: this is not a one-step reaction."])
M(ZO,'easy',"2025:56/6;2024:56/5,VI C;2023:56/3,56/5,VI",
 ["Assertion–Reason: for a zero order reaction the units of k and rate are the same; the rate does not depend on concentration. Both true, and R explains A, because rate = k[R]^0 = k. The marking schemes of the main papers accepted both choices; the 2024 Compartment scheme took R as not explaining A. (2024, 2023)"],
 "For which reaction are the units of rate and rate constant the same?",
 ["First order","Second order","Zero order","Third order"],2,
 "For zero order, rate = k[R]^0 = k. So k has the unit of rate, mol L^-1 s^-1.\nKey idea: Put each order in rate = k[R]<sup>n</sup> and see when the concentration term disappears.")
W(ZO,'easy',2,"2025:56/5;2024:56/1,56/4;2023:56/2;2022:56/6 C",
 ["Write the unit of k for this reaction: mol L^-1 s^-1. (2024, 2022)","MCQ: slope and intercept of this graph: slope = –k, intercept = [R]0. (2024)","MCQ: slope of [R] against time for a zero order reaction: –k. (2023)","MCQ: which order gives this graph, with k = –slope? Zero order. (2025)"],
 "For a reaction R → P, the graph of [R] (y-axis) against time (x-axis) is a straight line that starts at [R]0 and slopes down.\n(a) Predict the order of the reaction.\n(b) What is the slope of the line?",
 "(a) Zero order, because [R] = –kt + [R]0 is the equation of a straight line.\n(b) Slope = –k (minus k)",
 ["zero order/zero/zero-order","-k/minus k/negative of k/negative"],"For first order, [R] against time is a curve; ln[R] against time is the straight line.")
W(ZO,'easy',1,"2023:56/4;2022:56/5",
 ["MCQ: choose the rate equation of a zero order reaction A → products: k = ([A]0 – [A])/t. (2023)"],
 "Write the integrated rate equation for a zero order reaction.",
 "k = ([R]0 – [R])/t\nor [R] = –kt + [R]0\nwhere [R]0 is the initial concentration and [R] is the concentration at time t.",
 ["[R]0 – [R]/[R] = –kt + [R]0/[R]0 - [R]/[R] = -kt + [R]0/[A]0 - [A]/[A] = -kt + [A]0/kt"],"There is no log and no 2.303 in the zero order equation.")
M(ZO,'easy',"2024:56/2;2023:56/4,56/C C",
 ["Write the relation between the rate constant and half-life of a zero order reaction. (2023)"],
 "What is the half-life of a zero order reaction? ([R]0 = initial concentration, k = rate constant)",
 ["0.693/k","[R]0/2k","2k/[R]0","1/(k[R]0)"],1,
 "At t = t₁/₂, [R] = [R]0/2. So t₁/₂ = ([R]0 – [R]0/2)/k = [R]0/2k.\nKey idea: Put [R] = [R]0/2 in k = ([R]0 – [R])/t.",["0.693/k is for first order."])
M(ZO,'medium',"2023:56/3,56/4",
 ["The initial concentration of a zero order reaction is reduced to one-fourth: the half-life also becomes one-fourth. (2023)"],
 "The half-life of a reaction is doubled when the initial concentration is doubled. What is the order of the reaction?",
 ["1","2","0","4"],2,
 "For zero order, t₁/₂ = [R]0/2k, so t₁/₂ is directly proportional to [R]0.\nKey idea: Check which half-life formula has [R]0 in the numerator.",["For first order, the half-life would not change."])
W(ZO,'medium',2,"2025:56/2",[],
 "The rate constant of a zero order reaction A → P is 0.0030 mol L^-1 s^-1. How long will it take for [A] to fall from 0.10 M to 0.075 M?",
 "For zero order: t = ([A]0 – [A])/k\nt = (0.10 – 0.075)/0.0030\nt = 0.025/0.0030 = 8.3 s",
 ["0.10 – 0.075/0.025/0.10 - 0.075","8.3/8.33"],"The unit mol L^-1 s^-1 of k also tells you that the order is zero.")
W(ZO,'medium',2,"2025:56/2",[],
 "The decomposition of NH3 on a platinum surface is a zero order reaction. What are the rates of production of N2 and H2 if k = 2.5 × 10^-4 mol L^-1 s^-1?",
 "2NH3 → N2 + 3H2\nZero order, so rate = k = 2.5 × 10^-4 mol L^-1 s^-1\nRate = Δ[N2]/Δt = (1/3) Δ[H2]/Δt\nRate of production of N2 = 2.5 × 10^-4 mol L^-1 s^-1\nRate of production of H2 = 3 × 2.5 × 10^-4 = 7.5 × 10^-4 mol L^-1 s^-1",
 ["rate = k","2.5 × 10-4","7.5 × 10-4"],"No concentration of NH3 is given because it is not needed for zero order.")
# ---------- First order
M(FO,'medium',"2026:56/7 C;2025:56/7;2024:56/2;2023:56/2",
 ["The graph of ln[R] against time is a straight line that starts at ln[R]0 and slopes down. Order: first; slope: –k. (2026)","log[R] against time is a straight line with slope –1.25 s^-1: first order. (2024)"],
 "What is the slope of the graph of ln[R] against time for a first order reaction?",
 ["+k","–k/2.303","+k/2.303","–k"],3,
 "ln[R] = –kt + ln[R]0 has the form y = mx + c, so the slope is –k and the intercept is ln[R]0.\nKey idea: Write the first order equation as y = mx + c.",["–k/2.303 is the slope when log[R] is plotted, not ln[R]."])
W(FO,'medium',2,"2025:56/6;2023:56/2;2022:56/5",
 ["MCQ: slope of log([R]0/[R]) against time for a first order reaction: +k/2.303. (2023)","Also write the relation between k and t₁/₂ for this reaction: t₁/₂ = 0.693/k. (2022)"],
 "The graph of log([R]0/[R]) on the y-axis against time on the x-axis is a straight line rising from the origin.\n(a) What is the order of the reaction?\n(b) What is the slope of the line?",
 "(a) First order\n(b) log([R]0/[R]) = (k/2.303) t, so the slope = k/2.303",
 ["first order/first/first-order","k ÷ 2.303/k 2.303"],"This line goes up, so its slope is positive. The line of ln[R] goes down.")
W(FO,'easy',2,"2026:56/1,56/3;2025:56/2,VI;2024:56/3;2023:56/5;2022:56/6 C",
 ["MCQ: which graph is for first order? t₁/₂ against [R]0 is a horizontal straight line. (2026)","MCQ: t₁/₂ of decomposition of NH3 is 80 min at 704, 75 and 34.5 torr: first order. (2026)","MCQ: initial concentration doubled, half-life unchanged: first order. (2024)","Assertion–Reason: in a first order reaction, doubling the concentration doubles the half-life; half-life does not depend on the initial concentration. A is false, R is true. (2025)","Assertion–Reason: half-life is the time in which concentration falls to half; in first order, doubling the concentration doubles the half-life. A is true, R is false. (2023)"],
 "For a reaction R → P, the half-life does not depend on the initial concentration of R. What is the order of the reaction? Give the reason.",
 "First order.\nFor a first order reaction t₁/₂ = 0.693/k. There is no concentration term in it, so the half-life is constant.",
 ["first order/first/first-order","0.693","no concentration term/independent of concentration/constant"],"For zero order the half-life is proportional to [R]0.")
W(FO,'easy',2,"2025:56/2;2024:56/4;2023:56/5,56/C C;2022:56/5",
 ["Write the relation between k and t₁/₂ for a first order reaction. (2023, 2022)"],
 "Define half-life of a reaction. Write its relation with the rate constant for a first order reaction.",
 "Half-life is the time in which the concentration of a reactant is reduced to half of its initial concentration.\nFor a first order reaction: t₁/₂ = 0.693/k",
 ["time","half of its initial concentration/half/one half","0.693"],"It comes from t = (2.303/k) log 2 = 0.693/k.")
M(FO,'easy',"2026:56/5,VI C;2025:56/S C;2024:56/2,56/3;2023:56/1",
 ["t₁/₂ = 2772 s: k = 2.5 × 10^-4 s^-1. (2025)","k = 3 min^-1: t₁/₂ = 0.231 min. (2024)","k = 2.31 × 10^-6 s^-1: t₁/₂ = 3 × 10^5 s. (2026)","t₁/₂ = 30 min: k = 2.31 × 10^-2 min^-1. The paper printed 2.31 × 10^-3 by mistake, and marks were given for any option. (2023)"],
 "The half-life of a first order reaction is 1386 s. What is its rate constant?",
 ["5.0 × 10^-3 s^-1","5.0 × 10^-4 s^-1","5.0 × 10^-5 s^-1","5.0 × 10^-2 s^-1"],1,
 "k = 0.693/t₁/₂ = 0.693/1386 = 5.0 × 10^-4 s^-1.\nKey idea: For first order, t₁/₂ × k = 0.693.",["Watch the power of ten: 0.5 × 10^-3 is the same as 5.0 × 10^-4."])
W(FO,'medium',2,"2025:56/4",
 ["Same question with [A] = 0.88, 0.44, 0.22, 0.11 M at 0, 1, 2, 3 hours: first order. (2025)"],
 "The concentration of A in a decomposition reaction was measured.\nTime 0 h: 0.40 M\nTime 1 h: 0.20 M\nTime 2 h: 0.10 M\nTime 3 h: 0.05 M\nPredict the order and write the rate law.",
 "The concentration becomes half in every 1 hour, so the half-life is constant (1 h).\nA constant half-life means a first order reaction.\nRate = k[A]",
 ["half / half-life is constant/half/half-life/halved","first order/order 1/first-order","k[A]"],"For zero order, [A] would fall by the same amount each hour, not by the same fraction.")
M(FO,'easy',"2026:56/4",[],
 "The rate of a first order reaction is 5.6 × 10^-4 mol L^-1 s^-1 when the concentration of the reactant is 0.2 mol L^-1. What is the rate constant?",
 ["2.8 × 10^-3 s^-1","2.8 × 10^-4 s^-1","5.6 × 10^-3 s^-1","2.8 × 10^-5 s^-1"],0,
 "Rate = k[R], so k = 5.6 × 10^-4/0.2 = 2.8 × 10^-3 s^-1.\nKey idea: Use the rate law, not the integrated equation, when the rate itself is given.",["Dividing by 2 in place of 0.2 gives 2.8 × 10^-4."])
W(FO,'medium',3,"2026:VI;2023:56/3;2022:56/1,56/4,56/6 C",
 ["t₁/₂ = 60 min, time for 90%: 199.4 min. (2023)","50% in 77.78 min, time for 30%: 40 min. (2022)","50% in 24 min, time for 25%: 9.97 min. (2022)","50% in 20 min, time for 75%: 40 min, which is two half-lives. (2026)"],
 "A first order reaction is 50% complete in 40 minutes. Calculate the time needed for 90% completion. (log 10 = 1)",
 "k = 0.693/t₁/₂ = 0.693/40 = 0.0173 min^-1\nFor 90% completion, [R]0 = 100 and [R] = 10\nt = (2.303/k) log(100/10)\nt = (2.303 × 40/0.693) × 1 = 132.9 min",
 ["k = 0.0173/0.0173/0.693","132.9/133/132"],"[R] is what is left: 100 – 90 = 10, not 90.")
W(FO,'medium',3,"2026:56/3;2022:56/3",
 ["t₁/₂ of <sup>14</sup>C = 6930 years and the wood has 75% of the <sup>14</sup>C of a living tree: age = about 2879 years. (2022)"],
 "The half-life of a radioactive element is 1.5 × 10^10 years. Calculate the time in which its activity falls to 75% of the original value. (log 2 = 0.30, log 3 = 0.48, log 4 = 0.60)",
 "Radioactive decay is first order.\nk = 0.693/(1.5 × 10^10) year^-1\nt = (2.303/k) log(100/75) = (2.303/k) (log 4 – log 3)\nt = (2.303 × 1.5 × 10^10/0.693) × (0.60 – 0.48)\nt = 5.98 × 10^9 years",
 ["first order/0.693/first-order","log 4 – log 3/log 4 log 3","5.98 × 10^9/5.98/6 × 10^9/5.9"],"The activity falls to 75%, so 75% is left. It does not fall by 75%.")
W(FO,'hard',3,"2026:56/7 C;2024:56/3,56/5;2022:56/2,VI",
 ["25% complete in 30 min: k = 9.6 × 10^-3 min^-1, t₁/₂ = 72.2 min. (2022)","75% complete in 30 min: t₁/₂ = 15 min. (2022)","75% complete in 40 min: k = 0.0345 min^-1. (2024)","20% complete in 10 min: k = 0.023 min^-1; 80% complete in 70 min. (2026)"],
 "A first order reaction is 25% complete in 40 minutes. Calculate the rate constant. In what time will it be 80% complete? (log 3 = 0.48, log 4 = 0.60, log 5 = 0.69)",
 "k = (2.303/t) log([R]0/[R]) = (2.303/40) log(100/75)\nk = (2.303/40) (log 4 – log 3) = (2.303/40) × 0.12 = 6.9 × 10^-3 min^-1\nFor 80% completion, [R] = 20\nt = (2.303/k) log(100/20) = (2.303/0.0069) log 5\nt = (2.303/0.0069) × 0.69 = 230 min",
 ["log 4 – log 3/log 4 log 3","6.9 × 10-3/0.0069","log 5","230/230.3"],"Find k first from the given data, then use it for the second part.")
W(FO,'medium',2,"2026:56/2;2024:56/2,56/S C;2022:56/3,56/4,VI C",
 ["k = 2 × 10^-3 s^-1, 6 g to 2 g: 549 s. (2022)","k = 1 × 10^-3 s^-1, 5 g to 3 g: 511 s. (2022)","k = 40 s^-1, concentration to 1/10: 0.058 s. (2022)","k = 1.25 × 10^-3 s^-1, 5 g to 2.5 g: about 554 s. (2024)","k = 2.3 × 10^-3 s^-1, three-fourths of an acid decomposed: about 603 s. (2024)"],
 "The rate constant of a first order reaction is 2.54 × 10^-3 s^-1. Calculate the time needed for three-fourths of the reactant to decompose. (log 4 = 0.60)",
 "Three-fourths has decomposed, so one-fourth is left: [R] = [R]0/4\nt = (2.303/k) log([R]0/[R]) = (2.303/k) log 4\nt = (2.303/(2.54 × 10^-3)) × 0.60 = 544 s",
 ["log 4","544/543"],"Mass can be used in place of concentration, because only the ratio is needed.")
W(FO,'medium',3,"2026:56/2;2025:56/4",
 ["Concentration falls from 0.6 to 0.2 mol L^-1 in 5 min: k = 0.22 min^-1. (2026)"],
 "N2O5(g) → 2NO2(g) + ½O2(g) is a first order reaction. The initial concentration of N2O5 was 1.2 × 10^-2 mol L^-1 and after 60 minutes it was 0.2 × 10^-2 mol L^-1. Calculate the rate constant at 318 K. (log 6 = 0.778)",
 "k = (2.303/t) log([R]0/[R])\nk = (2.303/60) log(1.2 × 10^-2/0.2 × 10^-2)\nk = (2.303/60) log 6 = (2.303/60) × 0.778\nk = 0.0299 min^-1",
 ["2.303","log 6","0.0299/0.0298/2.98 × 10-2/2.99 × 10-2/0.03"],"Time is in minutes, so k is in min^-1.")
W(FO,'hard',3,"2026:56/1;2025:56/7;2023:56/4",
 ["Same reaction: total pressure 0.30 atm at 0 s and 0.50 atm at 30 s: p(C2H5Cl) left = 0.10 atm, k = 0.0368 s^-1. (2026)","2N2O5(g) → 2N2O4(g) + O2(g): total pressure 0.5 atm at 0 s and 0.625 atm at 100 s. The rise x = 0.125 is p(O2), so p(N2O5) left = 0.5 – 2x = 0.25 atm and k = 6.93 × 10^-3 s^-1. (2025)"],
 "The first order decomposition C2H5Cl(g) → C2H4(g) + HCl(g) was followed at constant volume. The total pressure was 0.4 atm at the start and 0.6 atm after 100 s. Calculate the rate constant. (log 2 = 0.3010)",
 "Let the pressure of C2H5Cl fall by x.\nTotal pressure = (0.4 – x) + x + x = 0.4 + x = 0.6, so x = 0.2 atm\nPressure of C2H5Cl left = 0.4 – 0.2 = 0.2 atm\nk = (2.303/t) log(p_0/p) = (2.303/100) log(0.4/0.2)\nk = (2.303/100) × 0.3010 = 6.93 × 10^-3 s^-1",
 ["x = 0.2/0.2 atm/0.2","2.303","6.93 × 10-3/0.00693/6.9 × 10-3"],"Do not put the total pressure in the log. Use the pressure of the reactant only.")
W(FO,'medium',2,"2026:VI C;2025:VI C;2024:56/5,VI;2023:56/5",
 ["For a first order reaction derive the relation t(99%) = 2 t(90%). (2023)"],
 "For a first order reaction, show that the time for 99% completion is twice the time for 90% completion. (log 10 = 1)",
 "t = (2.303/k) log([R]0/[R])\nt(99%) = (2.303/k) log(100/1) = (2.303/k) × 2\nt(90%) = (2.303/k) log(100/10) = (2.303/k) × 1\nSo t(99%) = 2 × t(90%)",
 ["log 100/2.303","t(99%) = 2 × t(90%)/2 t(90%)/twice/double"],"Write the general equation first; it carries half a mark.")
W(FO,'medium',3,"2026:56/7 C;2024:56/4",
 ["Find the ratio of the time for three-fourths completion to the time for half completion: log 4/log 2 = 2 : 1. (2026)"],
 "Show that the time needed for 99.9% completion of a first order reaction is 10 times its half-life. (log 2 = 0.3010, log 10 = 1)",
 "t = (2.303/k) log([R]0/[R])\nt(99.9%) = (2.303/k) log(100/0.1) = (2.303/k) × 3 = 6.909/k\nt₁/₂ = (2.303/k) log 2 = 0.693/k\nt(99.9%)/t₁/₂ = 6.909/0.693 = 10 (nearly)\nSo t(99.9%) = 10 × t₁/₂",
 ["6.909/6.9/log 1000","0.693","10"],"Check: ten half-lives leave 1/1024 of the reactant, about 0.1%.")
# ---------- Pseudo first order
W(PF,'easy',2,"2026:56/7 C;2025:56/2;2024:VI C;2023:56/1,56/2,56/C C",
 ["Give an example of a pseudo first order reaction. (2026)"],
 "What is a pseudo first order reaction? Give one example.",
 "A reaction that appears to be of higher order but follows first order kinetics, because one reactant is present in large excess, is a pseudo first order reaction.\nExample: hydrolysis of an ester (or of cane sugar) in acidic medium, with excess water.\nCH3COOC2H5 + H2O → CH3COOH + C2H5OH",
 ["higher order/appears to be of higher order/bimolecular/second order/excess","first order/first-order","hydrolysis of ester / cane sugar/hydrolysis/inversion/sucrose"],"'Pseudo' means false: the order looks like 1 but the molecularity is 2.")
W(PF,'easy',2,"2026:56/4;2025:56/4,56/7;2024:56/1,56/3",
 ["Account for: a bimolecular reaction may be kinetically of first order under a specified condition. (2025)"],
 "State the condition under which a bimolecular reaction is kinetically of first order. Give an example.",
 "When one of the two reactants is in large excess. Its concentration hardly changes, so the rate depends only on the other reactant.\nExample: acid hydrolysis of ethyl acetate in excess water; rate = k[CH3COOC2H5].",
 ["one reactant in excess/excess/large excess","hydrolysis / ethyl acetate/hydrolysis/inversion/sucrose/cane sugar"],"Molecularity stays 2; only the order becomes 1.")
W(PF,'medium',2,"2026:VI C;2025:56/6,VI C;2023:VI C",
 ["Assertion–Reason: hydrolysis of an ester follows first order kinetics; the concentration of water hardly changes during the reaction. Both true, and R explains A. (2026, 2025)","Assertion–Reason: hydrolysis of an ester in acidic medium is second order; for a complex reaction the slowest step gives the order. A is false, R is true. (2023)"],
 "For CH3COOCH3 + H2O → CH3COOH + CH3OH in acid, rate = k[CH3COOCH3][H2O]^0. What is the effect on the rate if (i) the concentration of CH3COOCH3 is doubled, (ii) the concentration of H2O is doubled? Why is the order in water zero?",
 "(i) The rate is doubled (first order in the ester).\n(ii) The rate does not change (zero order in water).\nWater is present in large excess, so its concentration remains almost constant during the reaction.",
 ["doubled/doubles/twice","does not change/no effect/unchanged/no change","excess/almost constant/constant"],"Anything raised to the power zero is 1, so [H2O]^0 = 1.")
W(PF,'medium',3,"2024:56/S C",
 ["Same three parts for CH3COOC2H5 + H2O (excess) → CH3COOH + C2H5OH in acid: rate = k[CH3COOC2H5]; molecularity 2, order 1; pseudo first order. (2024)"],
 "Hydrolysis of sucrose in acid: C12H22O11 + H2O (excess) → C6H12O6 (glucose) + C6H12O6 (fructose)\nWrite (a) the rate law, (b) the molecularity and order, (c) the name given to such reactions.",
 "(a) Rate = k[C12H22O11]\n(b) Molecularity = 2, order = 1\n(c) Pseudo first order reactions",
 ["k[C12H22O11]","molecularity = 2/molecularity 2","order = 1/order 1/first order/first-order","pseudo first order/pseudo"],"Water is left out of the rate law because it is in excess.")
M(PF,'medium',"2026:56/5,56/7 C;2025:VI;2023:56/3",
 ["Rate = k[A][B]^2 and A is in large excess: overall order 2. (2026)","First order in A, second order in B, and A is taken in excess: the rate depends only on B, so the reaction becomes second order. (2026 Compartment)"],
 "The rate law of the reaction A + B → products is: rate = k[A][B]. What will the order be if B is taken in large excess?",
 ["2","0","It cannot be predicted","1"],3,
 "The concentration of B hardly changes, so k[B] is a constant. Rate = k′[A], which is first order.\nKey idea: A reactant in large excess drops out of the rate law.",["The rate does not become zero order: it still depends on A."])
M(PF,'medium',"2025:56/6",[],
 "The value of the rate constant of a pseudo first order reaction:",
 ["depends only on temperature","depends on the concentration of the reactant in small amount","depends on the concentration of the reactant in large excess","does not depend on the concentration of any reactant"],2,
 "For ester + water: rate = k[ester][H2O] = k′[ester], where k′ = k[H2O]. So k′ includes the concentration of the reactant in excess.\nKey idea: Write k′ in terms of the true rate constant k.",["A true rate constant depends only on temperature, but k′ is not a true rate constant."])
# ---------- Temperature
W(AR,'medium',2,"2025:56/1;2023:56/5;2022:56/3",
 ["What is the effect of temperature on the rate constant? It increases with temperature; it nearly doubles for a rise of 10 K. (2025, 2022)"],
 "What happens to the rate constant k and the activation energy E_a when the temperature of a reaction is increased? Justify.",
 "k increases: k = A "+ARR+", so k becomes larger when T increases.\nE_a does not change: it depends on the nature of the reactants (the energy gap between the reactants and the activated complex), not on temperature.",
 ["k increases/increases","E_a does not change/no change/unchanged/remains same/constant","nature of the reactants/activated complex"],"A catalyst does the opposite kind of change: it lowers E_a at the same temperature.")
W(AR,'easy',2,"2026:VI,VI C;2025:56/5,56/S C;2024:56/3,56/S C;2022:56/4",
 ["What happens to the rate when the temperature is decreased? It decreases, because effective collisions decrease. (2025)","Assertion–Reason: the rate (or k) increases with temperature; effective collisions (or the fraction of molecules with energy above E_a) increase. Both true, and R explains A. (2024)","Assertion–Reason: the rate decreases with increase in temperature; effective collisions increase. A is false, R is true. (2024)","Assertion–Reason: the rate increases with temperature; effective collisions decrease. A is true, R is false. (2026)"],
 "What is the effect of increasing the temperature on the rate of a reaction? Give the reason.",
 "The rate increases. At a higher temperature, a larger fraction of molecules has energy equal to or greater than the activation energy, so the number of effective collisions increases.",
 ["rate increases/increases","fraction of molecules/larger fraction/number of molecules","effective collisions/activation energy"],"The number of all collisions rises only a little; the number of effective ones rises a lot.")
W(AR,'easy',2,"2025:56/5,56/6;2024:56/4;2023:56/C C",
 ["MCQ: choose the correct form of the Arrhenius equation: k = A "+ARR+". (2024)","MCQ: what does A represent? The frequency factor. (2025)"],
 "Write the Arrhenius equation and the meaning of each term.",
 "k = A "+ARR+"\nor ln k = ln A – E_a/RT\nk = rate constant, A = Arrhenius (frequency) factor, E_a = activation energy, R = gas constant, T = temperature in kelvin",
 ["k = A e/ln A","frequency factor/Arrhenius factor/frequency","activation energy"],"The minus sign means: larger E_a → smaller k.")
M(AR,'easy',"2026:56/1;2025:56/7;2024:56/4",[],
 "Which expression gives the fraction of molecules with energy equal to or greater than the activation energy?",
 ["–E_a/RT",ARR,"A "+ARR,"e<sup>+E_a/RT</sup>"],1,
 "In k = A "+ARR+", the factor "+ARR+" is the fraction of molecules with energy equal to or more than E_a.\nKey idea: A fraction must be less than 1, and it must grow when T grows.",["A "+ARR+" is the whole rate constant k."])
M(AR,'medium',"2026:56/1;2025:56/7;2024:56/1",
 ["From the slope of which graph can E_a be found? ln k against 1/T; slope = –E_a/R. (2026, 2025)"],
 "When log k is plotted against 1/T, a straight line is obtained. Its slope and intercept are:",
 ["–E_a/R and ln A","A/R and E_a","–E_a/2.303R and log A","–E_a/RT and log A"],2,
 "log k = log A – (E_a/2.303R)(1/T). This is y = c + mx with slope –E_a/2.303R and intercept log A.\nKey idea: Write the log form of the Arrhenius equation as y = mx + c with x = 1/T.",["The slope has no T in it: T is on the x-axis.","For ln k against 1/T the slope is –E_a/R."])
W(AR,'medium',2,"2023:56/4",[],
 "The rate constant for the first order decomposition of N2O5 is given by log k = 23.6 – (2 × 10^4 K)/T. Calculate E_a. (R = 8.314 J K^-1 mol^-1)",
 "Compare with log k = log A – E_a/(2.303 RT)\nE_a/(2.303 R) = 2 × 10^4 K\nE_a = 2.303 × 8.314 × 2 × 10^4\nE_a = 3.83 × 10^5 J mol^-1 = 383 kJ mol^-1",
 ["2.303 R/2.303 × 8.314/2.303","3.83 × 10^5/383/382.9"],"Here log A = 23.6. It is not needed for E_a.")
W(AR,'medium',3,"2026:56/5;2025:56/4,VI;2024:VI C;2023:56/3,VI C",
 ["The rate doubles from 298 K to 308 K: E_a = 52.7 kJ mol^-1. (2026, 2025)","k rises from 0.04 to 0.08 s^-1, 27 °C to 37 °C: 53.6 kJ mol^-1. (2025, 2024)","k rises from 2 × 10^-2 to 4 × 10^-2 s^-1, 300 K to 310 K: 53.6 kJ mol^-1. (2023)"],
 "The rate of a reaction doubles when the temperature changes from 27 °C to 37 °C. Calculate the activation energy. (R = 8.314 J K^-1 mol^-1, log 2 = 0.3010)",
 "T_1 = 300 K, T_2 = 310 K, k_2/k_1 = 2\nlog 2 = log(k_2/k_1) = (E_a/2.303R) × (T_2 – T_1)/(T_1 T_2)\n0.3010 = (E_a/19.147) × 10/(300 × 310)\nE_a = 0.3010 × 19.147 × 300 × 310/10\nE_a = 53598 J mol^-1 = 53.6 kJ mol^-1",
 ["log 2/0.3010","300 × 310/300 K/300x310/300","53.6/53/53598/53599/53600"],"Change °C to K first. With 2.303R = 19.15 you get the same 53.6 kJ mol^-1.")
W(AR,'medium',3,"2026:56/5;2025:56/1;2024:56/2,56/5;2023:VI,56/C C",
 ["Quadruples from 300 K to 320 K: about 55.2 kJ mol^-1. (2026, 2024)","Quadruples from 700 K to 720 K, 2.303R = 19.15: about 289.5 kJ mol^-1. (2024)","k rises from 2 × 10^-2 to 8 × 10^-2 s^-1, 300 K to 340 K: 29.4 kJ mol^-1. (2023)","Triples from 17 °C to 27 °C, log 3 = 0.48: 80.0 kJ mol^-1. (2024)"],
 "The rate of a reaction quadruples when the temperature changes from 293 K to 313 K. Calculate the energy of activation, assuming that it does not change with temperature. (R = 8.314 J K^-1 mol^-1, log 4 = 0.60)",
 "k_2/k_1 = 4\nlog 4 = log(k_2/k_1) = (E_a/2.303R) × (T_2 – T_1)/(T_1 T_2)\n0.60 = (E_a/19.147) × 20/(293 × 313)\nE_a = 0.60 × 19.147 × 293 × 313/20\nE_a = 52679 J mol^-1 = 52.7 kJ mol^-1",
 ["log 4/0.60","293 × 313/293x313/293","52.7/52/52679/52700"],"Quadruple = 4 times. The ratio of rates is equal to the ratio of rate constants.")
W(AR,'hard',3,"2025:56/1;2023:56/2",
 ["50% complete in 30 min at 300 K and in 10 min at 320 K: k_2/k_1 = 3, E_a = 43.85 kJ mol^-1. (2023)"],
 "A first order reaction is 50% complete in 20 minutes at 300 K and in 5 minutes at 350 K. Calculate the activation energy. (R = 8.314 J K^-1 mol^-1, log 4 = 0.602)",
 "k_1 = 0.693/20 = 0.03465 min^-1\nk_2 = 0.693/5 = 0.1386 min^-1\nk_2/k_1 = 4\nlog 4 = (E_a/2.303R) × (350 – 300)/(300 × 350)\nE_a = 0.602 × 19.147 × 300 × 350/50\nE_a = 24206 J mol^-1 = 24.2 kJ mol^-1",
 ["0.03465/0.0346/0.0347","log 4/ratio 4","24.2/24206/24209/24200"],"Short cut: k_2/k_1 = t₁/₂ at T_1 ÷ t₁/₂ at T_2 = 20/5 = 4.")
# ---------- Catalyst and collisions
M(CC,'easy',"2026:VI C;2025:56/5,VI C;2024:56/2,VI C;2023:56/1",
 ["What is the effect of a catalyst on E_a? It lowers E_a by giving another path for the reaction. (2026, 2025)"],
 "Which of these is changed by a catalyst?",
 ["Enthalpy of reaction, ΔH","Gibbs energy of reaction, ΔG","Equilibrium constant","Activation energy, E_a"],3,
 "A catalyst gives another path with a lower activation energy. It does not change ΔH, ΔG, ΔS or the equilibrium constant.\nKey idea: The energies of the reactants and products stay the same; think about the barrier between them.")
W(CC,'easy',2,"2025:56/S C;2024:56/3",
 ["MCQ: when a catalyst increases the rate, what happens to the rate constant? It increases. (2024)"],
 "What happens to the rate and the rate constant of a reaction when a catalyst is added? Give the reason.",
 "Both increase. The catalyst gives another path with a lower activation energy, so more molecules can cross the energy barrier. From k = A "+ARR+", a lower E_a gives a larger k.",
 ["increase/increases","lower activation energy/lowers the activation energy/activation energy"],"The 2024 marking scheme says that k remains constant, but by the Arrhenius equation k increases.")
W(CC,'easy',1,"2026:56/2;2024:56/4",[],
 "Define activation energy.",
 "Activation energy is the minimum extra energy that the reactant molecules need to form the activated complex, so that they can change into products.",
 ["energy","activated complex/cross the energy barrier/barrier/products/intermediate"],"Activation energy = threshold energy – average energy of the reactants.")
W(CC,'medium',1,"2025:VI C",[],
 "There is plenty of oxygen in air, yet fuels do not burn by themselves at room temperature. Why?",
 "The activation energy of the combustion reaction is very high. At room temperature the molecules do not have enough energy to cross this barrier.",
 ["activation energy","high/very high"],"A lighted match gives the energy needed; then the heat released keeps the fuel burning.")
W(CC,'easy',1,"2026:56/2;2023:56/C C",[],
 "What is collision frequency?",
 "Collision frequency (Z) is the number of collisions per second per unit volume of the reaction mixture.",
 ["number of collisions","per second/per unit time","per unit volume/unit volume"],"Only a small part of these collisions is effective.")
W(CC,'easy',2,"2026:56/2;2025:VI C;2024:56/4",
 ["MCQ: what must colliding molecules have for an effective collision? Threshold energy and proper orientation, both. (2024)","Define effective collision. (2026, 2024)","Assertion–Reason: all collisions lead to products; only collisions with proper orientation and threshold energy do. A is false, R is true. (2025)"],
 "What are effective collisions? Why do all collisions not lead to products?",
 "Collisions that lead to the formation of products are effective collisions.\nFor this the molecules must have (1) energy equal to or more than the threshold energy and (2) proper orientation. Collisions without both of these do not give products.",
 ["formation of products/form products/products","threshold energy/sufficient energy","proper orientation/orientation"],"Rate = P Z<sub>AB</sub> "+ARR+", where P is the steric factor for orientation.")
P=S.build()
