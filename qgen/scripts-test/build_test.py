import json, sys

T1 = "3.1 Physical properties"
T2 = "3.2 Chemical properties of metals"
T3 = "3.3 How do metals and non-metals react?"
T4 = "3.4 Occurrence of metals"
T5 = "3.5 Corrosion"
AR = [
    "Both A and R are true, and R is the correct explanation of A.",
    "Both A and R are true, but R is not the correct explanation of A.",
    "A is true, but R is false.",
    "A is false, but R is true.",
]

Q = []
def add(level, topic, pattern, q, options, answer, explain, mistakes, time=None, fixed=False):
    d = {"level": level, "topic": topic, "pattern": pattern, "q": q, "options": options,
         "answer": answer, "explain": explain, "mistakes": mistakes}
    if time: d["time"] = time
    if fixed: d["fixed"] = True
    d["test"] = True
    Q.append(d)

# ---------- 3.1 ----------
add("easy", T1, "chemical (not physical) property used to classify an element as a metal",
    "Which of the following is a CHEMICAL property that helps us decide that an element is a metal?",
    ["It is lustrous when freshly cut.",
     "Its oxide dissolves in water to give a solution that turns red litmus blue.",
     "It can be drawn into thin wires.",
     "It is a good conductor of electricity."],
    1,
    "Lustre, ductility and conductivity are physical properties, and each has exceptions (iodine is lustrous, graphite conducts). Metals form basic oxides, so a solution of the oxide turning red litmus blue is a chemical test that points to a metal.",
    {"0": "Lustre is a physical property, and iodine is lustrous too. Tip: physical properties don't change the substance.",
     "2": "Ductility is a physical property. Tip: drawing a wire does not form a new substance.",
     "3": "Conductivity is physical, and graphite (a non-metal) also conducts. Tip: chemical property = forms a new substance, like an oxide."})

add("medium", T1, "activity: ranking heat conduction of several metal rods",
    "Three rods of the same size, made of copper, iron and lead, are fixed side by side. A pin is stuck with wax at the far end of each rod. The near ends are heated equally with one burner. Which pin falls first and which falls last?",
    ["Lead first, copper last",
     "Iron first, lead last",
     "Copper first, iron last",
     "Copper first, lead last"],
    3,
    "The wax melts first on the rod that carries heat fastest. Copper is one of the best conductors of heat, while lead is a comparatively poor conductor. So the pin on copper falls first and the pin on lead falls last.",
    {"0": "This reverses the order; lead is a poor conductor of heat. Tip: Ag and Cu best, Pb and Hg poor.",
     "1": "Copper conducts heat better than iron. Tip: copper bottoms are put on pans for this reason.",
     "2": "Iron is not the poorest here; lead conducts heat worse than iron. Tip: remember the poor pair Pb and Hg."})

add("hard", T1, "mixed 3.1+3.3: which samples conduct (non-metal exception, liquid metal, ionic solid vs melt)",
    "A student tests five samples in a circuit with a cell and a bulb:\n(i) a graphite rod\n(ii) mercury in a glass tube\n(iii) a dry crystal of sodium chloride\n(iv) a few iodine crystals\n(v) molten sodium chloride\nIn which samples will the bulb glow?",
    ["(i), (iii) and (v)",
     "(i), (ii) and (v)",
     "(ii), (iv) and (v)",
     "(i), (ii), (iii) and (v)"],
    1,
    "Graphite is a non-metal that conducts, and mercury is a liquid metal that conducts. Sodium chloride conducts only when molten (or in solution), because only then its ions can move. Iodine is lustrous but does not conduct, and the dry NaCl crystal has ions fixed in place.",
    {"0": "Solid NaCl has ions, but they cannot move, and mercury does conduct. Tip: ionic compounds conduct only when molten or dissolved.",
     "2": "Iodine is shiny but is a non-conductor, and graphite conducts. Tip: lustre does not mean conductor.",
     "3": "The dry NaCl crystal does not conduct. Tip: ions must be free to move to carry current."},
    time=60)

# ---------- 3.2 ----------
add("easy", T2, "recall order of reactivity series for five metals",
    "Which shows zinc, potassium, copper, aluminium and iron in DECREASING order of reactivity?",
    ["K > Zn > Al > Fe > Cu",
     "K > Al > Fe > Zn > Cu",
     "K > Al > Zn > Fe > Cu",
     "Al > K > Zn > Fe > Cu"],
    2,
    "The reactivity series reads K, Na, Ca, Mg, Al, Zn, Fe, Pb, [H], Cu, Hg, Ag, Au. Picking out the five metals gives K > Al > Zn > Fe > Cu.",
    {"0": "Aluminium and zinc are swapped; Al is above Zn. Tip: 'Mg Al Zn Fe' is the order of the middle metals.",
     "1": "Zinc is above iron, not below it. Tip: zinc can displace iron from FeSO₄ solution.",
     "3": "Potassium is the most reactive of all these. Tip: K reacts violently with cold water; Al does not."})

add("medium", T2, "mixed with Ch 2: pH of solutions of metal oxide vs non-metal oxide",
    "A student dissolves the white ash of a burnt magnesium ribbon in water (solution A). She also dissolves the gas formed by burning sulphur in water (solution B). What will be the pH of A and B?",
    ["A: less than 7; B: more than 7",
     "A: more than 7; B: less than 7",
     "A: exactly 7; B: less than 7",
     "Both more than 7"],
    1,
    "Magnesium burns to form MgO, a basic oxide; with water it gives Mg(OH)₂, so solution A is basic (pH more than 7). Sulphur burns to form SO₂, an acidic oxide, which gives an acidic solution (pH less than 7).",
    {"0": "The values are swapped. Tip: metal oxides are basic, non-metal oxides are acidic.",
     "2": "MgO is not neutral; its solution turns red litmus blue. Tip: basic solution means pH above 7.",
     "3": "SO₂ is a non-metal oxide and is acidic. Tip: only metal oxides give basic solutions."})

add("medium", T2, "real-life: amphoteric Al₂O₃ layer on anodised utensil attacked by acid and alkali",
    "The label on an anodised aluminium pan says: \"Do not clean with caustic soda (NaOH) cleaners. Do not store sour pickles in it.\" Which is the best reason for both warnings?",
    ["The oxide layer on the pan is basic, so it reacts with caustic soda only.",
     "Aluminium catches fire when it comes in contact with acids or alkalis.",
     "The protective layer is aluminium oxide, which is amphoteric and reacts with both acids and bases.",
     "The pan is coated with zinc, which dissolves in pickles and caustic soda."],
    2,
    "Anodising makes a thick layer of Al₂O₃ on the pan. Al₂O₃ is amphoteric: it reacts with acids (Al₂O₃ + 6HCl → 2AlCl₃ + 3H₂O) and with bases (Al₂O₃ + 2NaOH → 2NaAlO₂ + H₂O). So both sour pickles and caustic soda can eat away the protective layer.",
    {"0": "A basic oxide would react with acids, not with NaOH; and this layer reacts with both. Tip: Al₂O₃ and ZnO are amphoteric.",
     "1": "Aluminium does not catch fire with acids or alkalis. Tip: only K and Na react so violently (with water).",
     "3": "Anodising gives an oxide layer, not a zinc coating. Tip: zinc coating = galvanising."})

add("medium", T2, "real-life: nitric acid test separates gold from brass (gold resists HNO₃ alone)",
    "A jeweller puts a drop of concentrated nitric acid on two similar-looking yellow chains. One is pure gold and the other is brass (copper + zinc). What will she observe?",
    ["Both chains are attacked, because nitric acid is a strong acid.",
     "Neither chain is attacked, because all these metals lie below hydrogen.",
     "Only the gold chain is attacked, because gold is softer than brass.",
     "Only the brass chain is attacked; the gold chain is unchanged."],
    3,
    "Gold is very unreactive: it is not attacked by concentrated nitric acid or concentrated hydrochloric acid alone, only by aqua regia (3:1 conc. HCl : conc. HNO₃). Copper and zinc in brass are attacked by nitric acid, a strong oxidising agent. So the spot on brass reacts and the gold stays unchanged.",
    {"0": "Gold resists nitric acid alone. Tip: gold dissolves only in aqua regia.",
     "1": "Zinc lies above hydrogen, and nitric acid attacks copper too. Tip: check each metal's place in the series.",
     "2": "Softness has nothing to do with reaction with acid, and gold is not attacked. Tip: reactivity decides, not hardness."})

add("hard", T2, "assertion–reason: storage of Mg vs Na, true but irrelevant reason (hardness)",
    "Assertion (A): Magnesium ribbon can be kept in an open bottle in the laboratory, but sodium must be kept under kerosene.\nReason (R): Magnesium is a harder metal than sodium.",
    AR, 1,
    "Both statements are true: sodium is soft enough to cut with a knife, while magnesium is not. But storage depends on reactivity, not hardness. Sodium reacts so vigorously with air and moisture that it can catch fire, while magnesium reacts slowly and gets a protective oxide layer.",
    {"0": "Hardness does not decide how a metal is stored. Tip: kerosene keeps reactive metals away from air and moisture.",
     "2": "R is true; sodium is soft and can be cut with a knife, magnesium cannot. Tip: check R separately before linking.",
     "3": "A is true; Mg is less reactive and forms an oxide layer, so it can be stored openly. Tip: only K and Na are kept under kerosene."},
    fixed=True)

add("hard", T2, "spot the correct equations across water/steam/acid reactions",
    "Which of these equations are correct?\n(i) 2Na + 2H₂O → 2NaOH + H₂ (cold water)\n(ii) 2Fe + 3H₂O → Fe₂O₃ + 3H₂ (steam)\n(iii) Mg + 2H₂O → Mg(OH)₂ + H₂ (hot water)\n(iv) Cu + 2HCl → CuCl₂ + H₂ (dilute acid)\n(v) 2Al + 3H₂O → Al₂O₃ + 3H₂ (steam)",
    ["(i), (iii) and (v)",
     "(i), (ii) and (iii)",
     "(ii), (iv) and (v)",
     "(i), (iii) and (iv)"],
    0,
    "Sodium gives NaOH and H₂ with cold water, magnesium gives Mg(OH)₂ and H₂ with hot water, and aluminium gives Al₂O₃ and H₂ with steam. Iron with steam gives Fe₃O₄ (3Fe + 4H₂O → Fe₃O₄ + 4H₂), not Fe₂O₃. Copper is below hydrogen and does not react with dilute HCl.",
    {"1": "Iron with steam forms Fe₃O₄, not Fe₂O₃. Tip: 3Fe + 4H₂O → Fe₃O₄ + 4H₂.",
     "2": "Both (ii) and (iv) are wrong reactions. Tip: Cu is below H, so it cannot release H₂ from dilute acids.",
     "3": "Copper does not react with dilute HCl. Tip: metals below hydrogen give no H₂ with dilute acids."},
    time=60)

add("hard", T2, "mixed 3.2+3.3: compare two elements from configurations (2,8,1 vs 2,8,3)",
    "Element X has the configuration 2,8,1 and element Y has 2,8,3. Which statements are correct?\n(i) X reacts violently with cold water, while Y reacts only with steam.\n(ii) The oxide of X dissolves in water to form an alkali, while the oxide of Y is amphoteric.\n(iii) Y can displace X from a solution of a salt of X.\n(iv) Their oxides have the formulae X₂O and Y₂O₃.",
    ["(i), (ii) and (iii)",
     "(ii), (iii) and (iv)",
     "(i), (iii) and (iv)",
     "(i), (ii) and (iv)"],
    3,
    "X is sodium (valency 1) and Y is aluminium (valency 3). Sodium reacts violently with cold water and Na₂O gives NaOH; aluminium reacts only with steam and Al₂O₃ is amphoteric. The oxides are Na₂O and Al₂O₃. Aluminium is less reactive than sodium, so it cannot displace sodium.",
    {"0": "Statement (iii) is wrong: Al is below Na in the series. Tip: only a more reactive metal displaces another.",
     "1": "Statement (iii) is wrong, and (i) is correct. Tip: Na with cold water, Al only with steam.",
     "2": "Statement (iii) is wrong, and (ii) is correct. Tip: Na₂O gives an alkali; Al₂O₃ is amphoteric."},
    time=60)

# ---------- 3.3 ----------
add("easy", T3, "count total and outer-shell electrons in an anion (Cl⁻)",
    "How many electrons in all, and how many in the outermost shell, does a chloride ion (Cl⁻) have? (Atomic number of chlorine = 17)",
    ["17 in all; 7 in the outermost shell",
     "18 in all; 8 in the outermost shell",
     "16 in all; 8 in the outermost shell",
     "18 in all; 7 in the outermost shell"],
    1,
    "A chlorine atom (2,8,7) has 17 electrons. It gains one electron to form Cl⁻, which has 18 electrons arranged as 2,8,8. So it has 8 electrons in its outermost shell, like argon.",
    {"0": "These are the numbers for a chlorine atom, not the ion. Tip: Cl⁻ has gained one electron.",
     "2": "Cl⁻ gains an electron; it does not lose one. Tip: negative ion = electron gained.",
     "3": "Gaining one electron fills the outer shell to 8. Tip: Cl⁻ is 2,8,8."})

add("medium", T3, "atom vs ion: why Na⁺ in salt is unreactive with water though Na metal is violent",
    "Sodium metal reacts violently with water, yet common salt (NaCl), which contains sodium, dissolves in water quietly. Why?",
    ["Sodium in salt is present as Na⁺ ions, which have already lost their outer electron and have a stable octet (2,8).",
     "Common salt does not actually dissolve in water; it only spreads out.",
     "Chlorine in salt acts like kerosene and keeps sodium away from water.",
     "Sodium in salt is present as Na⁻ ions, which have gained an electron and become stable."],
    0,
    "A sodium atom (2,8,1) reacts by losing its single outer electron. In NaCl, sodium has already lost this electron and exists as Na⁺ with the stable configuration 2,8. So Na⁺ ions do not react with water; they only get separated as the salt dissolves.",
    {"1": "Common salt does dissolve in water. Tip: ionic compounds are generally soluble in water.",
     "2": "Chlorine does not shield sodium; the change is in sodium itself. Tip: compare Na (2,8,1) with Na⁺ (2,8).",
     "3": "Metals lose electrons; sodium forms Na⁺, not Na⁻. Tip: metals form positive ions."})

add("medium", T3, "deduce configuration of metal from chloride formula and ionic properties",
    "Element X forms a chloride XCl₂. It is a white solid with a high melting point that conducts electricity when molten. Which could be the electronic configuration of X?",
    ["2,8,1",
     "2,8,6",
     "2,4",
     "2,8,2"],
    3,
    "The properties show XCl₂ is ionic, so X is a metal. XCl₂ needs X²⁺, so X loses 2 electrons; a metal with 2 outer electrons fits, such as 2,8,2 (magnesium). This gives MgCl₂.",
    {"0": "An element with 1 outer electron forms X⁺ and a chloride XCl. Tip: number of Cl = charge on the metal ion.",
     "1": "2,8,6 is a non-metal that gains electrons; it would not form an ionic XCl₂ with chlorine. Tip: ionic chlorides come from metals.",
     "2": "2,4 is carbon; its chloride CCl₄ is covalent and does not conduct. Tip: high m.p. + conducts when molten = ionic."},
    time=60)

add("hard", T3, "mixed with Ch 2: test that shows NaCl is ionic but HCl is not",
    "Solutions of both NaCl and HCl in water conduct electricity. Which observation shows that NaCl is an ionic compound but HCl is not?",
    ["Molten NaCl conducts electricity, but pure liquid HCl (without water) does not.",
     "Solid NaCl conducts electricity, but solid HCl does not.",
     "An HCl solution turns blue litmus red, but an NaCl solution does not.",
     "NaCl dissolves in water, but HCl does not dissolve in water."],
    0,
    "An ionic compound is made of ions, so it conducts when molten because the ions become free to move. HCl is a covalent compound; it forms ions only when it dissolves in water, so pure liquid HCl does not conduct. So conduction in the molten/pure liquid state tells them apart.",
    {"1": "Solid ionic compounds do not conduct, because their ions cannot move. Tip: NaCl conducts only when molten or dissolved.",
     "2": "Litmus shows acidity, not whether a compound is ionic. Tip: test conduction without water.",
     "3": "HCl is very soluble in water; that is how hydrochloric acid is made. Tip: solubility in water does not prove ionic nature here."})

# ---------- 3.4 ----------
add("easy", T4, "meaning of enrichment (concentration) of ore",
    "The first step in getting a metal from its ore is 'enrichment'. What does it mean?",
    ["Heating the ore with carbon to get the metal",
     "Removing the gangue (soil, sand, rocks) from the ore",
     "Heating the sulphide ore strongly in excess air",
     "Purifying the metal by passing electric current"],
    1,
    "Ores dug from the earth contain large amounts of impurities like soil and sand, called gangue. Enrichment means removing this gangue so that the ore is concentrated before the metal is extracted.",
    {"0": "That is reduction, which comes later. Tip: enrichment happens before any chemical change.",
     "2": "That is roasting, a later step. Tip: enrichment only removes gangue.",
     "3": "That is electrolytic refining, the last step. Tip: order = enrich → oxide → reduce → refine."})

add("easy", T4, "mixed with Ch 1: type of reaction in HgO → Hg step",
    "In the extraction of mercury, mercury(II) oxide is heated: 2HgO → 2Hg + O₂. What type of reaction is this?",
    ["Combination reaction",
     "Displacement reaction",
     "Double displacement reaction",
     "Decomposition reaction"],
    3,
    "One substance, HgO, breaks down on heating into two simpler substances, mercury and oxygen. So it is a (thermal) decomposition reaction. It also shows that HgO is reduced to Hg by heat alone.",
    {"0": "In a combination reaction two substances join to make one. Tip: here one substance splits into two.",
     "1": "No other element pushes mercury out here. Tip: displacement needs a second, more reactive element.",
     "2": "Double displacement is an exchange of ions between two compounds. Tip: only one reactant here."})

add("medium", T4, "choose pair of oxides both reducible by carbon",
    "In which pair can BOTH oxides be reduced to the metal by heating with carbon?",
    ["ZnO and MgO",
     "ZnO and PbO",
     "Al₂O₃ and Fe₂O₃",
     "CaO and CuO"],
    1,
    "Carbon reduces oxides of metals in the middle of the series, such as zinc, iron and lead (ZnO + C → Zn + CO). Oxides of Mg, Al and Ca cannot be reduced by carbon, because these metals have a greater affinity for oxygen than carbon. They are obtained by electrolysis.",
    {"0": "MgO cannot be reduced by carbon. Tip: Na, Mg, Ca, Al are obtained by electrolysis.",
     "2": "Al₂O₃ cannot be reduced by carbon. Tip: aluminium holds oxygen more strongly than carbon does.",
     "3": "CaO cannot be reduced by carbon. Tip: calcium is near the top of the series."})

add("medium", T4, "electrolytic refining: why Cu²⁺ concentration (blue colour) stays the same",
    "During the electrolytic refining of copper, the blue colour of the acidified copper sulphate solution does not fade even after many hours. Why?",
    ["Cu²⁺ ions take no part in the process; only the acid conducts.",
     "The blue colour comes from the sulphuric acid, not from Cu²⁺ ions.",
     "For every Cu²⁺ ion deposited as copper on the cathode, a Cu²⁺ ion enters the solution from the impure copper anode.",
     "The thin pure copper strip dissolves and supplies Cu²⁺ ions to the solution."],
    2,
    "At the anode, impure copper dissolves as Cu²⁺ ions. At the cathode, Cu²⁺ ions from the solution gain electrons and deposit as pure copper. Copper lost from the solution is replaced from the anode, so the Cu²⁺ concentration and the blue colour stay nearly the same.",
    {"0": "Cu²⁺ ions are what deposit as pure copper. Tip: Cu²⁺ + 2e⁻ → Cu at the cathode.",
     "1": "Sulphuric acid is colourless; the blue is from Cu²⁺. Tip: copper sulphate solution is blue.",
     "3": "The pure strip is the cathode and grows thicker. Tip: the impure anode is the one that dissolves."})

add("medium", T4, "electrolytic refining: why anode mass lost exceeds cathode mass gained",
    "In a copper refining cell, the impure copper anode lost 100 g, but the pure copper cathode gained only 94 g. What best explains the difference?",
    ["About 6 g of copper escaped from the cell as a gas.",
     "The cathode itself slowly dissolved during the process.",
     "Some copper stayed behind as anode mud.",
     "The impurities in the anode went into the solution or settled below the anode as anode mud, and did not reach the cathode."],
    3,
    "The anode contains copper plus impurities. As it dissolves, soluble impurities go into the solution and insoluble ones settle below the anode as anode mud. Only pure copper deposits on the cathode, so the cathode gains less than the anode loses.",
    {"0": "Copper does not form a gas here. Tip: the missing mass is impurities, not copper.",
     "1": "The cathode only gains pure copper; it does not dissolve. Tip: anode dissolves, cathode grows.",
     "2": "Anode mud is made of insoluble impurities, not copper. Tip: the 6 g is impurity removed from the copper."})

add("hard", T4, "mixed 3.2+3.4: which reducing agents can reduce Fe₂O₃ (carbon and more reactive metals)",
    "Which of these can reduce iron(III) oxide, Fe₂O₃, to iron when heated with it?\n(i) aluminium powder\n(ii) carbon (coke)\n(iii) copper powder\n(iv) zinc powder",
    ["(i) and (ii) only",
     "(i), (ii) and (iv)",
     "(i), (iii) and (iv)",
     "(ii) and (iii) only"],
    1,
    "Iron is in the middle of the reactivity series, so carbon can reduce its oxide. A metal more reactive than iron can also take oxygen from Fe₂O₃: aluminium does this in the thermite reaction (Fe₂O₃ + 2Al → 2Fe + Al₂O₃), and zinc is also above iron. Copper is below iron, so it cannot reduce Fe₂O₃.",
    {"0": "Zinc is more reactive than iron, so it can also reduce Fe₂O₃. Tip: any metal above iron can displace iron from its oxide.",
     "2": "Copper is less reactive than iron, and carbon can reduce Fe₂O₃. Tip: carbon reduces oxides of Zn, Fe, Pb.",
     "3": "Copper cannot reduce iron oxide, and aluminium can. Tip: thermite = Fe₂O₃ + Al."},
    time=60)

add("hard", T4, "assertion–reason: aluminium needs electrolysis yet reduces MnO₂ (affinity for oxygen)",
    "Assertion (A): Carbon cannot be used to obtain aluminium from aluminium oxide, but aluminium can be used to obtain manganese from manganese dioxide.\nReason (R): Aluminium has a greater affinity for oxygen than both carbon and manganese.",
    AR, 0,
    "Both are true. Because aluminium holds oxygen more strongly than carbon, carbon cannot remove oxygen from Al₂O₃, so aluminium is obtained by electrolysis. For the same reason aluminium can take oxygen from MnO₂: 3MnO₂ + 4Al → 3Mn + 2Al₂O₃. So R explains both parts of A.",
    {"1": "R is the very reason for both parts of A. Tip: affinity for oxygen decides who can reduce whom.",
     "2": "R is true; Al is above Mn and its oxide is not reduced by carbon. Tip: this is why Al is used as a reducing agent.",
     "3": "A is true; the MnO₂ + Al reaction is in NCERT. Tip: 3MnO₂ + 4Al → 3Mn + 2Al₂O₃ + heat."},
    fixed=True)

# ---------- 3.5 ----------
add("easy", T5, "classify: which change is NOT corrosion (combustion vs slow attack)",
    "Which of the following is NOT an example of corrosion?",
    ["A copper vessel slowly getting a green coat",
     "A silver anklet slowly turning black",
     "A magnesium ribbon burning with a dazzling white flame",
     "An iron nail slowly turning reddish-brown in moist air"],
    2,
    "Corrosion is the slow eating away of a metal surface by substances around it, such as moist air or gases. Copper turning green, silver turning black and iron rusting are all slow corrosion. Burning magnesium is a fast combustion reaction, not corrosion.",
    {"0": "The green coat on copper is basic copper carbonate, a corrosion product. Tip: corrosion is slow.",
     "1": "Silver blackens by forming silver sulphide, which is corrosion. Tip: tarnishing of silver is corrosion.",
     "3": "Rusting of iron is the best-known corrosion. Tip: rust needs air and water."})

add("easy", T5, "apply rusting conditions to real places",
    "Four identical unpainted iron gates are kept in different places. Which will rust the fastest?",
    ["In a dry desert town",
     "Inside a dry storeroom, covered with a thick layer of grease",
     "Inside an air-conditioned room with very dry air",
     "In a humid town near the sea"],
    3,
    "Iron rusts only when both air (oxygen) and water (moisture) are present. A humid seaside town has plenty of moisture in the air, so the gate there rusts fastest. Dry air or a layer of grease keeps water away and slows rusting.",
    {"0": "Desert air has very little moisture. Tip: no water, very little rusting.",
     "1": "Grease keeps both air and moisture away from the iron. Tip: greasing is a method of preventing rust.",
     "2": "Very dry air has little moisture. Tip: rusting needs both air and water."})

add("medium", T5, "alloy vs coated metal: galvanised iron is not an alloy",
    "Which of the following is NOT an alloy?",
    ["Galvanised iron",
     "Solder",
     "Stainless steel",
     "Brass"],
    0,
    "An alloy is a homogeneous mixture made by melting a metal and dissolving other elements in it. Solder (Pb + Sn), stainless steel (Fe + Ni + Cr) and brass (Cu + Zn) are alloys. Galvanised iron is iron with a thin coating of zinc on its surface, not a mixture made by melting.",
    {"1": "Solder is an alloy of lead and tin. Tip: alloys are mixed in the molten state.",
     "2": "Stainless steel is an alloy of iron with nickel and chromium. Tip: it is mixed throughout, not just coated.",
     "3": "Brass is an alloy of copper and zinc. Tip: brass is the same throughout, so it is homogeneous."})

add("hard", T5, "mixed 3.2+3.4+3.5: in which electrolytic processes the metal is the anode",
    "In which of these processes is the metal article or sample made the ANODE?\n(i) An aluminium article being anodised\n(ii) An impure copper block in electrolytic refining\n(iii) The thin strip of pure copper in electrolytic refining\n(iv) The electrode where sodium collects in the electrolysis of molten NaCl",
    ["(ii) and (iii)",
     "(i) and (iv)",
     "(iii) and (iv)",
     "(i) and (ii)"],
    3,
    "In anodising, a clean aluminium article is made the anode; oxygen formed there thickens its oxide layer and protects it from corrosion. In refining, the impure metal is the anode, which dissolves. The pure copper strip is the cathode, and sodium (from Na⁺ + e⁻ → Na) collects at the cathode.",
    {"0": "The pure copper strip is the cathode, where copper deposits. Tip: impure = anode, pure = cathode.",
     "1": "Sodium ions are positive, so sodium forms at the cathode. Tip: metals are deposited at the cathode.",
     "2": "Both are cathodes, where metal is deposited. Tip: in anodising the article itself is the anode, hence the name."},
    time=60)

for i, d in enumerate(Q, 1):
    d["id"] = "c10-3-T%02d" % i

order = ["id", "level", "topic", "pattern", "q", "options", "answer", "explain", "mistakes", "time", "fixed", "test"]
Q = [{k: d[k] for k in order if k in d} for d in Q]
json.dump(Q, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(Q))
