import re
EL='Cl|Br|Na|Ca|Mg|Fe|Al|Ag|Mn|Cu|Pb|Ba|Mo|Cr|Hg|Zn|Ni|Pd|Pt|Si|Sn|Sb|Co|Sr|Sc|Ti|Rb|Au|H|C|N|O|F|S|P|B|D|I|K|X|V'
SUB=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'); SUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
def c(s):
    s=re.sub(r'(?<!d)sp([23])',lambda m:'sp'+m[1].translate(SUP),s)
    s=re.sub(r'S_?N([12])(?!\d)',lambda m:'S_N'+'①②'[int(m[1])-1],s)
    s=re.sub(r'\^(\d+[+-](?!\d)|[+-]\d+|\d+|[+-])',lambda m:m[1].translate(SUP),s)
    s=re.sub(r'((?:'+EL+r')|[)\]])(\d+)',lambda m:m[1]+m[2].translate(SUB),s)
    return s.replace('①','1').replace('②','2')
NAMES={'1':'Some Basic Concepts of Chemistry','2':'Structure of Atom','3':'Classification of Elements and Periodicity in Properties','4':'Chemical Bonding and Molecular Structure','5':'Thermodynamics','6':'Equilibrium','7':'Redox Reactions','8':'Organic Chemistry: Some Basic Principles and Techniques','9':'Hydrocarbons',
'sol':'Solutions','el':'Electrochemistry','kin':'Chemical Kinetics','df':'The d- and f-Block Elements','co':'Coordination Compounds','hx':'Haloalkanes and Haloarenes','al':'Alcohols, Phenols and Ethers','ald':'Aldehydes, Ketones and Carboxylic Acids','am':'Amines','bio':'Biomolecules','pr':'Practical Chemistry'}
ORDER=list(NAMES)
class Bank:
    def __init__(s,pre): s.pre=pre; s.L={}
    def put(s,ch,id_,o,q,ex,key,traps,also,aimg):
        o={'id':id_,**{k:v for k,v in o.items() if v is not None}}; o['q']=c(q)
        e=ex+('\nKey idea: '+key if key else '')
        o['explain']=c(e)
        if also:  # same question in another year: 'Asked N times' badge
            part=re.match(r'\((\w)\) ',also); m=re.search(r'(20\d\d) \((.*)\)$',also)
            o['asked']=[[o['year'],f"Q{o['qno']}"+(f' (part {part[1]})' if part else '')],[int(m[1]),m[2]]]
        if traps: o['traps']=[c(t) for t in ([traps] if isinstance(traps,str) else traps)]
        if aimg: o['aimg']=[f'img/kar/{aimg}.webp']
        s.L.setdefault(ch,[]).append(o)
    def M(s,ch,y,no,t,lv,q,opts,a,ex,key=None,traps=None,also=None,fixed=None,paper=None,time=70):
        assert len(opts)==4==len(set(opts)),(y,no)
        s.put(ch,f'{s.pre}{y%100}-{no:02d}',dict(year=y,paper=paper,qno=no,topic=t,level=lv,marks=1,time=time,options=[c(x) for x in opts],answer=a,fixed=fixed),q,ex,key,traps,also,None)
    def W(s,ch,y,no,t,lv,mk,q,a,kw,ex,also=None,aimg=None,sfx=''):
        s.put(ch,f'{s.pre}{y%100}-{no:02d}{sfx}',dict(year=y,qno=no,topic=t,level=lv,marks=mk,type='written',answer=c(a),keywords=[c(k).replace('S_N','SN') for k in kw]),q,ex,None,None,also,aimg)
    def N(s,ch,y,no,t,lv,q,ans,rng,ex,key=None,paper=None,time=90):
        s.put(ch,f'{s.pre}{y%100}-{no:02d}',dict(year=y,paper=paper,qno=no,topic=t,level=lv,time=time,type='num',answer=ans,range=rng),q,ex,key,None,None,None)
