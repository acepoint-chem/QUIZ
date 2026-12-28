import re
K={
'soln':r"raoult|vapou?r pressure|osmotic|osmosis|molal(?!it?y of cu)|freezing point|boiling point of (?:a |the )?(?:solution|water)|van.?t hoff|henry|azeotrop|ideal solution|colligative|k ?f ?=|molality|hypertonic|hypotonic|isotonic|elevation|depression|mole fraction|kH\b|deviation from",
'electro':r"electroly|electrode|faraday|cell potential|\bemf\b|e\.m\.f|conductiv|nernst|galvanic|kohlrausch|fuel cell|corrosion|battery|E.?cell|Λ|limiting molar|leclanch|mercury cell|\bcell\b(?!s| wall)",
'kinet':r"half.?life|order of (?:the )?reaction|rate constant|rate law|activation energy|arrhenius|first order|zero order|molecularity|rate of (?:the )?reaction|pseudo|t1/2|catalyst .{0,40}(?:energy|rate)|collision|\bEa\b|rate expression",
'dblock':r"transition (?:metal|element)|lanth|actin|KMnO4|K2Cr2O7|permanganate|dichromate|oxidation states?.{0,60}(?:Mn|series|show)|mischmetal|interstitial|3d series|d.block|f.block|Cr2\+|Mn3\+|MnO4|zirconium|Zr\b|enthalpy of atomi[sz]ation|paramagnetic|magnetic moment|chromite",
'coord':r"coordination|ligand|complex|crystal field|t2g|hybridi[sz]ation and|IUPAC name.{0,40}\[|linkage isomer|ionisation isomer|chelat|\[Co|\[Fe|\[Ni|\[Cr|\[Pt|ambident|spin|Δo|homoleptic|werner|secondary valenc|EDTA|\ben\)",
'halo':r"halide|haloalkane|haloarene|S ?N ?[12I]\b|chlorobenzene|bromo|iodo|chloroform|CHCl3|racemi[sc]|enantiomer|chiral|optically|grignard|freon|DDT|wurtz|fittig|finkelstein|swarts|vinyl chloride|benzyl chloride|chloro|saytzeff|nucleophilic substitution|sandmeyer|p,p|–Cl|–Br|-Br|-Cl",
'alc':r"phenol|alcohol|ether|ethanol|methanol|propanol|butan.?\d?.?ol|anisole|reimer|kolbe|williamson|salicyl|aspirin|lucas|hydroboration|cumene|picric|methoxy|ethoxy|glycol|OH",
'carb':r"aldehyde|ketone|carboxylic|acetone|benzaldehyde|aldol|cannizzaro|clemmensen|wolff|tollen|fehling|acetophenone|propanon|ethanal|propanal|butan-?2-?one|pentan-?\d-?one|rosenmund|hell.?volhard|HVZ|etard|semicarb|oxime|benzoic|ethanoic|acetic|carbonyl|2, ?4-?DNP|stephen|gatterman|decarbox|CHO|COOH",
'amine':r"amine|aniline|diazo|hofmann|hinsberg|carbylamine|gabriel|coupling|NH ?2|azo dye|pKb|isocyanide|acetanilide|nitrobenzene|methylami|phthalimide|zwitter",
'bio':r"glucose|protein|vitamin|amino acid|dna|rna|nucleo|carbohydrate|sucrose|starch|cellulose|peptide|glycosid|denatur|lactose|maltose|fructose|glycogen|helix|anomer|invert sugar|reducing sugar|enzyme|insulin|hormone",
}
K={k:re.compile(v,re.I) for k,v in K.items()}
