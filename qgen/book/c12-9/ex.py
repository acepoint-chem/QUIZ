import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-9','exemplar')
CN,PA,PP,BA,RX,DT,DZ=range(7)
PQ=['P','Q','R','S']

# ---------- MCQ-I ----------
b.M('1',CN,'easy','Three of these amines are primary or secondary. Which one is tertiary (3°)?',
 ['1-Methylcyclohexylamine','tert-Butylamine','Triethylamine','N-Methylaniline'],2,
 'Count the carbon groups bonded to nitrogen.\nTriethylamine is (C2H5)3N. Its nitrogen has three carbon groups and no H atom, so it is a 3° amine.\n1-Methylcyclohexylamine and tert-butylamine have –NH2 (1°). N-Methylaniline has –NH– (2°).',
 ['Its C-1 is a tertiary carbon, but nitrogen has only one carbon group: –NH2. Tip: look at nitrogen, not at carbon.','"tert" tells you about the carbon of the butyl group. The amine is (CH3)3C–NH2, which is primary. Tip: –NH2 always means a primary amine.','Its nitrogen has two carbon groups (C6H5 and CH3) and one H, so it is secondary. Tip: –NH– means secondary.'])
b.M('2',CN,'easy','Give the IUPAC name of the amine CH2=CH–CH2–NH–CH3.',
 ['Allylmethylamine','N-Methylprop-2-en-1-amine','2-Amino-4-pentene','4-Aminopent-1-ene'],1,
 'Nitrogen is bonded to two groups: CH2=CH–CH2– and CH3–.\nThe larger group is the parent chain: three carbon atoms, with the amine on C-1 and the double bond at C-2. This is prop-2-en-1-amine.\nThe smaller group is written as N-methyl.\nName: N-methylprop-2-en-1-amine.',
 ['This is the common name. Tip: an IUPAC name ends in -amine joined to the name of the parent chain.','Nitrogen is between the carbon atoms, so there is no five-carbon chain. Tip: a chain cannot pass through nitrogen.','This also counts five carbon atoms in one chain, and it treats the amine as a prefix. Tip: the smaller group on nitrogen gets the prefix N-.'])
b.M('3',BA,'medium','All four compounds are dissolved in water. Which one is the strongest base?',
 ['(CH3)2NH','CH3NH2','NC–CH2–NH2','C6H5NHCH3'],0,
 'A smaller pK_b means a stronger base.\n(CH3)2NH has two CH3 groups that release electrons, and its cation is still well hydrated. pK_b = 3.27.\nCH3NH2 has only one CH3 group: pK_b = 3.38.\nThe CN group pulls electrons away from nitrogen. In C6H5NHCH3 the lone pair is shared with the ring (pK_b = 9.30). Both are weaker.',
 ['It has only one electron releasing CH3 group, so it is a little weaker than (CH3)2NH. Tip: for methylamines in water, 2° > 1° > 3°.','CN is an electron withdrawing group (–I effect), so the lone pair is less available. Tip: a withdrawing group makes an amine a weaker base.','The lone pair is shared with the benzene ring by resonance. Tip: arylamines are much weaker bases than alkylamines.'])
b.M('4',BA,'easy','Four amines P, Q, R and S are drawn. Which one accepts a proton least easily, that is, which is the weakest Brönsted base?',
 PQ,0,
 'P is aniline. Its lone pair is shared with the benzene ring by resonance, so it is less available for H^+.\nQ (piperidine), R (cyclohexylamine) and S (methylamine) have nitrogen on sp3 carbon atoms. Alkyl groups release electrons, so they are much stronger bases.',
 ['Q is a 2° aliphatic amine with a ring. The ring has no double bonds, so there is no resonance. Tip: check if the ring is aromatic.','R looks like aniline, but its ring is saturated. Tip: a hexagon without double bonds is cyclohexane.','S has an electron releasing CH3 group, so it is stronger even than ammonia. Tip: aliphatic amine > NH3 > aromatic amine.'],fixed=True,img='c12-9-E04')
b.M('5',RX,'medium','Benzylamine is alkylated with a halide R–X:\nC6H5CH2NH2 + R–X → C6H5CH2NHR\nWhich halide is the best choice if the reaction must go by the SN1 path?',
 ['CH3Br','C6H5Br','C2H5Br','C6H5CH2Br'],3,
 'In an SN1 reaction, a carbocation forms in the slow step.\nC6H5CH2Br gives the benzyl cation, C6H5CH2^+. The benzene ring spreads its positive charge by resonance, so it is stable and forms easily.\nCH3^+ and C2H5^+ are unstable. C6H5Br does not ionise.',
 ['CH3Br reacts by SN2, because CH3^+ is very unstable. Tip: methyl halides are best for SN2, not SN1.','The C–Br bond on the ring has partial double bond character and does not break easily. Tip: aryl halides and benzyl halides are very different.','C2H5Br is a primary halide without resonance help, so it also prefers SN2. Tip: for SN1 look for benzyl, allyl or 3° halides.'])
b.M('6',PA,'medium','A student wants to change Ar–NO2 into Ar–NH2. Three of these reagents work well. Which one is NOT a good choice?',
 ['Excess H2 with Pt','Fe and HCl','LiAlH4 in ether','Sn and HCl'],2,
 'H2 with Pt, Fe with HCl and Sn with HCl all reduce an aryl nitro compound to the primary amine.\nLiAlH4 behaves differently. With aryl nitro compounds it mostly gives azo compounds, Ar–N=N–Ar.',
 ['Catalytic hydrogenation is a standard way to reduce NO2 to NH2. Tip: Ni, Pd and Pt all work as catalysts.','Iron scrap and HCl is the reagent preferred in industry. Tip: metal + acid reduces aryl nitro compounds to amines.','Tin with HCl is a common laboratory reagent for this change. Tip: remember nitrobenzene to aniline with Sn and HCl.'])
b.M('7',PA,'easy','R–X must be changed into the primary amine R–CH2–NH2, which has one more CH2 group. Which reagent should supply the nitrogen atom?',
 ['Potassium cyanide, KCN','Sodium amide, NaNH2','Sodium azide, NaN3','Potassium phthalimide, C6H4(CO)2N^-K^+'],0,
 'KCN brings both one carbon atom and one nitrogen atom.\nR–X + KCN → R–CN + KX\nThe nitrile is then reduced:\nR–CN + 4[H] → R–CH2–NH2\nThe other reagents bring nitrogen only, so the chain does not grow.',
 ['It has nitrogen but no carbon atom to add. Tip: to make the chain longer, the reagent must contain carbon.','An azide gives R–N3, and its reduction gives R–NH2 with the same number of carbon atoms. Tip: azide does not add carbon.','Its carbon atoms leave as phthalic acid, so only nitrogen stays in the amine. Tip: Gabriel synthesis keeps the chain length.'])
b.M('8',PA,'easy','In the Gabriel synthesis, where does the nitrogen atom of the amine come from?',
 ['Sodium azide, NaN3','Sodium nitrite, NaNO2','Potassium cyanide, KCN','Potassium phthalimide, C6H4(CO)2N^-K^+'],3,
 'Phthalimide reacts with ethanolic KOH and forms potassium phthalimide.\nIts nitrogen attacks the alkyl halide and gives N-alkylphthalimide.\nHydrolysis with alkali then sets free the primary amine R–NH2. So the nitrogen comes from phthalimide.',
 ['Azides can also be reduced to amines, but that is another method. Tip: Gabriel = phthalimide.','NaNO2 with HCl is used to make diazonium salts. Tip: nitrite is a reagent for amines, not their source here.','KCN gives a nitrile, and the amine then has one more carbon atom. Tip: Gabriel synthesis does not change the chain length.'])
b.M('9',PA,'medium','Which set of reactants is the most suitable for making a secondary (2°) amine?',
 ['2° R–Br with NH3','1° R–NH2 with RCHO, then H2 with Pt','2° R–Br with NaCN, then H2 with Pt','1° R–Br (2 mol) with potassium phthalimide, then H3O^+ and heat'],1,
 'The primary amine and the aldehyde form an imine:\nR–NH2 + RCHO → R–N=CH–R + H2O\nH2 with Pt reduces the C=N bond:\nR–N=CH–R + H2 → R–NH–CH2–R\nNitrogen now has two carbon groups, so it is a 2° amine.',
 ['Here "2°" is the class of the halide. The first product is R–NH2, a 1° amine, in a mixture. Tip: the class of the amine depends on nitrogen only.','The nitrile R–CN is reduced to R–CH2–NH2, a 1° amine. Tip: cyanide followed by reduction always gives –CH2NH2.','Phthalimide nitrogen takes only one alkyl group, so the product is a 1° amine. Tip: Gabriel synthesis gives only primary amines.'])
b.M('10',PA,'easy','Which reagent is best for this change?\n2-Phenylpropanamide → 2-phenylpropan-1-amine\nC6H5CH(CH3)CONH2 → C6H5CH(CH3)CH2NH2',
 ['Excess H2','Br2 in aqueous NaOH','LiAlH4 in ether','Iodine with red phosphorus'],2,
 'The C=O group becomes CH2 and the number of carbon atoms stays the same.\nThis is the reduction of an amide, and LiAlH4 does it:\nR–CONH2 → R–CH2–NH2',
 ['An amide is very hard to reduce with hydrogen in ordinary conditions. Tip: for amides think of LiAlH4.','This is the Hoffmann bromamide reaction; the amine would lose one carbon atom. Tip: count the carbon atoms on both sides.','I2 with red phosphorus is used to make alkyl iodides from alcohols. Tip: it is not a reagent for amides.'])
b.M('11',PA,'easy','2-Phenylpropanamide must be changed into 1-phenylethanamine:\nC6H5CH(CH3)CONH2 → C6H5CH(CH3)NH2\nWhich reagent is best?',
 ['NaOH with Br2','Excess H2 with Pt','NaBH4 in methanol','LiAlH4 in ether'],0,
 'The product has one carbon atom less than the amide: the C=O carbon is lost.\nThis is the Hoffmann bromamide degradation:\nR–CONH2 + Br2 + 4NaOH → R–NH2 + Na2CO3 + 2NaBr + 2H2O',
 ['Hydrogenation cannot remove a carbon atom. Tip: a shorter chain means degradation, not reduction.','NaBH4 is a mild reducing agent and does not reduce amides. Tip: it is used for aldehydes and ketones.','LiAlH4 keeps the carbon and gives 2-phenylpropan-1-amine. Tip: LiAlH4 = same carbon number, Br2 with NaOH = one carbon less.'])
b.M('12',PA,'easy','Which compound undergoes the Hoffmann bromamide degradation?',
 ['ArNH2','ArCONH2','ArNO2','ArCH2NH2'],1,
 'This reaction needs an amide with a free –CONH2 group.\nArCONH2 + Br2 + 4NaOH → ArNH2 + Na2CO3 + 2NaBr + 2H2O\nThe aryl group moves from the C=O carbon to nitrogen, and the C=O carbon leaves as carbonate.',
 ['ArNH2 is the product of the reaction, not the starting compound. Tip: amide in, amine out.','A nitro compound has no C=O group. It is changed to an amine by reduction. Tip: the name "bromamide" means bromine + amide.','This is already an amine, with no C=O group. Tip: look for –CONH2.'])
b.M('13',BA,'medium','Compare the basic strength of I, II and III in the picture. Which order goes from the weakest base to the strongest?',
 ['II < III < I','III < I < II','III < II < I','II < I < III'],3,
 'I is aniline, the reference.\nII has NO2 at the para position. It pulls electrons away from nitrogen (–I and –R effects), so II is weaker than aniline.\nIII has CH3 at the para position. It releases electrons, so III is stronger than aniline.\nOrder: II < I < III',
 ['CH3 releases electrons, so III must be stronger than I. Tip: releasing group, stronger base.','This is the exact opposite: it treats NO2 as a releasing group. Tip: NO2 makes a base weaker.','III cannot be the weakest, because CH3 helps the lone pair. Tip: place aniline in the middle, then add each substituent.'],img='c12-9-E13')
b.M('14',RX,'easy','Methylamine is treated with aqueous nitrous acid. According to the general reaction of 1° aliphatic amines, what does it form?',
 ['CH3–O–N=O','CH3–O–CH3','CH3OH','CH3CHO'],2,
 'A 1° aliphatic amine and HNO2 first give an alkyldiazonium salt. It is very unstable and loses N2.\nWater then gives the alcohol:\nCH3NH2 + HNO2 → CH3OH + N2 + H2O',
 ['This is methyl nitrite. It is not the product given by the general reaction, which is an alcohol. Tip: 1° aliphatic amine + HNO2 → alcohol + N2.','An ether has two carbon groups on oxygen; the general reaction puts OH in place of NH2. Tip: replace NH2 by OH.','Nothing here oxidises the carbon, and methylamine has only one carbon atom. Tip: count the carbon atoms.'])
b.M('15',RX,'easy','Bubbles of a gas are seen when nitrous acid is added to methylamine. Which gas is it?',
 ['NH3','N2','H2','C2H6'],1,
 'Methylamine and HNO2 form an unstable diazonium salt. It breaks down at once and gives nitrogen gas.\nCH3NH2 + HNO2 → CH3OH + N2 + H2O\nThe volume of N2 can be measured, so this reaction is used to estimate amino acids and proteins.',
 ['The nitrogen of the amine joins the nitrogen of HNO2; it does not leave as ammonia. Tip: diazonium salts lose N2.','No H2 forms, because no metal reacts with the acid. Tip: write the balanced equation first.','Two CH3 groups do not join here. Tip: the carbon part ends as an alcohol.'])
b.M('16',RX,'easy','Benzene is nitrated with a mixture of conc. HNO3 and conc. H2SO4. Which species attacks the ring first?',
 ['NO2^+','NO2','NO^+','NO2^-'],0,
 'H2SO4 gives H^+ to HNO3, which then loses water:\nHNO3 + 2H2SO4 ⇌ NO2^+ + H3O^+ + 2HSO4^-\nNO2^+ is the nitronium ion. It is a strong electrophile and attacks the electron-rich ring.',
 ['NO2 is a neutral molecule. The attack needs a positive electrophile. Tip: write the charge on the nitronium ion.','NO^+ is the nitrosonium ion. It forms from nitrous acid. Tip: nitration needs NO2^+, nitrosation needs NO^+.','A negative ion is not attracted by the π electrons of the ring. Tip: in electrophilic substitution the attacker is short of electrons.'])
b.M('17',PA,'easy','Aromatic nitro compounds are reduced with iron and hydrochloric acid. What class of compound forms?',
 ['Aromatic oxime','Aromatic hydrocarbon','Aromatic amide','Aromatic primary amine'],3,
 'Fe with HCl changes the –NO2 group into an –NH2 group:\nAr–NO2 + 6[H] → Ar–NH2 + 2H2O\nAr–NH2 is an aromatic primary amine. For example, nitrobenzene gives aniline.',
 ['An oxime has a C=N–OH group and comes from an aldehyde or a ketone. Tip: NO2 is reduced to NH2.','The nitrogen atom stays on the ring. Tip: only the oxygen atoms of NO2 are removed.','An amide needs a C=O group, and there is none here. Tip: amide = –CONH2, amine = –NH2.'])
b.M('18',BA,'medium','P, Q, R and S are drawn in the picture. Which amine reacts most readily with dilute hydrochloric acid?',
 PQ,1,
 'The stronger base reacts more readily with H^+.\nFor methylamines in water, the order is (CH3)2NH > CH3NH2 > (CH3)3N. The inductive effect, hydration of the cation and crowding act together.\nAniline (S) is the weakest, because its lone pair is shared with the ring.\npK_b values: Q 3.27, P 3.38, R 4.22, S 9.38.',
 ['CH3NH2 has only one electron releasing group, so it is slightly weaker than Q. Tip: in water 2° amines are the strongest.','Three CH3 groups release more electrons, but the cation is poorly hydrated and nitrogen is crowded. Tip: the 3° amine is not the strongest in water.','The ring takes part of the lone pair. Tip: aniline is a much weaker base than aliphatic amines.'],fixed=True,img='c12-9-E18')
b.M('19',RX,'easy','A primary amine reacts with an acid anhydride. What type of compound is formed?',
 ['Imide','Amide','Secondary amine','Imine'],1,
 'The amine replaces one part of the anhydride. This is acylation:\nR–NH2 + (R\'CO)2O → R–NH–CO–R\' + R\'COOH\nR–NH–CO–R\' is an amide (N-substituted).\nExample: aniline with ethanoic anhydride gives acetanilide.',
 ['An imide has two C=O groups on the same nitrogen. Normally only one acyl group enters. Tip: acylation of an amine stops after one acyl group.','A secondary amine forms with an alkyl halide, not with an acylating agent. Tip: C=O next to N means amide.','An imine (C=N) forms from an amine and an aldehyde or ketone. Tip: anhydride → amide, aldehyde → imine.'])
b.M('20',DZ,'easy','Ar–N2^+Cl^- → Ar–Cl + N2\nThe reagent is copper powder with HCl. What is the name of this reaction?',
 ['Sandmeyer reaction','Claisen reaction','Gattermann reaction','Carbylamine reaction'],2,
 'In the Gattermann reaction, a diazonium salt reacts with HCl or HBr in the presence of copper powder and gives the aryl halide.\nIn the Sandmeyer reaction, the reagent is a copper(I) salt: CuCl with HCl, or CuBr with HBr.',
 ['The product is the same, but the Sandmeyer reaction uses Cu2Cl2 or Cu2Br2. Tip: copper salt = Sandmeyer, copper powder = Gattermann.','The Claisen reaction joins carbonyl compounds and has no diazonium salt. Tip: look at the starting compound.','The carbylamine reaction is a test for 1° amines with CHCl3 and KOH. Tip: it gives a bad-smelling isocyanide.'])
b.M('21',PA,'easy','Which method is best for changing an alkyl halide into a primary amine with the same number of carbon atoms?',
 ['Gabriel phthalimide synthesis','Hoffmann bromamide reaction','Sandmeyer reaction','Reaction with NH3'],0,
 'In the Gabriel synthesis, R–X gives R–NH2 with no change in the number of carbon atoms.\nThe phthalimide nitrogen can take only one alkyl group, so no 2° or 3° amine forms and the product is pure.',
 ['It starts from an amide, not from an alkyl halide, and it removes one carbon atom. Tip: Hoffmann = one carbon less.','It changes a diazonium salt into an aryl halide or cyanide. Tip: Sandmeyer uses up an amine; it does not make one.','Ammonia keeps the chain length, but it gives a mixture of 1°, 2°, 3° amines and a quaternary salt. Tip: "best" means a pure product.'])
b.M('22',DZ,'medium','Benzenediazonium chloride is added to each compound. Which one will NOT give an azo coupling product?',
 ['Aniline','Phenol','Anisole','Nitrobenzene'],3,
 'The diazonium ion is a weak electrophile. It attacks only rings that are rich in electrons.\nNH2, OH and OCH3 release electrons by resonance and activate the ring.\nNO2 withdraws electrons and deactivates the ring, so nitrobenzene does not couple.',
 ['NH2 is a strong activating group; aniline couples and gives p-aminoazobenzene. Tip: amines are common partners in coupling.','Phenol couples in mild alkali and gives an orange dye. Tip: OH activates the ring strongly.','OCH3 releases electrons by resonance, so anisole can couple. Tip: look for the electron withdrawing group.'])
b.M('23',BA,'medium','P, Q, R and S are drawn in the picture. Which compound is the weakest Brönsted base?',
 PQ,2,
 'Oxygen is more electronegative than nitrogen, so it holds its lone pair more tightly. The OH compounds R and S are weaker bases than the amines P and Q.\nIn R (phenol), the lone pair of oxygen is also shared with the benzene ring. In S (cyclohexanol) it is not.\nSo R is the weakest base.',
 ['Aniline is a weak base for an amine, but nitrogen still gives its lone pair more easily than oxygen. Tip: compare the atoms first, N or O.','Cyclohexylamine is the strongest base here: nitrogen, with no resonance. Tip: a saturated ring behaves like an alkyl group.','Cyclohexanol has no resonance, so its lone pair is more available than that of phenol. Tip: after the atom, check for resonance.'],fixed=True,img='c12-9-E23')
b.M('24',BA,'medium','Four bases P, Q, R and S are drawn in the picture. Which one is the strongest Brönsted base?',
 PQ,3,
 'S is pyrrolidine, a saturated 2° amine. Two alkyl parts of the ring release electrons to nitrogen, and there is no resonance. It is the strongest base.\nIn R (pyrrole), the lone pair of nitrogen is a part of the aromatic system, so it is not free.\nIn P (aniline), the lone pair is shared with the ring. Q (ammonia) has no alkyl group.',
 ['The lone pair of aniline is shared with the benzene ring. Tip: aniline is weaker than ammonia.','Ammonia has no electron releasing group. Tip: aliphatic amines are stronger bases than ammonia.','The lone pair of pyrrole is needed for its six π electrons, so it is hardly basic. Tip: check if the lone pair is a part of an aromatic ring.'],fixed=True,img='c12-9-E24')
b.M('25',BA,'medium','Arrange H2O, NH3, OH^- and NH2^- from the strongest base to the weakest.',
 ['OH^- > NH2^- > H2O > NH3','NH2^- > OH^- > NH3 > H2O','NH3 > H2O > NH2^- > OH^-','H2O > NH3 > OH^- > NH2^-'],1,
 'A negative ion gives its lone pair more easily than a neutral molecule. So NH2^- and OH^- come before NH3 and H2O.\nNitrogen is less electronegative than oxygen, so it gives its lone pair more easily. So NH2^- > OH^- and NH3 > H2O.\nOrder: NH2^- > OH^- > NH3 > H2O',
 ['This puts oxygen before nitrogen. Tip: NH3 is a weaker acid than H2O, so NH2^- is a stronger base than OH^-.','The neutral molecules are placed before the ions. Tip: a negative charge makes a base stronger.','This is the exact reverse, the order from weakest to strongest. Tip: check the direction that is asked.'])
b.M('26',PP,'easy','Four compounds are given:\n(I) CH3CH2CH2NH2\n(II) (CH3)3N\n(III) CH3CH2–NH–CH3\n(IV) CH3CH2CH3\nWhich one is the most volatile?',
 ['I','II','III','IV'],3,
 'The most volatile compound has the weakest forces between its molecules.\nI and III have N–H bonds, so their molecules form hydrogen bonds.\nII has no N–H bond, but its molecules are polar.\nIV is propane. It is a non-polar hydrocarbon with only weak dispersion forces, so it is the most volatile.',
 ['A 1° amine has two N–H bonds and the strongest hydrogen bonding of the three amines. Tip: more N–H bonds, higher boiling point.','It has no hydrogen bonding with its own kind, but it is still polar and heavier than propane. Tip: it is only the most volatile amine here.','A 2° amine has one N–H bond, so it still forms hydrogen bonds. Tip: compare the amines with the alkane too.'],fixed=True)
b.MU('27',PA,'medium','In which of these methods does the amine have the same total number of carbon atoms as the starting compound? For the phthalimide method, take the alkyl halide as the starting compound. (More than one may be correct)',
 ['Reduction of a nitrile R–CN with LiAlH4','Reduction of an amide R–CONH2 with LiAlH4, then water','Heating an alkyl halide R–X with potassium phthalimide, then hydrolysis','Treating an amide R–CONH2 with Br2 in aqueous NaOH'],[0,1,2],
 'Nitrile: R–CN → R–CH2–NH2. The CN carbon stays, so the number is the same.\nAmide with LiAlH4: R–CONH2 → R–CH2–NH2. The number is the same.\nGabriel synthesis: R–X → R–NH2. The number is the same.\nHoffmann bromamide reaction: R–CONH2 → R–NH2. The C=O carbon is lost, so the amine has one carbon atom less.\nSome copies of the book print "nitrite" for nitrile and give only the phthalimide method as the answer.',
 ['A nitrile route is called a step-up method when you count from the alkyl halide: R–X → R–CN → R–CH2NH2. Counted from the nitrile, nothing is added.','LiAlH4 and Br2 with NaOH both act on an amide, but only the second one removes a carbon atom.'])

# ---------- MCQ-II ----------
b.MU('28',DZ,'easy','Sandmeyer\'s reaction makes many aryl compounds from diazonium salts. Which of these can NOT be made by it? (More than one may be correct)',
 ['Chlorobenzene','Iodobenzene','Bromobenzene','Fluorobenzene'],[1,3],
 'Sandmeyer\'s reaction uses copper(I) salts: CuCl, CuBr or CuCN. It puts Cl, Br or CN on the ring.\nIodobenzene is made by warming the diazonium salt with KI. No copper salt is needed.\nFluorobenzene is made by treating the salt with HBF4 and then heating the diazonium fluoroborate.',
 ['Iodobenzene and fluorobenzene can be made from diazonium salts, but by other reactions, not by Sandmeyer\'s.','Read the word NOT in the question before you choose.'])
b.MU('29',PA,'easy','Nitrobenzene must be reduced to aniline. Which reagents can do this? (More than one may be correct)',
 ['Sn with HCl','Fe with HCl','Sn with NH4OH','H2 with Pd'],[0,1,3],
 'C6H5NO2 + 6[H] → C6H5NH2 + 2H2O\nA metal such as Sn or Fe with HCl does this reduction. Hydrogen with a finely divided Pd, Pt or Ni catalyst does it too.\nTin with NH4OH does not give aniline. The complete reduction by a metal needs an acidic medium.',
 ['The metal alone is not enough. Tin and iron reduce NO2 to NH2 in acid, not in a weak base.','Do not forget catalytic hydrogenation: it needs no acid.'])
b.MU('30',DT,'easy','A primary amine is warmed with a reagent in the carbylamine test. Which of these species take part in this test as a reactant or a product? (More than one may be correct)',
 ['COCl2','R–NC','CHCl3','NaNO2 + HCl'],[1,2],
 'R–NH2 + CHCl3 + 3KOH → R–NC + 3KCl + 3H2O\nThe reactant is chloroform, CHCl3, with ethanolic KOH.\nThe product is the isocyanide (carbylamine) R–NC. Its very bad smell shows that a primary amine is present.',
 ['COCl2 is phosgene. It can form when chloroform stands in air and light, but it has no part in this test.','NaNO2 with HCl is the reagent for the nitrous acid test, not for the carbylamine test.'])
b.MU('31',DZ,'easy','Which reagents change benzenediazonium chloride into benzene? (More than one may be correct)',
 ['H3PO2','SnCl2 with HCl','LiAlH4','CH3CH2OH'],[0,3],
 'Here the N2^+ group must be replaced by H. A mild reducing agent does this.\nC6H5N2Cl + H3PO2 + H2O → C6H6 + N2 + H3PO3 + HCl\nC6H5N2Cl + CH3CH2OH → C6H6 + N2 + CH3CHO + HCl\nH3PO2 is oxidised to H3PO3, and ethanol is oxidised to ethanal.',
 ['SnCl2 with HCl keeps both nitrogen atoms and gives phenylhydrazine, C6H5NHNH2.','LiAlH4 is a strong reducing agent and is not used for this change. Think of "mild" for removing the diazonium group.'])
b.MU('32',RX,'medium','Acetanilide is treated with Br2 in CH3COOH, as in the picture. Which of the structures P, Q, R and S are formed? (More than one may be correct)',
 PQ,[0,1],
 'The –NHCOCH3 group releases electrons to the ring by resonance, so it directs Br to the ortho and para positions.\nP is the para product. It is the major product, because the para position is less crowded. Q is the ortho product (minor).\nThe C=O group also pulls the lone pair of nitrogen. So –NHCOCH3 activates the ring less than –NH2, and only one Br atom enters.',
 ['The tribromo product forms when aniline itself reacts with bromine water. Acetylation controls the reaction.','–NHCOCH3 is not a meta director, because its nitrogen has a lone pair next to the ring.'],fixed=True,img='c12-9-E32')
b.MU('33',RX,'hard','In the bromination of aniline, Br^+ adds to the ring and forms an arenium ion. This ion is a hybrid of resonance forms. Which structures in the picture show such an ion for aniline? (More than one may be correct)',
 PQ,[0,1,2],
 'The NH2 group directs Br to the ortho and para positions.\nP and Q: Br and H are on the ortho carbon. In Q, the positive charge is on a ring carbon. In P, it is on nitrogen, which shares its lone pair.\nR: Br and H are on the para carbon, and the positive charge is on nitrogen.\nS: Br and H are on the meta carbon. In this ion nitrogen cannot share the positive charge, so it is less stable and does not form in a useful amount.',
 ['Find the carbon that carries both H and Br, and then count its position from the NH2 group: 2 = ortho, 3 = meta, 4 = para.','A form with C=NH2^+ is specially stable, because every atom except H has a complete octet.'],fixed=True,img='c12-9-E33')
b.MU('34',PA,'easy','Which of these amines can be made by the Gabriel phthalimide synthesis? (More than one may be correct)',
 ['Aniline','Isobutylamine','2-Phenylethylamine','N-Methylbenzylamine'],[1,2],
 'Gabriel synthesis gives primary amines in which NH2 is on an sp3 carbon.\nIsobutylamine, (CH3)2CHCH2NH2, and 2-phenylethylamine, C6H5CH2CH2NH2, are of this type.\nAniline is a 1° amine, but it would need an aryl halide. Aryl halides do not react with the phthalimide ion.\nN-Methylbenzylamine is a 2° amine.',
 ['A benzene ring in the molecule is not a problem. In 2-phenylethylamine, NH2 is on the side chain, so an alkyl halide is used.','The nitrogen of phthalimide can take only one alkyl group, so 2° and 3° amines are not possible.'])
b.MU('35',RX,'medium','Four reactions P, Q, R and S are drawn in the picture. In which of them is the correct main product shown? (More than one may be correct)',
 PQ,[0,2],
 'P is correct. Chloroethane and ammonia give ethanamine. The second NH3 molecule takes up HCl and forms NH4Cl.\nQ is wrong. Aqueous KOH gives substitution, so the main product is 2-methylpropan-2-ol. The alkene needs alcoholic KOH.\nR is correct. Alcoholic KOH removes HCl from chlorocyclohexane and gives cyclohexene.\nS is wrong. Propan-1-amine has three carbon atoms, but the alcohol shown has four.',
 ['Aqueous KOH and alcoholic KOH give different products. Read the solvent first.','Count the carbon atoms on both sides. HNO2 changes NH2 into OH but cannot add a carbon atom.'],fixed=True,img='c12-9-E35')
b.MU('36',RX,'medium','A chemist wants the p-nitro derivative as the clear main product from aniline. Which procedures are suitable? (More than one may be correct)',
 ['Acetyl chloride with pyridine first, then conc. H2SO4 + conc. HNO3','Conc. HNO3 + conc. H2SO4 directly','Dilute HCl first, then conc. H2SO4 + conc. HNO3','Acetic anhydride with pyridine first, then conc. H2SO4 + conc. HNO3'],[0,3],
 'Acetyl chloride and acetic anhydride both change –NH2 into –NHCOCH3. This group is ortho and para directing and is not changed into a meta directing group by the acid. So the p-nitro compound is the main product. Hydrolysis then gives p-nitroaniline.\nIn strong acid, free aniline becomes the anilinium ion, –NH3^+, which is meta directing. Direct nitration gives about 51% para, 47% meta and 2% ortho product, with tarry oxidation products.',
 ['Dilute HCl does not protect the NH2 group. It changes it into –NH3^+, which directs to the meta position.','In direct nitration, the para isomer is only a little more than the meta isomer, so the method is not useful.'])
b.MU('37',RX,'medium','Which of these reactions are electrophilic aromatic substitutions? (More than one may be correct)',
 ['Diazotisation of aniline','Bromination of acetanilide','Acylation of aniline','Coupling of an aryldiazonium salt with phenol'],[1,3],
 'In electrophilic aromatic substitution, an electrophile replaces an H atom of the ring.\nBromination: Br replaces a ring H.\nCoupling: Ar–N2^+ is the electrophile and replaces the para H of phenol.\nIn diazotisation and in acylation of aniline, the change takes place at the nitrogen of the NH2 group. No ring H is replaced.',
 ['The presence of a benzene ring is not enough. Ask where the new bond forms: on a ring carbon or on nitrogen.','Acylation of aniline is N-acylation. It is not a Friedel–Crafts reaction.'])

# ---------- Short answer ----------
b.W('38',RX,'medium',2,'Benzene is nitrated with a mixture of conc. HNO3 and conc. H2SO4. What does HNO3 do in this mixture? Write the equations.',
 'HNO3 acts as a base in the mixture. It accepts H^+ from the stronger acid H2SO4.\nHNO3 + H2SO4 ⇌ H2NO3^+ + HSO4^-\nThe protonated acid then loses water and gives the nitronium ion:\nH2NO3^+ → NO2^+ + H2O\nNO2^+ is the electrophile that attacks the benzene ring.',
 ['acts as a base','accepts H^+ / takes H^+','nitronium ion / NO2^+','electrophile'],
 'An acid can act as a base when a stronger acid is present. H2SO4 is stronger than HNO3.')
b.W('39',RX,'medium',3,'Aniline is first changed into acetanilide, and only then is it nitrated. Why is the NH2 group acetylated before nitration?',
 'Problems with direct nitration of aniline:\n1. HNO3 is also an oxidising agent. The electron-rich ring of aniline is oxidised, and tarry products form.\n2. In the strongly acidic mixture, aniline changes to the anilinium ion, –NH3^+. This group is meta directing, so much m-nitroaniline forms.\nWhat acetylation does:\nThe –NHCOCH3 group activates the ring less than –NH2, so oxidation is avoided. It is ortho and para directing, so the p-nitro product is the main product.\nHydrolysis at the end gives back the NH2 group.',
 ['tarry products / oxidised','anilinium ion','meta directing','p-nitro product is the main product / ortho and para directing'],
 'Acetylation is a protection step: put on the acetyl group, do the substitution, then remove it by hydrolysis.',aimg='c12-9-E60s')
b.W('40',RX,'easy',1,'Benzylamine, C6H5CH2NH2, is treated with nitrous acid. Which organic product forms? Write the equation.',
 'The product is benzyl alcohol (phenylmethanol), and nitrogen gas is given off.\nC6H5CH2NH2 + HNO2 → C6H5CH2OH + N2 + H2O',
 ['benzyl alcohol / phenylmethanol / C6H5CH2OH','nitrogen gas / N2'],
 'NH2 is on the CH2 group, not on the ring. So benzylamine behaves like an aliphatic amine, and its diazonium salt is unstable.')
b.W('41',PA,'easy',1,'Name a suitable reagent for changing a nitrile, R–CN, into a primary amine. Write the general equation.',
 'Lithium aluminium hydride (LiAlH4) in ether, followed by water, is the best reagent.\nR–C≡N + 4[H] → R–CH2–NH2\nSodium in ethanol, or H2 with a nickel catalyst, can also be used.',
 ['lithium aluminium hydride / LiAlH4 / sodium in ethanol','R–CH2–NH2'],
 'The CN carbon becomes the CH2 of the amine, so R–X → R–CN → R–CH2–NH2 makes the chain longer by one carbon.')
b.W('42',DZ,'medium',2,'Look at the reaction in the picture. Find the structure and the name of A, and explain the two steps.',
 'A is 3-nitrotoluene (m-nitrotoluene).\nStep 1: NaNO2 and HCl at 273–278 K change the –NH2 group into the diazonium group, –N2^+Cl^-.\nStep 2: H3PO2 with water replaces the diazonium group by H, and N2 is given off.\nThe CH3 and NO2 groups do not change. NO2 is at the meta position to CH3.',
 ['3-nitrotoluene / m-nitrotoluene','diazonium group','replaces the diazonium group by H'],
 'Together, these two steps remove an NH2 group from the ring. NH2 first helps to place other groups, and then it is taken away.',img='c12-9-E42',aimg='c12-9-E42s')
b.W('43',DT,'easy',1,'Which compound is known as Hinsberg\'s reagent? Give its formula and one use.',
 'Hinsberg\'s reagent is benzenesulphonyl chloride, C6H5SO2Cl.\nIt is used to distinguish primary, secondary and tertiary amines from one another, and to separate their mixture.',
 ['benzenesulphonyl chloride / C6H5SO2Cl','distinguish primary, secondary and tertiary amines / separate their mixture'],
 '1° amine: product soluble in alkali. 2° amine: product insoluble in alkali. 3° amine: no reaction.')
b.W('44',DZ,'easy',1,'A solution of benzenediazonium chloride is used as soon as it is made, and it is not kept in a bottle. Why?',
 'Benzenediazonium chloride is very unstable.\nIn solution it is stable only for a short time at 273–278 K. When it becomes warmer, it reacts with water and gives phenol and N2.\nC6H5N2Cl + H2O → C6H5OH + N2 + HCl\nThe dry solid also decomposes easily.',
 ['very unstable / unstable','reacts with water / gives phenol','decomposes easily / 273–278 K'],
 'N2 is a very stable molecule and a very good leaving group. This is why the salt breaks down so easily.')
b.W('45',RX,'medium',2,'The NH2 group activates the benzene ring strongly, but the NHCOCH3 group activates it much less. Explain why.',
 'In aniline, the lone pair of nitrogen is shared only with the benzene ring. So the ring becomes very rich in electrons.\nIn acetanilide, nitrogen is also bonded to a C=O group. The lone pair is pulled towards the oxygen atom of C=O by resonance.\nSo the lone pair is less available to the ring, and the ring is less activated.',
 ['lone pair of nitrogen / lone pair','C=O group','resonance','less available to the ring / less available'],
 'Two groups compete for one lone pair: the ring and C=O. The NHCOCH3 group is still ortho and para directing.',aimg='c12-9-E45s')
b.W('46',BA,'easy',2,'CH3NH2 and CH3OH both have a lone pair and a CH3 group. Why is CH3NH2 the stronger base?',
 'Nitrogen is less electronegative than oxygen.\nSo nitrogen holds its lone pair less tightly and gives it to H^+ more easily.\nThe ion CH3NH3^+ is also more stable than CH3OH2^+, because nitrogen carries a positive charge better than oxygen.\nSo CH3NH2 is a stronger base than CH3OH.',
 ['nitrogen is less electronegative than oxygen / less electronegative','lone pair'],
 'Compare the atom with the lone pair first: the more electronegative atom gives its electrons less easily.')
b.W('47',RX,'easy',2,'Amines are often acylated with an acid chloride in the presence of pyridine. What does pyridine do?',
 'Pyridine acts as a base. It takes up the HCl that forms as a side product.\nR–NH2 + R\'COCl → R–NH–CO–R\' + HCl\nC5H5N + HCl → C5H5NH^+Cl^-\nThis moves the equilibrium to the right. It also stops HCl from changing the free amine into its salt, which could not react.',
 ['base','takes up the HCl / removes HCl','equilibrium to the right / side product'],
 'Without a base, a part of the amine would be lost as R–NH3^+Cl^-, whose nitrogen has no free lone pair.')
b.W('48',DZ,'medium',2,'An aryldiazonium chloride is coupled with aniline. Should the medium be acidic or basic? Give the reason and write the equation for benzenediazonium chloride.',
 'The coupling with aniline is done in a weakly acidic medium (pH about 4–5).\nC6H5N2^+Cl^- + C6H5NH2 → C6H5–N=N–C6H4–NH2 + HCl\nThe product is p-aminoazobenzene (yellow dye).\nIn a strongly acidic medium, aniline changes into C6H5NH3^+. This ion has no free lone pair, so its ring is not reactive.\nIn a strongly basic medium, the diazonium ion reacts with OH^- and is no longer an electrophile.',
 ['weakly acidic medium / weakly acidic','p-aminoazobenzene','C6H5NH3^+ / no free lone pair','electrophile'],
 'Phenol couples in a mildly alkaline medium, but aniline couples in a weakly acidic medium. Some copies of the book print "mild basic conditions" for aniline; the correct medium is weakly acidic.')
b.W('49',RX,'medium',2,'Aniline reacts with bromine dissolved in CS2, a non-polar solvent. Predict the products. How is this different from the reaction with bromine water?',
 'In CS2, only one Br atom enters the ring. A mixture of 4-bromoaniline (major) and 2-bromoaniline (minor) forms.\nC6H5NH2 + Br2 → Br–C6H4–NH2 + HBr\nWith bromine water, a white precipitate of 2,4,6-tribromoaniline forms at once.\nReason: in a non-polar solvent, Br2 is less polarised and is a weaker electrophile, so the reaction is slower.',
 ['4-bromoaniline','2-bromoaniline','less polarised / non-polar solvent'],
 'Phenol behaves in the same way: one Br in CS2, three Br atoms in water.',aimg='c12-9-E49s')
b.W('50',PP,'easy',2,'Three compounds have similar molar masses: CH3CH2CH3, CH3CH2NH2 and CH3CH2OH. Write them in order of increasing dipole moment and give the reason.',
 'Increasing dipole moment: CH3CH2CH3 < CH3CH2NH2 < CH3CH2OH\nPropane has only C–C and C–H bonds. It is almost non-polar (dipole moment nearly zero).\nOxygen is more electronegative than nitrogen. So the C–O and O–H bonds are more polar than the C–N and N–H bonds, and ethanol has a larger dipole moment than ethanamine.',
 ['CH3CH2CH3 < CH3CH2NH2 < CH3CH2OH','oxygen is more electronegative than nitrogen / more electronegative','non-polar'],
 'The boiling points follow the same order, because hydrogen bonds with O–H are stronger than those with N–H.')
b.W('51',CN,'easy',1,'"Allyl amine" is a common name. Write the structure of this compound and its IUPAC name.',
 'The allyl group is CH2=CH–CH2–.\nStructure of allyl amine: CH2=CH–CH2–NH2\nIUPAC name: prop-2-en-1-amine',
 ['CH2=CH–CH2–NH2','prop-2-en-1-amine'],
 'Give the lower number to the carbon with NH2. Do not mix allyl (CH2=CH–CH2–) with vinyl (CH2=CH–).',aimg='c12-9-E51s')
b.W('52',CN,'easy',1,'The picture shows an aromatic amine. What is its IUPAC name? To which class of amines (1°, 2° or 3°) does it belong?',
 'The parent compound is benzenamine (aniline).\nTwo CH3 groups are on nitrogen, so the prefix is N,N-dimethyl.\nIUPAC name: N,N-dimethylbenzenamine (also called N,N-dimethylaniline)\nNitrogen has three carbon groups and no H, so it is a 3° amine.',
 ['N,N-dimethylbenzenamine / N,N-dimethylaniline','3° amine'],
 'The letter N shows that the group is on nitrogen, not on the ring. Write N once for each group.',img='c12-9-E52')
b.W('53',DT,'medium',3,'Compound Z has the formula C3H9N. With benzenesulphonyl chloride, C6H5SO2Cl, it gives a solid that does not dissolve in alkali. Find Z and explain each step of your reasoning.',
 'Step 1: Z reacts with C6H5SO2Cl, so it is a 1° or a 2° amine. A 3° amine does not react.\nStep 2: The solid is insoluble in alkali. So it has no acidic H atom on nitrogen, and Z must be a secondary amine.\nStep 3: The only secondary amine with the formula C3H9N is CH3–NH–C2H5.\nZ is N-methylethanamine (ethylmethylamine).\nCH3–NH–C2H5 + C6H5SO2Cl → C6H5SO2–N(CH3)(C2H5) + HCl\nThe solid is N-ethyl-N-methylbenzenesulphonamide.',
 ['secondary amine','no acidic H atom on nitrogen / no acidic H','N-methylethanamine / ethylmethylamine'],
 'The other amines C3H9N are propan-1-amine and propan-2-amine (1°, product soluble in alkali) and (CH3)3N (3°, no reaction).',aimg='c12-9-E53s')
b.W('54',PA,'hard',3,'R–NH2 reacts with CH3–X to give R–NHCH3, but a 3° amine and a quaternary ammonium salt form as well. Suggest a two-step method that changes R–NH2 into R–NHCH3 only.',
 'Step 1: Carbylamine reaction. Heat the primary amine with chloroform and ethanolic KOH. An isocyanide forms.\nR–NH2 + CHCl3 + 3KOH → R–NC + 3KCl + 3H2O\nStep 2: Reduce the isocyanide with H2 and a Pd catalyst.\nR–NC + 2H2 → R–NH–CH3\nOnly one carbon atom is joined to nitrogen, so the product is a secondary amine only. No 3° amine or quaternary salt can form.',
 ['carbylamine reaction / isocyanide','chloroform / CHCl3','H2 and a Pd catalyst / reduce the isocyanide','R–NH–CH3'],
 'The carbon of CHCl3 becomes the new CH3 group. Do not confuse R–NC (gives R–NHCH3) with R–CN (gives R–CH2NH2).')
b.W('55',DZ,'easy',2,'Complete the reaction shown in the picture. Name the product and the type of reaction.',
 'The product is p-hydroxyazobenzene, an orange dye.\nC6H5N2^+Cl^- + C6H5OH → C6H5–N=N–C6H4–OH + HCl (the alkali takes up HCl)\nThis is a coupling reaction (azo coupling). It is an electrophilic aromatic substitution.\nIn mild alkali, phenol changes to the phenoxide ion, whose ring is very rich in electrons. The diazonium ion attacks its para position.',
 ['p-hydroxyazobenzene','coupling reaction / azo coupling','para position'],
 'Both nitrogen atoms stay in the product as the –N=N– group. Coupling is a reaction in which the diazo group is kept.',img='c12-9-E55',aimg='c12-9-E55s')
b.W('56',BA,'easy',2,'Aniline hardly dissolves in water, but it dissolves easily in aqueous HCl. Explain.',
 'Aniline is a base. The lone pair on nitrogen accepts H^+ from HCl, and a salt forms.\nC6H5NH2 + HCl → C6H5NH3^+Cl^-\nThe salt is anilinium chloride. It is ionic, and water hydrates its ions well, so it is soluble in water.\nAniline itself has a large hydrophobic ring, so it is only sparingly soluble in water.',
 ['base / accepts H^+','anilinium chloride','ionic / soluble in water'],
 'If NaOH is added to this solution, aniline comes back. This is used to separate amines from non-basic organic compounds.',aimg='c12-9-E56s')
b.W('57',PA,'hard',3,'Suggest a route for the change shown in the picture: cyclohexanecarboxamide to N-methylcyclohexanamine. Give the reagents of each step.',
 'Step 1: Hoffmann bromamide degradation. Br2 with KOH changes the amide into cyclohexanamine. The C=O carbon is lost.\nC6H11–CONH2 → C6H11–NH2\nStep 2: Carbylamine reaction. Heat with CHCl3 and alcoholic KOH. The isocyanide forms.\nC6H11–NH2 → C6H11–NC\nStep 3: Reduce the isocyanide with H2 and Pd.\nC6H11–NC → C6H11–NH–CH3',
 ['Hoffmann bromamide degradation / Br2 with KOH','carbylamine reaction / CHCl3','isocyanide','H2 and Pd'],
 'Reduction of the amide with LiAlH4 would give C6H11–CH2–NH2. It has the same number of carbon atoms, but nitrogen is in a different place.',img='c12-9-E57',aimg='c12-9-E57s')
b.W('58',PA,'medium',2,'Look at the two-step reaction in the picture. Identify A and B, and name the type of change in each step.',
 'A is the nitrile 3-(2-oxocyclohexyl)propanenitrile. CN^- replaces Cl on the side chain (nucleophilic substitution).\nSide chain: –CH2CH2Cl → –CH2CH2CN\nB is the primary amine 2-(3-aminopropyl)cyclohexan-1-one. H2 with Pd reduces the CN group to CH2NH2.\nSide chain: –CH2CH2CN → –CH2CH2CH2NH2\nThe C=O group of the ring does not change in these steps.',
 ['nitrile / –CH2CH2CN','nucleophilic substitution / replaces Cl','primary amine / –CH2CH2CH2NH2','reduces the CN group'],
 'KCN followed by reduction makes the side chain longer by one carbon atom: two carbon atoms become three.',img='c12-9-E58',aimg='c12-9-E58s')
b.W('59',DZ,'medium',4,'Write the steps and reagents for these two changes:\n(i) toluene to p-toluidine (4-methylaniline)\n(ii) p-toluidine diazonium chloride (4-methylbenzenediazonium chloride) to p-toluic acid (4-methylbenzoic acid)',
 '(i) Step 1: Nitrate toluene with conc. HNO3 and conc. H2SO4. CH3 directs NO2 to the ortho and para positions. Separate the p-nitrotoluene.\nStep 2: Reduce p-nitrotoluene with Fe and HCl (or Sn and HCl).\nCH3–C6H4–NO2 + 6[H] → CH3–C6H4–NH2 + 2H2O\n(ii) Step 1: Treat the diazonium salt with CuCN and KCN (Sandmeyer reaction).\nCH3–C6H4–N2Cl → CH3–C6H4–CN + N2\nStep 2: Hydrolyse the nitrile by boiling with dilute acid.\nCH3–C6H4–CN → CH3–C6H4–COOH',
 ['p-nitrotoluene','Fe and HCl / Sn and HCl','CuCN / Sandmeyer reaction','hydrolyse the nitrile'],
 'COOH cannot be put on the ring directly. Go through CN: diazonium salt → nitrile → acid.',aimg='c12-9-E59s')
b.W('60',RX,'medium',4,'Show with reagents how to carry out these changes:\n(i) nitrobenzene to acetanilide\n(ii) acetanilide to p-nitroaniline',
 '(i) Step 1: Reduce nitrobenzene with Sn and HCl, and then add alkali to set aniline free.\nC6H5NO2 + 6[H] → C6H5NH2 + 2H2O\nStep 2: Acetylate aniline with acetic anhydride and pyridine.\nC6H5NH2 + (CH3CO)2O → C6H5NHCOCH3 + CH3COOH\n(ii) Step 1: Nitrate acetanilide with conc. HNO3 and conc. H2SO4. The main product is p-nitroacetanilide.\nStep 2: Hydrolyse it by heating with dilute acid or alkali.\nO2N–C6H4–NHCOCH3 + H2O → O2N–C6H4–NH2 + CH3COOH',
 ['Sn and HCl','acetic anhydride','p-nitroacetanilide','hydrolyse'],
 'The two parts together show how the acetyl group is put on, used and taken off.',aimg='c12-9-E60s')
b.W('61',DZ,'hard',3,'A solution contains one mole of p-toluenediazonium chloride and one mole of p-nitrobenzenediazonium chloride. One mole of phenol in alkaline solution is added. Which azo compound is the main product? Explain.',
 'Main product: 4-hydroxy-4′-nitroazobenzene, O2N–C6H4–N=N–C6H4–OH.\n1. Coupling is an electrophilic aromatic substitution. In alkali, phenol changes to the phenoxide ion. Its ring is very rich in electrons and is attacked at the para position.\n2. The diazonium ion is the electrophile. A stronger electrophile reacts faster.\n3. The NO2 group withdraws electrons, so the p-nitrobenzenediazonium ion is a stronger electrophile.\n4. The CH3 group releases electrons, so the p-toluenediazonium ion is a weaker electrophile.\nThere is only one mole of phenol for two moles of diazonium salts, so the faster reaction uses up the phenol.',
 ['4-hydroxy-4′-nitroazobenzene / O2N–C6H4–N=N–C6H4–OH','phenoxide ion','stronger electrophile','NO2 group withdraws electrons / withdraws electrons'],
 'When two electrophiles compete for a small amount of the ring compound, the stronger electrophile wins.',aimg='c12-9-E61s')
b.W('62',DZ,'medium',3,'The picture shows p-nitroaniline and 3,4,5-tribromonitrobenzene. Write the steps to change the first into the second.',
 'Step 1: Treat p-nitroaniline with Br2 in CH3COOH. The NH2 group directs Br to both its ortho positions. The para position is already taken by NO2. The product is 2,6-dibromo-4-nitroaniline.\nStep 2: Diazotise it with NaNO2 and HCl at 273–278 K. NH2 becomes N2^+Cl^-.\nStep 3: Treat the diazonium salt with CuBr and HBr (Sandmeyer reaction). The diazonium group is replaced by Br.\nThe product is 3,4,5-tribromonitrobenzene.',
 ['2,6-dibromo-4-nitroaniline','NaNO2 and HCl','CuBr and HBr / Sandmeyer reaction'],
 'Two Br atoms come from bromination, and the third takes the place of the NH2 group.',img='c12-9-E62',aimg='c12-9-E62s')
b.W('63',RX,'hard',4,'Start with benzene and prepare p-nitroaniline, as shown in the picture. Give the reagent and the product of every step.',
 'Step 1: Benzene + conc. HNO3 + conc. H2SO4 (about 330 K) → nitrobenzene\nStep 2: Nitrobenzene + Sn and HCl, then alkali → aniline\nStep 3: Aniline + acetic anhydride and pyridine → acetanilide (the NH2 group is protected)\nStep 4: Acetanilide + conc. HNO3 + conc. H2SO4 → p-nitroacetanilide (main product)\nStep 5: p-Nitroacetanilide + H2O with H^+, heat → p-nitroaniline',
 ['nitrobenzene','aniline','acetanilide','p-nitroacetanilide','acetic anhydride'],
 'Do not nitrate twice first: NO2 is meta directing, so the second NO2 would go to the meta position.',img='c12-9-E63',aimg='c12-9-E63s')
b.W('64',DZ,'hard',4,'Aniline must be changed into m-bromonitrobenzene, as shown in the picture. Give the steps and reagents.',
 'Step 1: Aniline + NaNO2 and HCl at 273–278 K → benzenediazonium chloride\nStep 2: Add fluoroboric acid, HBF4 → benzenediazonium fluoroborate (solid)\nStep 3: Heat it with aqueous NaNO2 and copper powder → nitrobenzene\nStep 4: Brominate nitrobenzene with Br2 and FeBr3, with heating → m-bromonitrobenzene\nNO2 is a meta directing group, so Br enters at the meta position.',
 ['benzenediazonium chloride','benzenediazonium fluoroborate / HBF4','nitrobenzene','FeBr3','meta directing'],
 'NO2 deactivates the ring, so a Lewis acid such as FeBr3 and heat are needed in the last step. Some copies of the book print Br2 in CH3COOH there, but this reagent is too weak for nitrobenzene.',img='c12-9-E64',aimg='c12-9-E64s')
b.W('65',DZ,'hard',5,'Starting from aniline, prepare the two compounds shown in the picture:\n(i) 1,3-dibromo-5-nitrobenzene\n(ii) 1,3-dibromo-2-iodo-5-nitrobenzene',
 'Steps common to both:\nStep 1: Aniline + acetic anhydride and pyridine → acetanilide\nStep 2: Acetanilide + conc. HNO3 + conc. H2SO4 → p-nitroacetanilide\nStep 3: Hydrolysis with H2O and H^+ → p-nitroaniline\nStep 4: Br2 in CH3COOH → 2,6-dibromo-4-nitroaniline\nStep 5: NaNO2 and HCl at 273–278 K → the diazonium salt\nLast step for (i): the diazonium salt + H3PO2 and H2O. The diazonium group is replaced by H → 1,3-dibromo-5-nitrobenzene\nLast step for (ii): the diazonium salt + KI, warm. The diazonium group is replaced by I → 1,3-dibromo-2-iodo-5-nitrobenzene',
 ['acetanilide','p-nitroaniline','2,6-dibromo-4-nitroaniline','H3PO2','KI'],
 'The NH2 group is used as a guide for the two Br atoms. At the end it is changed into H or I through the diazonium salt.',img='c12-9-E65',aimg='c12-9-E65s')

# ---------- Matching ----------
b.MT('66',PA,'easy','Match each reaction of List-I with its description in List-II.',
 ['Ammonolysis','Gabriel phthalimide synthesis','Hoffmann bromamide reaction','Carbylamine reaction'],
 ['Gives an amine with fewer carbon atoms','Test to detect primary amines','Phthalimide reacts with KOH and then with R–X','Alkyl halide reacts with NH3'],
 ['P-3, Q-4, R-1, S-2','P-4, Q-3, R-1, S-2','P-4, Q-3, R-2, S-1','P-4, Q-1, R-3, S-2'],1,
 'Ammonolysis: the C–X bond of an alkyl halide is broken by ammonia.\nGabriel synthesis: phthalimide with KOH gives the potassium salt, which then reacts with R–X.\nHoffmann bromamide reaction: the C=O carbon of the amide is lost, so the amine has one carbon atom less.\nCarbylamine reaction: only primary amines give the bad-smelling isocyanide, so it is a test.',
 ['Ammonolysis and Gabriel synthesis are exchanged. Tip: "ammono" means ammonia.','The bad smell in the carbylamine reaction is the test; the Hoffmann reaction is a method of preparation. Tip: test = CHCl3 + KOH, preparation = Br2 + NaOH.','Phthalimide belongs to Gabriel synthesis, and the loss of carbon belongs to the Hoffmann reaction. Tip: Hoffmann = one carbon less.'])
b.MT('67',DZ,'easy','Match each compound of List-I with the item of List-II that fits it best.',
 ['Benzenesulphonyl chloride','Sulphanilic acid','Alkyldiazonium salts','Aryldiazonium salts'],
 ['Zwitter ion','Hinsberg\'s reagent','Dyes','Change into alcohols'],
 ['P-1, Q-2, R-4, S-3','P-2, Q-1, R-3, S-4','P-2, Q-1, R-4, S-3','P-2, Q-3, R-4, S-1'],2,
 'C6H5SO2Cl is Hinsberg\'s reagent.\nSulphanilic acid has both an NH2 and an SO3H group. H^+ moves from SO3H to NH2 and gives a zwitter ion with –NH3^+ and –SO3^-.\nAlkyldiazonium salts are very unstable. They lose N2 and give alcohols with water.\nAryldiazonium salts couple with phenols and arylamines and give azo dyes.',
 ['Benzenesulphonyl chloride has no NH2 group, so it cannot be a zwitter ion. Tip: a zwitter ion needs an acidic and a basic group in one molecule.','Alkyldiazonium salts break down too fast to couple. Tip: only aryldiazonium salts make dyes.','Dyes are made from aryldiazonium salts, and sulphanilic acid itself exists as a zwitter ion. Tip: think of –NH3^+ and –SO3^-.'])

# ---------- Assertion-Reason ----------
O4=['Both A and R are correct, and R explains A.','A is correct but R is incorrect.','A is incorrect but R is correct.','Both A and R are incorrect.']
b.AR('68',RX,'medium','Acylation of an amine gives a monosubstituted product, but alkylation gives polysubstituted products.','An acyl group hinders the approach of more acyl groups by its size (steric hindrance).',2,
 'After one acyl group enters, the lone pair of nitrogen is shared with the C=O group by resonance. The amide is a poor nucleophile, so no second acyl group enters.\nAfter alkylation, the new amine is still a good nucleophile, so it reacts again.\nA is correct. R is incorrect, because the cause is electronic, not steric.',
 ['R gives a wrong cause: the lone pair is used in resonance with C=O. Tip: think of electrons before you think of size.','R is not a true statement here, so this choice cannot be right. Tip: check R alone first.','A is a true fact: acylation stops after one group, and alkylation goes on to a quaternary salt. Tip: this is why alkylation gives mixtures.'])
b.AR('69',PA,'medium','Hoffmann\'s bromamide reaction is given by primary amines.','Primary amines are more basic than secondary amines.',3,
 'The Hoffmann bromamide reaction is given by primary amides, R–CONH2. A primary amine is the product, not the starting compound. So A is incorrect.\nIn general, secondary aliphatic amines are more basic than primary ones: (CH3)2NH has pK_b 3.27 and CH3NH2 has 3.38. So R is incorrect.\nSome copies of the book mark A as correct. That fits only if the statement says "primary amides".',
 ['Both statements are false, so neither can explain the other. Tip: read "amine" and "amide" carefully.','The reaction gives a primary amine but starts from an amide. Tip: "bromamide" = bromine + amide.','Two alkyl groups release more electrons than one, so the 2° amine is the stronger base. Tip: compare the pK_b values 3.27 and 3.38.'],opts=O4)
b.AR('70',DT,'medium','N-Ethylbenzenesulphonamide dissolves in alkali.','The hydrogen atom on the nitrogen of this sulphonamide is strongly acidic.',0,
 'N-Ethylbenzenesulphonamide is C6H5SO2–NH–C2H5.\nThe SO2 group withdraws electrons strongly, so the H on nitrogen is acidic. Alkali removes it and a soluble salt forms:\nC6H5SO2–NH–C2H5 + KOH → C6H5SO2–N^-K^+–C2H5 + H2O\nR explains A.',
 ['The acidic H is the direct cause of the solubility in alkali. Tip: an acid dissolves in alkali because it forms a salt.','The strong electron withdrawing SO2 group next to nitrogen makes this H acidic. Tip: compare it with an ordinary amine, whose H is not acidic.','The sulphonamide of a 1° amine does dissolve in alkali. This is a part of Hinsberg\'s test. Tip: one H left on nitrogen means soluble.'])
b.AR('71',DT,'medium','N,N-Diethylbenzenesulphonamide does not dissolve in alkali.','The sulphonyl group on the nitrogen atom is a strong electron withdrawing group.',1,
 'C6H5SO2–N(C2H5)2 has no H atom on nitrogen. So it has no acidic hydrogen and cannot form a salt with alkali. A is correct.\nThe SO2 group does withdraw electrons strongly. R is correct.\nBut R does not explain A. The real reason is that there is no H on nitrogen.',
 ['The withdrawing effect of SO2 would make an N–H bond acidic, but there is no N–H bond here. Tip: the missing H is the reason.','R is a true statement: SO2 is a strong electron withdrawing group. Tip: a true reason may still not be the right explanation.','A is true: the product of a 2° amine is insoluble in alkali. Tip: 1° product soluble, 2° product insoluble.'])
b.AR('72',PA,'medium','When a nitro compound is reduced with iron scrap and HCl in the presence of steam, only a small amount of HCl is needed.','The FeCl2 formed is hydrolysed by steam and releases HCl during the reaction.',0,
 'Iron and HCl give FeCl2. Steam hydrolyses FeCl2 and HCl is formed again.\nThis HCl attacks more iron. So a small amount of HCl is enough to start the reaction.\nR is correct and explains A.',
 ['The HCl that is released again is exactly why little HCl is needed. Tip: say "A because R" and see if it fits.','FeCl2 is hydrolysed under these conditions, so R is true. Tip: this is why iron is preferred to tin in industry.','Only a small amount of HCl is needed, because it is formed again. Tip: the HCl works in a cycle.'])
b.AR('73',PA,'easy','Aromatic primary amines can be made by the Gabriel phthalimide synthesis.','Aryl halides undergo nucleophilic substitution with the anion formed by phthalimide.',3,
 'To make Ar–NH2 by this method, the phthalimide ion would have to replace the halogen of Ar–X.\nThe C–X bond of an aryl halide has partial double bond character, and the ring repels the nucleophile. So this substitution does not take place.\nBoth statements are incorrect.',
 ['The two statements fit together, but both are false. Tip: check each fact alone first.','Aniline cannot be made in this way; it is made by reduction of nitrobenzene. Tip: Gabriel synthesis is for 1° aliphatic amines.','Aryl halides resist nucleophilic substitution. Tip: alkyl halides react, aryl halides do not.'],opts=O4)
b.AR('74',BA,'easy','Acetanilide is a weaker base than aniline.','Acetylation of aniline lowers the electron density on nitrogen.',0,
 'In acetanilide, the lone pair of nitrogen is shared with the C=O group by resonance. So the electron density on nitrogen is lower than in aniline.\nThe lone pair is then less available for H^+, and the compound is a weaker base.\nR is correct and explains A.',
 ['Basic strength depends directly on the electron density on nitrogen, so R is the explanation. Tip: less electron density, weaker base.','The C=O group does pull electrons from nitrogen, so R is true. Tip: C=O next to N always lowers its basic strength.','Acetanilide is almost neutral, so A is true. Tip: amides are much weaker bases than amines.'],opts=O4)

# ---------- Long answer ----------
b.W('75',RX,'hard',5,'Use these facts to find A, B, C and D:\n1. Hydrocarbon A, C4H8, adds HCl and gives B, C4H9Cl.\n2. B reacts with ammonia and gives C, C4H11N.\n3. C reacts with NaNO2 and HCl, and then with water. The product is an alcohol D that can show optical activity.\n4. Ozonolysis of one mole of A gives two moles of ethanal.\nExplain the reactions.',
 'Step 1: A adds HCl, so A is an alkene. Ozonolysis gives only CH3CHO, so each C of the double bond carries one CH3 and one H.\nA is but-2-ene, CH3–CH=CH–CH3.\nStep 2: Addition of HCl:\nCH3–CH=CH–CH3 + HCl → CH3–CHCl–CH2–CH3\nB is 2-chlorobutane.\nStep 3: NH3 replaces Cl (nucleophilic substitution):\nCH3–CHCl–CH2–CH3 + 2NH3 → CH3–CH(NH2)–CH2–CH3 + NH4Cl\nC is butan-2-amine, a 1° aliphatic amine.\nStep 4: C gives an unstable diazonium salt. It loses N2 and water gives the alcohol:\nCH3–CH(NH2)–CH2–CH3 + HNO2 → CH3–CH(OH)–CH2–CH3 + N2 + H2O\nD is butan-2-ol. Its C-2 has four different groups: H, OH, CH3 and C2H5. So it is chiral.',
 ['but-2-ene','2-chlorobutane','butan-2-amine','butan-2-ol','four different groups / chiral'],
 'Start from the ozonolysis: join the two C=O carbon atoms of the products to get the alkene.',g='Long answer',aimg='c12-9-E75s')
b.W('76',DT,'hard',5,'A is a colourless compound, C6H7N, which dissolves only a little in water. Identify A to F from these facts and write the equations:\n1. A and a mineral acid give B, which dissolves in water.\n2. A with CHCl3 and alcoholic KOH gives C, which has a very bad smell.\n3. A with benzenesulphonyl chloride gives D, which dissolves in alkali.\n4. A with NaNO2 and HCl (273–278 K) gives E.\n5. E reacts with phenol in alkaline medium and gives an orange dye F.',
 'C gives the bad smell of an isocyanide, so A is a primary amine. E couples with phenol, so A is an aromatic amine. With the formula C6H7N, A is aniline, C6H5NH2.\nB is anilinium chloride:\nC6H5NH2 + HCl → C6H5NH3^+Cl^-\nC is phenyl isocyanide:\nC6H5NH2 + CHCl3 + 3KOH → C6H5NC + 3KCl + 3H2O\nD is N-phenylbenzenesulphonamide. It has an acidic H on nitrogen, so it dissolves in alkali:\nC6H5NH2 + C6H5SO2Cl → C6H5SO2–NH–C6H5 + HCl\nE is benzenediazonium chloride:\nC6H5NH2 + NaNO2 + 2HCl → C6H5N2^+Cl^- + NaCl + 2H2O\nF is p-hydroxyazobenzene:\nC6H5N2^+Cl^- + C6H5OH → C6H5–N=N–C6H4–OH + HCl',
 ['aniline','anilinium chloride','phenyl isocyanide / C6H5NC','N-phenylbenzenesulphonamide','benzenediazonium chloride','p-hydroxyazobenzene'],
 'Two tests show a 1° amine: the carbylamine test and a sulphonamide that dissolves in alkali. The azo dye shows that the amine is aromatic.',g='Long answer',aimg='c12-9-E76s')
b.W('77',DZ,'hard',5,'The picture shows how p-nitrotoluene is changed into m-nitrotoluene. Numbers 1, 3 and 5 are reagents. Numbers 2 and 4 are products. Find all five and explain each step.',
 '1: Sn and HCl (or Fe and HCl). They reduce NO2 to NH2 and give p-toluidine.\nAcetic anhydride then protects the NH2 group as –NHCOCH3.\n2: 4-Methyl-2-nitroacetanilide. The –NHCOCH3 group directs NO2 to its ortho position, because the para position already has CH3.\n3: H2O with H^+. Hydrolysis removes the acetyl group and gives 4-methyl-2-nitroaniline.\n4: 4-Methyl-2-nitrobenzenediazonium chloride. NaNO2 and HCl at 273–278 K change NH2 into N2^+Cl^-.\n5: H3PO2 with H2O. The diazonium group is replaced by H. The product is 3-nitrotoluene (m-nitrotoluene).',
 ['Sn and HCl / Fe and HCl','4-methyl-2-nitroacetanilide','H2O with H^+ / hydrolysis','4-methyl-2-nitrobenzenediazonium chloride','H3PO2'],
 'Direct nitration of toluene gives mainly the ortho and para isomers. The NH2 group is used to guide NO2 to the meta position of CH3, and is then removed.',g='Long answer',img='c12-9-E77',aimg='c12-9-E77s')
