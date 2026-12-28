import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-6','exemplar')
PH,KC,QL,AB,WK,HY,BU,SP=range(8)

# ---------- MCQ-I ----------
b.M('1',KC,'easy','K_p and K_c of a gas reaction are linked by K_p = K_c × (RT) raised to the power Δn, where Δn is the change in the number of moles of gas.\nFind Δn for:\nNH4Cl(s) ⇌ NH3(g) + HCl(g)',
 ['1','2','0.5','1.5'],1,
 'Δn = moles of gaseous products – moles of gaseous reactants.\nThe products have 1 mol NH3 and 1 mol HCl, so 2 mol of gas. NH4Cl is a solid, so it is not counted.\nΔn = 2 – 0 = 2.',
 ['This comes from 2 – 1, counting solid NH4Cl as a gas. Tip: read the state symbols and count only (g).','0.5 is reactant moles divided by product moles. Tip: Δn is a difference, not a ratio.','Each product has a coefficient of 1, so a half cannot appear. Tip: add the coefficients of the gases only.'])
b.M('2',QL,'easy','The standard free energy change ΔG° is positive for H2(g) + I2(g) ⇌ 2HI(g) at a certain temperature. What does this tell you about its equilibrium constant K?',
 ['K = 0','K > 1','K < 1','K = 1'],2,
 'The two are linked by ΔG° = –RT ln K.\nIf ΔG° is positive, ln K must be negative.\nThe logarithm is negative only for numbers between 0 and 1, so K < 1.',
 ['K = 0 would mean no product at all, and ln 0 is not defined. Tip: K of a real equilibrium is always more than zero.','K > 1 needs a negative ΔG°. Tip: do not miss the minus sign in ΔG° = –RT ln K.','K = 1 gives ln K = 0, so ΔG° would be zero. Tip: positive ΔG° goes with a small K.'])
b.M('3',PH,'easy','Four statements about equilibrium in physical processes are given. Which one is wrong?',
 ['Once equilibrium is reached, the physical processes come to a stop.','The system must be closed and at a fixed temperature.','The measurable properties of the system stay constant.','The two opposite processes go on at equal rates, so the state is dynamic but stable.'],0,
 'Equilibrium is dynamic. In a closed bottle, water keeps evaporating and vapour keeps condensing.\nThe two rates are equal, so nothing seems to change, but neither process has stopped.',
 ['This is true: in an open vessel the vapour escapes and equilibrium is never reached. Tip: the question asks for the wrong statement.','This is true: for example, the vapour pressure becomes constant. Tip: constant properties do not mean that the molecules are at rest.','This is true and it is the definition of dynamic equilibrium. Tip: equal rates, not zero rates.'])
b.M('4',KC,'medium','A closed vessel at 500 K holds an equilibrium mixture with these concentrations:\nPCl5: 0.8 × 10^-3 mol L^-1\nPCl3: 1.2 × 10^-3 mol L^-1\nCl2: 1.2 × 10^-3 mol L^-1\nWhat is K_c for PCl5(g) ⇌ PCl3(g) + Cl2(g)?',
 ['1.8 × 10^3 mol L^-1','1.8 × 10^-3 L mol^-1','0.55 × 10^4','1.8 × 10^-3'],3,
 'K_c = [PCl3][Cl2] ÷ [PCl5]\n= (1.2 × 10^-3)(1.2 × 10^-3) ÷ (0.8 × 10^-3)\n= 1.8 × 10^-3.\nIf a unit is written, it is mol L^-1.',
 ['The sign of the power is wrong. Tip: 10^-6 ÷ 10^-3 = 10^-3.','The number is right, but the unit is upside down. Tip: two concentrations over one leaves mol L^-1.','This is about 1 ÷ K_c, the constant of the reverse reaction. Tip: products go in the numerator.'],time=90)
b.M('5',QL,'medium','Which of these statements is not correct?',
 ['Ice and water at equilibrium in a perfectly insulated flask keep the same masses as time passes.','A catalyst does not change the value of the equilibrium constant.','Oxalic acid makes the red colour deeper when it is added to a mixture of iron(III) nitrate and potassium thiocyanate solutions.','For a reaction with negative ΔH, the equilibrium constant becomes smaller on heating.'],2,
 'The red colour is due to [Fe(SCN)]^2+, formed in Fe^3+ + SCN^- ⇌ [Fe(SCN)]^2+.\nOxalate ions remove Fe^3+ as the stable complex [Fe(C2O4)3]^3-.\nThe equilibrium shifts back to replace Fe^3+, so the red colour becomes lighter, not deeper.',
 ['This is correct: melting and freezing go on at equal rates and no heat enters or leaves. Tip: look for the wrong statement.','This is correct: a catalyst speeds up both directions equally. Tip: only temperature changes K.','This is correct: heating shifts an exothermic reaction backward. Tip: treat heat as a product when ΔH is negative.'])
b.M('6',QL,'medium','Hydrochloric acid is added to a cobalt(II) nitrate solution at room temperature. The mixture turns blue:\n[Co(H2O)6]^2+(aq) (pink) + 4Cl^-(aq) ⇌ [CoCl4]^2-(aq) (blue) + 6H2O(l)\nWhen the mixture is cooled, it turns pink. What does this show about ΔH of the forward reaction?',
 ['ΔH > 0','ΔH < 0','ΔH = 0','These observations are not enough to find the sign of ΔH.'],0,
 'Cooling turns the mixture pink, so it favours the backward reaction.\nLowering the temperature always favours the exothermic direction, so the backward reaction is exothermic.\nThe forward reaction is therefore endothermic: ΔH > 0.\n(Some copies print the charge of the pink ion as 3+; the correct charge is 2+.)',
 ['Then cooling would favour the blue product, but the mixture turns pink. Tip: cooling shifts towards the side that gives out heat.','Then temperature would not shift the equilibrium at all. Tip: a colour change on cooling means ΔH is not zero.','The direction of the shift on cooling is enough. Tip: use Le Chatelier’s principle for temperature.'])
b.M('7',AB,'easy','Pure water at 25 °C has pH 7.0. On heating, more water molecules ionise, but [H^+] and [OH^-] stay equal to each other. What can you say about the pH of pure water at 60 °C?',
 ['It is exactly 7.0','It is more than 7.0','It is zero','It is less than 7.0'],3,
 'More ionisation means [H^+] is greater than 10^-7 mol L^-1 at 60 °C.\npH = –log [H^+], so a larger [H^+] gives a pH below 7.0.\nThe water is still neutral, because [H^+] = [OH^-].',
 ['pH 7 is neutral only at 25 °C, where K_w = 10^-14. Tip: K_w increases with temperature.','This would need a smaller [H^+], but heating makes more ions. Tip: larger [H^+] means lower pH.','pH 0 means [H^+] = 1 mol L^-1, as in a strong acid. Tip: the change in pH on heating is small.'])
b.M('8',WK,'medium','The ionisation constant K_a shows how strong an acid is.\nAcetic acid: K_a = 1.74 × 10^-5\nHypochlorous acid: K_a = 3.0 × 10^-8\nFormic acid: K_a = 1.8 × 10^-4\nEach acid is taken as a 0.1 mol dm^-3 solution. What is the correct order of their pH?',
 ['Acetic acid > hypochlorous acid > formic acid','Hypochlorous acid > acetic acid > formic acid','Formic acid > hypochlorous acid > acetic acid','Formic acid > acetic acid > hypochlorous acid'],1,
 'At the same concentration, a larger K_a gives more H^+ and so a lower pH.\nOrder of K_a: formic > acetic > hypochlorous.\nThe order of pH is the reverse: hypochlorous acid (about 4.3) > acetic acid (about 2.9) > formic acid (about 2.4).\nSome answer keys give the order of acid strength here; that is the opposite of the order of pH.',
 ['Hypochlorous acid is the weakest acid, so its pH must be the highest. Tip: smallest K_a, highest pH.','Formic acid is the strongest of the three, so its pH is the lowest. Tip: first arrange by K_a, then reverse the order.','This is the order of acid strength, not of pH. Tip: read again whether the question asks for strength or pH.'],time=90)
b.M('9',WK,'easy','The ionisation constants for three equilibria are:\nH2S ⇌ H^+ + HS^- (K_a1)\nHS^- ⇌ H^+ + S^2- (K_a2)\nH2S ⇌ 2H^+ + S^2- (K_a3)\nHow is K_a3 related to the other two?',
 ['K_a3 = K_a1 + K_a2','K_a3 = K_a1 – K_a2','K_a3 = K_a1 × K_a2','K_a3 = K_a1 ÷ K_a2'],2,
 'Adding the first two equations gives the third one.\nWhen equations are added, their equilibrium constants are multiplied.\nCheck: ([H^+][HS^-] ÷ [H2S]) × ([H^+][S^2-] ÷ [HS^-]) = [H^+]^2[S^2-] ÷ [H2S] = K_a3.',
 ['The equations are added, but the constants are not. Tip: add equations, multiply constants.','Subtracting has no meaning here. Tip: write the expressions and see what cancels.','Division is for subtracting (reversing) an equation. Tip: here [HS^-] cancels only when you multiply.'])
b.M('10',AB,'easy','Which concept can explain why BF3 is an acid?',
 ['The Lewis concept only','The Arrhenius concept only','The Brönsted–Lowry concept only','Both the Brönsted–Lowry and the Lewis concepts'],0,
 'Boron in BF3 has only six electrons in its outer shell, so it can accept a lone pair. An electron pair acceptor is a Lewis acid.\nBF3 has no hydrogen, so it cannot give H^+. The Arrhenius and Brönsted–Lowry concepts do not cover it.',
 ['An Arrhenius acid gives H^+ in water, but BF3 has no hydrogen. Tip: check first if the molecule has an H atom.','A Brönsted–Lowry acid donates a proton, and BF3 has none to give. Tip: proton donor is not the same as electron pair acceptor.','Only the Lewis part is right; there is no proton to donate. Tip: an electron-deficient molecule without H is an acid only in the Lewis sense.'])
b.M('11',BU,'medium','Equal volumes of the two solutions in each pair are mixed. Which pair gives a buffer solution?',
 ['0.1 mol dm^-3 NH4OH and 0.1 mol dm^-3 HCl','0.1 mol dm^-3 NH4OH and 0.05 mol dm^-3 HCl','0.05 mol dm^-3 NH4OH and 0.1 mol dm^-3 HCl','0.1 mol dm^-3 CH3COONa and 0.1 mol dm^-3 NaOH'],1,
 'A basic buffer needs a weak base together with its salt.\nTake 1 dm^3 of each: 0.1 mol NH4OH reacts with 0.05 mol HCl.\nThis makes 0.05 mol NH4Cl and leaves 0.05 mol NH4OH. The mixture of NH4OH and NH4Cl is a buffer.',
 ['All the base is used up, so only NH4Cl is left. Tip: the weak base must be in excess.','HCl is in excess here, so the mixture has NH4Cl and a strong acid. Tip: no weak base is left, so no buffer.','This has a strong base and a salt but no weak acid. Tip: acetate needs acetic acid beside it to be a buffer.'],time=90)
b.M('12',SP,'medium','AgCl is shaken with each of these liquids. In which one does the most AgCl dissolve?',
 ['0.1 mol dm^-3 AgNO3 solution','0.1 mol dm^-3 HCl solution','Pure water','Aqueous ammonia'],3,
 'AgCl(s) ⇌ Ag^+(aq) + Cl^-(aq)\nAmmonia removes Ag^+ by forming the complex ion [Ag(NH3)2]^+, so more AgCl dissolves.\nAgNO3 supplies the common ion Ag^+ and HCl supplies Cl^-. Both reduce the solubility below that in water.',
 ['Ag^+ is a common ion, so the equilibrium shifts back to the solid. Tip: a common ion lowers solubility.','Cl^- is a common ion here. Tip: an acid does not help AgCl to dissolve, because Cl^- is a very weak base.','More dissolves here than in the common ion solutions, but nothing removes Ag^+. Tip: look for a liquid that forms a complex.'])
b.M('13',WK,'medium','What is the pH of a 0.01 mol dm^-3 solution of CH3COOH? (K_a = 1.74 × 10^-5)',
 ['3.6','3.9','3.4','3.0'],2,
 'For a weak acid, [H^+] = √(K_a × C), where C is the concentration.\n[H^+] = √(1.74 × 10^-5 × 0.01) = √(1.74 × 10^-7) = 4.17 × 10^-4 mol dm^-3.\npH = –log (4.17 × 10^-4) = 3.38, which is about 3.4.',
 ['This comes from subtracting log 4.17 wrongly. Tip: pH = 4 – log 4.17 = 4 – 0.62.','pH 3.9 means [H^+] is only about 1.3 × 10^-4. Tip: take the square root before the logarithm.','pH 3.0 means 10% of the acid has ionised, but only about 4% has. Tip: use [H^+] = √(K_a × C).'],time=120)
b.M('14',HY,'medium','K_a of CH3COOH and K_b of NH4OH are both 1.8 × 10^-5. What is the pH of an ammonium acetate solution at 25 °C?',
 ['7.0','7.005','4.75','Between 6 and 7'],0,
 'For a salt of a weak acid and a weak base, pH = 7 + ½ (pK_a – pK_b).\nK_a = K_b, so pK_a = pK_b and the bracket is zero.\npH = 7.0. The solution is neutral.',
 ['pK_a and pK_b are exactly equal, so there is no small extra term. Tip: put the values in pH = 7 + ½ (pK_a – pK_b).','4.75 is close to pK_a of acetic acid, not the pH of its salt. Tip: this would be the pH of an equal mixture of acetic acid and sodium acetate.','This needs K_a to be greater than K_b. Tip: compare K_a and K_b first; equal values mean neutral.'],time=90)
b.M('15',QL,'medium','The reaction A ⇌ B starts with only A and reaches equilibrium when exactly half of A has changed to B. Which is correct for this reaction?',
 ['ΔG° > 0','ΔG° = 0','ΔG° < 0','ΔG° = –RT ln 2'],1,
 'At equilibrium half of A has become B, so [A] = [B].\nK = [B] ÷ [A] = 1.\nΔG° = –RT ln K = –RT ln 1 = 0.',
 ['A positive value needs K < 1, that is, less B than A. Tip: here [A] = [B].','A negative value needs K > 1, that is, more B than A. Tip: half of each means K = 1.','This would need K = 2. Tip: half completed does not put a 2 in the formula; find [B] ÷ [A].'])
b.M('16',QL,'easy','The equilibrium N2(g) + 3H2(g) ⇌ 2NH3(g) is disturbed by raising the total pressure. The temperature is kept the same. What happens to the equilibrium constant K?',
 ['K becomes smaller.','K becomes larger.','K first becomes larger, then smaller at very high pressure.','K does not change.'],3,
 'K depends only on temperature, and the temperature is fixed.\nHigher pressure does shift the equilibrium towards NH3, because 4 mol of gas become 2 mol. The amounts change, but K keeps the same value.',
 ['Pressure cannot change K. Tip: only a change of temperature changes K.','More NH3 forms, so K seems to grow, but the concentrations adjust until K is the same again. Tip: a shift is not a change in K.','K does not follow the pressure at all. Tip: first ask if the temperature has changed.'])
b.M('17',PH,'easy','Water has the highest boiling point and ether the lowest among water, acetone and ether. What is the order of their vapour pressures at 30 °C?',
 ['Water < ether < acetone','Ether < acetone < water','Water < acetone < ether','Acetone < ether < water'],2,
 'A liquid with weaker forces between its molecules evaporates more easily. It has a higher vapour pressure and a lower boiling point.\nBoiling points: ether < acetone < water.\nVapour pressures are in the reverse order: water < acetone < ether.',
 ['Ether boils at the lowest temperature, so its vapour pressure must be the highest. Tip: lowest boiling point, highest vapour pressure.','This is the order of boiling points. Tip: reverse it for vapour pressure.','Water has the highest boiling point, so its vapour pressure is the lowest. Tip: the two orders are always opposite.'])
b.M('18',KC,'medium','K_c = 5 at 500 K for the reaction\n½ H2(g) + ½ I2(g) ⇌ HI(g)\nWhat is K_c at the same temperature for\n2HI(g) ⇌ H2(g) + I2(g)?',
 ['0.04','0.4','25','2.5'],0,
 'Step 1: double the first equation: H2 + I2 ⇌ 2HI. K_c becomes 5^2 = 25.\nStep 2: reverse it: 2HI ⇌ H2 + I2. K_c becomes 1 ÷ 25 = 0.04.',
 ['This is 2 ÷ 5. Tip: when an equation is doubled, square K; do not multiply it by 2.','This is K_c for H2 + I2 ⇌ 2HI. Tip: the equation is also reversed, so take the reciprocal.','This is 5 ÷ 2. Tip: doubling means square, reversing means reciprocal.'],time=90)
b.M('19',QL,'medium','A little argon is added at constant volume to each of these equilibrium mixtures:\n(P) H2(g) + I2(g) ⇌ 2HI(g)\n(Q) PCl5(g) ⇌ PCl3(g) + Cl2(g)\n(R) N2(g) + 3H2(g) ⇌ 2NH3(g)\nWhich equilibrium is not disturbed?',
 ['Only P','P, Q and R','Only Q','Only R'],1,
 'Argon does not react. At constant volume it does not change the concentration (or partial pressure) of any reacting gas.\nSo Q_c stays equal to K_c in each case, and none of the three equilibria is disturbed. Only the total pressure rises.',
 ['Equal moles of gas on both sides matter only when the volume changes. Tip: read “constant volume” carefully.','The number of moles of gas changes in this reaction, but the concentrations stay the same. Tip: find out if any concentration changes.','A higher total pressure caused by argon does not shift it. Tip: only the partial pressures of the reacting gases count.'])

# ---------- MCQ-II ----------
b.MU('20',QL,'medium','For N2O4(g) ⇌ 2NO2(g), K = 50 at 400 K and K = 1700 at 500 K. Which statements are correct? (More than one may be correct)',
 ['The forward reaction absorbs heat.','The forward reaction gives out heat.','If NO2 at 20 bar and N2O4 at 2 bar are mixed at 400 K, more N2O4 will form.','The entropy of the system rises when the forward reaction takes place.'],[0,2,3],
 'K rises from 50 to 1700 on heating, so the forward reaction is endothermic.\nFor the mixture, Q = (20)^2 ÷ 2 = 200. This is more than K = 50, so the reaction goes backward and forms N2O4.\n1 mol of gas gives 2 mol of gas, so the entropy increases.',
 ['Square the pressure of NO2 before you divide: Q = 400 ÷ 2, not 20 ÷ 2.','K that grows with temperature means endothermic, not exothermic.'],time=120)
b.MU('21',PH,'easy','A pure substance is kept at atmospheric pressure. At one temperature its solid and liquid forms are in equilibrium. Which names can be used for this temperature? (More than one may be correct)',
 ['Normal boiling point','Normal melting point','Equilibrium temperature','Freezing point'],[1,3],
 'At this temperature the solid melts and the liquid freezes at the same rate.\nIt is called the normal melting point when we heat the solid and the freezing point when we cool the liquid. Both names mean the same temperature, for example 0 °C for ice and water.',
 ['The boiling point is for liquid and vapour, not for solid and liquid.','“Equilibrium temperature” is not a special name for this point; any equilibrium has a temperature.'],time=60)

# ---------- Short answer ----------
b.W('22',AB,'easy',2,'HCl ionises in water as follows:\nHCl(aq) + H2O(l) ⇌ H3O^+(aq) + Cl^-(aq)\nName the two conjugate acid–base pairs.',
 'HCl gives a proton, so it is the acid. What is left, Cl^-, is its conjugate base.\nH2O accepts the proton, so it is the base. It becomes H3O^+, its conjugate acid.\nPair 1: HCl (acid) and Cl^- (conjugate base).\nPair 2: H2O (base) and H3O^+ (conjugate acid).',
 ['HCl','Cl^- (conjugate base) / conjugate base','H2O (base) / H2O','H3O^+ (conjugate acid) / conjugate acid'],
 'The two members of a conjugate pair differ by just one proton.')
b.W('23',AB,'easy',2,'A solution of sugar in water does not conduct electricity, but a solution of sodium chloride does.\n(a) Explain this with the idea of ionisation.\n(b) How does the conduction change when more sodium chloride is dissolved?',
 '(a) Current is carried through a solution by ions.\nSugar dissolves as neutral molecules. It does not ionise, so there are no ions to carry the current.\nSodium chloride breaks up completely in water: NaCl(s) → Na^+(aq) + Cl^-(aq). These ions move and carry the current.\n(b) More sodium chloride gives more ions in the same volume, so the conductance of the solution increases.',
 ['sugar does not ionise / not ionise / neutral molecules','NaCl gives Na^+ and Cl^- ions / Na^+ Cl^- / ions','more ions','conductance increases / increases'],
 'Dissolving is not the same as ionising: only substances that give ions are electrolytes.')
b.W('24',AB,'easy',2,'BF3 has no hydrogen atom, yet it is an acid and combines with NH3. Give the reason. What kind of bond joins BF3 and NH3?',
 'Boron in BF3 has only six electrons in its valence shell, so BF3 is electron deficient.\nIt completes its octet by accepting a pair of electrons. An electron pair acceptor is a Lewis acid.\nNH3 has a lone pair on nitrogen, so it donates the pair and acts as a Lewis base.\nH3N: + BF3 → H3N→BF3\nThe bond is a coordinate (dative) bond, because both shared electrons come from nitrogen.',
 ['electron deficient / six electrons','Lewis acid','lone pair / electron pair','coordinate bond / dative / coordinate'],
 'An acid need not contain hydrogen: a Lewis acid only has to accept an electron pair.')
b.W('25',WK,'easy',2,'A weak base MOH ionises as MOH ⇌ M^+ + OH^-, and K_b = [M^+][OH^-] ÷ [MOH].\nK_b values at one temperature:\nDimethylamine: 5.4 × 10^-4\nUrea: 1.3 × 10^-14\nPyridine: 1.77 × 10^-9\nAmmonia: 1.77 × 10^-5\nFor solutions of equal concentration, write the bases in decreasing order of ionisation. Which base is the strongest?',
 'A larger K_b means that more of the base is ionised at equilibrium.\nCompare the powers of ten: 10^-4 > 10^-5 > 10^-9 > 10^-14.\nOrder of ionisation: dimethylamine > ammonia > pyridine > urea.\nDimethylamine ionises the most, so it is the strongest base.',
 ['larger K_b means more ionised / larger K_b','dimethylamine > ammonia > pyridine > urea','dimethylamine is the strongest base / strongest base'],
 'A less negative power of ten is the larger number: 10^-4 is greater than 10^-14.')
b.W('26',AB,'medium',2,'The weaker a base, the stronger is its conjugate acid. Use this idea to write these ions in decreasing order of basic strength:\nOH^-, RO^-, CH3COO^-, Cl^-',
 'Write the conjugate acid of each ion:\nRO^-: ROH (alcohol)\nOH^-: H2O\nCH3COO^-: CH3COOH\nCl^-: HCl\nAcid strength: HCl > CH3COOH > H2O > ROH.\nThe strongest acid has the weakest conjugate base, so the order of basic strength is the reverse:\nRO^- > OH^- > CH3COO^- > Cl^-',
 ['HCl > CH3COOH > H2O > ROH / HCl CH3COOH H2O ROH','strongest acid has the weakest conjugate base / weakest conjugate base','RO^- > OH^- > CH3COO^- > Cl^-'],
 'Alkyl groups push electrons towards oxygen, so most alcohols are slightly weaker acids than water, and RO^- is a stronger base than OH^-.')
b.W('27',HY,'medium',3,'Equal concentrations of these salts are dissolved in water. Write them in increasing order of pH, with reasons:\nKNO3, CH3COONa, NH4Cl, C6H5COONH4\n(K_a of C6H5COOH = 6.5 × 10^-5, K_b of NH4OH = 1.77 × 10^-5)',
 'NH4Cl: salt of a strong acid and a weak base. NH4^+ hydrolyses and gives H^+, so the solution is acidic. It has the lowest pH.\nC6H5COONH4: salt of a weak acid and a weak base. K_a is a little larger than K_b, so the solution is slightly acidic (pH just below 7).\nKNO3: salt of a strong acid and a strong base. It does not hydrolyse, so it is neutral (pH 7).\nCH3COONa: salt of a weak acid and a strong base. CH3COO^- hydrolyses and gives OH^-, so the solution is basic (pH above 7).\nIncreasing pH: NH4Cl < C6H5COONH4 < KNO3 < CH3COONa',
 ['NH4Cl acidic / acidic','C6H5COONH4 slightly acidic / slightly acidic','KNO3 neutral / neutral','CH3COONa basic / basic','NH4Cl < C6H5COONH4 < KNO3 < CH3COONa'],
 'Find the parent acid and base of each salt; the stronger parent decides whether the solution is acidic or basic.')
b.W('28',QL,'medium',3,'K_c = 1 × 10^-4 for 2HI(g) ⇌ H2(g) + I2(g). At some moment the mixture contains:\n[HI] = 2 × 10^-5 mol L^-1\n[H2] = 1 × 10^-5 mol L^-1\n[I2] = 1 × 10^-5 mol L^-1\nWhich way will the reaction go?',
 'Find the reaction quotient Q_c and compare it with K_c.\nQ_c = [H2][I2] ÷ [HI]^2\n= (1 × 10^-5)(1 × 10^-5) ÷ (2 × 10^-5)^2\n= 1 ÷ 4 = 0.25 = 2.5 × 10^-1\nK_c = 1 × 10^-4, so Q_c > K_c.\nThere is too much product, so the reaction goes in the reverse direction and forms more HI.',
 ['Q_c = [H2][I2] ÷ [HI]^2 / [H2][I2] ÷ [HI]^2','0.25 / 2.5 × 10^-1','Q_c > K_c','reverse direction / backward'],
 'Q_c has the same form as K_c but uses the concentrations of that moment. Q_c > K_c always means backward.')
b.W('29',AB,'medium',2,'If you put 10^-8 mol dm^-3 HCl into pH = –log [H^+], you get pH 8. The measured pH is a little less than 7. Why?',
 'The solution is very dilute. The acid gives only 10^-8 mol dm^-3 of H^+.\nWater also ionises and gives H^+ close to 10^-7 mol dm^-3, which is more than the acid gives. So the H^+ from water cannot be left out.\nTotal [H^+] = H^+ from HCl + H^+ from water. This is a little more than 10^-7 mol dm^-3.\nSo the pH is a little less than 7 (about 6.98). An acid solution can never have pH 8 at 25 °C.',
 ['very dilute / dilute','H^+ from water','total [H^+] is more than 10^-7 / more than 10^-7','pH less than 7 / less than 7'],
 'Add the H^+ from water whenever the acid concentration is near or below 10^-6 mol dm^-3.')
b.W('30',AB,'hard',3,'A solution of a strong acid has pH 5.0. It is diluted 100 times with water at 25 °C. Find the pH of the diluted solution. (K_w = 1.0 × 10^-14, √5 = 2.236, log 1.618 = 0.209)',
 'Before dilution: [H^+] = 10^-5 mol L^-1.\nAfter 100 times dilution, the acid gives 10^-5 ÷ 100 = 10^-7 mol L^-1.\nThis alone would give pH 7, which is not possible for an acid. The H^+ from water must be added.\nLet water give x mol L^-1 of H^+ and x mol L^-1 of OH^-.\nTotal [H^+] = 10^-7 + x and [OH^-] = x\n(10^-7 + x) × x = 1.0 × 10^-14\nSolving, x = 0.618 × 10^-7 mol L^-1.\nTotal [H^+] = 1.618 × 10^-7 mol L^-1\npH = 7 – log 1.618 = 7 – 0.209 = 6.79',
 ['acid gives 10^-7 mol L^-1 / 10^-7','H^+ from water','1.618 × 10^-7','6.79'],
 'Some copies simply add 10^-7 from the acid and 10^-7 from water and get pH 6.70. That is a rough value, because H^+ from the acid holds back the ionisation of water; the correct value is 6.79.')
b.W('31',SP,'hard',4,'A sparingly soluble salt separates out only when its ionic product becomes greater than its solubility product K_sp.\nTake the solubility of BaSO4 in water as 8 × 10^-4 mol dm^-3. Find its solubility in 0.01 mol dm^-3 H2SO4. (Treat H2SO4 as fully ionised.)',
 'BaSO4(s) ⇌ Ba^2+(aq) + SO4^2-(aq)\nIn water: K_sp = [Ba^2+][SO4^2-] = (8 × 10^-4)^2 = 6.4 × 10^-7\nLet S be the solubility in 0.01 mol dm^-3 H2SO4.\n[Ba^2+] = S and [SO4^2-] = S + 0.01\nK_sp does not change: S × (S + 0.01) = 6.4 × 10^-7\nS is much smaller than 0.01, so S + 0.01 is nearly 0.01.\nS = 6.4 × 10^-7 ÷ 0.01 = 6.4 × 10^-5 mol dm^-3\n(Solving the full quadratic equation gives 6.36 × 10^-5, so the approximation is fine.)',
 ['K_sp = 6.4 × 10^-7 / 6.4 × 10^-7','[SO4^2-] = S + 0.01 / S + 0.01','6.4 × 10^-5'],
 'The common ion SO4^2- makes BaSO4 more than 10 times less soluble. Some copies print 6 × 10^-4, which comes from a slip in a power of ten; the correct value is about 6.4 × 10^-5 mol dm^-3.')
b.W('32',WK,'medium',3,'A 0.08 mol dm^-3 solution of HOCl has a pH of 2.85. Work out the ionisation constant K_a from these data. (10 raised to the power –2.85 is 1.413 × 10^-3)',
 'HOCl ⇌ H^+ + OCl^-\n[H^+] = 10 raised to the power –2.85 = 1.413 × 10^-3 mol dm^-3\nEach HOCl that ionises gives one H^+ and one OCl^-, so [OCl^-] = [H^+].\nOnly a small part of the acid ionises, so [HOCl] is nearly 0.08 mol dm^-3.\nK_a = [H^+]^2 ÷ C = (1.413 × 10^-3)^2 ÷ 0.08\nK_a = 2.5 × 10^-5',
 ['[H^+] = 1.413 × 10^-3 / 1.413 × 10^-3','K_a = [H^+]^2 ÷ C / [H^+]^2','2.5 × 10^-5'],
 'Go from pH to [H^+] first, then to K_a. (These are practice data; the real K_a of HOCl is much smaller, about 3 × 10^-8.)')
b.W('33',AB,'medium',3,'Solution A (pH 6) and solution B (pH 4) are both solutions of the same strong acid. Equal volumes of A and B are mixed. What is the pH of the mixture? (log 5.05 = 0.70)',
 'Take 1 L of each solution.\nA: [H^+] = 10^-6 mol L^-1, so it has 10^-6 mol of H^+.\nB: [H^+] = 10^-4 mol L^-1, so it has 10^-4 mol of H^+.\nTotal H^+ = 10^-6 + 10^-4 = 1.01 × 10^-4 mol\nTotal volume = 2 L\n[H^+] = 1.01 × 10^-4 ÷ 2 = 5.05 × 10^-5 mol L^-1\npH = –log (5.05 × 10^-5) = 5 – 0.70 = 4.3',
 ['1.01 × 10^-4','volume 2 L / 2 L','5.05 × 10^-5','4.3'],
 'Do not average the two pH values (that gives 5). Add the moles of H^+, divide by the total volume, then take the log.')
b.W('34',SP,'hard',4,'K_sp of Al(OH)3 is given as 2.7 × 10^-11. Find\n(a) its solubility in g L^-1,\n(b) the pH of its saturated solution at 25 °C.\n(Atomic masses: Al = 27 u, O = 16 u, H = 1 u; log 3 = 0.4771)',
 'Al(OH)3(s) ⇌ Al^3+(aq) + 3OH^-(aq)\nLet the solubility be S mol L^-1. Then [Al^3+] = S and [OH^-] = 3S.\n(a) K_sp = [Al^3+][OH^-]^3 = S × (3S)^3 = 27S^4\nS^4 = 2.7 × 10^-11 ÷ 27 = 1 × 10^-12\nS = 1 × 10^-3 mol L^-1\nMolar mass of Al(OH)3 = 27 + 3 × (16 + 1) = 78 g mol^-1\nSolubility = 1 × 10^-3 × 78 = 7.8 × 10^-2 g L^-1\n(b) [OH^-] = 3S = 3 × 10^-3 mol L^-1\npOH = 3 – log 3 = 3 – 0.4771 = 2.5229\npH = 14 – 2.5229 = 11.48',
 ['K_sp = 27S^4 / 27S^4','S = 1 × 10^-3 mol L^-1 / 1 × 10^-3','7.8 × 10^-2 g L^-1 / 7.8 × 10^-2 / 0.078','[OH^-] = 3 × 10^-3 / 3 × 10^-3','11.48'],
 'One formula unit gives three OH^- ions, so use 3S for [OH^-] and then cube the whole of 3S.')
b.W('35',SP,'hard',4,'What volume of water is just enough to dissolve 0.1 g of lead(II) chloride and give a saturated solution? (K_sp of PbCl2 = 3.2 × 10^-8; atomic masses: Pb = 207 u, Cl = 35.5 u)',
 'PbCl2(s) ⇌ Pb^2+(aq) + 2Cl^-(aq)\nLet the solubility be S mol L^-1. Then [Pb^2+] = S and [Cl^-] = 2S.\nK_sp = S × (2S)^2 = 4S^3\nS^3 = 3.2 × 10^-8 ÷ 4 = 8 × 10^-9\nS = 2 × 10^-3 mol L^-1\nMolar mass of PbCl2 = 207 + 2 × 35.5 = 278 g mol^-1\nSolubility = 2 × 10^-3 × 278 = 0.556 g L^-1\nVolume for 0.1 g = 0.1 ÷ 0.556 = 0.18 L\nAbout 0.18 L (180 mL, nearly 0.2 L) of water is needed.',
 ['K_sp = 4S^3 / 4S^3','S = 2 × 10^-3 mol L^-1 / 2 × 10^-3','0.556 g L^-1 / 0.556','0.18 L / 180 mL'],
 'Go from K_sp to S in mol L^-1, change it to g L^-1, then find the volume for the given mass.')
b.W('36',AB,'easy',3,'Ammonia reacts with boron trifluoride:\n:NH3 + BF3 → H3N:BF3\n(a) Which reactant is the acid and which is the base?\n(b) Which theory explains this?\n(c) What is the hybridisation of B and of N in the reactants?',
 '(a) BF3 accepts the electron pair, so it is the acid. NH3 donates its lone pair, so it is the base.\n(b) The Lewis theory explains it: an acid is an electron pair acceptor and a base is an electron pair donor.\n(c) B in BF3 has 3 bond pairs and no lone pair, so it is sp2 hybridised.\nN in NH3 has 3 bond pairs and 1 lone pair, so it is sp3 hybridised.',
 ['BF3 acid / BF3 accepts','NH3 base / NH3 donates','Lewis theory / Lewis','sp2','sp3'],
 'No proton moves in this reaction, so only the electron pair idea works. After bonding, B also becomes sp3.')
b.W('37',QL,'medium',3,'Standard enthalpies of formation, Δ_fH°:\nCaO(s): –635.1 kJ mol^-1\nCO2(g): –393.5 kJ mol^-1\nCaCO3(s): –1206.9 kJ mol^-1\nUse them to predict how the equilibrium constant of this reaction changes with temperature:\nCaCO3(s) ⇌ CaO(s) + CO2(g)',
 'Δ_rH° = sum of Δ_fH° of products – sum of Δ_fH° of reactants\n= [–635.1 + (–393.5)] – (–1206.9)\n= –1028.6 + 1206.9\n= +178.3 kJ mol^-1\nΔ_rH° is positive, so the reaction is endothermic.\nBy Le Chatelier’s principle, heating favours the direction that absorbs heat, which is the forward direction.\nSo the equilibrium constant increases when the temperature is raised, and decreases when it is lowered.',
 ['+178.3 / 178.3','endothermic','forward direction / forward','equilibrium constant increases / increases'],
 'The sign of ΔH decides how K changes: for positive ΔH, K rises with temperature.')

# ---------- Matching ----------
b.MT('38',PH,'easy','Match each equilibrium with the condition it belongs to. The pressure is 1 atm for the first three.',
 ['Liquid ⇌ Vapour','Solid ⇌ Liquid','Solid ⇌ Vapour','Solute(s) ⇌ Solute(solution)'],
 ['Saturated solution','Boiling point','Sublimation point','Melting point','Unsaturated solution'],
 ['P-4, Q-2, R-3, S-1','P-2, Q-3, R-4, S-1','P-2, Q-4, R-3, S-1','P-2, Q-4, R-3, S-5'],2,
 'Liquid and vapour are in equilibrium at 1 atm at the boiling point.\nSolid and liquid are in equilibrium at the melting point, and solid and vapour at the sublimation point.\nUndissolved solute is in equilibrium with dissolved solute only in a saturated solution.',
 ['Boiling and melting points are exchanged. Tip: melting joins solid and liquid; boiling joins liquid and vapour.','Melting and sublimation are exchanged. Tip: sublimation skips the liquid state.','An unsaturated solution can still dissolve more, so there is no equilibrium with solid. Tip: equilibrium needs a saturated solution.'])
b.MT('39',KC,'medium','For N2(g) + 3H2(g) ⇌ 2NH3(g), the equilibrium constant is K_c = [NH3]^2 ÷ ([N2][H2]^3). Match each reaction with its own equilibrium constant.',
 ['2N2(g) + 6H2(g) ⇌ 4NH3(g)','2NH3(g) ⇌ N2(g) + 3H2(g)','½ N2(g) + 3/2 H2(g) ⇌ NH3(g)'],
 ['2K_c','√K_c (square root of K_c)','1 ÷ K_c','(K_c)^2'],
 ['P-4, Q-3, R-2','P-1, Q-3, R-2','P-4, Q-2, R-3','P-2, Q-3, R-4'],0,
 'P is the given equation multiplied by 2, so K_c is squared.\nQ is the given equation reversed, so the constant is 1 ÷ K_c.\nR is the given equation multiplied by ½, so the constant is the square root of K_c.',
 ['Doubling the equation squares K_c; it does not double it. Tip: coefficients become powers in the K_c expression.','The reversed and the halved equations are exchanged. Tip: reverse gives the reciprocal, half gives the square root.','The doubled and the halved equations are exchanged. Tip: multiply by n, then raise K_c to the power n.'])
b.MT('40',QL,'easy','Match the standard free energy change of a reaction with its equilibrium constant K.',
 ['ΔG° > 0','ΔG° < 0','ΔG° = 0'],['K > 1','K = 1','K = 0','K < 1'],
 ['P-1, Q-4, R-2','P-4, Q-1, R-3','P-3, Q-1, R-2','P-4, Q-1, R-2'],3,
 'Use ΔG° = –RT ln K.\nPositive ΔG° makes ln K negative, so K < 1.\nNegative ΔG° makes ln K positive, so K > 1.\nZero ΔG° makes ln K = 0, so K = 1.',
 ['The minus sign in ΔG° = –RT ln K was missed. Tip: positive ΔG° goes with small K.','ln K = 0 means K = 1, not K = 0. Tip: ln 1 = 0.','K is never exactly zero for an equilibrium. Tip: positive ΔG° only means K is less than 1.'])
b.MT('41',AB,'easy','Match each species with its conjugate acid.',
 ['NH3','HCO3^-','H2O','HSO4^-'],['CO3^2-','NH4^+','H3O^+','H2SO4','H2CO3'],
 ['P-2, Q-1, R-3, S-4','P-2, Q-5, R-3, S-4','P-3, Q-5, R-2, S-4','P-2, Q-4, R-3, S-5'],1,
 'To get the conjugate acid, add one H^+ to the species.\nNH3 + H^+ → NH4^+\nHCO3^- + H^+ → H2CO3\nH2O + H^+ → H3O^+\nHSO4^- + H^+ → H2SO4',
 ['CO3^2- is the conjugate base of HCO3^-, formed by losing H^+. Tip: conjugate acid = add H^+.','The ions of ammonia and water are exchanged. Tip: the central atom must stay the same.','The carbon and sulphur acids are exchanged. Tip: only one H^+ is added; the other atoms do not change.'])
b.MT('42',QL,'easy','The picture has three graphs, P, Q and R, of concentration against time for a reversible reaction that starts with reactants only. Match each graph with its description.',
 ['Graph P','Graph Q','Graph R'],
 ['Product concentration changing with time','Both sides shown together, until the reaction is at equilibrium','Reactant concentration changing with time'],
 ['P-1, Q-3, R-2','P-3, Q-2, R-1','P-3, Q-1, R-2','P-2, Q-1, R-3'],2,
 'Graph P falls from a high value: a reactant is being used up.\nGraph Q starts at zero and rises: a product is being formed.\nGraph R shows a falling and a rising curve together. Both become level, so the reaction has reached equilibrium.',
 ['The reactant and product curves are exchanged. Tip: reactants fall, products rise.','A single rising curve shows only the product. Tip: look for both curves becoming level together.','Graph P has only one curve, and it falls. Tip: a falling curve is a reactant.'],img='c11-6-E42')
b.MT('43',QL,'medium','ΔG is the free energy change of a reaction, ΔG° its standard value, K its equilibrium constant and Q_c its reaction quotient. Match each state with the condition that is always true for it.',
 ['Equilibrium','Spontaneous in the forward direction','Not spontaneous in the forward direction'],
 ['ΔG > 0, Q_c > K','ΔG = 0','ΔG° = 0','ΔG < 0, Q_c < K'],
 ['P-3, Q-4, R-1','P-2, Q-4, R-1','P-2, Q-1, R-4','P-3, Q-1, R-4'],1,
 'ΔG = RT ln (Q_c ÷ K) decides the direction.\nAt equilibrium Q_c = K, so ΔG = 0. If ΔG < 0 the forward reaction is spontaneous, and if ΔG > 0 it is not.\nΔG° = 0 is true at equilibrium only in the special case K = 1. Some copies pair it with equilibrium too, but it is not a general condition.',
 ['ΔG° is zero only if K = 1. Tip: the condition for equilibrium is ΔG = 0, without the ° sign.','The signs for spontaneous and non-spontaneous are exchanged. Tip: spontaneous means free energy falls.','Both the sign of ΔG and the ° sign are mixed up. Tip: ΔG tells the direction; ΔG° tells the size of K.'])

# ---------- Assertion-Reason ----------
b.AR('44',AB,'medium','The acid strength of the hydrogen halides increases in the order HF < HCl < HBr < HI.',
 'For acids H–A of elements in the same group, the strength of the H–A bond matters more for acidity than the polarity of the bond.',0,
 'Down the group the halogen atom becomes larger and the H–A bond becomes weaker, so H^+ is lost more easily.\nHF has the most polar bond, yet it is the weakest acid of the four. This shows that bond strength is the deciding factor, so R explains A.',
 ['Bond strength is exactly what fixes this order. Tip: in a group look at bond strength; in a period look at polarity.','The reason is a correct rule for a group. Tip: HF is very polar but a weak acid, which supports the rule.','The order is correct: HI has the weakest bond and is the strongest acid. Tip: do not judge acids by electronegativity alone.'])
b.AR('45',BU,'easy','The pH of a solution of acetic acid and sodium acetate stays almost constant when a little acid or alkali is added.',
 'A solution of acetic acid and sodium acetate is a buffer around pH 4.75.',0,
 'Added H^+ is taken up by CH3COO^-, and added OH^- is removed by CH3COOH.\nThis is what a buffer does. The mixture works best near pH = pK_a of acetic acid, about 4.75. So R explains A.',
 ['The pH stays constant just because the mixture is a buffer. Tip: ask “why is A true?” and see if R answers it.','pK_a of acetic acid is about 4.75, so the reason is correct. Tip: a buffer works best near its pK_a.','A weak acid with its salt does resist a change in pH. Tip: weak acid + its conjugate base = buffer.'])
b.AR('46',BU,'medium','Hydrogen sulphide ionises only a little in water that contains hydrochloric acid.',
 'Hydrogen sulphide is a weak acid.',1,
 'H2S ⇌ 2H^+ + S^2-. HCl supplies a large amount of the common ion H^+, so the equilibrium shifts to the left and H2S ionises less.\nThe effect of HCl is due to the common ion effect. H2S is a weak acid, but this alone does not say why HCl lowers its ionisation. So R does not explain A.',
 ['Being weak explains low ionisation in pure water, not the further fall caused by HCl. Tip: the missing words are “common ion effect”.','H2S is a weak acid (K_a1 is about 10^-7), so the reason is correct. Tip: learn the few strong acids; H2S is not one of them.','H^+ from HCl does push the equilibrium back. Tip: a common ion always lowers the ionisation of a weak acid.'])
b.AR('47',KC,'easy','At a given temperature, every chemical reaction has its own fixed value of the equilibrium constant.',
 'The equilibrium constant does not depend on temperature.',2,
 'At one temperature, K has the same value whatever the starting concentrations, so A is correct.\nBut K changes when the temperature changes: it rises for endothermic and falls for exothermic reactions. So R is incorrect.',
 ['R is false, so it cannot explain anything. Tip: A itself says “at a given temperature”, which hints that temperature matters.','K does change with temperature. Tip: temperature is the only factor that changes K.','A is correct and R is wrong, not the other way round. Tip: K is fixed only while the temperature is fixed.'])
b.AR('48',HY,'medium','A solution of ammonium carbonate in water is basic.',
 'For a salt of a weak acid and a weak base, the K_a of the acid and the K_b of the base decide whether its solution is acidic or basic.',0,
 'Ammonium carbonate comes from the weak base NH4OH (K_b about 1.8 × 10^-5) and the ion HCO3^- acting as a very weak acid (K_a about 5.6 × 10^-11).\nK_b is much larger than K_a, so CO3^2- hydrolyses more than NH4^+ and gives an excess of OH^-. The solution is basic, and R explains why.',
 ['Comparing K_a and K_b is just how we find that the solution is basic. Tip: K_b > K_a means basic.','Both ions of such a salt hydrolyse, so both constants matter. Tip: only salts of a strong acid and a strong base do not hydrolyse.','The solution is basic, since the acid part is much weaker than the base part. Tip: compare the numbers, not the names.'])
b.AR('49',BU,'hard','A solution of ammonium acetate alone is as good a buffer as an equally concentrated mixture of acetic acid and sodium acetate.',
 'Acetic acid is a weak acid and NH4OH is a weak base.',3,
 'R is a correct fact.\nA good buffer needs large amounts of a weak acid and its conjugate base together. A solution of ammonium acetate alone has pH about 7 and holds very little free CH3COOH or NH4OH.\nSo it resists a change in pH only weakly, and A is incorrect. Some books call it a weak or “simple” buffer for this reason.',
 ['R is true but A is not. Tip: a good buffer has comparable amounts of acid and conjugate base.','A is not correct: pH 7 is far from pK_a 4.76 of CH3COOH and 9.25 of NH4^+. Tip: a buffer works best within about 1 unit of pK_a.','It is the other way round. Tip: weak parents alone do not make the salt solution a good buffer.'])
b.AR('50',QL,'hard','PCl5(g) ⇌ PCl3(g) + Cl2(g) is at equilibrium. When helium is added at constant pressure and temperature, more PCl5 dissociates.',
 'Helium removes Cl2 from the reaction mixture.',2,
 'At constant pressure, adding helium makes the volume larger. The partial pressures of the reacting gases fall, so the equilibrium shifts to the side with more moles of gas, that is, towards PCl3 and Cl2. So A is correct.\nHelium is inert and does not react with Cl2, so R is incorrect.\nSome answer keys call both statements false; that would fit A only if the volume were kept constant.',
 ['Helium does not react with Cl2, so R is false. Tip: inert gases do not remove any reactant or product.','R is false, not just a poor explanation. Tip: the real cause is the larger volume.','A is true at constant pressure, and R is false. Tip: constant volume gives no shift; constant pressure shifts to the side with more gas.'])

# ---------- Long answer ----------
b.W('51',QL,'easy',3,'Q_c is the reaction quotient and K_c is the equilibrium constant of a reaction. How do you use them to tell that\n(a) the net reaction goes forward,\n(b) the net reaction goes backward,\n(c) there is no net reaction?',
 'For aA + bB ⇌ cC + dD, Q_c has the same form as K_c (products over reactants, each raised to its coefficient). Q_c uses the concentrations at any moment, while K_c uses the equilibrium concentrations.\n(a) Q_c < K_c: there is too little product. The net reaction goes in the forward direction until Q_c = K_c.\n(b) Q_c > K_c: there is too much product. The net reaction goes in the backward direction until Q_c = K_c.\n(c) Q_c = K_c: the mixture is already at equilibrium. The forward and backward rates are equal, so there is no net reaction.',
 ['Q_c < K_c','forward direction / forward','Q_c > K_c','backward direction / backward','Q_c = K_c','equilibrium'],
 'The reaction always moves so that Q_c comes closer to K_c.',g='Long answer')
b.W('52',QL,'medium',5,'Ammonia is made by\nN2(g) + 3H2(g) ⇌ 2NH3(g), ΔH = –92.38 kJ mol^-1\n(a) Use Le Chatelier’s principle to explain which temperature and pressure give more ammonia.\n(b) What happens if argon is added to the equilibrium mixture at constant volume?',
 '(a) Temperature: ΔH is negative, so the forward reaction gives out heat.\nLow temperature favours the exothermic direction, so it increases the yield of ammonia.\nBut at very low temperature the reaction is too slow. So a moderate temperature of about 700 K is used with an iron catalyst. The catalyst makes equilibrium come faster but does not change the yield.\nPressure: 4 mol of gas (1 N2 + 3 H2) change to 2 mol of gas (NH3).\nHigh pressure favours the side with fewer moles of gas, so it increases the yield. About 200 atm is used.\n(b) Argon is inert. At constant volume the total pressure rises, but the concentrations and partial pressures of N2, H2 and NH3 stay the same.\nQ_c is still equal to K_c, so there is no effect on the equilibrium.',
 ['forward reaction is exothermic / exothermic / gives out heat','low temperature','high pressure','fewer moles of gas / fewer moles','argon has no effect / no effect','partial pressures stay the same / partial pressures'],
 'Yield and speed pull in opposite directions: low temperature gives more ammonia but slowly, so a middle temperature with a catalyst is chosen.',g='Long answer')
b.W('53',SP,'hard',4,'A sparingly soluble salt has the formula AₓB_y. In water it gives x cations of A (charge p+) and y anions of B (charge q–). Its molar solubility is S. Derive the relation between S and its solubility product K_sp.',
 'Step 1. Write the equilibrium between the solid and its ions:\nAₓB_y(s) ⇌ x A(aq) + y B(aq) (A has charge p+ and B has charge q–)\nStep 2. S mol of the salt in one litre gives xS mol of A ions and yS mol of B ions.\n[A] = xS and [B] = yS\nStep 3. K_sp = [A]ˣ × [B]ʸ\nStep 4. Put in the concentrations:\nK_sp = (xS)ˣ × (yS)ʸ = xˣ × yʸ × S⁽ˣ⁺ʸ⁾\nStep 5. Rearrange for S:\nS⁽ˣ⁺ʸ⁾ = K_sp ÷ (xˣ × yʸ)\nSo S is the (x + y)th root of K_sp ÷ (xˣ × yʸ).\nExample: for PbCl2, x = 1 and y = 2, so K_sp = 4S^3.',
 ['[A] = xS / xS','[B] = yS / yS','K_sp = (xS)ˣ × (yS)ʸ / xS yS','S is the (x + y)th root / root'],
 'The number of ions is used twice: once in the concentration (xS) and once as the power (x).',g='Long answer',aimg='c11-6-E53s')
b.W('54',QL,'hard',5,'Write the equation that links ΔG with the reaction quotient Q, and give the meaning of every term. Then answer:\n(a) Why does a reaction go forward when Q < K, and why is there no net reaction when Q = K?\n(b) Use Q to explain what a rise in pressure does to the equilibrium CO(g) + 3H2(g) ⇌ CH4(g) + H2O(g).',
 'ΔG = ΔG° + RT ln Q\nΔG = free energy change of the reaction at that moment; ΔG° = standard free energy change; R = gas constant; T = absolute temperature in kelvin; Q = reaction quotient.\n(a) At equilibrium ΔG = 0 and Q = K, so ΔG° = –RT ln K.\nPut this in the first equation: ΔG = –RT ln K + RT ln Q = RT ln (Q ÷ K)\nIf Q < K, then Q ÷ K is less than 1 and its logarithm is negative. ΔG is negative, so the forward reaction is spontaneous.\nIf Q = K, then ln 1 = 0 and ΔG = 0. There is no net reaction.\n(b) K_c = [CH4][H2O] ÷ ([CO][H2]^3)\nSuppose the pressure is doubled by making the volume half. Every concentration becomes 2 times.\nQ_c = (2[CH4] × 2[H2O]) ÷ (2[CO] × (2[H2])^3) = (4 ÷ 16) × K_c = K_c ÷ 4\nNow Q_c < K_c, so the reaction goes in the forward direction and more CH4 and H2O form.',
 ['ΔG = ΔG° + RT ln Q','ΔG = RT ln (Q ÷ K) / RT ln (Q ÷ K)','ΔG is negative / negative','ΔG = 0','K_c ÷ 4 / Q_c < K_c','forward direction / forward'],
 'A rise in pressure changes Q, not K. The reaction then moves to the side with fewer moles of gas (4 mol → 2 mol) until Q = K again.',g='Long answer')
