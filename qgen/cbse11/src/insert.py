import json,re
from goc_ex import B as G; from hc_ex import B as H
p='/home/claude/quiz/index.html'; s=open(p,encoding='utf8').read()
J=lambda a:"[\n      "+",\n      ".join(json.dumps(q,ensure_ascii=False) for q in a)+"\n    ]"
for b,name in((G,"Organic Chemistry: Some Basic Principles and Techniques"),(H,"Hydrocarbons")):
    # keep whatever practice questions (qs) and topics are already in the chapter; replace only ncert + exemplar
    i=s.index('{id:"%s", name:'%b.ch); e=s.index('\n    {id:"' if b is G else '\n  ]',i); seg=s[i:e]
    a=seg.index('topics:')+7; dec=json.JSONDecoder(); old,a2=dec.raw_decode(seg,a); q=seg.index('qs:',a2)+3; _,q2=dec.raw_decode(seg,q)
    tops=old+[t for t in b.T if t not in old]; tail=seg[seg.index('pyq:',q2 if 'exemplar' not in seg[q2:] else seg.rindex('], pyq:')):]
    s=s[:i]+seg[:a]+json.dumps(tops,ensure_ascii=False)+seg[a2:q2]+', ncert:'+J(b.n)+', exemplar:'+J(b.e)+', '+tail+s[e:]
if 'const aImgs' not in s:
    def rep(a,b,n=1):
        global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
    rep('const qHTML = q =>','// Pictures that belong to the solution (structures, set-ups): aimg:[...]\nconst aImgs = q => (q.aimg||[]).length ? `<div class="qzoom" data-zoom="${esc(q.aimg.join("|"))}">${q.aimg.map(src => `<img class="qimg" src="${esc(src)}" alt="Drawing for the solution" draggable="false" loading="lazy" oncontextmenu="return false">`).join("")}</div>` : "";\nconst qHTML = q =>')
    rep('<div class="model"><b>Model answer</b><div>${fx(q.answer)}</div>','<div class="model"><b>Model answer</b><div>${fx(q.answer)}</div>${aImgs(q)}',4)
    rep('<p>${fx(q.explain)}</p>${msg','<p>${fx(q.explain)}</p>${aImgs(q)}${msg',2)
    rep('In the real JEE Advanced paper this gets part marks; here it counts','${isPYQ(q) ? "In the real JEE Advanced paper this gets part marks; here it" : "It"} counts')
open(p,'w',encoding='utf8').write(s)
json.dump({b.ch:{'ncert':b.n,'exemplar':b.e} for b in(G,H)},open('/home/claude/quiz/qgen/cbse11/questions.json','w'),ensure_ascii=False,indent=1)
print([(b.ch,len(b.n),len(b.e)) for b in(G,H)])
