import re
from kwalt import kwfix
EL='Cl|Br|Na|Ca|Mg|Fe|Al|Ag|Mn|Cu|Pb|Ba|Mo|Cr|Hg|Zn|Ni|Pd|Pt|Si|Sn|Sb|Co|H|C|N|O|F|S|P|B|D|I|K|X'
SUB=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'); SUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
def c(s):
    s=s.replace('sp2','sp²').replace('sp3','sp³');s=re.sub(r'S_?N([12])(?!\d)',lambda m:'S_N'+'①②'[int(m[1])-1],s)
    s=re.sub(r'\^(\d+[+-](?!\d)|[+-]\d+|\d+|[+-])',lambda m:m[1].translate(SUP),s)
    s=re.sub(r'((?:'+EL+r')|[)\]])(\d+)',lambda m:m[1]+m[2].translate(SUB),s)
    return s.replace('①','1').replace('②','2')
T=['Classification and Naming','Preparation','Physical Properties','SN1 and SN2 Reactions','Elimination and Reactions with Metals','Reactions of Haloarenes','Polyhalogen Compounds']
NM,PR,PH,SN,EM,HA,PO=range(7)
IC=lambda x:[f'img/cbse/{i}.webp' for i in ([x] if isinstance(x,str) else x)]
class Set:
    """kind: ncert | exemplar | pyq"""
    def __init__(s): s.L=[]
    def add(s,id_,d,img=None,aimg=None):
        o={'id':id_}
        for k,v in d.items():
            if v is None or v==[]: continue
            if k in('q','answer','explain') and isinstance(v,str): v=c(v)
            if k in('options','traps'): v=[c(x) for x in v]
            if k=='keywords': v=[c(kwfix(x)).replace('S_N','SN') for x in v]
            if k=='mistakes': v={a:c(b) for a,b in v.items()}
            o[k]=v
        if img: o['img']=IC(img)
        if aimg: o['aimg']=IC(aimg)
        s.L.append(o)
AR4=['Both A and R are correct, and R explains A.','Both A and R are correct, but R does not explain A.','A is correct but R is incorrect.','A is incorrect but R is correct.']
