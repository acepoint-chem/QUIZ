import sys,importlib,re,json
from kw import miss
m=importlib.import_module(sys.argv[1]); P=m.P; ok=1
for q in P:
    for k in q.get('keywords',[]):
        if miss(q['answer'].replace('S_N','SN'),k): print('KW',q['id'],q['q'][:40],'|',k); ok=0
    body=re.sub('S_?N[12]','',' '.join(str(q.get(k,'')) for k in('q','options','answer','explain','traps','keywords','ways')))
    for x in re.finditer(r'(?:Cl|Br|Na|H|C|N|O|F|P|S|I|K|\)|\])\d|\^|->|\.\.(?!\.)|undefined|₁ and',body): print('RAW',q['id'],body[max(0,x.start()-15):x.end()+12]); ok=0
import collections
print(len(P),'questions; asked>1:',sum(len(q['asked'])>1 for q in P),collections.Counter(q['topic'] for q in P),'ok' if ok else 'FIX')
