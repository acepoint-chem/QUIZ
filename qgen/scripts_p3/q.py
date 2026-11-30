import json
T="3.3 How do metals and non-metals react?"
Q=[]
def add(level,pattern,q,options,answer,explain,mistakes,time=None):
    d={"level":level,"topic":T,"pattern":pattern,"q":q,"options":options,"answer":answer,"explain":explain,"mistakes":{str(k):v for k,v in mistakes.items()}}
    if time: d["time"]=time
    Q.append(d)

# ---------------- EASY ----------------
add("easy","noble gas configuration / octet as reason for reactivity",
"Neon and argon hardly react with any element. What is the main reason?",
["Their atoms are too heavy to react","Their outermost shell is completely filled","They are gases at room temperature","They have only one electron in the outermost shell"],1,
"Noble gases have a completely filled outermost shell (an octet; 2 for helium). This stable arrangement gives them little tendency to lose, gain or share electrons, so they hardly react.",
{0:"Mass has nothing to do with reactivity; argon is lighter than many reactive metals. Tip: think of the outer shell, not the mass.",2:"Many gases such as chlorine and oxygen are very reactive, so being a gas is not the reason. Tip: link stability to a filled outer shell.",3:"One outer electron is the case of sodium and potassium, which are very reactive. Tip: noble gases have 8 (helium 2) outer electrons."})

add("easy","metals lose electrons to form cations",
"When a metal atom takes part in forming an ionic compound, it usually",
["gains electrons and becomes a negative ion","shares electrons with a non-metal atom","loses electrons and becomes a positive ion","loses protons and becomes a negative ion"],2,
"Metal atoms have 1 to 3 electrons in the outermost shell. They lose these electrons to get a noble gas configuration and become positive ions (cations), e.g. Na → Na⁺ + e⁻.",
{0:"Gaining electrons is what non-metals such as Cl and O do. Tip: Metals Lose, Non-metals Gain.",1:"Sharing of electrons gives covalent compounds, not ionic ones. Tip: ionic = transfer of electrons.",3:"Protons stay in the nucleus during chemical reactions; only electrons are transferred. Tip: losing negative electrons leaves the atom positive."})

add("easy","non-metals gain electrons to form anions",
"A chlorine atom (2,8,7) completes its octet in the reaction with sodium by",
["losing seven electrons","gaining one electron","losing one electron","gaining seven electrons"],1,
"Chlorine needs only one more electron to reach 2,8,8 (argon configuration). It gains one electron from sodium and becomes the chloride ion, Cl + e⁻ → Cl⁻.",
{0:"Losing seven electrons needs far too much energy; gaining one is much easier. Tip: choose the shorter path to the octet.",2:"Losing one electron would leave 2,8,6, further from an octet. Tip: non-metals gain electrons.",3:"Gaining seven would give 2,8,14, which is not a stable octet. Tip: count how many are needed to make 8."})

add("easy","names and charges of common ions (chloride vs chlorine, oxide, sodium cation)",
"Which pair correctly gives the name of the ion and its charge?",
["Oxygen ion, O⁺","Chlorine ion, Cl²⁻","Oxide ion, O²⁻","Magnesium ion, Mg⁺"],2,
"Oxygen (2,6) gains two electrons to form the oxide ion, O²⁻. Negative ions of non-metals take the ending ‘-ide’: chloride (Cl⁻), oxide (O²⁻).",
{0:"Oxygen gains electrons, so its ion is negative, and the ion is called oxide. Tip: anions of non-metals end in ‘-ide’.",1:"Chlorine gains only one electron, so the chloride ion is Cl⁻, and the name is chloride, not chlorine. Tip: charge = electrons gained.",3:"Mg (2,8,2) loses two electrons, so the ion is Mg²⁺. Tip: charge equals the number of outer electrons lost."})

add("easy","ionic = electrovalent compound, formed by electron transfer",
"Compounds formed by the transfer of electrons from a metal to a non-metal are called",
["covalent compounds","electrovalent compounds","alloys","amalgams"],1,
"When electrons are transferred from a metal to a non-metal, oppositely charged ions are formed and held by electrostatic attraction. Such compounds are called ionic or electrovalent compounds.",
{0:"Covalent compounds form by sharing of electrons, mostly between non-metals. Tip: transfer → ionic/electrovalent.",2:"An alloy is a homogeneous mixture of metals (or a metal and a non-metal), not a compound formed by electron transfer. Tip: alloys are mixtures.",3:"An amalgam is an alloy in which one metal is mercury. Tip: amalgams belong to the corrosion and alloys part."})

add("easy","physical nature: hard, brittle solids",
"A crystal of common salt breaks into small pieces when hit with a hammer. This shows that ionic solids are",
["brittle","malleable","ductile","sonorous"],0,
"Ionic compounds are hard solids, but they are brittle: they break into pieces when pressure is applied, instead of spreading into sheets.",
{1:"Malleable substances flatten into sheets on beating, like metals. Tip: salt breaks; it does not flatten.",2:"Ductility means being drawn into wires, a property of metals. Tip: ionic solids cannot be drawn into wires.",3:"Sonorous means giving a ringing sound when struck, a metal property. Tip: ‘breaks into pieces’ = brittle."})

add("easy","high m.p./b.p. due to strong electrostatic attraction",
"Ionic compounds such as NaCl have high melting points because",
["they contain shared pairs of electrons","a large amount of energy is needed to overcome the strong attraction between ions","their ions are very light","they react with air on heating"],1,
"In an ionic solid, oppositely charged ions are held by strong electrostatic forces. A lot of energy is needed to overcome these forces, so melting and boiling points are high.",
{0:"Shared electron pairs are found in covalent compounds, which generally have low melting points. Tip: ionic = attraction between ions.",2:"The mass of ions does not decide melting point here. Tip: think of the strength of the force holding the ions.",3:"Melting is a physical change and does not need reaction with air. Tip: high m.p. = strong inter-ionic attraction."})

add("easy","soluble in water, insoluble in kerosene/petrol",
"Some salt falls into a bottle of kerosene in a kitchen. What will be seen?",
["The salt dissolves completely","The salt does not dissolve","The salt catches fire","The salt melts"],1,
"Ionic compounds are generally soluble in water but insoluble in solvents like kerosene and petrol. So common salt stays undissolved in kerosene.",
{0:"Salt dissolves in water, not in kerosene. Tip: ionic compounds are insoluble in kerosene and petrol.",2:"Salt is not combustible; kerosene catches fire only when lit. Tip: NaCl is already a very stable compound.",3:"NaCl melts only at a very high temperature (1074 K), not at room temperature. Tip: no heating means no melting."})

add("easy","conduct in molten state and solution, not as solid",
"In which form does sodium chloride NOT conduct electricity?",
["Molten sodium chloride","Solution of sodium chloride in water","Dry solid sodium chloride","Sea water containing sodium chloride"],2,
"In solid NaCl the ions are held in fixed positions and cannot move, so it does not conduct. In the molten state or in water the ions are free to move and carry current.",
{0:"In the molten state the ions are free to move, so it conducts. Tip: heat frees the ions.",1:"In solution the ions separate and move freely, so it conducts. Tip: water frees the ions.",3:"Sea water is a salt solution with moving ions, so it conducts. Tip: solid is the only form that does not conduct."})

add("easy","ionic vs covalent (HCl, CCl₄, glucose) basic contrast",
"Which of these is an ionic compound?",
["CCl₄","HCl gas","Glucose","CaCl₂"],3,
"CaCl₂ is formed when calcium (a metal) transfers electrons to chlorine (a non-metal), so it is ionic. CCl₄, HCl and glucose contain only non-metals and are not ionic.",
{0:"CCl₄ has only non-metals (C and Cl), so it is not ionic even though it has chlorine. Tip: ionic needs a metal and a non-metal.",1:"HCl contains two non-metals; it is not ionic even though it forms an acid in water. Tip: check for a metal.",2:"Glucose is made of C, H and O only, all non-metals. Tip: no metal → not ionic."})

add("easy","electronic configuration of a simple ion equals a noble gas",
"The electronic configuration of the sodium ion, Na⁺, is the same as that of",
["neon","argon","sodium atom","magnesium atom"],0,
"Sodium (2,8,1) loses its one outer electron: Na (2,8,1) → Na⁺ (2,8) + e⁻. The configuration 2,8 is that of neon.",
{1:"Argon is 2,8,8, which is the configuration of Cl⁻, not Na⁺. Tip: write Na⁺ as 2,8.",2:"The atom is 2,8,1; the ion has lost one electron. Tip: atom and ion of the same element never have the same configuration.",3:"Magnesium atom is 2,8,2. Tip: remove the outer electron of Na and compare with a noble gas."})

add("easy","metals lose electrons to form cations",
"Which of these changes shows the formation of a cation?",
["Cl + e⁻ → Cl⁻","O + 2e⁻ → O²⁻","Mg → Mg²⁺ + 2e⁻","N + 3e⁻ → N³⁻"],2,
"A cation is a positive ion formed when an atom loses electrons. Mg → Mg²⁺ + 2e⁻ shows magnesium losing two electrons to become a cation.",
{0:"Chlorine gains an electron, forming an anion. Tip: electrons on the left = gained = anion.",1:"Oxygen gains two electrons, forming the oxide anion. Tip: cations are positive.",3:"Nitrogen gains three electrons, forming the nitride anion. Tip: look for electrons released on the right side."})

add("easy","conduct in molten state and solution, not as solid",
"Why does a solution of an ionic compound in water conduct electricity?",
["It contains free electrons like a metal","Its ions are free to move in the solution","Water itself is an excellent conductor","Its molecules share electrons"],1,
"When an ionic compound dissolves, its ions separate and move freely in water. These moving ions carry charge, so the solution conducts electricity.",
{0:"Free electrons carry current in metals, not in salt solutions. Tip: in solutions, ions carry the current.",2:"Pure (distilled) water conducts very poorly. Tip: it is the dissolved ions that conduct.",3:"Sharing of electrons describes covalent compounds, which usually do not conduct. Tip: ionic compounds have ions, not shared pairs."})

add("easy","names and charges of common ions (chloride vs chlorine, oxide, sodium cation)",
"Potassium chloride is made up of which ions?",
["K⁻ and Cl⁺","K⁺ and Cl⁻","K²⁺ and Cl²⁻","K⁺ and Cl₂⁻"],1,
"Potassium (2,8,8,1) loses one electron to form K⁺. Chlorine (2,8,7) gains one electron to form Cl⁻. So KCl contains K⁺ and Cl⁻ ions.",
{0:"The charges are reversed; the metal forms the positive ion. Tip: metal → cation, non-metal → anion.",2:"Each atom transfers only one electron here. Tip: K has one outer electron to give.",3:"The chloride ion is a single atom with one negative charge, Cl⁻, not Cl₂⁻. Tip: Cl₂ is the chlorine molecule, not an ion."})

# ---------------- MEDIUM ----------------
add("medium","number of electrons lost/gained from configuration",
"An element X has the electronic configuration 2,8,3. To attain a noble gas configuration, an atom of X will",
["gain 5 electrons","lose 3 electrons","gain 3 electrons","lose 5 electrons"],1,
"X (2,8,3) is aluminium, a metal. Losing 3 electrons gives 2,8 (neon configuration), which is far easier than gaining 5, so X forms X³⁺.",
{0:"Gaining 5 electrons to reach 2,8,8 needs too much energy. Tip: atoms with 1–3 outer electrons lose them.",2:"Gaining 3 would give 2,8,6, which is not an octet. Tip: count what is needed to reach a noble gas.",3:"X has only 3 outer electrons, so it cannot lose 5 to reach a noble gas. Tip: lose what is in the outermost shell."})

add("medium","electron count in transfers (Mg to two Cl, two Na to one O, K to O)",
"In the formation of magnesium chloride, which statement correctly describes the electron transfer?",
["One Mg atom gives two electrons to one Cl atom","One Mg atom gives one electron to each of two Cl atoms","Two Mg atoms each give one electron to one Cl atom","One Cl atom gives one electron to each of two Mg atoms"],1,
"Mg (2,8,2) has two electrons to lose, and each Cl (2,8,7) needs only one. So one Mg gives one electron to each of two Cl atoms, forming Mg²⁺ and 2Cl⁻ (MgCl₂).",
{0:"A Cl atom needs only one electron; taking two would give Cl²⁻, which does not form. Tip: each Cl accepts exactly one electron.",2:"Each Mg must lose both electrons to get 2,8; also this would give Mg₂Cl. Tip: Mg always loses 2.",3:"Chlorine is the non-metal; it gains electrons, it does not give them. Tip: electrons move from metal to non-metal."})

add("medium","formula from valency (Mg₃N₂, Li₂O, AlCl₃, K₂O, CaCl₂, CaF₂, Al₂O₃)",
"Magnesium forms Mg²⁺ ions and nitrogen forms nitride ions, N³⁻. The formula of magnesium nitride is",
["MgN","Mg₂N₃","Mg₃N₂","MgN₂"],2,
"Total positive and negative charges must be equal. 3 Mg²⁺ give +6 and 2 N³⁻ give −6, so the formula is Mg₃N₂ (cross the valencies 2 and 3).",
{0:"MgN would have charges +2 and −3, which do not balance. Tip: total charge of an ionic compound is zero.",1:"Mg₂N₃ gives +4 and −9; the valencies have been put on the wrong symbols. Tip: Mg's valency goes as N's subscript and vice versa.",3:"MgN₂ gives +2 and −6. Tip: find the LCM of 2 and 3, which is 6."},time=60)

add("medium","formula from valency (Mg₃N₂, Li₂O, AlCl₃, K₂O, CaCl₂, CaF₂, Al₂O₃)",
"Lithium (2,1) reacts with oxygen (2,6). What is the formula of the compound and how many electrons does each lithium atom give?",
["LiO; each Li gives 2 electrons","Li₂O; each Li gives 1 electron","LiO₂; each Li gives 1 electron","Li₂O; each Li gives 2 electrons"],1,
"Li (2,1) loses one electron to become Li⁺ (2). O (2,6) needs two electrons to become O²⁻ (2,8). So two Li atoms each give one electron to one O atom: Li₂O.",
{0:"Li has only one outer electron, so it cannot give 2. Tip: Li forms Li⁺.",2:"LiO₂ gives +1 and −4, which does not balance. Tip: O²⁻ needs two Li⁺.",3:"The formula is right but Li has only one electron to give. Tip: count the outer-shell electrons of Li."},time=60)

add("medium","ions and their configurations; isoelectronic ions",
"Which set of ions all have the configuration 2,8?",
["Na⁺, Mg²⁺, O²⁻","K⁺, Ca²⁺, Cl⁻","Na⁺, K⁺, Cl⁻","Li⁺, Na⁺, F⁻"],0,
"Na⁺ (11 − 1 = 10 electrons), Mg²⁺ (12 − 2 = 10) and O²⁻ (8 + 2 = 10) all have 10 electrons, arranged as 2,8 (neon configuration).",
{1:"K⁺, Ca²⁺ and Cl⁻ all have 18 electrons, i.e. 2,8,8 (argon). Tip: count electrons after loss or gain.",2:"K⁺ and Cl⁻ are 2,8,8, not 2,8. Tip: work out each ion separately.",3:"Li⁺ has only 2 electrons (helium configuration). Tip: Li (2,1) loses one to become 2."},time=60)

add("medium","metal vs non-metal from configuration and the ion it forms",
"Element P has the configuration 2,8,6. Which statement about P is correct?",
["P is a metal and forms P²⁺","P is a non-metal and forms P²⁻","P is a non-metal and forms P⁶⁺","P is a metal and forms P⁶⁻"],1,
"P (2,8,6) is sulphur. With 6 outer electrons it gains 2 electrons to reach 2,8,8, so it is a non-metal and forms the anion P²⁻ (sulphide).",
{0:"Atoms with 6 outer electrons gain electrons; they are non-metals. Tip: 1–3 outer electrons → metal; 5–7 → non-metal.",2:"Losing 6 electrons needs too much energy. Tip: non-metals form negative ions.",3:"A metal cannot form a negative ion, and P is not a metal. Tip: gain 2 → charge −2."})

add("medium","formula and ions of compound from two configurations",
"Element A is 2,8,8,2 and element B is 2,7. What is the formula of the compound formed between A and B?",
["AB","A₂B","AB₂","A₂B₇"],2,
"A (calcium) loses 2 electrons to form A²⁺. B (fluorine) gains 1 electron to form B⁻. Two B⁻ are needed to balance one A²⁺, so the formula is AB₂ (like CaF₂).",
{0:"AB would leave a charge of +1 unbalanced. Tip: A gives 2 electrons but each B takes only 1.",1:"A₂B would mean B takes 4 electrons; B needs only 1. Tip: put the metal's valency (2) as subscript on B.",3:"The 7 is the number of outer electrons of B, not its valency. Tip: valency of B = 8 − 7 = 1."},time=60)

add("medium","reason ionic compounds conduct in solution/molten (mobile ions)",
"Solid potassium chloride does not conduct electricity, but molten potassium chloride does. This is because on melting",
["electrons are released from the chloride ions","the ions become free to move","potassium metal is formed","new covalent bonds are formed"],1,
"In solid KCl the ions are held in fixed positions. On melting, the strong forces are overcome and the ions become free to move, so they can carry current.",
{0:"Melting does not release free electrons; the ions remain as K⁺ and Cl⁻. Tip: ions, not electrons, conduct in molten salts.",2:"Melting is a physical change; KCl does not break into metal just by melting. Tip: same ions, now mobile.",3:"No covalent bonds form; KCl remains ionic. Tip: conduction depends on moving ions."})

add("medium","melting point comparison using NCERT data (MgO, CaO vs chlorides)",
"Which of the following ionic compounds has the highest melting point?",
["Sodium chloride","Magnesium chloride","Calcium chloride","Magnesium oxide"],3,
"From the NCERT data, MgO melts at about 2900 K, while NaCl (1074 K), CaCl₂ (1045 K) and MgCl₂ (981 K) melt much lower. The oxides (MgO, CaO) have the highest melting points in the table.",
{0:"NaCl melts at 1074 K, much lower than MgO. Tip: the oxides in the NCERT table melt near 2900 K.",1:"MgCl₂ has the lowest melting point (981 K) among these. Tip: same metal, but the oxide melts far higher.",2:"CaCl₂ melts at 1045 K. Tip: compare chlorides with oxides."})

add("medium","choose the correct text depiction of an electron transfer",
"Which of the following correctly shows the formation of the oxide ion?",
["O (2,6) → O²⁻ (2,8) + 2e⁻","O (2,6) + 2e⁻ → O²⁻ (2,8)","O (2,6) + 2e⁻ → O²⁺ (2,4)","O (2,8) + 2e⁻ → O²⁻ (2,6)"],1,
"Oxygen (2,6) gains two electrons, so the electrons appear on the left side. The ion formed has 2,8 and a charge of 2−: O + 2e⁻ → O²⁻.",
{0:"Electrons gained must be added on the left, not released on the right. Tip: release of electrons is for metals.",2:"Gaining electrons gives a negative ion and more electrons, not 2,4. Tip: gain → negative charge.",3:"The configurations are swapped; the atom is 2,6 and the ion is 2,8. Tip: oxygen has 8 electrons, i.e. 2,6."})

add("medium","real-life context: salt solution/sea water conducts, sugar solution does not",
"A student tests two clear liquids with a bulb circuit. The bulb glows with a salt solution but not with a sugar solution. The best explanation is",
["sugar is an ionic compound that does not dissolve","salt solution contains free ions; sugar does not form ions in water","sugar solution is acidic","salt solution contains free electrons"],1,
"Common salt is ionic and gives Na⁺ and Cl⁻ ions in water, which carry current. Sugar is a covalent compound; it dissolves as molecules without forming ions, so the bulb does not glow.",
{0:"Sugar is not ionic, and it does dissolve in water. Tip: dissolving alone does not mean conducting; ions are needed.",2:"Sugar solution is neutral and acidity is not the reason here. Tip: compare ions present.",3:"Solutions conduct through moving ions, not free electrons. Tip: free electrons are found in metals."})

add("medium","name/ions present in a given ionic compound",
"Which ions are present in calcium oxide, CaO?",
["Ca⁺ and O⁻","Ca²⁺ and O²⁻","Ca²⁺ and O₂²⁻","Ca⁺ and O²⁻"],1,
"Ca (2,8,8,2) loses 2 electrons to give Ca²⁺. O (2,6) gains these 2 electrons to give O²⁻. One Ca²⁺ balances one O²⁻, giving CaO.",
{0:"Ca has 2 outer electrons and O needs 2, so the charges are 2+ and 2−. Tip: charge = electrons transferred.",2:"The oxide ion is a single O atom with a 2− charge. Tip: O₂ is the oxygen molecule, not an ion.",3:"Ca⁺ and O²⁻ do not balance and Ca loses both outer electrons. Tip: check that charges add up to zero."})

add("medium","electron count in transfers (Mg to two Cl, two Na to one O, K to O)",
"In the formation of potassium oxide, K₂O, how does the electron transfer take place?",
["One K atom gives two electrons to one O atom","Two K atoms each give one electron to one O atom","One O atom gives one electron to each of two K atoms","Two K atoms share two electrons with one O atom"],1,
"K (2,8,8,1) can give only one electron, while O (2,6) needs two. So two K atoms each give one electron to one O atom: 2K → 2K⁺ + 2e⁻; O + 2e⁻ → O²⁻.",
{0:"K has only one outer electron, so it cannot give two. Tip: K always forms K⁺.",2:"Oxygen is the non-metal and gains electrons. Tip: electrons go from metal to non-metal.",3:"K₂O is ionic, formed by transfer, not sharing. Tip: sharing is for covalent compounds."})

add("medium","formula from valency (Mg₃N₂, Li₂O, AlCl₃, K₂O, CaCl₂, CaF₂, Al₂O₃)",
"Aluminium forms Al³⁺ ions. What is the formula of aluminium oxide?",
["AlO","Al₃O₂","AlO₃","Al₂O₃"],3,
"Al has valency 3 and O has valency 2. Two Al³⁺ give +6 and three O²⁻ give −6, so the formula is Al₂O₃.",
{0:"AlO leaves +3 and −2 unbalanced. Tip: cross the valencies.",1:"Al₃O₂ gives +9 and −4; the valencies are placed on the wrong symbols. Tip: valency of O (2) goes as Al's subscript.",2:"AlO₃ gives +3 and −6. Tip: total charge must be zero."},time=60)

add("medium","metal vs non-metal from configuration and the ion it forms",
"An element Z has atomic number 19. The ion it forms in an ionic compound and its configuration are",
["Z⁺, 2,8,8","Z⁻, 2,8,8,2","Z²⁺, 2,8,7","Z⁺, 2,8,8,1"],0,
"Z (atomic number 19) is potassium, 2,8,8,1. It loses its single outer electron: Z (2,8,8,1) → Z⁺ (2,8,8) + e⁻, the argon configuration.",
{1:"Z has 1 outer electron and is a metal, so it loses, not gains, electrons. Tip: write the configuration first.",2:"Losing 2 electrons would break into the octet 2,8,8. Tip: Z loses only its one outer electron.",3:"2,8,8,1 is the atom, not the ion. Tip: the ion has one electron fewer."},time=60)

add("medium","melting point comparison using NCERT data (MgO, CaO vs chlorides)",
"Ionic compounds have high melting points, while covalent CCl₄ is a liquid at room temperature. Which property of ionic compounds explains this difference?",
["Ions are held by strong electrostatic forces of attraction","Ionic compounds contain metals that are always solid","Ionic compounds are soluble in water","Ionic compounds conduct electricity in solution"],0,
"Oppositely charged ions in ionic solids attract each other strongly, so a lot of heat is needed to separate them. Covalent compounds like CCl₄ have weak forces between molecules, so they melt and boil at low temperatures.",
{1:"Metals are not always solid (mercury is liquid), and the compound's m.p. depends on forces between ions. Tip: focus on the force of attraction.",2:"Solubility is a different property and does not explain melting point. Tip: m.p. is about forces holding particles.",3:"Conduction is also a different property. Tip: the reason for high m.p. is strong inter-ionic attraction."})

# ---------------- HARD ----------------
AR=["Both A and R are true, and R is the correct explanation of A","Both A and R are true, but R is not the correct explanation of A","A is true, but R is false","A is false, but R is true"]
add("hard","assertion–reason: solid ionic compounds do not conduct",
"Assertion (A): Solid sodium chloride does not conduct electricity.\nReason (R): Solid sodium chloride does not contain ions.",
AR,2,
"A is true: solid NaCl does not conduct. R is false: solid NaCl is made of Na⁺ and Cl⁻ ions, but they are held in fixed positions and cannot move. Conduction needs moving ions.",
{0:"R is wrong; ions are present but cannot move in the solid. Tip: no conduction because ions are fixed, not absent.",1:"R is not even true, so this option cannot be chosen. Tip: check R as a statement first.",3:"A is true; dry solid salt does not conduct. Tip: solid ionic compounds are non-conductors."})

add("hard","assertion–reason: high melting points of ionic compounds",
"Assertion (A): Magnesium oxide has a very high melting point.\nReason (R): Magnesium oxide is formed by the transfer of two electrons from Mg to O, and its ions are held by strong electrostatic forces.",
AR,0,
"Both are true. MgO is made of Mg²⁺ and O²⁻ ions formed by transfer of two electrons, and the strong attraction between these ions needs a lot of energy to overcome, which explains its very high melting point (about 2900 K).",
{1:"R does explain A: strong attraction between ions is the reason for the high melting point. Tip: ask ‘does R tell why A happens?’",2:"R is true; Mg (2,8,2) gives 2 electrons to O (2,6). Tip: check the electron count before rejecting R.",3:"A is true; MgO has one of the highest melting points in the NCERT table. Tip: oxides in the table melt near 2900 K."})

add("hard","assertion–reason: solubility in water vs kerosene",
"Assertion (A): Calcium chloride dissolves in water.\nReason (R): Ionic compounds are soluble in kerosene and petrol.",
AR,2,
"A is true: CaCl₂, like most ionic compounds, dissolves in water. R is false: ionic compounds are generally insoluble in solvents such as kerosene and petrol.",
{0:"R is false, so it cannot explain A. Tip: ionic compounds are insoluble in kerosene and petrol.",1:"R is false, not just unrelated. Tip: test each statement before linking them.",3:"A is true; calcium chloride is a water-soluble ionic compound. Tip: ionic compounds are generally soluble in water."})

add("hard","statement combinations on ionic properties",
"Which of the following statements about ionic compounds are correct?\n(i) They are generally hard and brittle solids.\n(ii) They conduct electricity in the solid state.\n(iii) They are generally soluble in water.\n(iv) They have low boiling points.",
["(i) and (iii) only","(ii) and (iv) only","(i), (ii) and (iii)","(iii) and (iv) only"],0,
"Ionic compounds are hard, brittle solids (i) and are generally soluble in water (iii). They do not conduct in the solid state because the ions cannot move (ii is wrong), and they have high, not low, boiling points (iv is wrong).",
{1:"Both (ii) and (iv) are false: solids do not conduct and boiling points are high. Tip: ionic = high m.p./b.p., conduct only when molten or dissolved.",2:"(ii) is false; solid ionic compounds are non-conductors. Tip: ions are fixed in the solid.",3:"(iv) is false; strong forces give high boiling points. Tip: check each statement separately."})

add("hard","multi-clue identification of X/Y and their compound",
"Element X is a soft metal with configuration 2,8,1. Element Y is a non-metal whose atoms have 2,8,6. Which statement about the compound of X and Y is correct?",
["Formula XY; it is covalent","Formula X₂Y; it conducts electricity in aqueous solution","Formula XY₂; it is insoluble in water","Formula X₂Y; it is a liquid at room temperature"],1,
"X is sodium (forms X⁺) and Y is sulphur (forms Y²⁻). Two X⁺ balance one Y²⁻, so the formula is X₂Y (Na₂S). Being ionic, its aqueous solution conducts electricity.",
{0:"X⁺ and Y²⁻ do not balance as XY, and a metal–non-metal compound formed by transfer is ionic. Tip: balance the charges.",2:"XY₂ would need X²⁺; also ionic compounds are generally water-soluble. Tip: X loses only one electron.",3:"The formula is right but ionic compounds are solids with high melting points. Tip: strong forces make them solid at room temperature."},time=60)

add("hard","spot the incorrect depiction (Na atom vs Na⁺ configuration, wrong electron count)",
"Which of the following representations is INCORRECT?",
["Na (2,8,1) → Na⁺ (2,8) + e⁻","Mg (2,8,2) → Mg²⁺ (2,8) + 2e⁻","Cl (2,8,7) + e⁻ → Cl⁻ (2,8,8)","Al (2,8,3) → Al³⁺ (2,8,3) + 3e⁻"],3,
"When Al loses 3 electrons, its configuration changes from 2,8,3 to 2,8. Writing the ion as 2,8,3 (same as the atom) is wrong; the correct one is Al (2,8,3) → Al³⁺ (2,8) + 3e⁻.",
{0:"This is correct: sodium loses its outer electron to become 2,8. Tip: look for an ion whose configuration was not changed.",1:"This is correct: Mg loses two electrons to reach 2,8. Tip: check each configuration after the change.",2:"This is correct: Cl gains one electron to reach 2,8,8. Tip: an ion never has the same configuration as its atom."},time=60)

add("hard","activity interpretation: conductivity tests of solid, solution, molten, kerosene mixtures",
"A student uses a bulb circuit to test four samples:\n(i) dry crystals of potassium chloride\n(ii) potassium chloride dissolved in distilled water\n(iii) potassium chloride stirred in kerosene\n(iv) molten potassium chloride\nIn which samples will the bulb glow?",
["(i) and (ii) only","(ii) and (iv) only","(ii), (iii) and (iv)","(i), (ii) and (iv)"],1,
"The bulb glows only when ions can move. In water (ii) the salt dissolves into free ions, and in the molten state (iv) the ions are also free. In dry crystals (i) the ions are fixed, and in kerosene (iii) the salt does not dissolve, so no free ions.",
{0:"Dry crystals have fixed ions and do not conduct. Tip: solid ionic compounds are non-conductors.",2:"KCl is insoluble in kerosene, so no free ions form there. Tip: ionic compounds don't dissolve in kerosene.",3:"Sample (i) is a solid and does not conduct. Tip: only molten or dissolved ionic compounds conduct."},time=60)

add("hard","total electrons transferred in Al₂O₃ / Mg₃N₂ / Na₂O formation",
"In forming one formula unit of aluminium oxide, Al₂O₃, from its atoms, the total number of electrons transferred from aluminium to oxygen is",
["3","5","6","2"],2,
"Each Al atom loses 3 electrons, so 2 Al atoms lose 2 × 3 = 6 electrons. Each O atom gains 2 electrons, so 3 O atoms gain 3 × 2 = 6 electrons. Total transferred = 6.",
{0:"3 is the number lost by one Al atom only. Tip: multiply by the number of Al atoms.",1:"5 is just the sum of the subscripts 2 + 3. Tip: subscripts count atoms, not electrons.",3:"2 is the number gained by one O atom only. Tip: three O atoms each gain 2."},time=60)

add("hard","proton vs electron count in ions; comparing isoelectronic species",
"Na⁺ and Ne both have the configuration 2,8. Which statement about them is correct?",
["They have the same number of protons","Na⁺ has one more proton than electrons, while Ne has equal numbers","Na⁺ has one more electron than Ne","Ne has a charge of +1"],1,
"Na⁺ has 11 protons and 10 electrons, so it carries a +1 charge. Neon has 10 protons and 10 electrons and is neutral. They have the same number of electrons but different numbers of protons.",
{0:"Na has 11 protons and Ne has 10; losing an electron does not change protons. Tip: same configuration ≠ same element.",2:"Both have 10 electrons. Tip: Na⁺ = 11 − 1 = 10 electrons.",3:"Neon is a neutral atom with equal protons and electrons. Tip: only ions carry a charge."},time=60)

add("hard","infer formula of oxide from chloride formula (valency transfer)",
"A metal M forms a chloride with the formula MCl₃. What will be the formula of its oxide, and what ion of M is present in it?",
["MO; M²⁺","M₂O₃; M³⁺","M₃O₂; M³⁺","MO₃; M⁶⁺"],1,
"In MCl₃, three Cl⁻ balance one M ion, so M forms M³⁺ (valency 3). With O²⁻, two M³⁺ (+6) balance three O²⁻ (−6), giving M₂O₃.",
{0:"MCl₃ shows M has valency 3, not 2. Tip: charge of M = number of Cl⁻ in the chloride.",2:"The valencies are crossed the wrong way; M₃O₂ gives +9 and −4. Tip: O's valency 2 becomes M's subscript.",3:"MO₃ would need M⁶⁺, which does not match MCl₃. Tip: the valency of M stays 3."},time=60)

add("hard","unknown compound from property data (ionic vs covalent)",
"A white solid S has these properties: melts only above 1000 K; does not conduct electricity as a solid; conducts when molten; dissolves in water but not in petrol. S is most likely",
["a covalent compound like glucose","a metal","an ionic compound","a non-metal like sulphur"],2,
"High melting point, no conduction as solid but conduction when molten, and solubility in water but not in petrol are all typical properties of ionic compounds.",
{0:"Covalent compounds like glucose have low melting points and do not conduct even when molten. Tip: conduction when molten points to ions.",1:"A metal conducts even as a solid, and metals don't dissolve in water like this. Tip: the solid S does not conduct.",3:"Sulphur has a low melting point and does not conduct in any state. Tip: check the melting point clue."},time=60)

add("hard","multi-clue identification of X/Y and their compound",
"Element A has atomic number 12 and element B has atomic number 17. They form a compound C. Which of the following is correct?",
["C is AB₂; A gives one electron to each of two B atoms; C has a high melting point","C is A₂B; two A atoms give one electron each to B; C is a liquid","C is AB; A shares two electrons with B; C does not conduct when molten","C is AB₂; each B gives one electron to A; C dissolves in kerosene"],0,
"A (12) is 2,8,2 (Mg) and B (17) is 2,8,7 (Cl). A gives one electron to each of two B atoms, forming A²⁺ and 2B⁻, so C = AB₂ (MgCl₂). Being ionic, C has a high melting point.",
{1:"A has 2 electrons to give and B needs only 1, so the formula is AB₂; ionic compounds are solids. Tip: write both configurations first.",2:"A metal and a non-metal form an ionic compound by transfer, not sharing, and molten ionic compounds conduct. Tip: transfer → ions → conducts when molten.",3:"Electrons move from metal to non-metal, and ionic compounds are insoluble in kerosene. Tip: A is the metal."},time=60)

add("hard","statement combinations on ionic properties",
"Consider the formation of sodium oxide, Na₂O.\n(i) Each Na atom loses one electron.\n(ii) The O atom gains two electrons.\n(iii) The oxide ion has the configuration 2,6.\n(iv) Both ions in Na₂O have the neon configuration.\nWhich statements are correct?",
["(i) and (ii) only","(i), (ii) and (iii)","(i), (ii) and (iv)","(ii), (iii) and (iv)"],2,
"Each Na (2,8,1) loses one electron to give Na⁺ (2,8), and O (2,6) gains two electrons to give O²⁻ (2,8). Both ions are 2,8 (neon). Statement (iii) is wrong because 2,6 is the oxygen atom, not the oxide ion.",
{0:"(iv) is also correct: Na⁺ and O²⁻ are both 2,8. Tip: work out each ion's configuration.",1:"(iii) is wrong; the oxide ion is 2,8. Tip: don't confuse an atom's configuration with its ion's.",3:"(iii) is wrong and (i) is correct. Tip: O²⁻ has 10 electrons."},time=60)

add("hard","total electrons transferred in Al₂O₃ / Mg₃N₂ / Na₂O formation",
"When magnesium burns in nitrogen, magnesium nitride, Mg₃N₂, is formed. How many electrons does each nitrogen atom (2,5) gain, and how many electrons in total are transferred per formula unit?",
["3 each; 6 in total","5 each; 10 in total","2 each; 6 in total","3 each; 3 in total"],0,
"Each N (2,5) gains 3 electrons to become N³⁻ (2,8). Three Mg atoms each lose 2 electrons, i.e. 3 × 2 = 6 electrons, which are gained by 2 N atoms (2 × 3 = 6).",
{1:"5 is the number of outer electrons of N, not the number it gains. Tip: gain = 8 − 5 = 3.",2:"Each N gains 3, not 2; 2 is the charge on Mg. Tip: N³⁻ is the nitride ion.",3:"3 is the gain of one N atom; there are two N atoms. Tip: multiply by the number of atoms."},time=60)

add("hard","assertion–reason: solid ionic compounds do not conduct",
"Assertion (A): An aqueous solution of glucose does not conduct electricity.\nReason (R): Ionic compounds conduct electricity in aqueous solution because their ions are free to move.",
AR,1,
"Both statements are true. But glucose is a covalent compound, so the reason it does not conduct is that it forms no ions in water. R describes ionic compounds and does not explain why glucose fails to conduct.",
{0:"R talks about ionic compounds; glucose is covalent, so R does not explain A. Tip: check whether R is about the same substance.",2:"R is a correct statement about ionic compounds. Tip: ions moving freely is why salt solutions conduct.",3:"A is true; glucose solution does not light a bulb. Tip: covalent compounds generally do not conduct."})

add("hard","activity interpretation: conductivity tests of solid, solution, molten, kerosene mixtures",
"An electrician says it is dangerous to touch switches with wet hands, especially after sweating. Which explanation is correct?",
["Sweat contains salts that give free ions, so it conducts electricity","Pure water is a good conductor","Sweat contains free electrons like a metal wire","Salt crystals on dry skin conduct well"],0,
"Sweat contains dissolved ionic salts such as sodium chloride. In solution, the ions are free to move and carry current, so wet, sweaty skin conducts electricity more easily.",
{1:"Pure (distilled) water conducts very poorly. Tip: dissolved ions make water conduct.",2:"Solutions conduct through ions, not free electrons. Tip: free electrons are in metals.",3:"Dry salt crystals have fixed ions and do not conduct. Tip: ionic solids conduct only when dissolved or molten."})

for i,d in enumerate(Q,1): d["id"]=f"c10-3-P3-{i:02d}"
Q=[{**{"id":d["id"]},**{k:v for k,v in d.items() if k!="id"}} for d in Q]
json.dump(Q,open('/home/claude/quiz/qgen/cbse10/c10-3/q-3.json','w'),ensure_ascii=False,indent=1)
