import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c12-10','ncert')
MO,DP,AA,PS,EN,VI,NU=range(7)
T=dict(g='intext')
P=lambda n:'c12-10-'+n

b.W('10.1',MO,'easy',2,'Cyclohexane and benzene do not dissolve in water. Glucose and sucrose also have rings, but they dissolve easily. What makes the difference?',
'''To dissolve in water, a molecule must attract water molecules strongly.
Glucose has five –OH groups and sucrose has eight –OH groups.
These polar groups form many hydrogen bonds with water, so both sugars dissolve.
Cyclohexane and benzene have only C–H and C–C bonds. They are non-polar and have no –OH group.
They cannot form hydrogen bonds with water, so they stay insoluble.''',
['–OH groups / hydroxyl groups','hydrogen bonds with water / H-bonds with water','non-polar / nonpolar / non polar'],
'The ring does not decide solubility. The polar –OH groups on it do.',aimg=P('T01s'),**T)

b.W('10.2',DP,'easy',2,'Lactose is hydrolysed completely. Name the products and write the equation.',
'''Lactose is a disaccharide. Its two units are joined by a glycosidic linkage from C-1 of galactose to C-4 of glucose.
Water breaks this linkage in the presence of a dilute acid or the enzyme lactase.
C12H22O11 + H2O → C6H12O6 + C6H12O6
lactose + water → D-galactose + D-glucose
Products: β-D-galactose and β-D-glucose, in equal amounts.''',
['galactose / D-galactose / β-D-galactose','glucose / D-glucose / α-D-glucose / β-D-glucose','C12H22O11 + H2O → C6H12O6 + C6H12O6 / glycosidic linkage'],
'Both products have the formula C6H12O6. They differ only in the position of –H and –OH at C-4.',aimg=P('T02s'),**T)

b.W('10.3',MO,'medium',2,'D-Glucose forms a pentaacetate, but this compound shows no sign of an aldehyde group. How can this be explained?',
'''A free –CHO group reacts with hydroxylamine, NH2OH, to give an oxime. Glucose pentaacetate does not react with NH2OH, so it has no free –CHO group.
Reason: glucose exists mainly as a ring. The –OH group on C-5 adds to the –CHO group and forms a cyclic hemiacetal.
C-1 then carries an –OH group in place of –CHO.
Acetic anhydride acetylates the five –OH groups of this ring, including the one on C-1.
With an acetyl group on C-1, the ring cannot open again to give –CHO.''',
['hydroxylamine / NH2OH','cyclic hemiacetal / hemiacetal','C-5','ring cannot open'],
'Glucose itself does react with NH2OH, because its ring can open. In the pentaacetate the –OH on C-1 is blocked.',aimg=P('T03s'),**T)

b.W('10.4',AA,'medium',2,'Compare an amino acid with the halo acid that has the same carbon chain. The amino acid usually melts at a higher temperature and is more soluble in water. Give the reason.',
'''An amino acid has an acidic –COOH group and a basic –NH2 group in the same molecule.
–COOH gives H^+ to –NH2, and a dipolar ion called a zwitter ion forms: H3N^+–CHR–COO^-.
Melting point: strong electrostatic forces act between these ions, as in a salt. Much energy is needed to separate them.
Solubility: water molecules are attracted strongly to the + and – charges, so the amino acid dissolves easily.
A halo acid such as Cl–CHR–COOH has no basic group, so it does not form a zwitter ion. Its molecules are held only by weaker forces such as hydrogen bonds and dipole forces.
So it melts at a lower temperature and is less soluble.''',
['zwitter ion / dipolar ion','electrostatic forces / ionic forces','halo acid has no basic group / no zwitter ion / does not form a zwitter ion'],
'Think of an amino acid as an internal salt. This explains its salt-like properties.',aimg=P('T04s'),**T)

b.W('10.5',PS,'easy',2,'A raw egg contains a lot of liquid water. When the egg is boiled it becomes solid and no liquid is seen. Where has the water gone?',
'''Egg white is a solution of globular proteins, mainly albumin, in water.
On heating, the proteins are denatured. Their coiled chains open out and then join together. This is called coagulation.
The coagulated protein forms a solid network.
The water is trapped (absorbed) inside this network and is held there by hydrogen bonds.
So the water is still in the egg, but it cannot flow.''',
['denatured / denaturation','coagulation / coagulated','trapped / absorbed','hydrogen bonds'],
'The water does not take part in a reaction, and almost none escapes through the shell.',**T)

b.W('10.6',VI,'easy',1,'The body cannot keep a store of vitamin C. Why?',
'''Vitamin C (ascorbic acid) is soluble in water and not in fat.
Any extra vitamin C dissolves in the body fluids and is quickly passed out in urine.
So it cannot be stored, and it must be taken regularly in food.''',
['soluble in water / water soluble','urine'],
'Fat-soluble vitamins (A, D, E and K) behave differently: they are stored in the liver and in fat tissue.',**T)

b.W('10.7',NU,'easy',2,'A nucleotide from DNA has thymine as its base. Name the products when this nucleotide is hydrolysed completely.',
'''A nucleotide has three parts: a base, a pentose sugar and a phosphate group.
Hydrolysis breaks the bonds between these parts. In DNA the sugar is 2-deoxyribose.
Products:
1. Thymine (the base)
2. 2-Deoxy-D-ribose (the sugar)
3. Phosphoric acid, H3PO4''',
['Thymine','2-Deoxy-D-ribose / deoxyribose / 2-deoxyribose','Phosphoric acid / H3PO4'],
'If the nucleotide came from RNA, the sugar would be D-ribose, and uracil would be found in place of thymine.',aimg=P('T07s'),**T)

b.W('10.8',NU,'medium',2,'All the RNA in a sample is hydrolysed, and the amount of each base is measured. No simple relation is found between these amounts. What does this tell us about the structure of RNA?',
'''In double-stranded DNA each base has a fixed partner: A pairs with T, and G pairs with C.
So hydrolysis of DNA always gives A = T and G = C in amount.
If RNA also had two complementary strands, we would find A = U and G = C.
No such relation is found, so the bases of RNA are not all paired.
This shows that RNA is single-stranded.''',
['A pairs with T','A = U','single-stranded / single strand / single stranded'],
'An RNA strand can fold back on itself and pair in some parts, but the whole molecule is not paired.',**T)

b.W('10.1',MO,'easy',2,'Define a monosaccharide. How are monosaccharides named, and what are some examples?',
'''A monosaccharide is a carbohydrate that cannot be hydrolysed into a simpler polyhydroxy aldehyde or ketone. It is a single sugar unit.
Names:
With an aldehyde group it is an aldose. With a keto group it is a ketose.
The number of carbon atoms is added to the name: triose (3), tetrose (4), pentose (5), hexose (6), heptose (7).
Examples:
Glucose: aldohexose
Fructose: ketohexose
Ribose: aldopentose''',
['cannot be hydrolysed','aldose','ketose','Glucose','Fructose / Ribose'],
'About 20 monosaccharides are found in nature. All of them are reducing sugars.',aimg=P('N01s'))

b.W('10.2',DP,'easy',2,'Which carbohydrates are called reducing sugars? Give examples of sugars that are reducing and of one that is not.',
'''A reducing sugar is a carbohydrate that reduces Tollens' reagent and Fehling's solution.
With Tollens' reagent it gives a silver mirror. With Fehling's solution it gives a red precipitate of Cu2O.
Its aldehyde or ketone carbon is free. This means that the carbon is not locked in a glycosidic linkage, so the ring can open.
Reducing: all monosaccharides (glucose, fructose), and also maltose and lactose.
Non-reducing: sucrose. Here C-1 of glucose and C-2 of fructose are both used in the linkage.''',
["Tollens' reagent",'Fehling\'s solution','carbon is free / ring can open','maltose / lactose','sucrose'],
'Fructose is a ketose, but it also reduces these reagents, because in the alkaline reagent it changes into glucose and mannose.',aimg=P('N02s'))

b.W('10.3',DP,'easy',2,'State two important jobs that carbohydrates do in plants. Give an example for each.',
'''1. Storage of food: plants store glucose in the form of starch, for example in cereals, roots and tubers. It is broken down to glucose when energy is needed.
2. Structural material: cellulose is the main part of the cell walls of plants and gives them strength. Wood and cotton fibre contain a lot of cellulose.''',
['Storage','starch','Structural material / structure','cellulose','cell walls'],
'Starch and cellulose are both polymers of glucose. Starch has α-glucose units and cellulose has β-glucose units.')

b.W('10.4',MO,'easy',2,'Sort these sugars into two groups, monosaccharides and disaccharides:\nmaltose, ribose, lactose, 2-deoxyribose, fructose, galactose',
'''A monosaccharide has one sugar unit. A disaccharide gives two units on hydrolysis.
Monosaccharides: ribose, 2-deoxyribose, galactose, fructose
Disaccharides: maltose (glucose + glucose), lactose (galactose + glucose)''',
['Monosaccharides: ribose, 2-deoxyribose, galactose, fructose','Disaccharides: maltose','lactose'],
'Ribose and 2-deoxyribose are pentoses. Galactose and fructose are hexoses.',aimg=P('N04s'))

b.W('10.5',DP,'easy',2,'What is a glycosidic linkage? Explain with an example.',
'''It is the linkage that joins two monosaccharide units through an oxygen atom (C–O–C).
It forms when two units combine and one molecule of water is lost.
Example: maltose. C-1 of one α-D-glucose unit is joined through O to C-4 of another α-D-glucose unit.
C6H12O6 + C6H12O6 → C12H22O11 + H2O''',
['oxygen atom','two monosaccharide units','water is lost / molecule of water','maltose / C-1'],
'Dilute acids and enzymes break this linkage by adding water again. This is how di- and polysaccharides are hydrolysed.',aimg=P('N05s'))

b.W('10.6',DP,'medium',3,'What is glycogen? In what ways does it differ from starch?',
'''Glycogen is a polysaccharide made of α-D-glucose units. Animals store carbohydrate in this form, so it is also called animal starch.
It is found in the liver, muscles and brain. Enzymes break it down to glucose when the body needs glucose.
Differences:
1. Place: glycogen is the food store of animals (also found in yeast and fungi). Starch is the food store of plants.
2. Parts: starch is a mixture of amylose (15–20%, unbranched) and amylopectin (80–85%, branched). Glycogen is only one kind of polymer, and it is branched.
3. Branching: glycogen is built like amylopectin, but it is more highly branched.''',
['animal starch / polymer of glucose','liver','plants','amylose','amylopectin','highly branched / more branched'],
'In both, the main chain has C-1 to C-4 linkages and the branches start with C-1 to C-6 linkages.',aimg=P('N06s'))

b.W('10.7',DP,'easy',2,'Which monosaccharides are obtained when these sugars are hydrolysed?\n(i) sucrose\n(ii) lactose',
'''(i) Sucrose → α-D-glucose + β-D-fructose
C12H22O11 + H2O → C6H12O6 + C6H12O6
(ii) Lactose → β-D-galactose + β-D-glucose
C12H22O11 + H2O → C6H12O6 + C6H12O6
In each case the two products form in equal amounts.''',
['glucose / D-glucose / α-D-glucose / β-D-glucose','fructose / D-fructose / β-D-fructose','galactose / D-galactose / β-D-galactose'],
'The product mixture from sucrose is called invert sugar. The sign of optical rotation changes from + to –, because fructose (–92.4°) is stronger than glucose (+52.5°).',aimg=P('N07s'))

b.W('10.8',DP,'medium',2,'Starch and cellulose are both polymers of glucose. What is the main difference in their structures?',
'''The difference is in the kind of glucose unit and so in the glycosidic linkage.
Starch: made of α-D-glucose units.
Amylose, one part of starch, is a long unbranched chain with α-linkages from C-1 to C-4.
Amylopectin, the other part, also has branches joined by C-1 to C-6 linkages.
Cellulose: made only of β-D-glucose units.
They are joined by β-linkages from C-1 to C-4. The chain is straight and has no branches.''',
['α-D-glucose / alpha-D-glucose / α-glucose / alpha glucose','β-D-glucose / beta-D-glucose / β-glucose / beta glucose','C-1 to C-4','branches / unbranched'],
'Human enzymes can break α-linkages but not β-linkages. So we can digest starch but not cellulose.',aimg=P('N08s'))

b.W('10.9',MO,'medium',3,'Write what is formed when D-glucose reacts with each reagent. Also say what each reaction shows about the structure of glucose.\n(i) HI, on heating for a long time\n(ii) bromine water\n(iii) nitric acid',
'''(i) HI: n-hexane is formed.
HOCH2–(CHOH)4–CHO → CH3–CH2–CH2–CH2–CH2–CH3
It shows that all six carbon atoms are in one straight chain.
(ii) Bromine water: this is a mild oxidising agent. It oxidises only –CHO to –COOH and gives gluconic acid.
HOCH2–(CHOH)4–CHO → HOCH2–(CHOH)4–COOH
It shows that the carbonyl group is an aldehyde group.
(iii) HNO3: this is a stronger oxidising agent. It oxidises both –CHO and the end –CH2OH to –COOH and gives saccharic acid, a dicarboxylic acid.
HOCH2–(CHOH)4–CHO → HOOC–(CHOH)4–COOH
It shows that glucose has a primary alcohol group, –CH2OH.''',
['n-hexane / hexane','straight chain','gluconic acid','aldehyde group','saccharic acid','primary alcohol group / –CH2OH'],
'Compare the acids: gluconic acid has one –COOH group, but saccharic acid has two.',aimg=P('N09s'))

b.W('10.10',MO,'medium',3,'The open chain structure of D-glucose has a free –CHO group. List the reactions and facts that this structure fails to explain.',
'''1. Glucose does not give Schiff's test, though most aldehydes do.
2. Glucose does not form an addition product with sodium hydrogensulphite, NaHSO3.
3. Glucose pentaacetate does not react with hydroxylamine, NH2OH. So it has no free –CHO group.
4. Glucose exists in two crystalline forms:
α-form: melting point 419 K, crystallised from a concentrated solution at 303 K
β-form: melting point 423 K, crystallised from a hot saturated solution at 371 K
The ring structure explains these facts. The –OH on C-5 adds to –CHO and gives a six-membered cyclic hemiacetal. C-1 can then have two arrangements, α and β.''',
["Schiff's test",'NaHSO3 / sodium hydrogensulphite','hydroxylamine / NH2OH','α-form / two crystalline forms','cyclic hemiacetal / ring structure'],
'The α- and β-forms are called anomers. They differ only in the arrangement at C-1, the anomeric carbon.',aimg=P('N10s'))

b.W('10.11',AA,'easy',2,'Amino acids can be essential or non-essential. Explain the two terms and name two amino acids of each type.',
'''Essential amino acids: the body cannot make them, so they must come from food.
Examples: valine, lysine (also leucine, isoleucine, phenylalanine)
Non-essential amino acids: the body can make them.
Examples: alanine, serine (also glycine, glutamic acid)''',
['body cannot make them / cannot be synthesised','food / diet','valine / lysine / leucine / isoleucine / phenylalanine','alanine / serine / glycine / glutamic acid'],
'"Non-essential" does not mean "not needed". The body needs these amino acids too, but it can make them itself.',aimg=P('N11s'))

b.W('10.12',PS,'medium',3,'Explain these terms used for proteins:\n(i) peptide linkage\n(ii) primary structure\n(iii) denaturation',
'''(i) Peptide linkage: the –CO–NH– bond that joins two amino acids. The –COOH group of one amino acid reacts with the –NH2 group of the next, and a water molecule is lost. It is an amide bond.
H2N–CH2–COOH + H2N–CH(CH3)–COOH → H2N–CH2–CO–NH–CH(CH3)–COOH + H2O
glycine + alanine → glycylalanine + water
(ii) Primary structure: the order (sequence) in which the amino acids are linked in the polypeptide chain. If this order changes, a different protein is formed.
(iii) Denaturation: the loss of biological activity of a native protein when temperature or pH changes. Hydrogen bonds break, globules unfold and helices uncoil. The secondary and tertiary structures are destroyed, but the primary structure does not change.
Example: egg white becomes solid on boiling.''',
['–CO–NH– / amide bond','water molecule is lost','sequence / order','loss of biological activity','temperature or pH','primary structure does not change'],
'Heating or a change of pH does not normally break peptide bonds. Breaking them needs hydrolysis.',aimg=P('N12s'))

b.W('10.13',PS,'easy',2,'Name the two common secondary structures of proteins and describe each one.',
'''1. α-Helix: the polypeptide chain twists into a right-handed screw. The –NH– group of each amino acid forms a hydrogen bond with the C=O group of the next turn of the helix.
2. β-Pleated sheet: the chains are stretched out almost fully and lie side by side. Hydrogen bonds between neighbouring chains hold them together. The sheet looks like folded cloth.''',
['α-Helix / alpha helix','β-Pleated sheet / beta pleated sheet','hydrogen bond','right-handed screw','side by side'],
'Both come from regular folding of the chain backbone, held by hydrogen bonds between C=O and –NH–.',aimg=P('N13s'))

b.W('10.14',PS,'easy',1,'Which kind of bond keeps the α-helix of a protein stable? Between which groups does it form?',
'''Hydrogen bonds keep the α-helix stable.
They are intramolecular: they form inside the same chain.
The –NH– group of an amino acid residue in one turn is bonded to the C=O group in the adjacent turn of the helix.''',
['Hydrogen bonds','–NH–','C=O','adjacent turn / same chain'],
'In the α-helix the hydrogen bonds are within one chain. In the β-pleated sheet they are between neighbouring chains.',aimg=P('N14s'))

b.W('10.15',PS,'easy',3,'How do fibrous proteins differ from globular proteins? Give examples of both.',
'''Shape: in fibrous proteins the polypeptide chains lie parallel and form long threads. In globular proteins the chains coil into a ball (spherical shape).
Forces: the parallel chains of fibrous proteins are held together by hydrogen bonds and disulphide bonds. In globular proteins such forces, with van der Waals and electrostatic forces, keep the chain folded.
Solubility: fibrous proteins are generally insoluble in water. Globular proteins are usually soluble.
Examples of fibrous proteins: keratin (hair, wool), myosin (muscles)
Examples of globular proteins: insulin, albumins''',
['parallel','coil / spherical','insoluble in water','soluble','keratin / myosin','insulin / albumins'],
'Shape fits the job: fibrous proteins mostly give strength and structure. Globular proteins, such as enzymes and hormones, move in solution.',aimg=P('N15s'))

b.W('10.16',AA,'medium',3,'An amino acid reacts with acids and also with bases. Explain this amphoteric behaviour with equations.',
'''In water, the –COOH group gives H^+ to the –NH2 group of the same molecule. A zwitter ion forms:
H2N–CHR–COOH ⇌ H3N^+–CHR–COO^-
With an acid, the –COO^- group accepts H^+. The zwitter ion acts as a base:
H3N^+–CHR–COO^- + H^+ → H3N^+–CHR–COOH
With a base, the –NH3^+ group gives H^+. The zwitter ion acts as an acid:
H3N^+–CHR–COO^- + OH^- → H2N–CHR–COO^- + H2O
It can react in both ways, so it is amphoteric.''',
['zwitter ion','–COO^- group accepts H^+','–NH3^+ group gives H^+','acid','base'],
'In the zwitter ion the acidic group is –NH3^+ and the basic group is –COO^-. Do not write –COOH and –NH2 for these roles.',aimg=P('N16s'))

b.W('10.17',EN,'easy',2,'What are enzymes? Write their main features and give one example.',
'''Enzymes are biological catalysts (biocatalysts). They speed up the reactions in living cells under mild conditions.
Almost all enzymes are globular proteins.
Specific action: an enzyme works on a particular substrate and a particular reaction.
Small quantity: only a little enzyme is needed.
How they work: they lower the activation energy of the reaction.
Example: maltase changes maltose into glucose.
C12H22O11 + H2O → 2C6H12O6''',
['biocatalysts / biological catalysts','globular proteins','Specific','activation energy','maltase'],
'The name usually comes from the substrate or the type of reaction, with the ending -ase: maltase, sucrase, oxidoreductase.')

b.W('10.18',PS,'easy',2,'What happens to the primary, secondary and tertiary structures of a protein when it is denatured?',
'''Heat or a change in pH disturbs the hydrogen bonds and other weak forces in the protein.
Tertiary structure: destroyed. Globules unfold.
Secondary structure: destroyed. Helices uncoil.
Primary structure: remains intact, because the peptide bonds are not broken. The order of amino acids is the same.
As a result the protein loses its biological activity.
Examples: boiling of egg white, curdling of milk''',
['hydrogen bonds','Tertiary structure: destroyed','Secondary structure: destroyed','Primary structure: remains intact','biological activity'],
'The activity of a protein depends on its folded shape. The right order of amino acids alone is not enough.',aimg=P('N18s'))

b.W('10.19',VI,'easy',2,'On what basis are vitamins classified? Give the classes with their members. Which vitamin helps blood to clot?',
'''Vitamins are classified by their solubility in water or in fat.
1. Fat soluble: vitamins A, D, E and K. They are stored in the liver and in adipose (fat) tissue.
2. Water soluble: B group vitamins and vitamin C. They are passed out in urine and must be taken regularly. Vitamin B12 is an exception, because it can be stored.
Vitamin K is needed for the coagulation (clotting) of blood.''',
['solubility','Fat soluble: vitamins A, D, E and K','Water soluble: B group vitamins and vitamin C','Vitamin K'],
'Without enough vitamin K, blood takes a longer time to clot.')

b.W('10.20',VI,'easy',3,'Our body needs vitamin A and vitamin C. For each one, state why it is needed and name some good food sources.',
'''Vitamin A
Need: it keeps the eyes healthy. Its deficiency causes night blindness and xerophthalmia (hardening of the cornea of the eye).
Sources: fish liver oil, carrots, butter, milk
Vitamin C (ascorbic acid)
Need: it keeps the gums healthy. Its deficiency causes scurvy (bleeding gums).
Sources: citrus fruits, amla, green leafy vegetables''',
['night blindness / xerophthalmia','carrots / fish liver oil / butter / milk','scurvy / bleeding gums','citrus fruits / amla / green leafy vegetables'],
'Vitamin C must be eaten regularly, because the body cannot store it. Extra vitamin A is stored in the liver, and too much of it is harmful.')

b.W('10.21',NU,'easy',2,'What are nucleic acids? State two important functions of these biomolecules.',
'''Nucleic acids are long chain polymers of nucleotides (polynucleotides). Each nucleotide has a nitrogen base, a pentose sugar and a phosphate group.
The two main types are DNA (deoxyribonucleic acid) and RNA (ribonucleic acid).
Functions:
1. Heredity: DNA stores genetic information. It makes copies of itself (replication), so the information passes from parents to children.
2. Protein synthesis: RNA molecules make the proteins of the cell. The message for each protein is present in DNA.''',
['polymers of nucleotides / polynucleotides','DNA','RNA','Heredity / genetic information','Protein synthesis'],
'In the chain, sugar and phosphate units alternate, and one base is attached to each sugar.',aimg=P('N21s'))

b.W('10.22',NU,'easy',2,'How is a nucleotide different from a nucleoside?',
'''Nucleoside: a base joined to C-1′ of a pentose sugar.
Nucleoside = base + sugar
Nucleotide: a nucleoside with a phosphate group joined to C-5′ of its sugar.
Nucleotide = base + sugar + phosphate
Example: adenine + ribose gives adenosine, a nucleoside. Adenosine with a phosphate group is adenylic acid (AMP), a nucleotide.
Nucleotides, and not nucleosides, are the repeating units of DNA and RNA.''',
['Nucleoside = base + sugar','Nucleotide = base + sugar + phosphate','C-1′','C-5′'],
'Memory aid: nucleoTide has Three parts.',aimg=P('N22s'))

b.W('10.23',NU,'medium',2,'In DNA the two strands are complementary to each other, but they are not identical. Explain this statement.',
'''The two strands of the double helix are held together by hydrogen bonds between their bases.
Only specific pairs form:
Adenine (A) pairs with thymine (T) by two hydrogen bonds.
Guanine (G) pairs with cytosine (C) by three hydrogen bonds.
So the order of bases in one strand fixes the order in the other. This makes them complementary.
Example:
Strand 1: A T G C C A
Strand 2: T A C G G T
The two orders are different, so the strands are not identical.''',
['hydrogen bonds','Adenine (A) pairs with thymine (T)','Guanine (G) pairs with cytosine (C)','order of bases'],
'This pairing also explains the equal amounts in DNA: A = T and G = C.',aimg=P('N23s'))

b.W('10.24',NU,'medium',5,'Compare DNA and RNA. Give the main differences in (i) structure and (ii) function.',
'''(i) Structure
1. Sugar: DNA has β-D-2-deoxyribose. RNA has β-D-ribose.
2. Bases: both have adenine, guanine and cytosine. The fourth base is thymine in DNA and uracil in RNA.
3. Strands: DNA is a double strand helix. RNA is a single strand, which sometimes folds back on itself.
(ii) Function
1. DNA is the chemical basis of heredity. It stores genetic information and passes it to the next generation. RNA carries out protein synthesis in the cell.
2. DNA can replicate (make identical copies of itself). RNA usually does not replicate.
3. DNA holds the coded message for proteins. RNA uses this message to build the proteins.''',
['2-deoxyribose / deoxyribose / 2-deoxy-D-ribose / β-D-2-deoxyribose','ribose / D-ribose / β-D-ribose','thymine in DNA and uracil in RNA','double strand','single strand','heredity / genetic information','protein synthesis'],
'The names tell you the sugar: deoxyribo means that the O atom at C-2′ is missing. In some viruses, RNA is the genetic material and does replicate.',aimg=P('N24s'))

b.W('10.25',NU,'easy',2,'Name the three types of RNA present in a cell and state the job of each.',
'''1. Messenger RNA (m-RNA): carries the message for a protein from DNA to the ribosomes.
2. Ribosomal RNA (r-RNA): is a part of the ribosomes, where proteins are made.
3. Transfer RNA (t-RNA): brings the amino acids to the ribosomes in the right order.''',
['Messenger RNA / m-RNA','Ribosomal RNA / r-RNA','Transfer RNA / t-RNA','ribosomes / amino acids'],
'All three types work together to make proteins.')
