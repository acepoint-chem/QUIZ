import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-7','exemplar')
CN,PA,PP,AC,RA,RP,CI,ET=range(8)

# ---------- MCQ-I ----------
b.M('1',PA,'easy','Toluene reacts with one mole of chlorine in sunlight. The product is then warmed with aqueous NaOH. What is the final organic product?',
 ['o-Cresol','m-Cresol','Benzyl alcohol','2,4-Dihydroxytoluene'],2,
 'In sunlight, chlorine reacts by a free radical path at the side chain, not at the ring.\nC6H5CH3 + Cl2 → C6H5CH2Cl + HCl\nAqueous NaOH then replaces Cl by OH:\nC6H5CH2Cl + NaOH → C6H5CH2OH + NaCl\nThe product is benzyl alcohol.',
 ['This needs chlorine on the ring, which happens with a Lewis acid such as FeCl3 in the dark. Tip: sunlight means side chain.','Chlorine does not enter the ring in sunlight, and CH3 is not a meta director. Tip: first decide between ring and side chain.','Only one chlorine atom enters, so only one OH group can form. Tip: "mono" means one.'])
b.M('2',CN,'medium','Consider all the structural isomers of C4H10O that are alcohols. How many of them have a chiral carbon atom?',
 ['One','Two','Three','Four'],0,
 'The four alcohols are butan-1-ol, butan-2-ol, 2-methylpropan-1-ol and 2-methylpropan-2-ol.\nA chiral carbon has four different groups.\nOnly C-2 of butan-2-ol has this: H, OH, CH3 and C2H5.\nSo only one alcohol is chiral.',
 ['2-Methylpropan-1-ol looks possible, but its C-2 has two CH3 groups. Tip: check all four groups on each carbon.','Straight and branched primary alcohols have CH2OH, a carbon with two H atoms, so it is not chiral. Tip: a CH2 or CH3 carbon is never chiral.','Four is the total number of alcohol isomers, not the number of chiral ones. Tip: read what is being counted.'],aimg='c12-7-E40s')
b.M('3',RA,'easy','Alcohols react with HCl in the presence of ZnCl2:\nR–OH + HCl → R–Cl + H2O\nHow does the class of alcohol (1°, 2°, 3°) affect the reactivity?',
 ['1° > 2° > 3°','3° > 2° > 1°','3° > 1° > 2°','2° > 3° > 1°'],1,
 'ZnCl2 helps the C–O bond to break, and a carbocation forms.\nStability of carbocations: 3° > 2° > 1°.\nA more stable carbocation forms faster, so tertiary alcohols react fastest and primary alcohols slowest.',
 ['This is the order for reactions where the O–H bond breaks, such as with sodium. Tip: first ask which bond breaks.','A secondary carbocation is more stable than a primary one, so 2° must come before 1°. Tip: more alkyl groups, more stable carbocation.','The tertiary carbocation is the most stable, so 3° must come first. Tip: in the Lucas test the tertiary alcohol turns turbid at once.'])
b.M('4',RA,'easy','Which treatment changes CH3CH2OH into CH3CHO and lets us stop at the aldehyde?',
 ['Hydrogen with a metal catalyst','LiAlH4','Acidified KMnO4','Pyridinium chlorochromate (PCC)'],3,
 'Ethanol to ethanal is a loss of two H atoms, so it is an oxidation.\nPCC is a mild oxidising agent. It stops at the aldehyde.\nCH3CH2OH → CH3CHO (with PCC)',
 ['Hydrogen with a catalyst is a reducing system; it changes an aldehyde into an alcohol. Tip: this change goes the other way.','LiAlH4 is a reducing agent, but here oxidation is needed. Tip: count the H atoms lost.','It is a strong oxidising agent and carries the oxidation on to CH3COOH. Tip: for an aldehyde choose a mild reagent.'])
b.M('5',PA,'easy','An alkyl halide is changed into an alcohol by aqueous alkali. What type of reaction is this?',
 ['Addition','Rearrangement','Substitution','Dehydrohalogenation'],2,
 'R–X + OH^- → R–OH + X^-\nThe OH group takes the place of the halogen atom. One group replaces another, so it is a (nucleophilic) substitution reaction.',
 ['Addition needs a multiple bond, but an alkyl halide has only single bonds at the reacting carbon. Tip: in addition nothing leaves.','The carbon chain does not change its structure here. Tip: compare the skeleton before and after.','That removes HX and gives an alkene. It is favoured by alcoholic KOH. Tip: aqueous alkali gives alcohols, alcoholic alkali gives alkenes.'])
b.M('6',CN,'easy','Look at the structures A, B, C and D. Which of them are aromatic alcohols (OH on a carbon of the side chain, not on the ring)?',
 ['A, B, C and D','A and D only','A only','B and C only'],3,
 'In B and C the OH group is on a CH2 carbon attached to the benzene ring. These are aromatic (benzylic) alcohols.\nIn A and D the OH group is directly on the ring carbon, so these are phenols.',
 ['An OH group on the ring gives a phenol, not an alcohol. Tip: look at the carbon that carries the OH.','These two are phenols: the OH is on an sp2 carbon of the ring. Tip: A is phenol itself and D is m-cresol.','A is phenol itself. Tip: an aromatic alcohol needs at least one carbon between the ring and the OH.'],img='c12-7-E06')
b.M('7',CN,'easy','The chain of this compound has six carbon atoms, with one Cl and one OH. What is its IUPAC name?',
 ['2-Chloro-5-hydroxyhexane','5-Chlorohexan-2-ol','2-Chlorohexan-5-ol','2-Hydroxy-5-chlorohexane'],1,
 'The OH group is the principal functional group, so it gives the ending -ol and gets the lowest number.\nNumber the chain from the end near OH: OH is on C-2 and Cl is on C-5.\nName: 5-chlorohexan-2-ol.',
 ['OH must be named as the ending -ol, not as hydroxy, when it is the main group. Tip: halogens are always prefixes.','The numbering starts from the wrong end; OH must get the lower number. Tip: principal group first, then prefixes.','OH is again written as a prefix, and the prefixes are not in alphabetical order. Tip: the ending -ol shows the alcohol.'],img='c12-7-E07')
b.M('8',CN,'easy','m-Cresol is a common name. What is its IUPAC name?',
 ['3-Methylphenol','3-Chlorophenol','3-Methoxyphenol','Benzene-1,3-diol'],0,
 'Cresols are phenols with one CH3 group on the ring.\n"m" (meta) means positions 1 and 3. OH is on C-1 and CH3 is on C-3.\nName: 3-methylphenol.',
 ['The name starts with "c", but cresol has a methyl group, not chlorine. Tip: cresol = methylphenol.','Methoxy is OCH3; cresol has CH3 without oxygen. Tip: the formula of cresol is CH3–C6H4–OH.','This compound has two OH groups and its common name is resorcinol. Tip: cresol has one OH.'])
b.M('9',ET,'easy','What is the IUPAC name of the ether in the picture?',
 ['1-Methoxy-1-methylethane','Isopropyl methyl ether','2-Methoxypropane','2-Methoxy-2-methylethane'],2,
 'The two groups on oxygen are CH3 and a three-carbon group.\nThe larger group gives the parent alkane: propane.\nThe smaller group with oxygen is the prefix methoxy. It is on C-2.\nName: 2-methoxypropane.',
 ['The longest chain has three carbon atoms, not two. Tip: include every carbon of the larger group in the chain.','This is the common name, not the IUPAC name. Tip: IUPAC names of ethers are "alkoxyalkane".','A CH3 on C-2 of ethane makes the chain longer, so the parent is propane. Tip: a methyl group at the end of a chain is a part of the chain.'],img='c12-7-E09')
b.M('10',AC,'medium','Four anions are given. Which one is the strongest base? (R = alkyl group)',
 ['HO^-','RO^-','C6H5O^-','m-O2N–C6H4–O^-'],1,
 'The strongest base is the conjugate base of the weakest acid.\nAcid strength: m-nitrophenol > phenol > water > ROH.\nSo RO^- is the strongest base. The +I effect of the alkyl group increases the negative charge on oxygen, and there is no resonance to spread it.',
 ['Water is a slightly stronger acid than most alcohols, so HO^- is a weaker base than RO^-. Tip: an alkyl group pushes electrons to O.','The charge is spread over the ring by resonance, so this ion takes H^+ less easily. Tip: a stable anion is a weak base.','The ring and the NO2 group both pull the charge away, so it is the weakest base here. Tip: NO2 makes the acid stronger and its anion a weaker base.'])
b.M('11',AC,'easy','Which compound reacts with NaOH dissolved in water?',
 ['C6H5CH2OH','(CH3)3COH','C2H5OH','C6H5OH'],3,
 'Phenol is a stronger acid than water, so aqueous NaOH can take its H^+.\nC6H5OH + NaOH → C6H5ONa + H2O\nThe other three are alcohols. They are weaker acids than water, so they do not react to any useful extent.',
 ['The OH is on a CH2 group, so benzyl alcohol is an alcohol and not a phenol. Tip: a ring in the molecule is not enough; OH must be on the ring.','A tertiary alcohol is the weakest acid of the group. Tip: alkyl groups reduce acidity.','Ethanol is a weaker acid than water. Tip: alkoxides are made with sodium metal, not with aqueous NaOH.'])
b.M('12',AC,'easy','Which of these compounds is clearly a stronger acid than phenol?',
 ['Ethanol','o-Methylphenol','o-Nitrophenol','o-Methoxyphenol'],2,
 'The NO2 group withdraws electrons. At the ortho position it spreads the negative charge of the phenoxide ion by resonance.\nThe ion becomes more stable, so H^+ leaves more easily.\npK_a: o-nitrophenol 7.2, phenol 10.0. A smaller pK_a means a stronger acid.',
 ['Ethanol (pK_a 15.9) has no resonance in its anion and is much weaker than phenol. Tip: alcohols are weaker acids than phenols.','CH3 releases electrons and makes the phenoxide ion less stable (pK_a 10.2). Tip: cresols are weaker acids than phenol.','OCH3 releases electrons by resonance; the acid strength stays about the same as phenol. Tip: look for a strong electron withdrawing group.'])
b.M('13',AC,'easy','Four compounds with an OH group are given. Pick the strongest acid.',
 ['m-Chlorophenol','Benzyl alcohol','Phenol','Cyclohexanol'],0,
 'Phenols are stronger acids than alcohols because the phenoxide ion is stabilised by resonance.\nChlorine at the meta position withdraws electrons by its –I effect and stabilises the phenoxide ion further.\nSo m-chlorophenol is a stronger acid than phenol.',
 ['Its OH is on a CH2 carbon, so the anion has no resonance with the ring. Tip: benzyl alcohol is an alcohol, not a phenol.','Phenol is a stronger acid than the two alcohols, but Cl makes m-chlorophenol even stronger. Tip: compare the substituents too.','It has no aromatic ring, so its anion has no resonance. Tip: cyclohexanol behaves like an ordinary alcohol.'])
b.M('14',AC,'hard','Arrange the phenols a, b, c, d and e in the picture in order of decreasing acid strength.\nHint: a methoxy group (OCH3) releases electrons by resonance from the para position, but from the meta position only its –I effect reaches the O–H carbon.',
 ['e > d > b > a > c','b > d > c > a > e','d > e > c > b > a','e > d > c > b > a'],1,
 'b (p-nitro): NO2 withdraws electrons by –I and –R effects. Strongest acid.\nd (m-nitro): only the –I effect of NO2 acts. Next.\nc (m-methoxy): the –I effect of OCH3 makes it slightly stronger than phenol.\na: phenol.\ne (p-methoxy): the +R effect of OCH3 makes it weaker than phenol.\nThe pK_a values agree: b 7.1, d 8.3, c 9.65, a 10.0, e 10.2.\nSome copies of the book print phenol before m-methoxyphenol; the measured pK_a values show that m-methoxyphenol is slightly stronger.',
 ['This puts p-methoxyphenol first, but it is the weakest acid of the five. Tip: electron releasing groups at para reduce acidity.','p-Nitrophenol must be stronger than m-nitrophenol, because –R acts only from ortho and para. Tip: NO2 is most effective at ortho and para.','This is nearly the reverse of the true order. Tip: withdrawing groups make a phenol a stronger acid.'],img='c12-7-E14')
b.M('15',RA,'medium','Benzyl alcohols a, b and c react with HBr or HCl through a carbocation. Which is the correct order of increasing reactivity?',
 ['a < b < c','b < a < c','b < c < a','c < b < a'],2,
 'The slow step is the formation of the carbocation Ar–CH2^+.\nGroups that withdraw electrons make this carbocation less stable and the reaction slower.\nNO2 (–I and –R) withdraws strongly. Cl withdraws weakly (–I is a little stronger than +R). H has no effect.\nReactivity: b (NO2) < c (Cl) < a (H).',
 ['The compound without a substituent forms the most stable cation of the three, so it cannot be the slowest. Tip: H is the reference; NO2 and Cl both reduce the rate.','Cl withdraws electrons overall, so c must be slower than a. Tip: halogens deactivate, although they direct to ortho and para.','NO2 is a much stronger withdrawing group than Cl, so b is the slowest. Tip: compare the strength of the withdrawing groups.'],img='c12-7-E15')
b.M('16',AC,'medium','Four alcohols are given: propan-1-ol, butan-1-ol, butan-2-ol and pentan-1-ol. Which list has them in order of increasing boiling point?',
 ['Propan-1-ol, butan-1-ol, butan-2-ol, pentan-1-ol','Pentan-1-ol, butan-2-ol, butan-1-ol, propan-1-ol','Pentan-1-ol, butan-1-ol, butan-2-ol, propan-1-ol','Propan-1-ol, butan-2-ol, butan-1-ol, pentan-1-ol'],3,
 'More carbon atoms mean larger van der Waals forces and a higher boiling point. So propan-1-ol is lowest and pentan-1-ol is highest.\nFor the same number of carbon atoms, branching reduces the surface area and the boiling point. So butan-2-ol boils below butan-1-ol.',
 ['The two butanols are in the wrong order. Tip: for isomers, 1° alcohols boil higher than 2° and 3° alcohols.','This list starts with the largest molecule, so it is not increasing. Tip: check the direction asked.','This is the order of decreasing boiling point. Tip: read "increasing" again before you choose.'])

# ---------- MCQ-II ----------
b.MU('17',PA,'easy','Which of these reagents convert an aldehyde RCHO into the primary alcohol RCH2OH? (More than one may be correct)',
 ['H2 with Pd','LiAlH4','RMgX, then water','NaBH4'],[0,1,3],
 'RCHO to RCH2OH needs the addition of two H atoms, which is a reduction.\nH2 with Pd (catalytic hydrogenation), LiAlH4 and NaBH4 all do this.\nRMgX adds a new R group. After hydrolysis it gives R2CHOH, a secondary alcohol.',
 ['A Grignard reagent also gives an alcohol, but it adds carbon atoms. From RCHO the product is a secondary alcohol.','Only methanal gives a primary alcohol with RMgX.'])
b.MU('18',PP,'medium','Four reactions P, Q, R and S are drawn in the picture. Which of them give phenol? (More than one may be correct)',
 ['P','Q','R','S'],[0,1,2],
 'P: chlorobenzene reacts with NaOH at high temperature and pressure to give sodium phenoxide. Acid then gives phenol.\nQ: aniline gives benzenediazonium chloride. Warm water changes it to phenol, with loss of N2.\nR: oleum gives benzenesulphonic acid. Heating with NaOH and then adding acid gives phenol.\nS: at 298 K and 1 atm chlorobenzene does not react, because its C–Cl bond has partial double bond character.',
 ['The reagents in P and S are nearly the same. The conditions decide: aryl halides need about 623 K and 300 atm.','Do not treat chlorobenzene like an alkyl halide. It is much less reactive towards nucleophiles.'],fixed=True,img='c12-7-E18')
b.MU('19',RA,'easy','A primary alcohol must be oxidised to an aldehyde and not further. Which reagents or conditions are suitable? (More than one may be correct)',
 ['CrO3 in an anhydrous medium','KMnO4 in an acidic medium','Pyridinium chlorochromate','Alcohol vapour over Cu at 573 K'],[0,2,3],
 'Anhydrous CrO3 and pyridinium chlorochromate (PCC) are mild oxidising agents. They stop at RCHO.\nHot copper at 573 K removes H2 from the alcohol: RCH2OH → RCHO + H2.\nAcidified KMnO4 is strong. It oxidises the aldehyde further to RCOOH.',
 ['Water helps the aldehyde to be oxidised further. So CrO3 must be used without water.','Hot copper is not an oxidising agent like KMnO4, but dehydrogenation also gives the aldehyde.'])
b.MU('20',RP,'easy','You have phenol in one test tube and ethanol in another. Which reagents can tell them apart? (More than one may be correct)',
 ['Bromine water','Sodium metal','Neutral FeCl3 solution','NaHCO3 solution'],[0,2],
 'Bromine water gives a white precipitate of 2,4,6-tribromophenol with phenol. Ethanol gives no precipitate.\nNeutral FeCl3 gives a violet colour with phenol. Ethanol gives no such colour.\nSodium gives H2 gas with both. NaHCO3 gives no gas with either, because both are weaker acids than carbonic acid.',
 ['Sodium reacts with every compound that has an O–H group, so it cannot separate alcohols from phenols.','NaHCO3 is a test for carboxylic acids. Ordinary phenol is too weak to release CO2.'])
b.MU('21',CN,'easy','In a benzylic alcohol, the OH group is on the carbon atom next to a benzene ring. Which of the compounds P, Q, R and S are benzylic alcohols? (More than one may be correct)',
 ['P','Q','R','S'],[1,2],
 'Q is C6H5CH2OH: the carbon with OH is joined directly to the ring. Primary benzylic alcohol.\nR is C6H5CH(OH)CH3: the carbon with OH is joined directly to the ring. Secondary benzylic alcohol.\nP is C6H5CH2CH2OH and S is C6H5CH2CH(OH)CH3. In both, one CH2 group stands between the ring and the carbon with OH.',
 ['A benzene ring somewhere in the molecule is not enough. The C–OH carbon itself must be bonded to the ring.','A benzylic alcohol can be primary, secondary or tertiary.'],fixed=True,img='c12-7-E21')

# ---------- Short answer ----------
b.W('22',CN,'easy',2,'Glycerol is a trihydric alcohol with three carbon atoms. Write its structure and its IUPAC name.',
 'Glycerol has a chain of three carbon atoms, and each carbon carries one OH group.\nStructure: CH2(OH)–CH(OH)–CH2(OH)\nIUPAC name: propane-1,2,3-triol',
 ['CH2(OH)–CH(OH)–CH2(OH) / each carbon carries one OH group','propane-1,2,3-triol'],
 'Keep the final "e" of propane before the ending "triol", because the ending starts with a consonant.',aimg='c12-7-E22s')
b.W('23',CN,'medium',2,'Give the IUPAC names of compounds (A) and (B) in the picture.',
 '(A) The longest chain with both OH groups has six carbon atoms: hexane.\nNumbering from the end that gives the OH groups the lowest numbers: OH on C-2 and C-4.\nThe C2H5 group is on C-3 and the CH3 group is on C-5.\nName: 3-ethyl-5-methylhexane-2,4-diol\n(B) The parent is the cyclohexane ring. The OCH3 and NO2 groups are prefixes, on carbon atoms 1 and 3.\nMethoxy comes before nitro in the alphabet, so methoxy gets number 1.\nName: 1-methoxy-3-nitrocyclohexane',
 ['3-ethyl-5-methylhexane-2,4-diol','1-methoxy-3-nitrocyclohexane'],
 'The OH groups decide the numbering in (A). In (B) neither group is a principal group, so alphabetical order decides.',img='c12-7-E23')
b.W('24',CN,'medium',2,'Name the compound in the picture by the IUPAC system.',
 'Step 1: The longest chain that has both OH groups and the double bond has five carbon atoms.\nStep 2: Number it from the CH2OH end: C-1 is CH2OH, C-2 is C(OH), C-3 is C(CH3), C-4 is CH2, C-5 is CH3.\nStep 3: OH groups are on C-1 and C-2. The double bond is between C-2 and C-3. The CH3 group is on C-3.\nName: 3-methylpent-2-ene-1,2-diol',
 ['3-methylpent-2-ene-1,2-diol','five carbon atoms','OH groups are on C-1 and C-2'],
 'The carbon of CH2OH is a part of the main chain. The OH groups get the lowest numbers, before the double bond.',img='c12-7-E24')
b.W('25',AC,'easy',2,'On which factors does the solubility of an alcohol in water depend?',
 '1. Hydrogen bonding: the OH group of the alcohol forms hydrogen bonds with water molecules. This increases the solubility.\n2. Size of the alkyl or aryl group: this part is hydrophobic. A larger group reduces the solubility.\nFor isomers, more branching makes the hydrophobic part more compact and increases the solubility.',
 ['hydrogen bonding / hydrogen bonds','size of the alkyl or aryl group / larger group reduces the solubility'],
 'Think of an alcohol as two parts: OH likes water, and the carbon part does not. The larger part decides.')
b.W('26',CI,'easy',2,'Ethanol for industry is often sold as denatured alcohol. What does this term mean, and why is it done?',
 'Denatured alcohol is ethanol that has been made unfit for drinking.\nSmall amounts of copper sulphate and pyridine are mixed with it.\nCopper sulphate gives it a colour, and pyridine gives it a bad smell.\nThis stops people from drinking the alcohol that is meant for industry.',
 ['made unfit for drinking / unfit for drinking','copper sulphate','pyridine'],
 'The ethanol itself is not changed chemically; other substances are only mixed with it.')
b.W('27',RA,'medium',1,'The picture shows a change of pent-3-en-2-ol. Name a reagent that brings about this change and explain the choice.',
 'Reagent: pyridinium chlorochromate, PCC (CrO3 with pyridine and HCl).\nThe secondary alcohol group is oxidised to a ketone.\nPCC is a mild oxidising agent, so it does not attack the C=C double bond.',
 ['pyridinium chlorochromate / PCC / CrO3 with pyridine and HCl','mild oxidising agent / does not attack the C=C double bond'],
 'A strong oxidising agent such as acidified KMnO4 would also break the double bond.',img='c12-7-E27')
b.W('28',AC,'easy',2,'Which is the stronger acid, ethanol or 2-chloroethanol? Give the reason.',
 '2-Chloroethanol is the stronger acid.\nThe chlorine atom withdraws electrons (–I effect).\nIt spreads the negative charge of the ion ClCH2CH2O^-, so this ion is more stable than CH3CH2O^-.\nIt also makes the O–H bond more polar, so H^+ leaves more easily.',
 ['2-chloroethanol','–I effect / withdraws electrons','ion is more stable / O–H bond more polar'],
 'To compare acids, compare the stability of the anions formed after H^+ leaves.')
b.W('29',RA,'easy',1,'Ethanal has to be prepared from ethanol. Which reagent will you use?',
 'Use pyridinium chlorochromate (PCC), which is made from CrO3, pyridine and HCl.\nCH3CH2OH → CH3CHO\nIt is a mild oxidising agent, so the oxidation stops at the aldehyde.\nAnhydrous CrO3, or hot copper at 573 K, can also be used.',
 ['pyridinium chlorochromate / PCC / anhydrous CrO3 / hot copper'],
 'The aldehyde is easily oxidised further, so the reagent must be mild and free of water.')
b.W('30',RA,'easy',1,'Which reagent will oxidise ethanol all the way to ethanoic acid?',
 'Use a strong oxidising agent: acidified KMnO4 or acidified K2Cr2O7.\nCH3CH2OH → CH3CHO → CH3COOH\nEthanol is first oxidised to ethanal and then to ethanoic acid.',
 ['acidified KMnO4 / acidified K2Cr2O7 / strong oxidising agent'],
 'Mild reagent: aldehyde. Strong reagent: carboxylic acid.')
b.W('31',RP,'medium',2,'A mixture contains o-nitrophenol and p-nitrophenol. Which one is more volatile? Explain with the help of hydrogen bonding.',
 'o-Nitrophenol is more volatile.\nIn o-nitrophenol, the OH and NO2 groups are close to each other. They form an intramolecular hydrogen bond (inside one molecule). So the molecules are not joined to each other and escape easily.\nIn p-nitrophenol, the groups are far apart. They form intermolecular hydrogen bonds (between molecules). The molecules are associated, so more energy is needed to separate them.',
 ['o-nitrophenol is more volatile / o-nitrophenol','intramolecular hydrogen bond','intermolecular hydrogen bonds'],
 'This difference is used to separate the two isomers by steam distillation: only o-nitrophenol passes over with steam.',aimg='c12-7-E31s')
b.W('32',AC,'easy',2,'o-Nitrophenol and o-cresol differ only in the group at the ortho position. Which is the stronger acid, and why?',
 'o-Nitrophenol is the stronger acid.\nThe NO2 group withdraws electrons by –I and –R effects. It spreads the negative charge of the phenoxide ion and makes the ion more stable.\nIn o-cresol, the CH3 group releases electrons. It increases the negative charge on the ion and makes the ion less stable.\npK_a: o-nitrophenol 7.2, o-cresol 10.2.',
 ['o-nitrophenol is the stronger acid / o-nitrophenol','NO2 group withdraws electrons / withdraws electrons','CH3 group releases electrons / releases electrons'],
 'Withdrawing groups make a phenol a stronger acid; releasing groups make it weaker.')
b.W('33',RP,'easy',2,'Phenol is shaken with bromine water and a white solid separates. Name this solid, describe its structure and write the equation.',
 'The white solid is 2,4,6-tribromophenol.\nStructure: OH is on C-1 of the benzene ring, and Br atoms are on C-2, C-4 and C-6 (both ortho positions and the para position).\nC6H5OH + 3Br2 → C6H2Br3OH + 3HBr',
 ['2,4,6-tribromophenol','C-2, C-4 and C-6 / ortho positions and the para position','3Br2'],
 'The OH group activates the ring so strongly that all three ortho and para positions are brominated, without a catalyst.',aimg='c12-7-E33s')
b.W('34',AC,'medium',3,'Three phenols are given: phenol, o-nitrophenol and o-cresol. Write them in order of increasing acid strength and justify the order.',
 'Increasing acid strength: o-cresol < phenol < o-nitrophenol\nThe acid strength depends on how stable the phenoxide ion is.\no-Cresol: CH3 is an electron releasing group. It makes the phenoxide ion less stable, so the acid is weaker than phenol.\no-Nitrophenol: NO2 is an electron withdrawing group. It spreads the negative charge and makes the phenoxide ion more stable, so the acid is stronger than phenol.\npK_a values: 10.2, 10.0 and 7.2.',
 ['o-cresol < phenol < o-nitrophenol','electron releasing group','electron withdrawing group','phenoxide ion more stable / phenoxide ion less stable'],
 'Use phenol as the reference and ask what each substituent does to the negative charge of the ion.')
b.W('35',AC,'easy',2,'Sodium metal reacts with alcohols and gives alkoxides and hydrogen. Compare the reactivity of primary, secondary and tertiary alcohols towards sodium. Write the decreasing order with a reason.',
 'Decreasing order of reactivity: 1° > 2° > 3°\n2R–OH + 2Na → 2R–ONa + H2\nIn this reaction the O–H bond breaks, so the alcohol acts as an acid.\nAlkyl groups release electrons (+I effect). They increase the electron density on oxygen and make the O–H bond less polar.\nA tertiary alcohol has the most alkyl groups, so it is the weakest acid and reacts slowest.',
 ['1° > 2° > 3°','O–H bond breaks / acts as an acid','release electrons / +I effect'],
 'The order is opposite to the Lucas test. Here the O–H bond breaks; in the Lucas test the C–O bond breaks.')
b.W('36',PP,'easy',1,'An aqueous solution of benzenediazonium chloride is warmed. What is formed? Write the equation.',
 'Phenol is formed, and nitrogen gas is given off.\nC6H5N2Cl + H2O → C6H5OH + N2 + HCl',
 ['phenol','nitrogen gas / N2','C6H5OH + N2 + HCl'],
 'This is why a diazonium salt solution is kept cold (273–278 K): on warming, water changes it to phenol.',aimg='c12-7-E36s')
b.W('37',AC,'medium',2,'Compare the acid strength of ethyne (HC≡CH), water and a simple alcohol ROH. Write the decreasing order and support it.',
 'Decreasing acid strength: H2O > ROH > HC≡CH\nIn H2O and ROH the hydrogen is bonded to oxygen, which is very electronegative. So these are stronger acids than ethyne, where hydrogen is bonded to carbon.\nIn ROH the alkyl group releases electrons (+I effect) and makes RO^- less stable than HO^-. So ROH is a weaker acid than water.\nProof: water changes sodium ethynide back to ethyne: HC≡C^- + H2O → HC≡CH + OH^-',
 ['H2O > ROH > HC≡CH','hydrogen is bonded to oxygen / oxygen very electronegative','alkyl group releases electrons / +I effect'],
 'pK_a values agree: water 15.7, ethanol 15.9, ethyne about 25.')
b.W('38',CI,'medium',3,'Ethanol can be made from sucrose by fermentation. Name the two enzymes that take part and write the reaction for each step.',
 'Step 1: The enzyme invertase breaks sucrose into glucose and fructose.\nC12H22O11 + H2O → C6H12O6 (glucose) + C6H12O6 (fructose)\nStep 2: The enzyme zymase changes glucose and fructose into ethanol and carbon dioxide.\nC6H12O6 → 2C2H5OH + 2CO2\nBoth enzymes are found in yeast. The reaction takes place in the absence of air.',
 ['invertase','zymase','C12H22O11 + H2O','2C2H5OH + 2CO2'],
 'Remember the order: invertase first (sugar splits), zymase second (alcohol forms).')
b.W('39',PA,'medium',2,'Start with propan-2-one and prepare tert-butyl alcohol (2-methylpropan-2-ol). Give the reagents and the equations.',
 'Use a Grignard reagent, methylmagnesium bromide (CH3MgBr).\nStep 1: CH3MgBr adds to the C=O group in dry ether.\n(CH3)2C=O + CH3MgBr → (CH3)3C–OMgBr\nStep 2: The adduct is hydrolysed with dilute acid.\n(CH3)3C–OMgBr + H2O → (CH3)3C–OH + Mg(OH)Br',
 ['Grignard reagent / methylmagnesium bromide / CH3MgBr','(CH3)3C–OMgBr / adduct','hydrolysed'],
 'A ketone with a Grignard reagent always gives a tertiary alcohol. Here the ketone brings two CH3 groups and the reagent brings the third.',aimg='c12-7-E39s')
b.W('40',CN,'medium',3,'The formula C4H10O fits several alcohols. Write the structures and names of all the structural isomers that are alcohols. Which one is optically active, and why?',
 'There are four alcohols:\n1. CH3CH2CH2CH2OH: butan-1-ol\n2. CH3CH2CH(OH)CH3: butan-2-ol\n3. (CH3)2CHCH2OH: 2-methylpropan-1-ol\n4. (CH3)3COH: 2-methylpropan-2-ol\nButan-2-ol shows optical activity. Its C-2 is a chiral carbon with four different groups: H, OH, CH3 and C2H5. Each of its two enantiomers rotates plane-polarised light.',
 ['butan-1-ol','butan-2-ol','2-methylpropan-1-ol','2-methylpropan-2-ol','chiral carbon / four different groups'],
 'First write the straight chain and move the OH, then write the branched chain and move the OH.',aimg='c12-7-E40s')
b.W('41',AC,'medium',2,'It is harder to break the OH group away from phenol than from an alcohol. Give two reasons.',
 '1. In phenol, a lone pair of oxygen is in conjugation with the benzene ring. Because of this resonance, the C–O bond has partial double bond character and is stronger.\nIn alcohols, there is no such resonance, and C–O is a pure single bond.\n2. In phenol, oxygen is bonded to an sp2 carbon. This carbon is more electronegative and holds the shared electrons more tightly than the sp3 carbon in alcohols. So the bond is shorter and stronger.',
 ['resonance / conjugation','partial double bond character','sp2 carbon'],
 'This is the reason why phenol does not give chlorobenzene with HCl, but alcohols give alkyl chlorides.',aimg='c12-7-E41s')
b.W('42',RP,'medium',2,'Phenols rarely take part in nucleophilic substitution. Why is this so?',
 '1. The C–O bond has partial double bond character because of resonance between the oxygen lone pair and the ring. So the OH group does not leave easily.\n2. The OH group releases electrons into the ring by resonance (+R effect). The ring becomes electron rich and repels a nucleophile.\nSo phenols do not easily give nucleophilic substitution. They give electrophilic substitution instead.',
 ['partial double bond character','electron rich / releases electrons into the ring','repels a nucleophile'],
 'A nucleophile looks for an electron-poor carbon. The ring of phenol is electron rich.',aimg='c12-7-E41s')
b.W('43',PA,'hard',3,'Alkenes add water in the presence of dilute acid and give alcohols. The first step is an attack by an electrophile. Explain the mechanism, taking propene as the example.',
 'Overall: CH3–CH=CH2 + H2O → CH3–CH(OH)–CH3 (with H^+ as catalyst)\nStep 1: Protonation of the alkene. The π electrons of the double bond attack H^+ of H3O^+. The more stable secondary carbocation forms.\nCH3–CH=CH2 + H3O^+ ⇌ CH3–CH^+–CH3 + H2O\nStep 2: Nucleophilic attack of water on the carbocation.\nCH3–CH^+–CH3 + H2O ⇌ CH3–CH(OH2^+)–CH3\nStep 3: Deprotonation. Another water molecule takes H^+.\nCH3–CH(OH2^+)–CH3 + H2O ⇌ CH3–CH(OH)–CH3 + H3O^+\nThe product is propan-2-ol.',
 ['protonation of the alkene / protonation','carbocation','nucleophilic attack of water / attack of water','deprotonation','propan-2-ol'],
 'H^+ is used in step 1 and comes back in step 3, so it is a catalyst. The product follows Markovnikov\'s rule.',aimg='c12-7-E43s')
b.W('44',ET,'medium',2,'Carbon dioxide, O=C=O, has no dipole moment, but an ether R–O–R has one. Explain the difference.',
 'In CO2 the carbon atom is sp hybridised and the molecule is linear (180°).\nThe two C=O bond dipoles are equal and point in opposite directions. They cancel, so the molecule is nonpolar.\nIn an ether the oxygen atom has two lone pairs and the molecule is bent (about 110°).\nThe two C–O bond dipoles do not cancel. Their resultant gives the molecule a net dipole moment, so it is polar.',
 ['linear','cancel','bent','net dipole moment / do not cancel'],
 'Polar bonds alone do not make a polar molecule. The shape decides whether the bond dipoles cancel.',aimg='c12-7-E44s')
b.W('45',RA,'medium',3,'Lucas reagent (conc. HCl with ZnCl2) reacts at different rates with primary, secondary and tertiary alcohols. Explain why, and state what is seen in each case.',
 'The reaction goes through a carbocation:\nR–OH → R^+ → R–Cl\nThe more stable the carbocation, the faster the reaction.\nStability of carbocations: 3° > 2° > 1°, because alkyl groups release electrons and spread the positive charge.\nThe alkyl chloride does not mix with the reagent, so it makes the solution turbid.\nTertiary alcohol: turbidity at once.\nSecondary alcohol: turbidity after a few minutes (about 5).\nPrimary alcohol: no turbidity at room temperature.',
 ['carbocation','3° > 2° > 1°','turbidity at once / turbidity immediately','no turbidity at room temperature / no turbidity'],
 'The turbidity comes from the insoluble alkyl chloride. The time taken shows the class of the alcohol.')
b.W('46',RP,'medium',3,'Aspirin is to be made from phenol. Write the steps with the reagents and equations.',
 'Step 1: Phenol is changed to sodium phenoxide with NaOH.\nC6H5OH + NaOH → C6H5ONa + H2O\nStep 2: Kolbe\'s reaction. Sodium phenoxide reacts with CO2 (under pressure, with heating), and then acid is added. The product is 2-hydroxybenzoic acid (salicylic acid).\nC6H5ONa + CO2 → HO–C6H4–COONa\nHO–C6H4–COONa + H^+ → HO–C6H4–COOH + Na^+\nStep 3: Acetylation. Salicylic acid reacts with ethanoic anhydride in the presence of a little acid.\nHO–C6H4–COOH + (CH3CO)2O → CH3COO–C6H4–COOH (aspirin) + CH3COOH',
 ['NaOH','Kolbe\'s reaction / CO2','salicylic acid / 2-hydroxybenzoic acid','ethanoic anhydride / acetic anhydride / (CH3CO)2O','aspirin'],
 'The COOH group must enter the ring first (Kolbe). The OH group is acetylated last.',aimg='c12-7-E46s')
b.W('47',RP,'medium',2,'Nitration is an electrophilic substitution. Which is nitrated more easily, benzene or phenol? Explain.',
 'Phenol is nitrated more easily.\nThe OH group gives its lone pair to the ring by resonance (+R effect).\nThis increases the electron density in the ring, mainly at the ortho and para positions.\nThe electrophile NO2^+ attacks an electron-rich ring faster. The carbocation formed in the slow step is also more stable.\nBenzene has no such group, so it needs a mixture of conc. HNO3 and conc. H2SO4, while phenol reacts even with dilute HNO3.',
 ['phenol is nitrated more easily / phenol','+R effect / resonance','electron density','ortho and para positions'],
 'OH is an activating group and directs the new group to the ortho and para positions.',aimg='c12-7-E41s')
b.W('48',RP,'medium',2,'Kolbe\'s reaction uses sodium phenoxide with carbon dioxide, not phenol itself. Give the reason.',
 'Carbon dioxide is a weak electrophile, so it needs a very electron-rich ring.\nThe phenoxide ion has a full negative charge on oxygen. It gives electrons to the ring much more strongly than the OH group of phenol.\nSo the phenoxide ion is more reactive than phenol towards electrophilic substitution and can react with CO2.',
 ['weak electrophile','phenoxide ion is more reactive than phenol / more reactive','negative charge on oxygen / electron-rich ring'],
 'A weak electrophile needs a very active ring. Change phenol to phenoxide first.')
b.W('49',AC,'medium',2,'The dipole moment of methanol is 1.71 D, but that of phenol is only 1.54 D. Account for the lower value of phenol.',
 'In phenol, the benzene ring withdraws electrons from oxygen: the carbon is sp2 hybridised, and the lone pair of oxygen is shared with the ring by resonance. So the C–O bond in phenol is less polar.\nIn methanol, the CH3 group releases electrons towards oxygen. So the C–O bond in methanol is more polar.\nA less polar C–O bond gives phenol a smaller dipole moment.',
 ['benzene ring withdraws electrons','C–O bond in phenol is less polar / less polar','CH3 group releases electrons'],
 'Compare the direction in which each group pushes or pulls the electrons of the C–O bond.')
b.W('50',ET,'medium',2,'Williamson synthesis joins an alkyl halide and a sodium alkoxide to give an ether. Why does it fail for di-tert-butyl ether?',
 'Di-tert-butyl ether would need a tertiary halide, (CH3)3C–Br, and sodium tert-butoxide, (CH3)3C–ONa.\nWilliamson synthesis is an SN2 reaction. A tertiary halide is too crowded for SN2 attack.\nThe alkoxide is also a strong base. It removes H^+ from the tertiary halide, so elimination takes place instead of substitution.\n(CH3)3C–Br + (CH3)3C–ONa → (CH3)2C=CH2 + (CH3)3C–OH + NaBr\nThe product is 2-methylpropene, not the ether.',
 ['SN2','tertiary halide','elimination','2-methylpropene / alkene'],
 'For a good yield in Williamson synthesis, the halide should be primary. The alkoxide may be tertiary, but here both sides are tertiary.',aimg='c12-7-E50s')
b.W('51',ET,'medium',2,'The tetrahedral angle is 109.5°. The C–O–H angle in an alcohol is a little smaller, but the C–O–C angle in an ether is a little larger. Explain both facts.',
 'In both, oxygen has two bond pairs and two lone pairs in a nearly tetrahedral arrangement.\nAlcohol: the two lone pairs repel the bond pairs strongly and push them closer. H is small, so nothing opposes this. The angle becomes slightly less than 109.5° (108.9° in methanol).\nEther: two bulky alkyl groups are on oxygen. They repel each other and open the angle. This is stronger than the lone pair effect, so the angle becomes slightly more than 109.5° (111.7° in methoxymethane).',
 ['two lone pairs','lone pairs repel the bond pairs / repel the bond pairs','two bulky alkyl groups / bulky alkyl groups','repel each other'],
 'Two effects work against each other: lone pairs close the angle, and bulky groups open it.',aimg='c12-7-E51s')
b.W('52',AC,'easy',2,'Methanol and ethanol mix with water in all proportions. Why are alcohols of low molecular mass soluble in water?',
 'The OH group of the alcohol forms hydrogen bonds with water molecules.\nIn small alcohols the alkyl group (the hydrophobic part) is small. It does not disturb the hydrogen bonds of water much.\nThe energy released by the new hydrogen bonds is enough to separate the molecules of water and of alcohol, so they mix.\nIn higher alcohols the alkyl group is large, and the solubility falls.',
 ['hydrogen bonds with water / hydrogen bonds','alkyl group is small / hydrophobic part'],
 'As the carbon chain grows, the alcohol behaves more like a hydrocarbon and less like water.',aimg='c12-7-E52s')
b.W('53',AC,'medium',2,'p-Nitrophenol has a pK_a of 7.1, while phenol has a pK_a of 10.0. Explain why p-nitrophenol is the stronger acid.',
 'The acid strength depends on the stability of the phenoxide ion formed after H^+ leaves.\nThe NO2 group is a strong electron withdrawing group (–I and –R effects).\nIn the p-nitrophenoxide ion, the negative charge spreads over the ring and also over the oxygen atoms of the NO2 group by resonance.\nSo this ion is more stable than the phenoxide ion, where the charge spreads over the ring only. H^+ leaves p-nitrophenol more easily.',
 ['electron withdrawing group','resonance','ion is more stable / more stable'],
 'The NO2 group takes part in this resonance only from the ortho and para positions.',aimg='c12-7-E53s')
b.W('54',ET,'easy',2,'Butan-1-ol and ethoxyethane have the same molecular mass, but they boil at 390 K and 308 K. Explain the difference between alcohols and ethers of similar mass.',
 'An alcohol has an O–H group. Its molecules are joined by intermolecular hydrogen bonds. Much energy is needed to separate them, so the boiling point is high.\nAn ether has no hydrogen atom bonded to oxygen. So ether molecules cannot form hydrogen bonds with each other.\nThey are held only by weak dipole–dipole and van der Waals forces, so the boiling point is much lower.',
 ['intermolecular hydrogen bonds','no hydrogen atom bonded to oxygen / cannot form hydrogen bonds','weak / van der Waals forces'],
 'Hydrogen bonding needs an H atom bonded to O, N or F. An ether can accept a hydrogen bond from water, but cannot give one.')
b.W('55',AC,'medium',2,'The C–O bond length is 136 pm in phenol and about 142 pm in methanol. Why is the carbon–oxygen bond of phenol a little stronger?',
 'A shorter bond is a stronger bond. There are two reasons:\n1. In phenol, the lone pair of oxygen is in conjugation with the aromatic ring. This gives the C–O bond partial double bond character.\n2. In phenol, oxygen is bonded to an sp2 carbon. In methanol, oxygen is bonded to an sp3 carbon. An sp2 orbital has more s character and is smaller, so it makes a shorter and stronger bond.',
 ['conjugation / resonance','partial double bond character','sp2 carbon'],
 'Resonance and hybridisation both act in the same direction here: they make the bond shorter.',aimg='c12-7-E41s')
b.W('56',AC,'medium',3,'Put ethanol, phenol and water in order of increasing acid strength. Explain each step of the order.',
 'Increasing acid strength: ethanol < water < phenol\nPhenol: after H^+ leaves, the negative charge of the phenoxide ion spreads over the ring by resonance. This ion is very stable, so phenol is the strongest acid here.\nEthanol: the C2H5 group releases electrons (+I effect). It increases the negative charge on oxygen in the ethoxide ion and makes the ion less stable. It also makes the O–H bond less polar. So ethanol is a weaker acid than water.\nWater: it has neither the resonance of phenol nor the +I effect of ethanol, so it comes between the two.',
 ['ethanol < water < phenol','resonance','+I effect / releases electrons'],
 'Phenol reacts with aqueous NaOH, but ethanol does not. This agrees with the order.')

# ---------- Matching ----------
J=lambda s: re.sub(r'\b([P-W])-(?=\d)','\\1\u2011',s)
b.M('57',CN,'medium','The structures P to U are in the picture. Match each one with its name. One name is extra.\n| Structure | Name |\n| P | 1. Hydroquinone |\n| Q | 2. Phenetole |\n| R | 3. Catechol |\n| S | 4. o-Cresol |\n| T | 5. Quinone |\n| U | 6. Resorcinol |\n|   | 7. Anisole |\nChoose the correct matching.',
 [J(x) for x in ['P-4, Q-6, R-3, S-1, T-7, U-2','P-4, Q-3, R-6, S-5, T-7, U-2','P-4, Q-3, R-6, S-1, T-7, U-2','P-4, Q-3, R-6, S-1, T-2, U-7']],2,
 'P has CH3 and OH at ortho positions: o-cresol.\nTwo OH groups: ortho (Q) is catechol, meta (R) is resorcinol, para (S) is hydroquinone.\nT is C6H5OCH3: anisole. U is C6H5OC2H5: phenetole.\nQuinone has two C=O groups and is not in the picture.',
 ['Catechol and resorcinol are exchanged. Tip: catechol is the ortho diol (1,2) and resorcinol is the meta diol (1,3).','Quinone has two C=O groups and no OH group; the para diol is hydroquinone. Tip: hydroquinone is the reduced form of quinone.','Anisole and phenetole are exchanged. Tip: anisole has a methyl group and phenetole has an ethyl group.'],g='Matching',time=90,img='c12-7-E57')
b.M('58',ET,'medium','Each ether P to S in the picture is heated with one mole of HI. Match it with its products 1 to 7. Some products are extra.',
 [J(x) for x in ['P-4, Q-5, R-2, S-1','P-4, Q-6, R-2, S-1','P-4, Q-5, R-7, S-1','P-4, Q-5, R-2, S-3']],0,
 'HI first gives H^+ to the oxygen atom. Then I^- attacks.\nP: CH3OCH3 → CH3OH + CH3I.\nQ: with a 1° and a 2° group, I^- attacks the smaller CH3 group (SN2): (CH3)2CHOH + CH3I.\nR: a tert-butyl group leaves as the stable 3° carbocation (SN1): (CH3)3CI + CH3OH.\nS: the bond between O and the ring is strong and does not break: C6H5OH + CH3I.',
 ['For Q, iodide goes to the smaller group, so methyl iodide forms and not isopropyl iodide. Tip: no 3° group means SN2 at the less crowded carbon.','For R, the tertiary group forms the iodide, because the 3° carbocation is stable. Tip: a tertiary group changes the path to SN1.','For S, iodobenzene does not form, because the ring–oxygen bond has partial double bond character. Tip: aryl ethers always give a phenol.'],g='Matching',time=120,img='c12-7-E58')
b.MT('59',CI,'easy','Match each use or description with the correct substance.',
 ['Antifreeze for car engines','Solvent used in perfumes','Starting material for picric acid','Wood spirit','Reagent that detects a phenolic OH group','By-product of the soap industry, used in cosmetics'],
 ['Neutral ferric chloride','Glycerol','Methanol','Phenol','Ethylene glycol','Ethanol'],
 ['P-2, Q-6, R-4, S-3, T-1, U-5','P-5, Q-3, R-4, S-6, T-1, U-2','P-5, Q-6, R-1, S-3, T-4, U-2','P-5, Q-6, R-4, S-3, T-1, U-2'],3,
 'Ethylene glycol lowers the freezing point of water: antifreeze.\nEthanol is a common solvent for perfumes.\nNitration of phenol gives picric acid (2,4,6-trinitrophenol).\nMethanol was first made by heating wood: wood spirit.\nNeutral FeCl3 gives a violet colour with phenol.\nSoap making gives glycerol as a by-product.',
 ['Glycerol and ethylene glycol are exchanged. Tip: glycol for engines, glycerol for soap and cosmetics.','Methanol is poisonous and is not used in perfumes; it is the wood spirit. Tip: wood gives methanol, sugar gives ethanol.','FeCl3 is the test reagent and phenol is the starting material, not the other way round. Tip: picric acid is trinitrophenol.'])
b.MT('60',RP,'medium','Match each substance or reaction with the item that belongs to it.',
 ['Methanol','Kolbe\'s reaction','Williamson synthesis','Change of a 2° alcohol to a ketone','Reimer–Tiemann reaction','Fermentation'],
 ['Phenol to o-hydroxybenzoic acid','Ethyl alcohol','Phenol to salicylaldehyde','Wood spirit','Heated copper at 573 K','Alkyl halide with sodium alkoxide'],
 ['P-4, Q-3, R-6, S-5, T-1, U-2','P-4, Q-1, R-6, S-5, T-3, U-2','P-2, Q-1, R-6, S-5, T-3, U-4','P-4, Q-1, R-5, S-6, T-3, U-2'],1,
 'Methanol is called wood spirit.\nKolbe: phenoxide with CO2, then acid, gives o-hydroxybenzoic acid (salicylic acid).\nWilliamson: R–X + R\'–ONa gives an ether.\nHot copper at 573 K removes H2 from a 2° alcohol and gives a ketone.\nReimer–Tiemann: phenol with CHCl3 and NaOH gives salicylaldehyde.\nFermentation of sugar gives ethyl alcohol.',
 ['Kolbe and Reimer–Tiemann are exchanged. Tip: CO2 gives the acid (COOH), CHCl3 gives the aldehyde (CHO).','Fermentation gives ethanol, not methanol. Tip: wood spirit is methanol.','Ether synthesis needs a halide and an alkoxide, while hot copper is for dehydrogenation. Tip: Williamson = ether.'])

# ---------- Assertion-Reason ----------
O4=['Both A and R are correct, and R explains A.','A is correct but R is incorrect.','A is incorrect but R is correct.','Both A and R are incorrect.']
b.AR('61',PA,'medium','When water adds to but-1-ene in an acidic medium, the product is butan-1-ol.','In an acidic medium, the addition of water takes place through a primary carbocation.',3,
 'H^+ adds to C-1 of but-1-ene, because this gives the more stable secondary carbocation CH3CH2CH^+CH3.\nWater then attacks C-2 and the product is butan-2-ol (Markovnikov addition).\nSo both statements are incorrect.',
 ['The two statements fit each other, but both are false. Tip: check each statement alone before you link them.','Butan-1-ol is not formed with dilute acid; it needs hydroboration–oxidation. Tip: acid gives the Markovnikov product.','A secondary carbocation is more stable than a primary one, so the primary one is not formed. Tip: H^+ goes to the carbon with more H atoms.'],opts=O4)
b.AR('62',AC,'easy','p-Nitrophenol is a stronger acid than phenol.','The nitro group spreads the negative charge of the phenoxide ion by resonance and makes this ion more stable.',0,
 'At the para position, NO2 withdraws electrons by resonance and shares the negative charge of the phenoxide ion.\nA more stable anion means a stronger acid: pK_a is 7.1 for p-nitrophenol and 10.0 for phenol.\nSo R is correct and it explains A.',
 ['R gives the direct reason: the stability of the anion decides the acid strength. Tip: say "A because R" and see if it makes sense.','NO2 at the para position does take part in resonance. Tip: –R acts from ortho and para positions.','The pK_a values show that A is true. Tip: a smaller pK_a means a stronger acid.'])
b.AR('63',ET,'medium','The compound in the picture has the IUPAC name 2-ethoxy-2-methylethane.','IUPAC treats an ether as a hydrocarbon in which one hydrogen atom is replaced by an –OR or –OAr group.',2,
 'The compound is (CH3)2CH–O–CH2CH2CH3. Both groups on oxygen have three carbon atoms, so the parent is propane, not ethane, and there is no ethoxy group.\nIts name is 1-(propan-2-yloxy)propane; it is also called 2-propoxypropane.\nSo A is incorrect. R states the IUPAC rule correctly.',
 ['The rule in R is right, but the name in A does not follow it. Tip: count the carbon atoms on each side of oxygen.','It is the other way round: the name is wrong and the rule is right. Tip: a methyl group on the last carbon only makes the chain longer.','R is the correct IUPAC rule: ethers are alkoxyalkanes. Tip: remember methoxymethane.'],opts=O4,img='c12-7-E63')
b.AR('64',ET,'easy','The bond angle at oxygen in an ether is slightly less than the tetrahedral angle.','The two bulky alkyl (–R) groups on oxygen repel each other.',3,
 'The two bulky R groups push each other apart. So the C–O–C angle is slightly greater than 109.5°; it is 111.7° in methoxymethane.\nA is incorrect and R is correct.',
 ['Repulsion between the R groups opens the angle, so R cannot explain a smaller angle. Tip: repelling groups move apart.','A is false, because the angle is larger than 109.5°. Tip: it is the alcohol angle that is slightly smaller.','The repulsion in R is real, and the angle in A is wrong. Tip: learn 108.9° for methanol and 111.7° for methoxymethane.'])
b.AR('65',ET,'medium','Alcohols and ethers both have high boiling points.','Molecules of alcohols and of ethers can both form hydrogen bonds with molecules of their own kind.',3,
 'Alcohols have an O–H group. Their molecules join by hydrogen bonds, so they boil at high temperatures.\nEthers have no O–H bond, so their molecules cannot form hydrogen bonds with each other. Their boiling points are low, close to those of alkanes of similar mass.\nBoth statements are false, because both include ethers.',
 ['Both statements are true for alcohols only, not for ethers. Tip: a statement about two families must be true for both.','Ethers have low boiling points: ethoxyethane boils at 308 K and butan-1-ol at 390 K. Tip: check the ether part too.','Ethers have no H atom on oxygen, so they cannot join to each other by hydrogen bonds. Tip: H must be bonded to O, N or F.'],opts=O4)
b.AR('66',RP,'easy','Phenol, like benzene, needs a Lewis acid for its bromination.','A Lewis acid polarises the bromine molecule.',2,
 'The OH group makes the ring of phenol very electron rich. The ring itself polarises Br2, so no Lewis acid is needed. A is incorrect.\nIn the bromination of benzene, FeBr3 polarises Br2 and produces the electrophile. R is correct.',
 ['R describes what happens with benzene, but phenol reacts without a catalyst. Tip: OH is a strong activating group.','A is false, because phenol reacts even with bromine water. Tip: remember the white precipitate test.','A Lewis acid such as FeBr3 does polarise Br2. Tip: this is the first step in the bromination of benzene.'],opts=O4)
b.AR('67',RP,'hard','o-Nitrophenol dissolves less in water than m-nitrophenol and p-nitrophenol.','m-Nitrophenol and p-nitrophenol exist as associated molecules.',1,
 'In o-nitrophenol the OH group forms a hydrogen bond with NO2 in the same molecule. So it is not free to form hydrogen bonds with water, and the solubility is low. A is correct.\nm- and p-Nitrophenol molecules are associated by intermolecular hydrogen bonds. R is correct.\nBut association with each other does not explain solubility in water. The real reason is hydrogen bonding with water.',
 ['R explains the higher boiling points of the m- and p-isomers, not their solubility. Tip: solubility depends on bonds with water.','R is true: the m- and p-isomers form hydrogen bonds between molecules. Tip: this is why they are not steam volatile.','A is true, because the hydrogen bond inside o-nitrophenol keeps its OH group busy. Tip: an intramolecular hydrogen bond reduces solubility in water.'])
b.AR('68',AC,'easy','Ethanol is a weaker acid than phenol.','Sodium ethoxide can be made from ethanol and aqueous NaOH.',1,
 'The phenoxide ion is stabilised by resonance, but the ethoxide ion is not. So ethanol is the weaker acid. A is correct.\nEthanol is a weaker acid even than water, so aqueous NaOH does not change it to sodium ethoxide. R is incorrect.\nSodium ethoxide is made from ethanol and sodium metal.',
 ['R is false, so it cannot explain A. Tip: phenol reacts with aqueous NaOH, but ethanol does not.','A is true: pK_a is 15.9 for ethanol and 10.0 for phenol. Tip: a larger pK_a means a weaker acid.','A is true, because resonance makes phenol the stronger acid. Tip: judge each statement on its own.'],opts=O4)
b.AR('69',RP,'medium','Phenol gives 2,4,6-tribromophenol with Br2 in carbon disulphide at 273 K.','Bromine gets polarised in carbon disulphide.',3,
 'CS2 is a solvent of low polarity. In it, bromine is not polarised by the solvent, and phenol is not ionised.\nSo only one Br atom enters the ring. The products are p-bromophenol (major) and o-bromophenol (minor).\n2,4,6-Tribromophenol forms with bromine water. Both statements are incorrect.',
 ['Both statements would suit water, not CS2. Tip: look at the solvent first.','In CS2 only monobromophenols form. Tip: low polarity and low temperature give one Br.','A nonpolar solvent such as CS2 cannot polarise Br2. Tip: water is polar and CS2 is not.'],opts=O4)
b.AR('70',RP,'medium','Phenol gives a mixture of o-nitrophenol and p-nitrophenol when it is nitrated with a mixture of conc. HNO3 and conc. H2SO4.','The OH group of phenol directs a new group to the ortho and para positions.',2,
 'With concentrated acids, the active ring of phenol is nitrated three times. The product is 2,4,6-trinitrophenol (picric acid), so A is incorrect.\nThe o- and p-nitrophenols form with dilute HNO3 at low temperature (298 K).\nThe OH group is ortho and para directing, so R is correct.',
 ['R is true, but A gives the wrong product for concentrated acids. Tip: check whether the acid is dilute or concentrated.','A is false, because the mixture of mononitrophenols needs dilute HNO3. Tip: concentrated acid gives picric acid.','The OH group is ortho and para directing by its +R effect, so R is true. Tip: picric acid also has its NO2 groups at ortho and para positions.'],opts=O4)

# ---------- Long answer ----------
b.W('71',ET,'hard',5,'Methoxybenzene (anisole) is heated with HI. Write the products and explain the mechanism step by step. Why are iodobenzene and methanol not formed?',
 'Reaction: C6H5–O–CH3 + HI → C6H5–OH + CH3–I\nStep 1: Protonation. The oxygen atom of the ether takes H^+ from HI. This gives an oxonium ion.\nC6H5–O–CH3 + HI ⇌ C6H5–O^+H–CH3 + I^-\nStep 2: Nucleophilic attack. I^- is a good nucleophile. It attacks the CH3 carbon by the SN2 mechanism, and phenol leaves.\nI^- + C6H5–O^+H–CH3 → CH3I + C6H5OH\nWhy iodobenzene and methanol do not form:\n1. The bond between oxygen and the ring has partial double bond character, because of resonance. The ring carbon is also sp2 hybridised. So this bond is stronger than the O–CH3 bond.\n2. I^- cannot attack the ring carbon by SN2.\nPhenol does not react further with HI, so the products are phenol and iodomethane.',
 ['phenol','iodomethane / CH3I','oxonium ion / protonation','SN2','partial double bond character'],
 'With any alkyl aryl ether, the alkyl–oxygen bond breaks. The products are always a phenol and an alkyl halide.',g='Long answer',aimg='c12-7-E71s')
b.W('72',RP,'medium',5,'Answer these questions about phenol:\n(a) From which compound is phenol made in industry?\n(b) Write the reactions of phenol with bromine in water and in a non-aqueous solvent such as CS2.\n(c) Why does the bromination of phenol not need a Lewis acid?',
 '(a) The starting material is cumene (isopropylbenzene). Air oxidises it to cumene hydroperoxide. Dilute acid then gives phenol, with propanone (acetone) as a by-product.\n(b) In water: a white precipitate of 2,4,6-tribromophenol forms.\nC6H5OH + 3Br2 → C6H2Br3OH + 3HBr\nIn CS2 at low temperature (273 K): only one Br atom enters. The products are p-bromophenol (major) and o-bromophenol (minor).\nC6H5OH + Br2 → Br–C6H4–OH + HBr\n(c) In the bromination of benzene, the Lewis acid polarises Br2. In phenol, the OH group releases electrons into the ring by resonance. The ring is so electron rich that it polarises the Br2 molecule itself. So a Lewis acid is not needed.',
 ['cumene / isopropylbenzene','2,4,6-tribromophenol','p-bromophenol','o-bromophenol','polarises the Br2 molecule / electron rich'],
 'The solvent decides the product: water gives three Br atoms on the ring, CS2 gives one.',g='Long answer',aimg='c12-7-E72s')
b.W('73',RP,'medium',4,'Describe the preparation of aspirin from phenol. Name the reaction in each stage, and give the IUPAC name of aspirin and one of its uses.',
 'Stage 1: Making salicylic acid (Kolbe\'s reaction)\nPhenol reacts with NaOH to give sodium phenoxide. This is heated with CO2 under pressure, and then acid is added. A COOH group enters at the ortho position.\nC6H5OH + NaOH → C6H5ONa + H2O\nC6H5ONa + CO2 → HO–C6H4–COONa\nHO–C6H4–COONa + HCl → HO–C6H4–COOH + NaCl\nStage 2: Making aspirin (acetylation)\nSalicylic acid is treated with ethanoic anhydride and a little conc. H2SO4. The H atom of the OH group is replaced by a CH3CO group.\nHO–C6H4–COOH + (CH3CO)2O → CH3COO–C6H4–COOH + CH3COOH\nIUPAC name of aspirin: 2-acetoxybenzoic acid (acetylsalicylic acid)\nUse: it reduces pain, fever and inflammation.',
 ['Kolbe\'s reaction / CO2 under pressure','salicylic acid','acetylation','ethanoic anhydride / acetic anhydride / (CH3CO)2O','2-acetoxybenzoic acid / acetylsalicylic acid'],
 'In the last stage, only the phenolic OH group is acetylated; the COOH group stays free.',g='Long answer',aimg='c12-7-E73s')
b.W('74',CI,'medium',5,'Enzymes are biocatalysts. Describe an industrial process in which enzymes are used to prepare a compound that you have studied. Give the raw material, the enzymes, the equations and the conditions.',
 'Process: preparation of ethanol by fermentation\nRaw material: sugar from molasses, sugarcane or fruits such as grapes. Yeast supplies the enzymes.\nStep 1: The enzyme invertase changes sucrose into glucose and fructose.\nC12H22O11 + H2O → C6H12O6 (glucose) + C6H12O6 (fructose)\nStep 2: The enzyme zymase changes these sugars into ethanol and carbon dioxide.\nC6H12O6 → 2C2H5OH + 2CO2\nConditions:\n1. The process is anaerobic: air is kept out. Oxygen of the air would oxidise ethanol to ethanoic acid.\n2. The action of zymase stops when the alcohol content is more than 14 percent. So a more concentrated product is obtained by distillation.\n3. A moderate temperature (about 298–303 K) is used, because enzymes lose their activity on strong heating.',
 ['ethanol by fermentation / fermentation','invertase','zymase','2C2H5OH + 2CO2','anaerobic / air is kept out','14 percent'],
 'The enzyme is the catalyst, so it is not used up. But it works only in mild conditions.',g='Long answer')
