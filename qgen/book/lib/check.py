# python3 lib/check.py c11-1 [ncert|exemplar]   -> must print OK
import sys,re,json,os,importlib.util,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from common import *
LOOSE=set('ion ions base acid stable lower higher electrons electron ionic covalent decreases increases equal different positive negative atoms small large order rate energy water'.split())
def load(ch,kind,clean=True):
    f={'ncert':'ncert','exemplar':'ex'}[kind]; p=f'{BOOK}/{ch}/{f}.py'
    if not os.path.exists(p): return []
    sp=importlib.util.spec_from_file_location(f'{ch}_{f}'.replace('-','_'),p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); L=m.b.L; fp=f'{BOOK}/{ch}/fixes.json'
    if os.path.exists(fp):
        by={q['id']:q for q in L}
        for x in json.load(open(fp,encoding='utf8')):
            q=by.get(x['id'])
            if q: a,b=(jt(x[z]) for z in('old','new')); q[x['field']]=json.loads(json.dumps(q[x['field']],ensure_ascii=False).replace(a,b,1))
    for q in L if clean else []:   # drop loose key-point words that accept almost any answer
        for i,w in enumerate(q.get('keywords',[])):
            alt=[a.strip() for a in w.split('/')]
            keep=alt[:1]+[a for a in alt[1:] if norm(a) not in LOOSE and not re.fullmatch('[a-z]',norm(a))]
            if len(keep)<len(alt) and norm(keep[0]) and not miss(q['answer'].replace('S_N','SN'),' / '.join(keep)): q['keywords'][i]=' / '.join(keep)
    return L
def check(ch,kinds=('ncert','exemplar'),pics=True):
    meta=json.load(open(f'{BOOK}/{ch}/meta.json',encoding='utf8')); D={}; err=[]; warn=[]
    for k in kinds:
        L=D[k]=load(ch,k); ids=[q['id'] for q in L]
        for i,n in collections.Counter(ids).items():
            if n>1: err.append((i,'duplicate id'))
        want=meta['expect'][k]; have=[(q['id'].split('-')[-1][0],q['qno']) for q in L]
        for pf,nos in want.items():
            for n in nos:
                if (pf,str(n)) not in have and str(n) not in meta.get('skip',{}): err.append((pf+str(n),'missing question'))
        for q in L:
            I=q['id']
            for im in q.get('img',[])+q.get('aimg',[]):
                if pics and not os.path.exists(ROOT+im): err.append((I,'no picture '+im))
            if q['topic'] not in meta['topics']: err.append((I,'topic'))
            if q['level'] not in('easy','medium','hard'): err.append((I,'level'))
            if q.get('type')=='written':
                if not q.get('marks') or not q.get('keywords'): err.append((I,'marks/keywords'))
                for w in q.get('keywords',[]):
                    if miss(q['answer'].replace('S_N','SN'),w): err.append((I,'key point not in model answer: '+w))
            else:
                if len(set(q['options']))!=4: err.append((I,'options repeat'))
                a=q['answer']
                if not(all(0<=x<4 for x in a) and a if isinstance(a,list) else 0<=a<4): err.append((I,'answer index'))
                if re.search(r'\b[Oo]ption (\(?[ivA-D1-4]+\)?)',q['explain']+json.dumps(q.get('mistakes',''))+json.dumps(q.get('traps',''))): err.append((I,'refers to an option by letter/number (options are shuffled)'))
                if not q.get('fixed') and re.search(r'\b(all|none|both) of (these|the above)|\b(above)\b',' '.join(q['options']),re.I): err.append((I,'"of these/above" option: reword or fixed=True'))
            for kf in('q','options','answer','explain','mistakes','traps','keywords'):
                v=q.get(kf); 
                if v is None or isinstance(v,int): continue
                t=v if isinstance(v,str) else ' ¦ '.join(map(str,v.values() if isinstance(v,dict) else v))
                for m in re.finditer(r'\^|->|(?<!\.)\.\.(?!\.)|\bsp[23]\b|undefined|<[a-z/]|\\[a-z(]|\$|\*\*|(?<=\d)[eE][+-]?\d|(?<=\d) ?x ?(?=10)|(?:[a-z]|\bmol|\bL|\bs|\bg|\bm) ?-[123]\b(?=[ ,.;)\n]|$)',t):
                    warn.append((I,kf,t[max(0,m.start()-18):m.end()+14]))
        print(k,len(L),dict(collections.Counter(q.get('type','mcq') for q in L)),dict(collections.Counter(q['level'] for q in L)))
    return D,err,warn
if __name__=='__main__':
    ch=sys.argv[1]; k=[sys.argv[2]] if len(sys.argv)>2 else ('ncert','exemplar'); D,err,warn=check(ch,k)
    for e in err: print('ERROR',*e)
    for w in warn: print('look ',*w)
    print('OK' if not err else f'{len(err)} ERRORS')
