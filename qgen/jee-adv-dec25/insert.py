# puts questions.json into the JEE Advanced chapters as topic-wise practice (no ladder rung); safe to re-run. Pictures: PNG -> img/jee/*.webp
import json,glob,os
from PIL import Image
R='../../';p=R+'index.html'; s=open(p,encoding='utf8').read(); D=json.JSONDecoder(); N=json.load(open('questions.json')); c0=s.index('const CHAPTERS = ')
for ch,new in N.items():
    i=s.index('"id": "%s"'%ch,c0) if '"id": "%s"'%ch in s else s.index('"id":"%s"'%ch,c0)
    t=s.index('"topics":',i)+9; 
    while s[t]==' ':t+=1
    tp,e=D.raw_decode(s,t)
    for q in new:
        for x in [q['topic']]+q.get('topics',[]):
            if x not in tp: print(ch,'new topic',x); tp.append(x)
    s=s[:t]+json.dumps(tp,ensure_ascii=False)+s[e:]
    a=s.index('"qs":',i)+5
    while s[a]==' ':a+=1
    old,e=D.raw_decode(s,a); ids={q['id'] for q in new}
    out=[q for q in old if q['id'] not in ids]+[{k:v for k,v in q.items() if k!='tier'} for q in new]
    s=s[:a]+'[\n'+',\n'.join('      '+json.dumps(q,ensure_ascii=False) for q in out)+'\n    ]'+s[e:]; print(ch,len(old),'->',len(out))
open(p,'w',encoding='utf8').write(s)
n=0
for f in glob.glob('/home/claude/adv/png/JA-*.png'):
    Image.open(f).convert('RGB').save(R+'img/jee/'+os.path.basename(f)[:-4]+'.webp',quality=82,method=6); n+=1
need={x for l in N.values() for q in l for x in q.get('img',[])+q.get('aimg',[])}
print(n,'pictures; missing',[x for x in need if not os.path.exists(R+x)])
