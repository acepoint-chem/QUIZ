# python3 lib/apply.py c11-1 fixes.json : fixes = [{id,field,old,new}] on the converted text -> saved in <ch>/fixes.json and applied by common.Bank at load time
import sys; from check import *
ch,f=sys.argv[1:3]; p=f'{BOOK}/{ch}/fixes.json'; old=json.load(open(p,encoding='utf8')) if os.path.exists(p) else []
new=[x for x in json.load(open(f,encoding='utf8')) if not x.get('skip') and (x.get('new') or re.search(r'(?i)\b(remove|delete)',x['problem']))]; Q={q['id']:q for k in('ncert','exemplar') for q in load(ch,k)}; ok=[]
for x in new:
    q=Q.get(x['id']); fl=re.split(r'[.\[]',x['field'].rstrip(']')); fl[0]={'question':'q','solution':'explain'}.get(fl[0],fl[0])
    if fl[0]=='group':
        m=re.search(r'(Short answer|Long answer)',x['old']),re.search(r'(Short answer|Long answer)',x['new'])
        if all(m): x['old'],x['new']=m[0][1],m[1][1]
    v=q and q.get(fl[0])
    if v is None: print('NO FIELD',x['id'],x['field']); continue
    n=json.dumps(v,ensure_ascii=False).count(json.dumps(x['old'],ensure_ascii=False)[1:-1])
    if n!=1: print('NOT UNIQUE',n,x['id'],x['field'],x['old'][:60]); continue
    ok.append({k:x[k] for k in('id','old','new')}|{'field':fl[0]})
json.dump(old+ok,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(ok),'of',len(new),'applied')
