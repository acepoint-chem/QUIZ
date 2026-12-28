import sys; from check import *
ch,mode=sys.argv[1:3]; kinds=sys.argv[3:] or ['ncert','exemplar']
import io,contextlib
for k in kinds:
    for q in load(ch,k):
        print(f"\n### {q['id']} [{q['group']} {q['qno']} · {q['topic']} · {q['level']} · {q.get('type','mcq')}{' · '+str(q['marks'])+' marks' if q.get('marks') else ''}] {' '.join(q.get('img',[]))}"); print('Q:',q['q'])
        for i,o in enumerate(q.get('options',[])): print(f'  [{i}] {o}')
        if mode=='full':
            print('ANSWER:',q['answer']); print('EXPLAIN:',q['explain'])
            for f in('keywords','mistakes','traps','aimg'):
                if q.get(f): print(f.upper()+':',json.dumps(q[f],ensure_ascii=False))
