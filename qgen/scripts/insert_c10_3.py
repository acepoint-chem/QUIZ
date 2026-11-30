import json, re, sys
D='/home/claude/quiz/qgen/cbse10/c10-3/'
L=lambda f: json.load(open(D+f))
TOPICS=["3.1 Physical properties","3.2 Chemical properties of metals","3.3 How do metals and non-metals react?","3.4 Occurrence of metals","3.5 Corrosion"]
DROP={'pattern','status','notes','group_note'}
def clean(q, book=None):
    q={k:v for k,v in q.items() if k not in DROP and v is not None}
    if q.get('type')=='mcq': del q['type']
    if 'mistakes' in q: q['mistakes']={str(k):v for k,v in q['mistakes'].items()}
    if book:
        m=re.match(r'(.*?)\s*Q\s*(\S.*)$', q.get('qno',''))
        if book=='ncert' and m: q['paper'], q['qno'] = m.group(1), m.group(2)
        if book=='exemplar' and m: q['paper'], q['qno'] = 'Unit 3', m.group(2)
    assert q['topic'] in TOPICS, (q['id'], q['topic'])
    if q.get('type')!='written':
        assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['answer']<=3
        assert len(q['mistakes'])==3 and str(q['answer']) not in q['mistakes'], q['id']
    else: assert q.get('answer') and q.get('marks'), q['id']
    return q
prac=[clean(q) for q in L('rev-practice.json')]
test=[clean({**q,'test':True}) for q in L('rev-test.json')]
try: test+= [clean({**q,'test':True}) for q in L('rev-test-written.json')]
except FileNotFoundError: print('no written test file')
nc=[clean(q,'ncert') for q in L('rev-ncert.json')]
ex=[clean(q,'exemplar') for q in L('rev-exemplar.json')]
ids=[q['id'] for q in prac+test+nc+ex]; assert len(ids)==len(set(ids))
J=lambda a: "[\n      " + ",\n      ".join(json.dumps(q,ensure_ascii=False) for q in a) + "\n    ]"
entry='{id:"c10-3", name:"Metals and Non-metals", topics:'+json.dumps(TOPICS,ensure_ascii=False)+', qs:'+J(prac+test)+', ncert:'+J(nc)+', exemplar:'+J(ex)+', pyq:[]}'
p='/home/claude/quiz/index.html'; s=open(p).read()
old='{id:"c10-3", name:"Metals and Non-metals", topics:[], qs:[], ncert:[], exemplar:[], pyq:[]}'
assert s.count(old)==1; s=s.replace(old,entry); open(p,'w').write(s)
print('practice',len(prac),'test',len(test),'ncert',len(nc),'exemplar',len(ex))
