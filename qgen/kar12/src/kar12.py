import json,re,sys,collections
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import CH
import ch01,ch02,ch03,ch04,ch05,ch06,ch07,ch08,ch09,ch10,ch11
from kw import miss
import os
R='/home/claude/quiz/'
bad=0; cov=collections.defaultdict(set); parts=0; ids=set()
for ci,ch in enumerate(CH,1):
    ch.L.sort(key=lambda q:(ch.topics.index(q['topic']),-len(q['asked'])))
    for i,q in enumerate(ch.L,1):
        q=ch.L[i-1]={'id':f'{ch.id}-K{i:02d}',**q}; ids.add(q['id'])
        for y,n,w in q['asked']: cov[y].add(int(re.match(r'Q(\d+)',n)[1])); parts+=1
        for k in q.get('keywords',[]):
            if miss(q['answer'].replace('S_N','SN'),k): print('KW',q['id'],'|',k,'|',q['answer'][:60]); bad+=1
        for f in q.get('img',[])+q.get('aimg',[]):
            if not os.path.exists(R+f): print('IMG',f); bad+=1
        body=' '.join([q['q'],str(q.get('answer','')),q.get('explain') or '']+q.get('options',[])+[a[2] for a in q['asked']])
        for m in re.finditer(r'(?:Cl|Br|Na|Al|Mg|Fe|Cu|Ag|Ni|Co|Mn|Cr|[HCNOFPSK)\]])\d|\^|->|\.\.(?!\.)|\bsp[23]\b|undefined|_[^a-zA-Z(]',body.replace('S_N1','').replace('S_N2','')): print('SUS',q['id'],body[max(0,m.start()-14):m.end()+10]); bad+=1
exp={2019:37,2020:37,2022:50,2024:49,2025:46,2026:46}
for y,n in exp.items(): print(y,'missing',sorted(set(range(1,n+1))-cov[y]))
rep=[(len(q['asked']),q['id'],q['q'][:60]) for c in CH for q in c.L if len(q['asked'])>=4]; print(*sorted(rep,reverse=True),sep='\n')
print('cards',sum(len(c.L) for c in CH),'from',parts,'bad',bad,[(c.id,len(c.L),sum(len(q['asked']) for q in c.L)) for c in CH])
def course():
    """Chapters of course kpuc2 in the shape data/karnataka.js uses: asked = [[year,"Q22"],...], ways = how each paper worded it"""
    assert not bad
    return [{'id':c.id,'name':c.name,'topics':[t for t in c.topics if any(q['topic']==t for q in c.L)],'qs':[],'kbpyq':[{**{k:v for k,v in q.items() if k!='asked'},'asked':[[y,n] for y,n,w in q['asked']],**({'ways':[f'{y}: {w}' for y,n,w in q['asked']]} if len(q['asked'])>1 else {})} for q in c.L]} for c in CH]
