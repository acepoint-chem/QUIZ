# Writes data/karnataka.js (Karnataka 2nd PUC + KCET). Run from anywhere: python3 qgen/karnataka/src/build.py
import json,os,re
from kcommon import NAMES,ORDER
from kcet import B as K  # puc.py = first version (2025-2026, 89 questions), replaced by qgen/kar12 (six papers, repeats merged)
import sys; sys.path.insert(0,'/home/claude/quiz/qgen/kar12/src'); import kar12
R='/home/claude/quiz/'
def course(B,pre,src,chs):
    out=[]
    for k in chs:
        L=sorted(B.L.get(k,[]),key=lambda q:(-q['year'],q['qno'],q['id']))
        T=[]; [T.append(q['topic']) for q in L if q['topic'] not in T]
        out.append({'id':f'{pre}-{k}','name':NAMES[k],'topics':T,'qs':[],src:L})
    return out
II=['sol','el','kin','df','co','hx','al','ald','am','bio']
D={'kpuc2':kar12.course(),'kcet':course(K,'kc','cetpyq',ORDER)}
ids=[]
for c in D.values():
    for ch in c:
        for q in ch.get('kbpyq',[])+ch.get('cetpyq',[]):
            ids.append(q['id'])
            for im in q.get('aimg',[])+q.get('img',[]): assert os.path.exists(R+im)
            if q.get('type')=='written': assert q['marks'] and q['keywords']
            elif q.get('type')=='num': assert q['range'][0]<=float(q['answer'])<=q['range'][1]
            else: assert len(set(q['options']))==4 and 0<=q['answer']<4
assert len(ids)==len(set(ids))
open(R+'data/karnataka.js','w',encoding='utf8').write('/* Karnataka 2nd PUC and KCET past questions. Built by qgen/karnataka/src/build.py */\nwindow.KARNATAKA='+json.dumps(D,ensure_ascii=False,indent=0).replace('V2O','V₂O')+';\n')
print({k:[(c['id'],len(c.get('kbpyq',c.get('cetpyq',[])))) for c in v] for k,v in D.items()},len(ids))
