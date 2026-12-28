import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-10','exemplar')
MO,DI,AM,PS,EN,VH,NA=range(7)
PQ=['P','Q','R','S']

# ---------- MCQ-I ----------
b.M('1',DI,'easy','In glycogen, α-D-glucose units form chains through C-1 to C-4 glycosidic linkages, and branches start through C-1 to C-6 linkages. Which substance has a similar structure?',
 ['Amylose','Glucose','Amylopectin','Cellulose'],2,
 'Amylopectin is also a branched polymer of α-D-glucose. Its chains have C-1 to C-4 linkages and its branches have C-1 to C-6 linkages.\nGlycogen is only more highly branched. This is why it is called animal starch.',
 ['Amylose has the same C-1 to C-4 linkages, but its chain has no branches. Tip: amylose = straight, amylopectin = branched.','Glucose is only the monomer, not a polymer. Tip: a chain with branches needs many units.','Cellulose is a straight chain of β-D-glucose. Tip: cellulose has β-linkages and no branches.'])
b.M('2',DI,'easy','Animals keep a store of carbohydrate in the liver. Which polymer is it?',
 ['Glycogen','Amylose','Cellulose','Amylopectin'],0,
 'Animals store carbohydrates as glycogen. It is found in the liver, muscles and brain.\nWhen the body needs glucose, enzymes break glycogen down to glucose.',
 ['Amylose is a part of starch, which plants store. Tip: starch for plants, glycogen for animals.','Cellulose builds the cell walls of plants. It is not a store of food. Tip: cellulose = structure.','Its structure is similar to that of glycogen, but it occurs in the starch of plants. Tip: similar structure does not mean the same place.'])
b.M('3',DI,'easy','What is formed when one molecule of cane sugar (sucrose) is hydrolysed completely?',
 ['Two glucose molecules','One glucose molecule and one fructose molecule','Two fructose molecules','Two glucose molecules and one fructose molecule'],1,
 'Sucrose is a disaccharide, so one molecule gives two monosaccharide molecules.\nC12H22O11 + H2O → C6H12O6 (glucose) + C6H12O6 (fructose)',
 ['Maltose gives two glucose molecules, not sucrose. Tip: maltose = glucose + glucose.','Sucrose has only one fructose unit. Tip: sucrose = glucose + fructose.','This would be three units, but a disaccharide has only two. Tip: "di" means two.'])
b.M('4',MO,'medium','Four pairs of monosaccharide structures are drawn in the picture. Which pair is a pair of anomers?',
 PQ,2,
 'Anomers are two cyclic forms of the same sugar. They differ only in the position of H and OH at C-1.\nPair R: only the top carbon (C-1) is different. These are α-D-glucose and β-D-glucose.\nPair P: open-chain sugars that differ only at C-2 (D-glucose and D-mannose).\nPair Q: mirror images (D-glucose and L-glucose).\nPair S: the forms differ at C-1, C-2, C-3 and C-4, so they are different sugars.',
 ['These two differ at C-2 and are open chains. They are called epimers. Tip: anomers must be ring forms.','These two are mirror images of each other, so they are enantiomers. Tip: in enantiomers every chiral carbon is reversed.','Both are rings, but four carbon atoms are different. Tip: in anomers only C-1 may differ.'],fixed=True,img='c12-10-E04')
b.M('5',PS,'easy','The secondary structure of a protein can be an α-helix or a β-pleated sheet. What keeps the α-helix stable?',
 ['Dipole-dipole interactions','Peptide bonds','van der Waals forces','Hydrogen bonds'],3,
 'In the α-helix, the –NH group of one amino acid residue forms a hydrogen bond with the C=O group in the next turn of the helix.\nThere are many such hydrogen bonds, and together they hold the helix in shape.',
 ['The N–H···O=C attraction is stronger and more specific than a simple dipole attraction. Tip: H on nitrogen + oxygen = hydrogen bond.','Peptide bonds join the amino acids in the chain. This is the primary structure. Tip: peptide bond = sequence, hydrogen bond = shape.','These weak forces help the tertiary structure, but they do not hold the turns of the helix. Tip: helix and sheet = hydrogen bonds.'])
b.M('6',DI,'medium','A disaccharide is non-reducing when the reducing groups (CHO or C=O) of both units take part in the glycosidic linkage. Which disaccharide in the picture is a non-reducing sugar?',
 PQ,1,
 'Look for a ring carbon that has both the ring O and a free OH. This is a free anomeric carbon. The ring can open there and give a reducing group.\nP (maltose), R (lactose) and S (two β-glucose units): C-1 of the right ring has a free OH, so they are reducing sugars.\nQ (sucrose): C-1 of glucose is linked to C-2 of fructose. Both anomeric carbon atoms are used, so Q is non-reducing.',
 ['This is maltose. C-1 of its second glucose unit still has OH. Tip: check the right ring too.','This is lactose. Only C-1 of the galactose unit is used in the linkage. Tip: a C-1 to C-4 linkage always leaves one C-1 free.','The β-linkage does not make a sugar non-reducing. C-1 of the right ring is free. Tip: the free C-1 matters, not α or β.'],fixed=True,img='c12-10-E06')
b.M('7',VH,'easy','One of these acids is a vitamin. Which one?',
 ['Ascorbic acid','Adipic acid','Aspartic acid','Saccharic acid'],0,
 'Ascorbic acid is vitamin C. It is found in citrus fruits, amla and green leafy vegetables. Its deficiency causes scurvy (bleeding gums).',
 ['Adipic acid is hexanedioic acid, used to make nylon-6,6. Tip: it has nothing to do with vitamins.','Aspartic acid sounds similar, but it is an amino acid. Tip: vitamin C = ascorbic acid = "no scurvy".','Saccharic acid is formed when glucose is oxidised by nitric acid. Tip: "sacchar" means sugar.'])
b.M('8',NA,'easy','Two nucleotides join by a phosphodiester linkage and give a dinucleotide. Which carbon atoms of the two pentose sugars does this linkage connect?',
 ['1′ and 5′','3′ and 3′','5′ and 5′','5′ and 3′'],3,
 'The phosphate group is on the 5′ carbon of one sugar. It forms a second ester bond with the OH on the 3′ carbon of the other sugar.\nSo the linkage is between the 5′ and 3′ carbon atoms.',
 ['The 1′ carbon holds the base. Tip: 1′ = base, 5′ = phosphate, 3′ = next nucleotide.','One of the two ester bonds is always at a 5′ carbon. Tip: the chain runs from 5′ to 3′.','One phosphate cannot take the 5′ carbon of both sugars in a normal chain. Tip: remember "5′ and 3′".'])
b.M('9',NA,'easy','Nucleic acids are long chains. What is the repeating unit (monomer) of these chains?',
 ['Nucleosides','Nucleotides','Bases','Sugars'],1,
 'A nucleotide has three parts: a base, a pentose sugar and a phosphate group.\nMany nucleotides join through phosphodiester linkages and form a nucleic acid. So nucleic acids are also called polynucleotides.',
 ['A nucleoside has only a base and a sugar. Without phosphate the units cannot join. Tip: nucleotide = nucleoside + phosphate.','Bases are only one part of the unit and are not joined to one another along the chain. Tip: bases point inwards from the chain.','Sugars alone form polysaccharides. Tip: sugar + phosphate make the backbone here.'])
b.M('10',MO,'medium','Four statements about glucose are given. Which one is NOT true?',
 ['It gives n-hexane when heated with HI for a long time.','It is an aldohexose.','Its usual ring form is a furanose (five-membered) ring.','It does not give the 2,4-DNP test.'],2,
 'Glucose forms a ring when the OH on C-5 adds to the CHO group. This ring has five carbon atoms and one oxygen atom, so it is a six-membered pyranose ring.\nThe furanose form is typical of fructose in sucrose.\nThe other three statements are correct facts about glucose.',
 ['This is true. It shows that the six carbon atoms are in a straight chain. Tip: HI removes all oxygen.','This is true: glucose has a CHO group and six carbon atoms. Tip: ald + hex + ose.','This is true: in glucose the CHO group is masked in the ring. Tip: glucose also fails the Schiff test and does not add NaHSO3.'])
b.M('11',PS,'easy','In each polypeptide of a protein, the amino acids are joined in a fixed order. What is this order called?',
 ['Quaternary structure','Secondary structure','Tertiary structure','Primary structure'],3,
 'The sequence of amino acids in the chain is the primary structure.\nIf this sequence changes, a different protein is formed.',
 ['Quaternary structure is the arrangement of two or more chains (sub-units). Tip: it needs more than one chain.','Secondary structure is the local shape of the chain: α-helix or β-pleated sheet. Tip: secondary = shape by hydrogen bonds.','Tertiary structure is the overall folding of the chain. Tip: tertiary = fibrous or globular shape.'])
b.M('12',NA,'easy','DNA has four bases and RNA has four bases. Which of these bases is absent in RNA?',
 ['Thymine','Adenine','Uracil','Cytosine'],0,
 'DNA has A, G, C and T. RNA has A, G, C and U.\nSo thymine (T) is found in DNA but not in RNA.',
 ['Adenine is found in both DNA and RNA. Tip: A, G and C are common to both.','Uracil is the special base of RNA. Tip: U for RNA, T for DNA.','Cytosine is found in both. Tip: only one base is different.'])
b.M('13',VH,'easy','Most vitamins of the B group leave the body in urine. Which one can be stored in the body?',
 ['Vitamin B1','Vitamin B12','Vitamin B2','Vitamin B6'],1,
 'Vitamins of the B group and vitamin C are soluble in water. They are excreted in urine and must be taken regularly.\nVitamin B12 is the exception: the body (mainly the liver) can store it.',
 ['Thiamine is water soluble and is not stored. Tip: its deficiency causes beri beri.','Riboflavin is water soluble and is not stored. Tip: its deficiency causes cheilosis.','Pyridoxine is water soluble and is not stored. Tip: B12 is the only exception in the group.'])
b.M('14',NA,'easy','Which base will you NOT find in a DNA molecule?',
 ['Cytosine','Thymine','Uracil','Adenine'],2,
 'The bases of DNA are adenine, guanine, cytosine and thymine.\nUracil is present only in RNA, in place of thymine.',
 ['Cytosine pairs with guanine in DNA. Tip: C with G.','Thymine is the special base of DNA. Tip: T pairs with A.','Adenine pairs with thymine in DNA. Tip: A, G and C are in both nucleic acids.'])
b.M('15',MO,'medium','The picture shows the ring forms I, II and III of some monosaccharides. Which of them are anomers of each other?',
 ['II and III','I and III','I, II and III','I and II'],3,
 'Compare the structures carbon by carbon from the top.\nI and II differ only at C-1: OH is on the right in I and on the left in II. They are α-D-glucose and β-D-glucose, a pair of anomers.\nIII has different positions of OH at C-2, C-3 and C-4 also. It is a different sugar, so it is not an anomer of I or II.',
 ['C-1 is the same in II and III, but C-2, C-3 and C-4 are different. Tip: anomers differ at C-1 only.','I and III differ at C-1, but also at three other carbon atoms. Tip: compare all rows, not only the top one.','A D-aldose ring of one size has only two anomers, α and β. Tip: anomers come in pairs.'],img='c12-10-E15')
b.M('16',MO,'medium','Some facts about glucose agree with an open chain. Which fact can be explained only by a cyclic structure?',
 ['Glucose pentaacetate does not react with hydroxylamine.','Glucose forms a pentaacetate.','Nitric acid oxidises glucose to saccharic acid.','Glucose forms an oxime with hydroxylamine.'],0,
 'Hydroxylamine reacts with a CHO group. An open-chain pentaacetate would still have a free CHO group and would react.\nIn the ring form, C-1 has no CHO group. In the pentaacetate, the OH on C-1 is changed to OCOCH3, so the ring cannot open.\nSo this fact needs a cyclic structure.',
 ['Five OH groups are present in the open chain too. Tip: this only counts OH groups.','The open chain has a CHO group and a CH2OH group at its ends, and both can become COOH. Tip: this fact fits the open chain.','An oxime needs a CHO group, and the open chain has it. Tip: free glucose reacts, its pentaacetate does not.'])
b.M('17',MO,'medium','The picture gives the structures and the signs of rotation of three compounds. Which of them have the D configuration?',
 ['II and III only','I, II and III','I and II only','III only'],1,
 'Look at the lowest chiral carbon, the one farthest from the CHO or C=O group. If its OH is on the right, the compound is D.\nI (glyceraldehyde), II (glucose) and III (fructose) all have this OH on the right. So all three are D.\nThe sign (+) or (–) comes from an experiment. It has no relation to D or L.',
 ['Glyceraldehyde with OH on the right is the standard for D. Tip: I is the reference compound.','This choice takes (+) as D and (–) as L. Tip: D-fructose is laevorotatory.','This choice takes (–) as D. Tip: never use the sign of rotation to find D or L.'],img='c12-10-E17')
b.M('18',DI,'medium','The disaccharide in the picture is made of a glucose unit and a fructose unit. The carbon atoms of each unit are marked a to f. Which are the anomeric carbon atoms?',
 ['a of glucose and a of fructose','a of glucose and e of fructose','a of glucose and b of fructose','f of glucose and f of fructose'],2,
 'The anomeric carbon was the C=O carbon before the ring closed. In a ring it is bonded to two oxygen atoms.\nGlucose is an aldose, so its anomeric carbon is C-1, marked a.\nFructose is a ketose. Its C=O group is at C-2, so its anomeric carbon is b.',
 ['Carbon a of fructose is C-1, a CH2OH group outside the ring. Tip: in a ketose the anomeric carbon is C-2.','Carbon e of fructose is C-5. It has the ring O, but only one oxygen atom. Tip: look for two C–O bonds on one carbon.','Both f carbon atoms are C-6, in CH2OH groups. Tip: the anomeric carbon is always a part of the ring.'],img='c12-10-E18')
b.M('19',DI,'medium','In each structure of the picture, two glucose units are joined through an oxygen atom. The linkages are marked A, B and C. Which carbon atoms do they connect?',
 ['A: C-1 and C-4; B and C: C-1 and C-6','A and B: C-1 and C-4; C: C-1 and C-6','A and C: C-1 and C-6; B: C-1 and C-4','A and C: C-1 and C-4; B: C-1 and C-6'],3,
 'Number each ring from the carbon at the right (C-1). C-4 is at the left. C-6 is the CH2 group outside the ring.\nA: C-1 of the left ring and C-4 of the right ring.\nB: C-1 of the upper ring and the CH2 group (C-6) of the lower ring.\nC: C-1 of the lower ring and C-4 of the upper ring.',
 ['In III the oxygen is bonded directly to a ring carbon, not to a CH2 group. Tip: a C-6 linkage always has O–CH2.','In II the O–CH2 group shows that C-6 is used. Tip: find the CH2 group first.','This is the exact reverse. Tip: C-4 is in the ring, C-6 is outside the ring.'],img='c12-10-E19')

# ---------- MCQ-II ----------
b.MU('20',DI,'easy','Which terms describe sucrose correctly? (More than one may be correct)',
 ['Non-reducing sugar','Monosaccharide','Disaccharide','Reducing sugar'],[0,2],
 'One molecule of sucrose gives two monosaccharide molecules on hydrolysis, so it is a disaccharide.\nC-1 of glucose is linked to C-2 of fructose. Both reducing groups are used, so sucrose is a non-reducing sugar.',
 ['Glucose and fructose are reducing sugars, but sucrose is not, because their reducing groups are linked to each other.'])
b.MU('21',PS,'easy','By shape, proteins are fibrous or globular. Which of these are globular proteins? (More than one may be correct)',
 ['Keratin','Insulin','Myosin','Albumin'],[1,3],
 'In globular proteins, the chains coil into a round shape. They usually dissolve in water. Insulin and albumin are examples.\nKeratin (hair, wool) and myosin (muscles) are fibrous proteins. Their chains lie side by side like threads.',
 ['Myosin and insulin end in the same letters, but myosin is a fibrous protein of muscles.','Think of the work done: hair and muscle need fibres; egg white and blood need soluble proteins.'])
b.MU('22',DI,'easy','Which of these are branched polymers of glucose? (More than one may be correct)',
 ['Amylopectin','Glycogen','Amylose','Cellulose'],[0,1],
 'Amylopectin and glycogen have chains with C-1 to C-4 linkages, and branches with C-1 to C-6 linkages.\nAmylose is an unbranched chain of α-D-glucose. Cellulose is a straight chain of β-D-glucose.',
 ['Amylose and amylopectin are both parts of starch, but only amylopectin is branched.','All four are polymers of glucose. The word "branched" decides the answer.'])
b.MU('23',AM,'easy','An amino acid is acidic, basic or neutral according to the number of its NH2 and COOH groups. Which of these are acidic? (More than one may be correct)',
 ['(CH3)2CH–CH(NH2)–COOH','HOOC–CH2–CH2–CH(NH2)–COOH','H2N–CH2–CH2–CH2–COOH','HOOC–CH2–CH(NH2)–COOH'],[1,3],
 'An acidic amino acid has more COOH groups than NH2 groups.\nHOOC–CH2–CH2–CH(NH2)–COOH (glutamic acid) and HOOC–CH2–CH(NH2)–COOH (aspartic acid) have two COOH groups and one NH2 group. They are acidic.\nThe other two have one COOH group and one NH2 group. They are neutral.',
 ['The position of NH2 does not matter here. H2N–CH2–CH2–CH2–COOH is a γ-amino acid, but it is neutral.','Every amino acid has a COOH group. Compare the numbers of the two groups.'])
b.MU('24',AM,'medium','Lysine has the structure H2N–(CH2)4–CH(NH2)–COOH. Which descriptions fit it? (More than one may be correct)',
 ['β-Amino acid','Basic amino acid','α-Amino acid','Amino acid that the body can make'],[1,2],
 'One NH2 group is on the carbon next to COOH (the α-carbon), so lysine is an α-amino acid.\nIt has two NH2 groups and one COOH group, so it is basic.\nLysine is an essential amino acid. The body cannot make it, so it must come from the diet.',
 ['The second NH2 group is at the end of the side chain. It makes lysine basic, but lysine is still an α-amino acid.','"Essential" means that it must be in the diet, not that the body makes it.'])
b.MU('25',MO,'medium','Think of the sugar units in RNA (ribose), sucrose (glucose and fructose) and lactose (galactose). Which of these units have a five-membered (furanose) ring? (More than one may be correct)',
 ['Fructose','Glucose','Galactose','Ribose'],[0,3],
 'A furanose ring has four carbon atoms and one oxygen atom.\nRibose in RNA and fructose in sucrose have this ring.\nGlucose and galactose have a six-membered pyranose ring with five carbon atoms and one oxygen atom.',
 ['Fructose has six carbon atoms, but its ring in sucrose is five-membered. Two of its carbon atoms are outside the ring.','Do not decide the ring size from the number of carbon atoms in the sugar.'])
b.MU('26',PS,'easy','The polypeptide chains of a fibrous protein run parallel to one another. Which two links are mainly responsible for holding these chains together? (More than one is correct)',
 ['van der Waals forces','Hydrogen bonds','Disulphide linkages','Electrostatic forces of attraction'],[1,2],
 'In fibrous proteins such as keratin, parallel chains are held together by hydrogen bonds and by disulphide linkages (–S–S–). This gives a fibre that does not dissolve in water.\nvan der Waals and electrostatic forces help in the folding of proteins, but they are not the main links between these chains.',
 ['All four forces can act in the tertiary structure of proteins. The question asks for the main links between the chains of a fibre.'])
b.MU('27',NA,'easy','Which of these bases belong to the purine group? (More than one may be correct)',
 ['Thymine','Uracil','Adenine','Guanine'],[2,3],
 'Purines have two fused rings. Adenine and guanine are purines.\nPyrimidines have one ring. Cytosine, thymine and uracil are pyrimidines.',
 ['The short name purine has the big molecules (two rings), and the long name pyrimidine has the small ones (one ring).'])
b.MU('28',EN,'easy','Which words describe most enzymes correctly? (More than one may be correct)',
 ['Proteins','Nucleic acids','Biocatalysts','Dinucleotides'],[0,2],
 'Almost all enzymes are globular proteins.\nThey make the reactions in living organisms faster, so they are called biocatalysts.\nNucleic acids and dinucleotides are made of nucleotides. They are another class of biomolecules.',
 ['Enzymes are made with the help of the information in nucleic acids, but they are not nucleic acids themselves.'])

# ---------- Short answer ----------
b.W('29',DI,'easy',2,'Which sugar is found in milk? Of how many monosaccharide units is it made? What name is given to oligosaccharides of this kind?',
 'The sugar in milk is lactose.\nOne molecule of lactose has two monosaccharide units: β-D-galactose and β-D-glucose.\nOligosaccharides with two monosaccharide units are called disaccharides.',
 ['lactose','two monosaccharide units / two','disaccharides'],
 'An oligosaccharide gives two to ten monosaccharide units on hydrolysis. The exact number gives the name: di-, tri-, tetrasaccharide.')
b.W('30',MO,'easy',1,'Which reaction shows that the six carbon atoms of glucose are joined in one straight chain?',
 'Glucose is heated with HI for a long time. It gives n-hexane.\nCHO–(CHOH)4–CH2OH → CH3–CH2–CH2–CH2–CH2–CH3 (HI, heat)\nn-Hexane has six carbon atoms in a straight chain. So the six carbon atoms of glucose are also in a straight chain.',
 ['n-hexane','HI','straight chain'],
 'HI removes the oxygen atoms but does not change the carbon skeleton.')
b.W('31',NA,'easy',1,'A nucleoside has a base on the 1′ carbon of the sugar. It changes to a nucleotide when phosphoric acid joins the sugar. On which carbon atom of the sugar is the phosphoric acid linked?',
 'Phosphoric acid is linked to the 5′ carbon of the sugar.\nThe OH group of the 5′ CH2OH forms an ester with phosphoric acid.\nNucleoside + phosphoric acid → nucleotide + H2O',
 ['5′ carbon / 5′'],
 'Nucleoside = base + sugar. Nucleotide = base + sugar + phosphate.',aimg='c12-10-E31s')
b.W('32',DI,'easy',1,'What is the name of the linkage that joins the monosaccharide units in a polysaccharide?',
 'It is the glycosidic linkage.\nTwo monosaccharide units are joined through an oxygen atom (C–O–C), and one molecule of water is lost.',
 ['glycosidic linkage'],
 'Do not mix the names: sugars have glycosidic linkages, amino acids have peptide linkages, nucleotides have phosphodiester linkages.')
b.W('33',MO,'easy',2,'Glucose can be oxidised to gluconic acid or to saccharic acid. Give the reagent for each change.',
 'Gluconic acid: use a mild oxidising agent, bromine water. Only the CHO group is oxidised to COOH.\nCHO–(CHOH)4–CH2OH → COOH–(CHOH)4–CH2OH\nSaccharic acid: use conc. nitric acid. Both the CHO group and the CH2OH group are oxidised to COOH.\nCHO–(CHOH)4–CH2OH → COOH–(CHOH)4–COOH',
 ['bromine water','nitric acid','CHO group and the CH2OH group / both the CHO group and the CH2OH group'],
 'Mild reagent: one end is oxidised. Strong reagent: both ends are oxidised.',aimg='c12-10-E33s')
b.W('34',MO,'easy',1,'Monosaccharides are classified by their carbonyl group and by their number of carbon atoms. What is the class of fructose?',
 'Fructose is a ketohexose.\nIt has a ketone group at C-2, so it is a ketose.\nIt has six carbon atoms, so it is a hexose.',
 ['ketohexose','ketone group / ketose','six carbon atoms / hexose'],
 'Glucose has the same formula, C6H12O6, but it has a CHO group. It is an aldohexose.',aimg='c12-10-E34s')
b.W('35',MO,'easy',1,'D and L show how the configuration of a sugar is related to glyceraldehyde. Does the compound in the picture have the D or the L configuration? Give the reason.',
 'It has the L configuration.\nLook at the lowest chiral carbon (C-5). Its OH group is on the left side.\nThis is the same as in L-glyceraldehyde.',
 ['L configuration','C-5 / lowest chiral carbon','on the left side / left'],
 'Only the lowest chiral carbon decides. The OH groups on the other carbon atoms are not used. This compound is L-glucose, the mirror image of D-glucose.',img='c12-10-E35')
b.W('36',NA,'medium',2,'Nucleic acids contain two aldopentoses: ribose and 2-deoxyribose. Which configuration, D or L, do they have? Explain.',
 'Both sugars have the D configuration.\nIn the open-chain form, the lowest chiral carbon is C-4. Its OH group is on the right side, as in D-glyceraldehyde.\nThe sugar of RNA is β-D-ribose, and the sugar of DNA is β-D-2-deoxyribose.',
 ['D configuration','C-4 / lowest chiral carbon','on the right side / right'],
 '2-Deoxyribose has H in place of OH at C-2. This does not change the configuration at C-4.',aimg='c12-10-E36s')
b.W('37',DI,'medium',2,'What is invert sugar? Explain the name.',
 'Invert sugar is the mixture of equal amounts of D-(+)-glucose and D-(–)-fructose that forms when sucrose is hydrolysed.\nC12H22O11 + H2O → C6H12O6 (glucose) + C6H12O6 (fructose)\nSucrose is dextrorotatory (+). In the mixture, the laevorotation of fructose (–92.4°) is larger than the dextrorotation of glucose (+52.5°), so the mixture is laevorotatory (–).\nThe sign of rotation is inverted from (+) to (–). This gives the name.',
 ['mixture of equal amounts / glucose and D-(–)-fructose','sucrose is hydrolysed / sucrose','sign of rotation','laevorotatory'],
 'Sucrose is the starting compound. The name invert sugar belongs to the product of its hydrolysis, not to sucrose itself.')
b.W('38',AM,'easy',1,'Amino acids are called α, β, γ, δ and so on, according to the position of the NH2 group. Which type forms the polypeptide chains of proteins? Write its general formula.',
 'Proteins are made of α-amino acids.\nGeneral formula: R–CH(NH2)–COOH\nThe NH2 group is on the α-carbon, the carbon next to the COOH group.',
 ['α-amino acids','R–CH(NH2)–COOH'],
 'R is the side chain. It is H in glycine and CH3 in alanine.')
b.W('39',PS,'easy',2,'In an α-helix, the polypeptide chain is twisted into a right-handed screw. Which interactions keep this shape stable? Between which groups do they act?',
 'Hydrogen bonds keep the α-helix stable.\nThe –NH– group of an amino acid residue in one turn forms a hydrogen bond with the C=O group of a residue in the adjacent turn.\nN–H···O=C',
 ['hydrogen bonds','NH','C=O group','adjacent turn'],
 'These hydrogen bonds are inside one chain. In a β-pleated sheet, they are between chains that lie side by side.',aimg='c12-10-E70s')
b.W('40',EN,'easy',1,'Some enzymes get their name from the reaction they catalyse. Which class of enzymes oxidises one substrate and reduces another substrate at the same time?',
 'These enzymes are called oxidoreductases (oxidoreductase enzymes).',
 ['oxidoreductases / oxidoreductase'],
 'The name shows the reaction: oxido (oxidation) + reduct (reduction) + ase (enzyme).')
b.W('41',PS,'easy',1,'Milk contains lactose. What happens to this sugar when milk curdles?',
 'Bacteria in the milk change lactose into lactic acid.\nThe acid lowers the pH. The milk protein is denatured, and the milk curdles.',
 ['lactic acid','bacteria'],
 'Curdling joins two ideas: a sugar is changed into an acid, and the acid then denatures a protein.')
b.W('42',MO,'easy',2,'How can we show that a glucose molecule has five OH groups?',
 'Treat glucose with acetic anhydride. Acetylation gives glucose pentaacetate.\nEach OH group takes up one acetyl group, so five acetyl groups mean five OH groups.\nThe compound is stable, so the five OH groups are on different carbon atoms.',
 ['acetic anhydride','glucose pentaacetate / pentaacetate','different carbon atoms'],
 'A carbon with two OH groups easily loses water. This is why a stable molecule normally has only one OH group on each carbon.')
b.W('43',MO,'medium',2,'Compound A in the picture does not give an oxime with hydroxylamine. Why? (Ac = CH3CO)',
 'A is the pentaacetate of glucose in its ring form.\nHydroxylamine, NH2OH, needs a free CHO group to give an oxime.\nIn free glucose, the OH group on C-1 lets the ring open and give a CHO group.\nIn A, C-1 has an OAc group in place of OH. So the ring cannot open, no CHO group forms, and there is no oxime.',
 ['pentaacetate','CHO group','C-1','ring cannot open / cannot open'],
 'Glucose itself gives an oxime, because its ring form is in equilibrium with a little open-chain form. Some copies of the book print OH in place of H on C-3 of this structure; the correct group is H.',img='c12-10-E43')
b.W('44',VH,'easy',1,'Our diet must contain vitamin C regularly. Give the reason.',
 'Vitamin C is soluble in water.\nIt is easily excreted in urine and cannot be stored in the body.\nSo it must be supplied regularly in the diet.',
 ['soluble in water / water soluble','excreted in urine','cannot be stored'],
 'Vitamins A, D, E and K are fat soluble and are stored in the liver and in fat tissue.')
b.W('45',DI,'medium',2,'A solution of sucrose rotates plane-polarised light to the right. After hydrolysis, the solution rotates it to the left. Explain.\n(Specific rotation: glucose +52.5°, fructose –92.4°)',
 'Hydrolysis of sucrose gives equal amounts of glucose and fructose.\nGlucose is dextrorotatory (+52.5°), and fructose is laevorotatory (–92.4°).\nThe laevorotation of fructose is larger than the dextrorotation of glucose.\nSo the net rotation of the mixture is to the left: the mixture is laevorotatory.',
 ['equal amounts of glucose and fructose / glucose and fructose','laevorotation of fructose is larger / larger than the dextrorotation','laevorotatory'],
 'The average of +52.5° and –92.4° is about –20°, so the sign of the mixture is negative.')
b.W('46',AM,'medium',2,'Amino acids have high melting points and dissolve in water, like salts. Why do they not behave like simple amines or carboxylic acids?',
 'An amino acid has an acidic group (COOH) and a basic group (NH2) in the same molecule.\nIn water, the COOH group loses a proton and the NH2 group accepts a proton. This gives a dipolar ion, called a zwitter ion:\nR–CH(NH2)–COOH ⇌ R–CH(NH3^+)–COO^-\nThe ion has both a positive and a negative charge. Strong electrostatic forces act between such ions, as in a salt.',
 ['zwitter ion / dipolar ion','loses a proton','accepts a proton','electrostatic forces / positive and a negative charge'],
 'A zwitter ion is neutral as a whole. It reacts with both acids and bases, so amino acids are amphoteric.',aimg='c12-10-E46s')
b.W('47',AM,'medium',2,'The structures of glycine and alanine are shown in the picture. Write the structure of glycylalanine and mark its peptide linkage.',
 'In glycylalanine, the COOH group of glycine reacts with the NH2 group of alanine. One molecule of water is lost.\nH2N–CH2–COOH + H2N–CH(CH3)–COOH → H2N–CH2–CO–NH–CH(CH3)–COOH + H2O\nThe peptide linkage is the –CO–NH– part between the two units.',
 ['H2N–CH2–CO–NH–CH(CH3)–COOH','COOH group of glycine','NH2 group of alanine','–CO–NH–'],
 'The first name (glycyl) belongs to the amino acid that uses its COOH group. Alanylglycine is a different dipeptide.',img='c12-10-E47',aimg='c12-10-E47s')
b.W('48',PS,'medium',2,'A native protein loses its biological activity when it is heated or when the pH changes. What is this change called, and what causes it?',
 'The change is called denaturation.\nHeat or a change in pH disturbs the hydrogen bonds in the protein.\nSo the globules unfold and the helices uncoil. The secondary and tertiary structures are destroyed.\nThe protein loses its special three-dimensional shape and so its biological activity. The primary structure does not change.',
 ['denaturation','hydrogen bonds','globules unfold / helices uncoil','primary structure does not change'],
 'The work of a protein depends on its shape. The peptide bonds stay, but the shape is lost.')
b.W('49',EN,'medium',2,'The activation energy for the hydrolysis of sucrose is 6.22 kJ mol^-1 with an acid as catalyst. It is only 2.15 kJ mol^-1 with the enzyme sucrase. Explain the difference.',
 'An enzyme is a biocatalyst. It gives the reaction another path with a lower activation energy.\nThe active site of sucrase holds the sucrose molecule in the right position, so its glycosidic bond breaks more easily.\nThe activation energy falls by 6.22 – 2.15 = 4.07 kJ mol^-1.\nMore molecules now have enough energy to react, so the hydrolysis is faster.',
 ['biocatalyst','another path / lower activation energy','active site','faster'],
 'An enzyme changes the path and the rate of a reaction. It does not change the reactants, the products or the enthalpy change.')
b.W('50',MO,'medium',3,'Which reactions show that glucose has an aldehyde group, and not a ketone group?',
 'Step 1: Glucose reacts with hydroxylamine and gives an oxime. It also adds one molecule of HCN and gives a cyanohydrin. So it has a carbonyl group, C=O.\nStep 2: Bromine water, a mild oxidising agent, changes glucose into gluconic acid.\nCHO–(CHOH)4–CH2OH → COOH–(CHOH)4–CH2OH\nGluconic acid still has six carbon atoms. A mild reagent can oxidise a CHO group to COOH without losing a carbon atom, but it cannot do this with a ketone.\nSo the carbonyl group is an aldehyde group.',
 ['oxime / cyanohydrin','carbonyl group','bromine water','gluconic acid','six carbon atoms'],
 'The first step finds C=O. The second step tells which kind it is.')
b.W('51',NA,'medium',3,'A dinucleotide contains a phosphodiester linkage.\n(i) Which parts of the nucleosides does it join?\n(ii) What does "diester" mean here?\n(iii) Which acid forms this linkage?',
 '(i) It joins the pentose sugars of the two nucleosides: the 3′ carbon of one sugar and the 5′ carbon of the other sugar.\n(ii) "Diester" means that there are two ester bonds. One phosphate group forms an ester bond with an OH group of each sugar.\n(iii) The acid is phosphoric acid, H3PO4.',
 ['pentose sugars / sugars','two ester bonds','phosphoric acid / H3PO4'],
 'The bases take no part in this linkage. Phosphoric acid has three OH groups: two form esters, and the third makes the nucleic acid acidic.',aimg='c12-10-E51s')
b.W('52',DI,'easy',2,'Explain the term glycosidic linkage. Which class of biomolecules has it?',
 'A glycosidic linkage is the bond between two monosaccharide units through an oxygen atom (C–O–C). It forms when one molecule of water is lost.\nIt is present in carbohydrates: in disaccharides (sucrose, maltose, lactose) and in polysaccharides (starch, cellulose, glycogen).',
 ['oxygen atom','one molecule of water is lost / water','carbohydrates','disaccharides','polysaccharides'],
 'Monosaccharides have only one unit, so they have no glycosidic linkage. Hydrolysis breaks this linkage.')
b.W('53',DI,'medium',3,'Name the monosaccharide unit in starch, in cellulose and in glycogen. Which linkages join the units in each of them?',
 'Starch: units of α-D-glucose. Amylose has C-1 to C-4 α-glycosidic linkages. Amylopectin has C-1 to C-4 linkages in the chain and C-1 to C-6 linkages at the branches, all of the α type.\nCellulose: units of β-D-glucose, joined by C-1 to C-4 β-glycosidic linkages.\nGlycogen: units of α-D-glucose, joined like amylopectin by α-glycosidic linkages, C-1 to C-4 in the chain and C-1 to C-6 at the branches.',
 ['α-D-glucose','β-D-glucose','C-1 to C-4','C-1 to C-6','β-glycosidic linkages'],
 'All three polymers are made of glucose. The type of linkage, α or β, makes the difference. Some copies of the book print "glucose" for glycogen in this question; glucose has only one unit and no linkage.')
b.W('54',EN,'medium',2,'A reagent attacks a substrate more easily when an enzyme is present. How does the enzyme help?',
 'An enzyme has active sites on its surface.\nThe active site holds the substrate molecule in a suitable position, so that the reagent can attack it effectively.\nThe substrate is held by ionic bonds, hydrogen bonds, van der Waals forces or dipole-dipole interactions.\nThis lowers the activation energy, and the reaction becomes faster.',
 ['active sites / active site','suitable position','lowers the activation energy / activation energy'],
 'Only a substrate with the right shape fits the active site. This is why an enzyme is specific.')
b.W('55',AM,'medium',2,'What do D and L mean for amino acids? Explain with alanine as the example.',
 'D and L show the arrangement of groups around the α-carbon, compared with glyceraldehyde.\nWrite the amino acid with COOH at the top and the side chain R at the bottom.\nIf the NH2 group is on the left side, it is an L-amino acid.\nIf the NH2 group is on the right side, it is a D-amino acid.\nExample: L-alanine has NH2 on the left and H on the right. D-alanine has NH2 on the right and H on the left.\nMost amino acids in nature have the L configuration.',
 ['α-carbon','left side','right side','L-alanine','D-alanine'],
 'Use the NH2 group here in the same way as the OH group in glyceraldehyde. Glycine has no D and L forms, because its α-carbon has two H atoms.',aimg='c12-10-E55s')
b.W('56',MO,'hard',3,'Glucose has both 1° and 2° alcoholic OH groups. Which reactions show that one OH group is primary and the others are secondary?',
 'Step 1: Acetic anhydride gives glucose pentaacetate. So there are five OH groups, each on a different carbon atom.\nStep 2: Bromine water oxidises glucose to gluconic acid. Only CHO changes to COOH.\nStep 3: Nitric acid oxidises both glucose and gluconic acid to saccharic acid, a dicarboxylic acid with six carbon atoms.\nCOOH–(CHOH)4–CH2OH → COOH–(CHOH)4–COOH\nThe second COOH group comes from a CH2OH group, so one OH group is primary (1°).\nThe other four OH groups are in CHOH groups. They are secondary (2°), and they do not change to COOH.',
 ['glucose pentaacetate / five OH groups','saccharic acid','nitric acid','one OH group is primary / CH2OH','four OH groups'],
 'Only a CH2OH group at the end of a chain can become COOH without breaking a C–C bond.',aimg='c12-10-E33s')
b.W('57',PS,'easy',2,'Egg white becomes a white solid when an egg is boiled. Explain this in terms of the structure of the protein.',
 'Egg white contains albumin, a soluble globular protein.\nHeat breaks the hydrogen bonds that hold its shape. The globules unfold and the helices uncoil.\nThe secondary and tertiary structures are destroyed, but the primary structure remains.\nThe unfolded chains then join together and form an insoluble solid. This is coagulation, an example of denaturation.',
 ['hydrogen bonds','globules unfold','secondary and tertiary structures are destroyed','primary structure remains','denaturation'],
 'Boiling does not break the peptide bonds. So the amino acid sequence of a boiled egg is the same as that of a raw egg.')

# ---------- Matching ----------
b.M('58',VH,'medium','Match each vitamin with the disease or problem that its deficiency causes. Two vitamins match two items.\n| Vitamin | Deficiency causes |\n| P. Vitamin A | 1. Pernicious anaemia |\n| Q. Vitamin B1 | 2. Increased blood clotting time |\n| R. Vitamin B12 | 3. Xerophthalmia |\n| S. Vitamin C | 4. Rickets |\n| T. Vitamin D | 5. Muscular weakness |\n| U. Vitamin E | 6. Night blindness |\n| V. Vitamin K | 7. Beri beri |\n|   | 8. Bleeding gums |\n|   | 9. Osteomalacia |\nChoose the correct matching.',
 [x.replace('-','\u2011') for x in ['P-3 and 6, Q-7, R-1, S-8, T-4 and 9, U-5, V-2','P-3 and 6, Q-1, R-7, S-8, T-4 and 9, U-5, V-2','P-4 and 9, Q-7, R-1, S-8, T-3 and 6, U-5, V-2','P-3 and 6, Q-7, R-1, S-2, T-4 and 9, U-5, V-8']],0,
 'Vitamin A: xerophthalmia and night blindness (eyes).\nVitamin B1: beri beri. Vitamin B12: pernicious anaemia.\nVitamin C: bleeding gums (scurvy).\nVitamin D: rickets in children and osteomalacia in adults (bones).\nVitamin E: muscular weakness. Vitamin K: increased blood clotting time.',
 ['Vitamins B1 and B12 are exchanged. Tip: B12 is needed for red blood cells, so its lack causes anaemia.','Vitamins A and D are exchanged. Tip: A for the eyes, D for the bones.','Vitamins C and K are exchanged. Tip: K for clotting, C for the gums (scurvy).'],g='Matching',time=120)
b.MT('59',EN,'easy','Match each enzyme of List-I with the reaction it catalyses in List-II.',
 ['Invertase','Maltase','Pepsin','Urease','Zymase'],
 ['Urea breaks down to NH3 and CO2','Glucose changes to ethyl alcohol','Maltose is hydrolysed to glucose','Cane sugar is hydrolysed','Proteins are hydrolysed to peptides'],
 ['P-3, Q-4, R-5, S-1, T-2','P-4, Q-3, R-5, S-1, T-2','P-4, Q-3, R-1, S-5, T-2','P-2, Q-3, R-5, S-1, T-4'],1,
 'Invertase hydrolyses cane sugar (sucrose) to invert sugar.\nMaltase hydrolyses maltose to glucose.\nPepsin hydrolyses proteins to peptides.\nUrease breaks down urea to NH3 and CO2.\nZymase changes glucose to ethyl alcohol (fermentation).',
 ['Invertase and maltase are exchanged. Tip: maltase takes its name from maltose.','Pepsin and urease are exchanged. Tip: urease takes its name from urea, and pepsin sounds like peptide.','Invertase and zymase are exchanged. Tip: zymase is the enzyme of fermentation in yeast.'])

# ---------- Assertion-Reason ----------
O4=['Both A and R are correct, and R explains A.','A is correct but R is incorrect.','A is incorrect but R is correct.','Both A and R are incorrect.']
b.AR('60',MO,'easy','D-(+)-Glucose is dextrorotatory.','The letter D shows that glucose is dextrorotatory.',2,
 'The sign (+) shows that glucose is dextrorotatory. So A is correct.\nThe letter D shows only the configuration: the OH group on the lowest chiral carbon is on the right, as in D-glyceraldehyde.\nR is incorrect. For example, D-fructose is laevorotatory.',
 ['D does not stand for dextrorotatory. Tip: small (+) and (–) give the rotation, capital D and L give the configuration.','R is not a true statement at all. Tip: think of D-(–)-fructose.','A is correct, because (+) means dextrorotatory. Tip: read the sign in the name.'])
b.AR('61',VH,'easy','The body can store vitamin D.','Vitamin D is a fat soluble vitamin.',0,
 'Fat soluble vitamins (A, D, E and K) are stored in the liver and in fat tissue.\nVitamin D dissolves in fat, so it is not lost in urine and can be stored. R is the reason for A.',
 ['R does explain A: solubility in fat makes storage possible. Tip: fat soluble = stored, water soluble = excreted.','R is correct. Tip: remember the fat soluble group as A, D, E, K.','A is correct. Only the water soluble vitamins (except B12) cannot be stored. Tip: D is not in the B and C group.'])
b.AR('62',DI,'medium','Maltose, shown in the picture, contains a β-glycosidic linkage.','In maltose, C-1 of one glucose unit is linked to C-4 of another glucose unit.',3,
 'Maltose is made of two α-D-glucose units. In the picture, the C-1–O bond of the left ring points down, on the side opposite to the CH2OH group. This is an α-linkage, so A is incorrect.\nThe linkage is between C-1 of one unit and C-4 of the other unit, so R is correct.',
 ['A is incorrect: the linkage in maltose is α. Tip: maltose is α, lactose is β.','A cannot be correct, because maltose has an α-linkage. Tip: O down at C-1 = α, O up at C-1 = β.','R is a correct fact about maltose, and it is A that is wrong. Tip: check the two statements separately.'],img='c12-10-E62')
b.AR('63',AM,'medium','Except glycine, all α-amino acids that occur in nature are optically active.','Most amino acids that occur in nature have the L configuration.',1,
 'In all these amino acids except glycine, the α-carbon has four different groups. So it is chiral, and the compounds are optically active. A is correct.\nR is also a correct fact. But the L configuration is not the reason for optical activity: D-amino acids are optically active too.\nThe reason is the chiral α-carbon.',
 ['R does not give the reason for A. Tip: ask "why is it optically active?" The answer is the chiral carbon, not the letter L.','R is a correct statement: natural amino acids are mostly L. Tip: true but not the reason.','A is correct. Glycine has two H atoms on its α-carbon, so only glycine is inactive. Tip: glycine is the exception.'])
b.AR('64',MO,'medium','Deoxyribose, C5H10O4, is not a carbohydrate.','Carbohydrates are hydrates of carbon, so every compound with the formula C_x(H2O)_y is a carbohydrate.',3,
 'Carbohydrates are optically active polyhydroxy aldehydes or ketones, or compounds that give them on hydrolysis.\nDeoxyribose is a polyhydroxy aldehyde, so it is a carbohydrate although it does not fit C_x(H2O)_y. A is incorrect.\nAcetic acid, CH3COOH = C2(H2O)2, fits the formula but is not a carbohydrate. R is incorrect.',
 ['Both statements use the old definition from the formula. Tip: today the functional groups decide.','Deoxyribose is the sugar of DNA, so it is a carbohydrate. Tip: rhamnose, C6H12O5, is another such example.','R fails for acetic acid. Tip: test a general rule with one simple example.'],opts=O4)
b.AR('65',AM,'easy','Glycine must be taken in the diet.','Glycine is an essential amino acid.',3,
 'Essential amino acids cannot be made in the body and must come from the diet.\nGlycine can be made in the body. It is a non-essential amino acid. So both statements are incorrect.',
 ['The logic between A and R is good, but both facts are wrong for glycine. Tip: first check the facts, then the link.','The body can make glycine, so it is not necessary to take it in the diet. Tip: non-essential = made in the body.','Glycine is not in the list of essential amino acids. Tip: valine, leucine and lysine are essential.'],opts=O4)
b.AR('66',EN,'easy','A reagent can attack a substrate molecule effectively when an enzyme is present.','The active site of an enzyme holds the substrate molecule in a suitable position.',0,
 'The substrate binds to the active site of the enzyme.\nThere it is held in the right position for the attack, so the reagent attacks it effectively. R is the reason for A.',
 ['R tells exactly how the enzyme helps, so it explains A. Tip: join them with "because" and read again.','R is correct: binding at the active site is the first step of enzyme action. Tip: enzyme + substrate → enzyme-substrate complex.','A is correct: enzymes make reactions easier and faster. Tip: enzymes lower the activation energy.'])

# ---------- Long answer ----------
b.W('67',MO,'hard',5,'Some reactions and facts of D-glucose do not agree with its open-chain structure. Write them. Then explain them with the cyclic structure.',
 'Facts that the open chain cannot explain:\n1. Glucose has a CHO group in the open chain, but it does not give the Schiff test. It also does not form an addition product with NaHSO3.\n2. Glucose pentaacetate does not react with hydroxylamine. So it has no free CHO group.\n3. Glucose exists in two crystalline forms: α (m.p. 419 K) and β (m.p. 423 K).\nExplanation with the cyclic structure:\nThe OH group on C-5 adds to the CHO group and forms a six-membered ring (pyranose). This is a cyclic hemiacetal.\nFor 1: the ring has no free CHO group. Only a very small amount of the open chain is present in solution, too little for these two reactions.\nFor 2: in the pentaacetate, the OH group on C-1 is acetylated. The ring cannot open, so no CHO group forms.\nFor 3: in the ring, C-1 becomes a new chiral carbon. Its OH group can have two positions. These two forms, α and β, are called anomers.',
 ['Schiff','NaHSO3','hydroxylamine','C-5','cyclic hemiacetal / six-membered ring','C-1','anomers'],
 'The α and β forms are in equilibrium in solution through the open chain. They differ only at C-1, the anomeric carbon.',g='Long answer',aimg='c12-10-E67s')
b.W('68',MO,'medium',5,'D-Glucose was given the open-chain structure CHO–(CHOH)4–CH2OH. Write the experimental evidence for each part of this structure.',
 '1. Molecular formula: it was found to be C6H12O6.\n2. Straight chain: long heating with HI gives n-hexane. So the six carbon atoms are in a straight chain.\n3. Carbonyl group: glucose gives an oxime with hydroxylamine and a cyanohydrin with HCN. So it has a C=O group.\n4. Aldehyde group: bromine water oxidises glucose to gluconic acid, which also has six carbon atoms. So the C=O group is a CHO group at the end of the chain.\n5. Five OH groups: acetic anhydride gives glucose pentaacetate. The compound is stable, so the OH groups are on five different carbon atoms.\n6. Primary alcohol group: nitric acid oxidises both glucose and gluconic acid to saccharic acid, a dicarboxylic acid. So there is one CH2OH group at the other end.\nTogether these facts give CHO–(CHOH)4–CH2OH.',
 ['n-hexane','oxime / cyanohydrin','gluconic acid','glucose pentaacetate / pentaacetate','saccharic acid'],
 'Learn it as reagent and result: HI – chain, NH2OH and HCN – C=O, bromine water – CHO, acetic anhydride – five OH, HNO3 – CH2OH.',g='Long answer',aimg='c12-10-E33s')
b.W('69',DI,'easy',3,'Plants and animals both need carbohydrates.\n(i) Which carbohydrate do plants store?\n(ii) Which carbohydrate do animals store?\n(iii) Which carbohydrate is present in wood and in cotton fibre?\nWrite one line about the structure of each.',
 '(i) Plants store starch. It is a polymer of α-D-glucose and has two parts: amylose (unbranched) and amylopectin (branched).\n(ii) Animals store glycogen, in the liver, muscles and brain. It is a polymer of α-D-glucose, like amylopectin but more highly branched.\n(iii) Wood and cotton fibre contain cellulose. It is a straight chain polymer of β-D-glucose with C-1 to C-4 linkages.',
 ['starch','glycogen','cellulose','α-D-glucose','β-D-glucose'],
 'Storage carbohydrates have α-linkages, which our enzymes can break. Cellulose has β-linkages, so we cannot digest it.',g='Long answer')
b.W('70',PS,'medium',5,'What are the primary structure and the secondary structure of a protein? Give the differences between the α-helix and the β-pleated sheet.',
 'Primary structure: the sequence in which the amino acids are joined in a polypeptide chain. Peptide bonds join them. A change in the sequence gives a different protein.\nSecondary structure: the shape in which a long polypeptide chain exists. It comes from regular folding of the chain by hydrogen bonds between C=O and –NH– groups. The two types are the α-helix and the β-pleated sheet.\nα-Helix:\n1. The chain is twisted into a right-handed screw.\n2. The hydrogen bonds are inside the same chain (intramolecular). The –NH group of one residue is bonded to the C=O group in the adjacent turn.\nβ-Pleated sheet:\n1. The chains are stretched out almost fully and lie side by side.\n2. The hydrogen bonds are between neighbouring chains (intermolecular). The sheet looks like the folds of a curtain.',
 ['sequence','peptide bonds','hydrogen bonds','right-handed screw','intramolecular / same chain','side by side','intermolecular / neighbouring chains'],
 'Both types use N–H···O=C hydrogen bonds. The difference is where: within one chain or between chains.',g='Long answer',aimg='c12-10-E70s')
b.W('71',NA,'hard',5,'DNA is hydrolysed completely.\n(i) Name the fragments that form and give their structures.\n(ii) How are these fragments linked in a DNA molecule?\n(iii) Show with a diagram how the bases pair in the double helix.',
 '(i) Complete hydrolysis of DNA gives three kinds of fragments:\n1. A pentose sugar: 2-deoxyribose (the β-D form)\n2. Phosphoric acid, H3PO4\n3. Four nitrogen bases: adenine (A) and guanine (G), which are purines, and cytosine (C) and thymine (T), which are pyrimidines\n(ii) Base + sugar: the base is linked to the 1′ carbon of the sugar. This unit is a nucleoside.\nNucleoside + phosphate: phosphoric acid is linked to the 5′ carbon of the sugar. This unit is a nucleotide.\nNucleotides are joined by phosphodiester linkages between the 5′ and 3′ carbon atoms of the sugars. This makes a long strand.\n(iii) Two strands are wound around each other in a double helix. Hydrogen bonds between the bases hold them together.\nA pairs with T by two hydrogen bonds: A = T\nG pairs with C by three hydrogen bonds: G ≡ C',
 ['2-deoxyribose','phosphoric acid','adenine','thymine','phosphodiester linkages','hydrogen bonds','A pairs with T','G pairs with C'],
 'A purine always pairs with a pyrimidine, so the two strands are complementary: the sequence of one strand fixes the sequence of the other.',g='Long answer',aimg=['c12-10-E71s','c12-10-E71bs'])
