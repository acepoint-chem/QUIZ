# python3 lib/sheet.py c11-1 outdir : reads the LIVE questions of the chapter from index.html -> two .xlsx (22 columns, same as the Question Bank)
import sys; from common import *; from openpyxl import Workbook; from openpyxl.styles import Font,PatternFill,Alignment
ch,out=sys.argv[1:3]; kinds=sys.argv[3].split(',') if len(sys.argv)>3 else['ncert','exemplar']; os.makedirs(out,exist_ok=True)
s=open(ROOT+'index.html',encoding='utf8').read(); i=s.index('{id:"%s", name:'%ch); name,_=json.JSONDecoder().raw_decode(s,s.index('name:',i)+5)
cls=re.match(r'c(\d+)',ch)[1]; H='Question ID|Status|Course|Chapter|Topic|Type|Section or Year|Marks|Level|Question|A|B|C|D|Answer|Model answer|Keywords|Explanation|Calculation|Mistake notes|Source|Notes'.split('|')
for k in kinds:
    L,_=json.JSONDecoder().raw_decode(s,re.compile(k+r':\s*(?=\[)').search(s,i).end()); wb=Workbook(); ws=wb.active; ws.title={'ncert':'NCERT','exemplar':'NCERT Exemplar','pyq':'CBSE PYQs'}[k]; ws.append(H)
    for q in L:
        q=json.loads(re.sub(r'</?su[bp]>','',json.dumps(q,ensure_ascii=False)))
        t=q.get('type'); a=q['answer']; o=q.get('options',['']*4); lab={'written':'Written','multi':'Multi-correct','num':'Numerical'}.get(t,'MCQ')
        ans='' if t=='written' else ', '.join('ABCD'[x] for x in a) if t=='multi' else a if t=='num' else 'ABCD'[a]
        notes='; '.join(filter(None,['Reworded from the book' if k!='pyq' else 'Reworded','Pictures: '+', '.join(q.get('img',[])+q.get('aimg',[])) if q.get('img') or q.get('aimg') else '']))
        src=f"{ws.title} Class {cls} {q.get('paper','')} {q.get('qno','')}" if k!='pyq' else ' '.join(str(q.get(x,'')) for x in('year','paper','qno'))
        ws.append([q['id'],'Live',f'CBSE Class {cls} Chemistry',name,q['topic'],lab,q.get('group') or str(q.get('year','')),q.get('marks') or(1 if t!='multi' else 2),q['level'].title(),q['q'],*o,ans,a if t=='written' else '','; '.join(q.get('keywords',[])),q.get('explain',''),'Yes' if q.get('time') else '',' | '.join(f"{'ABCD'[int(x)]}: {y}" for x,y in q.get('mistakes',{}).items()) or ' | '.join(q.get('traps',[])),src.strip(),notes])
    for x in ws[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='00427A')
    for r in ws.iter_rows(min_row=2):
        for x in r:
            x.alignment=Alignment(wrap_text=True,vertical='top')
            if isinstance(x.value,str) and x.value[:1] in '=+-@' : x.data_type='s'; x.quotePrefix=True
    for n,w in zip('ABCDEFGHIJKLMNOPQRSTUV',[12,8,22,26,26,12,18,7,9,60,26,26,26,26,8,60,34,50,10,50,28,30]): ws.column_dimensions[n].width=w
    ws.freeze_panes='B2'; f=f"{out}/{name.replace(':',' -')} – {ws.title}.xlsx"; wb.save(f); print(len(L),f)
