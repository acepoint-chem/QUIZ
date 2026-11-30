import json
T="3.5 Corrosion"
out=[]
def Q(level,pattern,q,opts,ans,explain,mist,time=False):
    wrong=[i for i in range(4) if i!=ans]
    assert len(mist)==3
    d={"id":"","level":level,"topic":T,"pattern":pattern,"q":q,"options":opts,"answer":ans,"explain":explain,
       "mistakes":{str(i):m for i,m in zip(wrong,mist)}}
    if time: d["time"]=60
    out.append(d)
AR=["Both A and R are true, and R is the correct explanation of A.",
    "Both A and R are true, but R is not the correct explanation of A.",
    "A is true, but R is false.",
    "A is false, but R is true."]
def ARq(level,pattern,A,R,ans,explain,mist):
    Q(level,pattern,"Assertion (A): "+A+"\nReason (R): "+R,AR,ans,explain,mist)

# ---------------- EASY ----------------
Q("easy","silver tarnish = Ag₂S (black)",
"A silver anklet kept in a drawer for some months turns black. The black coating is mainly:",
["silver oxide","silver nitrate","silver sulphide","silver carbonate"],2,
"Silver reacts with sulphur compounds (such as hydrogen sulphide) present in air. This forms a black coating of silver sulphide, Ag₂S.",
["Most metals form oxides in air, so students guess oxide. Tip: silver blackens due to sulphur in air, not oxygen.",
 "Silver nitrate is a salt made in the lab from nitric acid; it does not form on ornaments. Tip: think of sulphur compounds in air.",
 "Carbonate coating is the copper story (green layer). Tip: silver → black sulphide; copper → green basic carbonate."])

Q("easy","copper green coat = basic copper carbonate (not CuO)",
"An old copper statue in a park has a green coating on it. This green substance is:",
["copper(II) oxide","basic copper carbonate","copper sulphate","copper chloride"],1,
"Copper reacts slowly with moist carbon dioxide in the air. It loses its shiny brown surface and gets a green coat of basic copper carbonate.",
["Copper(II) oxide is black, not green; it forms when copper is heated in air. Tip: green coat = basic copper carbonate.",
 "Copper sulphate solution is blue; it does not form on statues from air. Tip: the air supplies moist CO₂, so a carbonate forms.",
 "Chlorine is not a part of ordinary air. Tip: link the green coat to moist carbon dioxide."])

Q("easy","rusting needs both air and water",
"For iron to rust, it must be exposed to:",
["air only","water only","both air and water","carbon dioxide only"],2,
"Rusting of iron needs both air (oxygen) and water (moisture). If either one is absent, iron does not rust.",
["Many think rust is just an oxide so only air is needed. Tip: iron in dry air does not rust.",
 "Iron in boiled water with no dissolved air does not rust. Tip: both oxygen and moisture are required.",
 "Carbon dioxide is linked with the green coat on copper. Tip: iron needs oxygen and water."])

Q("easy","galvanising = zinc coating (not tin)",
"Galvanisation is a method of protecting iron and steel from rusting by coating them with a thin layer of:",
["tin","zinc","chromium","copper"],1,
"In galvanisation, iron or steel is given a thin coating of zinc. This keeps air and moisture away from the iron.",
["Tin plating is a different process (used for food cans). Tip: galvanising = zinc.",
 "Chromium coating is called chrome plating. Tip: galvanising is always zinc.",
 "Copper is not used to protect iron from rusting. Tip: remember 'galvanised iron = zinc-coated iron'."])

Q("easy","alloy is a homogeneous mixture, not compound",
"Brass is an alloy. It is best described as:",
["a compound of copper and zinc with a fixed formula","an element","a heterogeneous mixture of metals","a homogeneous mixture of metals"],3,
"An alloy is a homogeneous mixture of two or more metals, or a metal and a non-metal. Its composition can vary, so it is not a compound.",
["Students think metals 'combine' in alloys. Tip: alloys have no fixed formula; they are mixtures.",
 "Brass contains two metals, so it cannot be an element. Tip: copper + zinc = mixture.",
 "Brass looks the same throughout, so it is not heterogeneous. Tip: alloys are uniform (homogeneous) mixtures."])

Q("easy","amalgam = alloy with mercury",
"An alloy is called an amalgam if one of its metals is:",
["mercury","lead","tin","silver"],0,
"If one of the metals in an alloy is mercury, the alloy is called an amalgam.",
["Lead is present in solder, which is not an amalgam. Tip: amalgam = mercury.",
 "Tin is present in bronze and solder. Tip: only mercury makes an alloy an amalgam.",
 "Silver may be present in an amalgam, but it is mercury that makes it an amalgam. Tip: look for Hg."])

Q("easy","brass = Cu + Zn",
"Brass, used for making door handles and musical instruments, is an alloy of:",
["copper and tin","lead and tin","copper and zinc","iron and zinc"],2,
"Brass is an alloy of copper and zinc.",
["Copper and tin make bronze. Tip: brass has zinc, bronze has tin.",
 "Lead and tin make solder. Tip: brass is copper based.",
 "Iron coated with zinc is galvanised iron, not an alloy. Tip: brass = Cu + Zn."])

Q("easy","bronze = Cu + Sn",
"Bronze is an alloy of copper and:",
["zinc","tin","lead","nickel"],1,
"Bronze is an alloy of copper and tin.",
["Copper with zinc is brass. Tip: brass has zinc, bronze has tin.",
 "Lead with tin is solder. Tip: bronze is copper with tin.",
 "Nickel is present in stainless steel. Tip: bronze = Cu + Sn."])

Q("easy","solder = Pb + Sn (not Pb + Al)",
"Solder is an alloy of:",
["lead and aluminium","copper and tin","lead and tin","iron and chromium"],2,
"Solder is an alloy of lead and tin. It has a low melting point.",
["Aluminium is a common wrong guess with lead. Tip: solder = Pb + Sn.",
 "Copper and tin make bronze. Tip: solder contains lead.",
 "Iron and chromium (with nickel) make stainless steel. Tip: solder = lead + tin."])

Q("easy","stainless steel = Fe + Ni + Cr",
"Stainless steel is obtained by mixing iron with:",
["nickel and chromium","copper and zinc","lead and tin","mercury"],0,
"Stainless steel is made by mixing iron with nickel and chromium. It is hard and does not rust.",
["Copper and zinc make brass. Tip: stainless steel is iron-based.",
 "Lead and tin make solder. Tip: stainless steel = Fe + Ni + Cr.",
 "Mercury alloys are amalgams. Tip: Ni and Cr make steel 'stainless'."])

Q("easy","steel = Fe + small amount of C",
"Pure iron becomes hard and strong when it is mixed with a small amount of:",
["sulphur","carbon","zinc","mercury"],1,
"When iron is mixed with a small amount of carbon (about 0.05%), it becomes hard and strong. This is steel.",
["Sulphur is a non-metal but it is not added to make steel. Tip: steel = iron + a little carbon.",
 "Zinc is used to coat iron (galvanising), not to make steel. Tip: carbon hardens iron.",
 "Mercury forms amalgams, not steel. Tip: steel contains carbon."])

Q("easy","24-carat = pure gold",
"Pure gold is described as:",
["18 carat","20 carat","22 carat","24 carat"],3,
"Pure gold is called 24-carat gold. Lower carat numbers mean some other metal has been mixed in.",
["18 carat has only 18 parts gold out of 24. Tip: pure gold = 24 carat.",
 "20 carat is not pure; it has 4 parts of other metal. Tip: 24 carat = 100% gold.",
 "22 carat is used in jewellery but has 2 parts of silver or copper. Tip: pure = 24."])

Q("easy","22-carat gold alloyed with Ag or Cu",
"22-carat gold jewellery is made by mixing 22 parts of pure gold with 2 parts of:",
["zinc or tin","silver or copper","mercury","iron or nickel"],1,
"22-carat gold is an alloy of 22 parts of pure gold with 2 parts of either silver or copper. This makes it harder than pure gold.",
["Zinc and tin are used in brass and bronze. Tip: gold is alloyed with silver or copper.",
 "Mercury would make an amalgam, not jewellery gold. Tip: think Ag or Cu.",
 "Iron and nickel belong to stainless steel. Tip: 22 carat = Au + Ag/Cu."])

Q("easy","pure iron is soft and stretches when hot",
"Which statement about pure iron is correct?",
["It is very hard and brittle.","It is soft and stretches easily when hot.","It never rusts.","It is a liquid at room temperature."],1,
"Pure iron is very soft and stretches easily when hot. So iron is rarely used in its pure form; it is mixed with carbon or other metals.",
["Students mix up pure iron with cast iron or steel. Tip: pure iron is soft; steel is hard.",
 "Pure iron rusts readily in moist air. Tip: only alloys like stainless steel resist rusting.",
 "Mercury is the metal that is liquid at room temperature. Tip: iron is a solid."])

Q("easy","definition of corrosion",
"When the surface of a metal is slowly eaten away by substances around it, such as moisture and acids, the metal is said to:",
["corrode","sublime","be galvanised","be refined"],0,
"This slow attack on a metal surface by moisture, acids, gases and so on is called corrosion. Rusting of iron is one example.",
["Sublimation is a solid turning directly into vapour. Tip: corrosion = slow damage of a metal surface.",
 "Galvanising is a method of preventing corrosion, not corrosion itself. Tip: read the process carefully.",
 "Refining is purifying an impure metal. Tip: corrosion damages the metal, refining purifies it."])

Q("easy","list of rust-prevention methods",
"Which of the following does NOT help to prevent rusting of an iron article?",
["Chrome plating","Greasing","Keeping it in a damp place","Painting"],2,
"Painting, greasing and chrome plating keep air and moisture away from iron. Keeping iron in a damp place supplies moisture and speeds up rusting.",
["Chrome plating is a valid method listed in NCERT. Tip: find the option that adds moisture.",
 "Greasing forms a layer that keeps out air and water. Tip: damp places cause rust.",
 "Painting covers the iron surface. Tip: look for the condition that helps rust form."])

# ---------------- MEDIUM ----------------
TT=("A student takes three test tubes with clean iron nails:\nTube P: nails in ordinary tap water, tube corked, some air above water.\n"
    "Tube Q: nails in boiled distilled water with a layer of oil on top, tube corked.\nTube R: nails in dry air with anhydrous calcium chloride, tube corked.\n")
Q("medium","three-test-tube activity: which tube rusts",
TT+"After a few days, rust will be seen in:",
["tube P only","tubes P and Q","tubes P and R","all three tubes"],0,
"Only tube P has both air and water. Tube Q has water but no air (boiling removed dissolved air and oil stops it from coming back), and tube R has air but no moisture. So rust forms only in P.",
["Students see water in Q and think it will rust. Tip: boiled water under oil has no dissolved air.",
 "Students see air in R and think it will rust. Tip: anhydrous CaCl₂ removes moisture, so the air is dry.",
 "Students assume iron always rusts. Tip: rust needs both air and water together."])

Q("medium","purpose of boiling water",
"In the activity on rusting, why is the distilled water boiled before the iron nails are put in?",
["To kill germs in the water","To remove dissolved air from the water","To make the water warm so it reacts faster","To remove dissolved salts"],1,
"Boiling drives out the air dissolved in water. Then the nails get water but no oxygen, which shows that water alone cannot cause rusting.",
["Germs have nothing to do with rusting. Tip: ask what rusting needs — air and water.",
 "Warm water would speed up a reaction, not stop it. Tip: the aim is to remove oxygen.",
 "Distilled water has hardly any salts anyway. Tip: boiling removes dissolved gases."])

Q("medium","purpose of oil layer",
"In the rusting activity, a layer of oil is poured over the boiled water. The oil is used to:",
["absorb moisture from the air","stop air from dissolving in the water again","coat the nails like grease","make the nails rust faster"],1,
"After boiling, air can dissolve back into the cooling water. The oil layer floats on top and prevents air from dissolving again.",
["Absorbing moisture is the job of anhydrous calcium chloride. Tip: oil acts as a barrier on the water surface.",
 "Oil floats on water and does not reach the nails at the bottom. Tip: its job is to keep air out of the water.",
 "Oil keeps air away, so it slows rusting. Tip: barriers prevent rust."])

Q("medium","purpose of anhydrous CaCl₂",
"Anhydrous calcium chloride is placed in one test tube of the rusting activity because it:",
["removes oxygen from the air","absorbs moisture and keeps the air dry","reacts with iron to coat it","gives off oxygen"],1,
"Anhydrous calcium chloride absorbs moisture. So the nails get air but no water, and they do not rust.",
["A common slip: thinking CaCl₂ removes oxygen. Tip: it is a drying agent; oxygen is still there.",
 "CaCl₂ does not coat iron. Tip: it only removes water vapour from the air.",
 "CaCl₂ does not release oxygen. Tip: anhydrous = without water; it absorbs water."])

Q("medium","choose prevention method for object (bicycle chain, taps, gates)",
"Which method is most suitable to protect the chain of a bicycle from rusting?",
["Painting","Oiling or greasing","Galvanising once a year","Keeping it covered with wet cloth"],1,
"A bicycle chain has moving parts that rub against each other. Oiling or greasing keeps out air and moisture and also lets the chain move smoothly; paint would rub off.",
["Painting suits fixed objects like gates, but on a moving chain it cracks and rubs off. Tip: moving parts need oil or grease.",
 "Galvanising a chain again and again is not practical. Tip: choose a simple method that suits moving parts.",
 "A wet cloth supplies moisture and causes rusting. Tip: keep moisture away."])

Q("medium","choose prevention method for object (bicycle chain, taps, gates)",
"Bathroom taps and car door handles made of iron or steel are given a shiny, rust-proof finish by:",
["chrome plating","oiling","painting","alloying with mercury"],0,
"Chrome plating coats the article with a thin, shiny layer of chromium. It prevents rusting and gives a bright finish.",
["Oil would make taps and handles greasy to touch. Tip: shiny metallic finish = chrome plating.",
 "Paint does not give a metallic shine. Tip: think of the bright chromium layer.",
 "Mercury alloys are amalgams and are not used for this. Tip: chromium gives the shine."])

Q("medium","galvanised iron protected even when coating broken",
"A galvanised iron bucket gets a deep scratch through its zinc coating. What happens to the exposed iron?",
["It rusts very quickly, faster than ordinary iron.","It is still protected from rusting.","It turns into zinc.","It becomes an alloy of zinc and iron."],1,
"A galvanised article is protected against rusting even if the zinc coating is broken. This is a special advantage of galvanising over painting.",
["Students treat zinc like paint, which fails when scratched. Tip: galvanised iron stays protected even when the coating breaks.",
 "Iron cannot change into another element. Tip: zinc protects the iron; it does not convert it.",
 "Galvanising is a coating, not alloy making. Tip: the zinc layer protects the iron."])

Q("medium","solder used for wires: low m.p.",
"An electrician uses solder to join two electrical wires. Solder is chosen because:",
["it has a low melting point","it is harder than steel","it does not conduct electricity","it is an amalgam"],0,
"Solder, an alloy of lead and tin, has a low melting point. It melts easily, flows into the joint and sets to hold the wires together.",
["Hardness is not the reason; a soldering iron must melt it. Tip: easy melting matters.",
 "Solder is a metal alloy and conducts electricity; a non-conducting joint would break the circuit. Tip: the joint must conduct.",
 "Solder contains no mercury. Tip: solder = lead + tin."])

Q("medium","copper not brass for wiring: alloy has lower conductivity",
"Electrical wires in a house are made of pure copper and not brass, because:",
["brass is a poorer conductor of electricity than copper","brass rusts very fast","brass is a compound","brass melts at room temperature"],0,
"The electrical conductivity of an alloy is less than that of the pure metal. Brass and bronze are not good conductors, so pure copper is used for circuits.",
["Brass does not rust; rusting is for iron. Tip: compare conductivity of alloy and pure metal.",
 "Brass is an alloy (a mixture), not a compound. Tip: alloys conduct less well than pure metals.",
 "Brass is a solid at room temperature. Tip: the issue is conductivity."])

Q("medium","22-carat preferred: 24-carat too soft",
"Jewellers usually make ornaments from 22-carat gold rather than 24-carat gold because 24-carat gold is:",
["too hard to shape","too soft","a poor conductor","easily corroded"],1,
"Pure (24-carat) gold is very soft, so ornaments made from it bend and wear out easily. Adding a little silver or copper makes it harder.",
["It is the opposite: pure gold is soft. Tip: alloying makes gold harder.",
 "Conductivity does not matter for ornaments. Tip: think of strength.",
 "Gold does not corrode easily; that is why it stays shiny. Tip: softness is the problem."])

Q("medium","carat to percentage of gold",
"An 18-carat gold chain contains what percentage of gold by mass?",
["18%","75%","82%","90%"],1,
"Pure gold is 24 carat. So 18-carat gold has 18 parts gold in 24 parts. Percentage = 18/24 × 100 = 75%.",
["Students treat the carat number as a percentage. Tip: carat is parts out of 24.",
 "This comes from 100 − 18. Tip: divide by 24, not subtract from 100.",
 "This is a guess close to 22-carat gold (about 91.7%). Tip: 18 ÷ 24 × 100."],time=True)

Q("medium","stainless steel for kitchen use: does not rust",
"Kitchen sinks and spoons are often made of stainless steel mainly because it:",
["does not rust easily","is a very good conductor of electricity","is lighter than aluminium","is pure iron"],0,
"Stainless steel is an alloy of iron with nickel and chromium. It is hard and does not rust, so it is good for articles that stay in contact with water.",
["Conductivity is not important for a sink. Tip: think of constant contact with water.",
 "Stainless steel is heavier than aluminium. Tip: its key property is rust resistance.",
 "Pure iron would rust in a sink. Tip: stainless steel is an alloy."])

Q("medium","gas responsible for silver/copper tarnish",
"Silver articles blacken faster in cities where the air contains more:",
["nitrogen","oxygen","hydrogen sulphide (sulphur compounds)","water vapour only"],2,
"Silver reacts with sulphur compounds such as hydrogen sulphide in the air to form black silver sulphide. More such gases mean faster blackening.",
["Nitrogen is quite unreactive. Tip: the black coat is a sulphide.",
 "Silver does not react with oxygen in air at room temperature. Tip: look for sulphur.",
 "Water vapour alone does not make silver black. Tip: Ag₂S needs sulphur."])

Q("medium","gas responsible for silver/copper tarnish",
"A shiny copper vessel loses its brown shine and develops a green coat. This is due to reaction of copper with:",
["moist carbon dioxide in the air","dry oxygen only","hydrogen sulphide","nitrogen"],0,
"Copper reacts with moist carbon dioxide in air and slowly forms a green coat of basic copper carbonate.",
["Heating copper in dry oxygen gives black copper oxide, not a green coat. Tip: green = carbonate, so CO₂ is involved.",
 "Hydrogen sulphide is the gas that blackens silver. Tip: copper's green coat comes from moist CO₂.",
 "Nitrogen does not react with copper at room temperature. Tip: think of carbonate."])

Q("medium","why paint prevents rust",
"Painting an iron gate prevents it from rusting because the paint:",
["changes iron into a non-metal","keeps air and moisture away from the iron surface","makes iron more reactive","reacts with rust and dissolves it"],1,
"Paint forms a layer over the iron. This stops air and moisture from reaching the iron, so rust cannot form.",
["Paint cannot change an element into another. Tip: paint is just a barrier.",
 "A more reactive iron would rust faster. Tip: paint protects by covering.",
 "Paint does not remove rust that has already formed. Tip: it prevents contact with air and water."])

Q("medium","rusting is oxidation",
"Rusting of iron is an example of:",
["reduction, as iron loses oxygen","oxidation, as iron combines with oxygen","neutralisation","decomposition"],1,
"During rusting, iron slowly combines with oxygen in the presence of water. Gain of oxygen is oxidation, so rusting is an oxidation reaction.",
["Iron gains oxygen, it does not lose it. Tip: gain of oxygen = oxidation.",
 "Neutralisation is acid + base. Tip: rusting is iron + oxygen + water.",
 "Decomposition breaks one substance into many. Tip: in rusting iron combines with oxygen."])

Q("medium","incorrect statement about corrosion products",
"Which of the following statements is INCORRECT?",
["Silver turns black due to formation of silver sulphide.","Iron develops a reddish-brown coat called rust.","The green coat on copper is copper(II) oxide.","Corrosion slowly damages metal articles."],2,
"The green coat on copper is basic copper carbonate, formed by reaction with moist CO₂. Copper(II) oxide is black. The other statements are correct.",
["This is a correct statement about silver. Tip: look for the wrong name of a product.",
 "Rust is indeed reddish brown. Tip: check the copper statement.",
 "Corrosion does damage metal objects (cars, bridges, railings). Tip: the incorrect one names the wrong copper product."])

Q("medium","anodising of aluminium",
"Anodising is a method used mainly to protect:",
["aluminium, by forming a thick oxide layer on it","iron, by coating it with zinc","silver, by coating it with oil","copper, by mixing it with tin"],0,
"Anodising forms a thick layer of aluminium oxide on aluminium articles. This layer protects the metal from further corrosion.",
["Zinc coating on iron is galvanising. Tip: anodising is linked to aluminium oxide.",
 "Oil coating is not anodising. Tip: anodising builds up an oxide layer.",
 "Copper + tin is bronze, an alloy. Tip: anodising is a surface oxide layer on aluminium."])

Q("medium","alloy preparation by melting and dissolving",
"How is an alloy usually prepared?",
["By heating the metal ores together with carbon","By first melting the primary metal and then dissolving the other elements in it in definite proportions, then cooling","By passing electricity through a mixture of metal salts","By hammering two metal sheets together"],1,
"An alloy is prepared by melting the primary metal and dissolving the other elements in it in definite proportions. The melt is then cooled to room temperature.",
["Heating ores with carbon is reduction during extraction. Tip: alloys start from molten metal.",
 "Electrolysis of salts is used for extraction and refining. Tip: alloy making needs melting and mixing.",
 "Hammering sheets only joins them; it does not mix them evenly. Tip: alloys are homogeneous, so they are mixed in molten state."])

# ---------------- HARD ----------------
ARq("hard","A-R galvanising reason",
"An iron gate coated with zinc remains protected from rusting even after the zinc layer is scratched.",
"Zinc is less reactive than iron.",2,
"A is true: a galvanised article is protected even if the zinc coating is broken. R is false: zinc is more reactive than iron, not less (zinc displaces iron from its salt solution).",
["Students accept both because the topic is familiar. Tip: check R against the reactivity series — Zn is above Fe.",
 "Here R is actually false, so it cannot be 'true but unrelated'. Tip: Zn is more reactive than Fe.",
 "A is a standard NCERT fact and is true. Tip: galvanised iron stays protected even when scratched."])

ARq("hard","A-R alloy mixture vs compound",
"Brass is a mixture and not a compound.",
"The proportion of copper and zinc in brass can be varied.",0,
"A compound has a fixed composition, while a mixture does not. Since the ratio of copper and zinc in brass can vary, brass is a (homogeneous) mixture. So R explains A.",
["Students fail to link variable composition with mixtures. Tip: variable composition is exactly why it is a mixture.",
 "Students think alloys are compounds. Tip: alloys are homogeneous mixtures.",
 "Some think brass has a fixed formula. Tip: brass composition varies, so R is true."])

ARq("hard","A-R conductivity of alloy",
"Copper wires, and not bronze wires, are used in household electric circuits.",
"The electrical conductivity of an alloy is less than that of its pure metal.",0,
"Bronze is an alloy of copper and tin, and alloys conduct electricity less well than the pure metal. So pure copper is preferred for circuits, and R explains A.",
["Students don't see the link. Tip: the reason copper is chosen is exactly its higher conductivity than the alloy.",
 "R is a standard NCERT fact. Tip: alloys have lower conductivity and lower melting points.",
 "A is true; household wires are copper. Tip: check what is actually used at home."])

ARq("hard","A-R role of CaCl₂",
"Iron nails kept in a corked tube with anhydrous calcium chloride do not rust.",
"Anhydrous calcium chloride absorbs oxygen from the air in the tube.",2,
"A is true because the nails get no moisture. R is false: anhydrous calcium chloride absorbs moisture, not oxygen; the air in the tube still has oxygen.",
["Students accept R because 'something is removed'. Tip: CaCl₂ is a drying agent — it removes water.",
 "R is false, so this option cannot apply. Tip: check what CaCl₂ absorbs.",
 "A is true; dry air cannot rust iron. Tip: rusting needs moisture too."])

ARq("hard","A-R 24-carat jewellery",
"Most gold ornaments are made of 24-carat gold.",
"Pure gold is very soft.",3,
"A is false: most ornaments are made of 22-carat gold, because pure 24-carat gold is very soft. R is true.",
["Students feel 'pure is best'. Tip: pure gold is too soft for ornaments.",
 "A is false, so neither 'both true' option fits. Tip: ornaments use 22-carat gold.",
 "Students mark A true by habit. Tip: R is the true statement here, A is false."])

ARq("hard","A-R true but unrelated reason (silver)",
"Silver articles become black after some time when exposed to air.",
"Silver is one of the best conductors of electricity.",1,
"Both statements are true. But blackening is due to reaction with sulphur compounds in air forming silver sulphide; electrical conductivity has nothing to do with it.",
["Both are true facts, so students link them. Tip: ask 'does R cause A?' — conductivity does not cause tarnishing.",
 "R is a true fact about silver. Tip: silver and copper are the best conductors.",
 "A is true; silver tarnishes in air. Tip: check each statement separately first."])

ARq("hard","A-R solder melting point",
"Solder is used for welding electrical wires together.",
"Solder has a higher melting point than both lead and tin.",2,
"A is true. R is false: an alloy has a lower melting point than its pure metals, so solder melts more easily than lead or tin, which makes it useful for joining wires.",
["Students assume alloys are 'stronger' so melt at higher temperature. Tip: alloys have lower melting points.",
 "R is false, so it cannot be a true-but-unrelated reason. Tip: low melting point is solder's key property.",
 "A is true; solder joins electrical wires. Tip: only R is wrong here."])

Q("hard","statement combo on rusting activity",
"Consider these statements about the three-test-tube activity on rusting:\n(i) Nails in tap water with air above them rust.\n(ii) Nails in boiled water covered with oil rust because water is present.\n(iii) Nails with anhydrous calcium chloride do not rust because the air is dry.\n(iv) The activity shows that both air and water are needed for rusting.\nThe correct statements are:",
["(i), (iii) and (iv)","(i) and (ii) only","(ii), (iii) and (iv)","(i), (ii), (iii) and (iv)"],0,
"Statement (ii) is wrong: boiled water under oil has no dissolved air, so the nails do not rust. Statements (i), (iii) and (iv) are correct.",
["Students miss that tube with CaCl₂ also teaches something. Tip: (iii) and (iv) are both correct.",
 "Students think water alone causes rust. Tip: boiled water has no dissolved oxygen.",
 "Students mark everything that mentions the activity. Tip: check (ii) — no air means no rust."])

Q("hard","statement combo on alloys",
"Which of the following statements are correct?\n(i) Alloys generally have lower melting points than their pure metals.\n(ii) An alloy of mercury with another metal is called an amalgam.\n(iii) Stainless steel contains iron, nickel and chromium.\n(iv) Bronze is an alloy of copper and zinc.",
["(i) and (iv) only","(i), (ii) and (iii)","(ii), (iii) and (iv)","(iii) and (iv) only"],1,
"Statements (i), (ii) and (iii) are correct. Statement (iv) is wrong: bronze is copper + tin; copper + zinc is brass.",
["Students accept (iv) by mixing up brass and bronze. Tip: bronze has tin.",
 "Students include (iv). Tip: copper + zinc is brass.",
 "Students doubt (i) thinking alloys are 'stronger' in every way. Tip: alloys melt at lower temperatures."])

Q("hard","identify metals A/B/C from corrosion clues",
"Three metal articles are kept outdoors for a long time:\nArticle A, shiny reddish-brown, develops a green coat.\nArticle B, shiny white, turns black.\nArticle C, grey, gets flaky reddish-brown deposits in rainy weather.\nA, B and C are respectively made of:",
["iron, silver, copper","copper, silver, iron","silver, copper, iron","copper, iron, silver"],1,
"Copper (reddish brown) gets a green coat of basic copper carbonate. Silver (white) turns black due to silver sulphide. Iron forms reddish-brown flaky rust in moist air.",
["Students link 'reddish-brown' with iron at first sight. Tip: reddish-brown metal is copper; reddish-brown deposit is rust on iron.",
 "Students swap silver and copper. Tip: green coat = copper; black coat = silver.",
 "Students swap iron and silver. Tip: white metal turning black = silver."],time=True)

Q("hard","modified activity (oil omitted) prediction",
"A student repeats the rusting activity but forgets to pour oil over the boiled water. The tube is left open for a week. Which observation is expected?",
["No rust forms in this tube, since the water was boiled.","Rust forms in this tube, as air dissolves again in the water.","The nails dissolve completely in the water.","A green coat forms on the nails."],1,
"Boiling only removes air for a while. Without the oil layer, air dissolves back into the cooling water, so the nails get both air and water and rust.",
["Students think boiling removes air permanently. Tip: the oil layer is what keeps air out.",
 "Iron does not dissolve in water; it only rusts slowly. Tip: expect reddish-brown rust.",
 "Green coat is the copper story. Tip: iron gives reddish-brown rust."])

Q("hard","mass of gold in carat ornament",
"A 22-carat gold ring has a mass of 12 g. What is the mass of pure gold in it?",
["10 g","11 g","12 g","22 g"],1,
"22-carat gold has 22 parts gold in 24 parts. Mass of gold = 22/24 × 12 g = 11 g. The remaining 1 g is silver or copper.",
["This uses 20 parts or a guess. Tip: multiply 12 by 22/24.",
 "Students think jewellery gold is pure. Tip: 22-carat has 2 parts of other metal.",
 "Students mix the carat number with grams. Tip: carat is parts out of 24, not mass."],time=True)

Q("hard","match alloys with uses",
"Match each alloy with a suitable use:\nAlloy: (P) Solder (Q) Stainless steel (R) Brass (S) 22-carat gold\nUse: (1) cooking utensils (2) joining electric wires (3) ornaments (4) door handles and musical instruments\nThe correct matching is:",
["P–2, Q–1, R–4, S–3","P–4, Q–1, R–2, S–3","P–2, Q–4, R–1, S–3","P–1, Q–2, R–4, S–3"],0,
"Solder has a low melting point, so it joins wires. Stainless steel does not rust, so it suits utensils. Brass is used for handles and musical instruments. 22-carat gold is used for ornaments.",
["Students swap solder and brass. Tip: solder's low melting point suits wire joints.",
 "Students swap stainless steel and brass. Tip: utensils need rust resistance.",
 "Students swap solder and stainless steel. Tip: you cook in steel, you join wires with solder."])

Q("hard","match objects with prevention methods",
"Match each object with the most suitable method of protection:\nObject: (P) iron window grill (Q) sewing machine moving parts (R) iron water tank and pipes (S) shiny car bumper\nMethod: (1) chrome plating (2) galvanising (3) oiling (4) painting\nThe correct matching is:",
["P–4, Q–2, R–3, S–1","P–3, Q–4, R–2, S–1","P–4, Q–3, R–2, S–1","P–1, Q–3, R–2, S–4"],2,
"A grill is fixed and can be painted. Moving machine parts need oil. Water tanks and pipes are galvanised so that they stay protected even if scratched. Bumpers are chrome plated for a shiny, rust-proof finish.",
["Students swap oiling and galvanising. Tip: moving parts need oil.",
 "Students swap painting and oiling. Tip: oil on a grill would collect dust; paint suits fixed objects.",
 "Students swap painting and chrome plating. Tip: shine is the clue for chrome."])

Q("hard","observation disproving 'only air needed'",
"Rehana says, 'Rust is an oxide of iron, so iron needs only air to rust.' Which observation from the test-tube activity proves her wrong?",
["Nails in tap water with air above them rust.","Nails in dry air with anhydrous calcium chloride do not rust.","Nails in boiled water under oil do not rust.","Nails rust faster in summer."],1,
"The tube with anhydrous calcium chloride contains air (oxygen) but no moisture, and the nails do not rust. This shows that air alone is not enough; water is also needed.",
["This only shows rusting happens with air and water. Tip: to disprove 'only air', find a tube with air but no water.",
 "This tube has water but no air, so it disproves 'only water is needed'. Tip: you need the dry-air tube.",
 "This is not an observation from the activity. Tip: use the controlled tube with dry air."])

Q("hard","observation disproving 'only water needed'",
"Arjun claims that iron rusts whenever it is in water. Which set-up best tests and disproves his claim?",
["Iron nails in tap water, tube left open","Iron nails in dry air with anhydrous calcium chloride","Iron nails in freshly boiled distilled water with an oil layer, tube corked","Iron nails painted and kept in rain"],2,
"In freshly boiled water under oil, the nails are fully in water but there is no dissolved air. They do not rust, which shows water alone cannot cause rusting.",
["Here both air and water are present, so nails rust; it does not test the claim. Tip: remove air but keep water.",
 "This set-up has no water at all. Tip: to test 'water alone', water must be present and air absent.",
 "Paint keeps water away, so water is not acting on the iron. Tip: the iron must be in contact with water."])

Q("hard","identify alloys from constituent clues",
"Metal M is reddish brown and is used for electrical wiring. Alloy X contains M and zinc. Alloy Y contains M and tin. Which statement is correct?",
["X is bronze and Y is brass; both conduct better than M.","X is brass and Y is bronze; both conduct electricity less well than M.","X is solder and Y is brass; both have higher melting points than M.","X is brass and Y is an amalgam; both are compounds."],1,
"M is copper. Copper + zinc is brass (X) and copper + tin is bronze (Y). Alloys conduct electricity less well than the pure metal.",
["Students swap brass and bronze and think alloys conduct better. Tip: brass has zinc; alloys conduct less.",
 "Solder is lead + tin, and alloys have lower melting points. Tip: both clues are wrong here.",
 "An amalgam needs mercury, and alloys are mixtures, not compounds. Tip: no Hg here."],time=True)

for i,d in enumerate(out,1): d["id"]=f"c10-3-P5-{i:02d}"
for d in out:
    o=d["options"]; assert len(o)==4 and len(set(o))==4 and 0<=d["answer"]<=3
    assert set(d["mistakes"])=={str(i) for i in range(4)}-{str(d["answer"])}
json.dump(out,open('/home/claude/quiz/qgen/cbse10/c10-3/q-5.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out),Counter(d["level"] for d in out),Counter(d["answer"] for d in out))
