import json,re,difflib,collections
A=json.load(open('seg.json'))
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
def norm(q): 
    q=re.sub(r'(?m)^.*(P\.? ?T\.? ?O|Page \d|\^5\d|\d+/[1-7SCB]/\d).*$','',q); return re.sub(r'[^a-z0-9]+',' ',q.lower().split('section')[0] if False else q.lower()).split()
def ser(b):
    m=re.match(r'(Q\d{4}C?)__56-?(B|[1-7SC])(?:-(B|[1-7S]))?',b); s=m[2]
    if 'B-' in b or '-B' in b: s='B' 
    return m[1][1:],s
B=[]
for b,Q in A.items():
    y,s=ser(b); st=re.search(r'56-(?:[1-7SC])-(\d)',b)
    for n,q in Q.items():
        q=re.sub(r'(?m)^\s*(\{\}|.*\[ ?P\.? ?T\.? ?O.*|\W*56/\S+\W*\d*\W*)$\n?','',q)
        q=re.sub(r'\n?\s*SE[CG]T[I1]ON\s*[-–—. ]*\s*[A-E]\b[\s\S]*$','',q)
        q=re.split(r'\n[^\n]*For Questions? number|\n\s*Questions? (?:number|No)', q)[0] if n!='0' else q
        B.append(dict(y=y,s=s,set=st[1] if st else '',n=int(n),q=re.sub(r'[ \t]{3,}','   ',q).strip()))
for r in B: r['w']=norm(r['q']); r['k']=[k for k,v in K.items() if v.search(r['q'])]
# cluster near-identical
C=[]
for r in B:
    sw=set(r['w']); best=None;bs=0
    for c in C:
        r0=c[0]; t=set(r0['w']); 
        if not sw or not t: continue
        j=len(sw&t)/len(sw|t)
        if j>.62 and j>bs:
            if difflib.SequenceMatcher(None,r['w'],r0['w'],autojunk=False).ratio()>.72: best=c;bs=j
    if best: best.append(r)
    else: C.append([r])
json.dump([[{k:v for k,v in r.items() if k!='w'} for r in c] for c in C],open('clusters.json','w'),ensure_ascii=False)
print(len(B),'questions',len(C),'distinct'); print(collections.Counter(k for c in C for k in c[0]['k'])); print('untagged',sum(not c[0]['k'] for c in C))
