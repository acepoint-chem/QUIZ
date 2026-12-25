# puts questions.json into JEE Main > Chemical Bonding (m03-bond) as topic-wise practice; safe to re-run
import json,re
p='../../index.html'; s=open(p,encoding='utf8').read(); i=s.index('{"id": "m03-bond"'); j=s.index('"qs": [',i); k=s.index('"jpyq"',i); assert j<k
new=json.load(open('questions.json')); old,_=json.JSONDecoder().raw_decode(s[j+6:])
ids={q['id'] for q in new}; qs=[q for q in old if q['id'] not in ids]+new
end=j+6+json.JSONDecoder().raw_decode(s[j+6:])[1]
s=s[:j+6]+'[\n'+',\n'.join('      '+json.dumps(q,ensure_ascii=False) for q in qs)+'\n    ]'+s[end:]
open(p,'w',encoding='utf8').write(s); print(len(old),'->',len(qs))
