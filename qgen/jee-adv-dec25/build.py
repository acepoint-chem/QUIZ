# JEE Advanced sets of 24-25 Dec 2026 -> site questions. Reads data/*.json, writes questions.json and pics.json (HTML for pictures)
import json,re,html,base64,os,glob
A='/home/claude/adv/'; L=lambda n:json.load(open(f'data/{n}.json'))
SUBD=str.maketrans('0123456789+−-','₀₁₂₃₄₅₆₇₈₉₊₋₋'); SUPD=str.maketrans('0123456789+−-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻')
def simple(s): return re.fullmatch(r'[0-9+−\-]+',s)
def frac(m):
    a,b=conv(m[1],0),conv(m[2],0); w=lambda t:t if re.fullmatch(r'\[[^\[\]]*\]|[A-Z]?_?[a-z]*\([^()]*\)|[\w.₀-₉⁰-⁹λπρ]+',t) else f'({t})'
    return f'{w(a)}/{w(b)}'
def table(m):
    rows=re.findall(r'<tr>(.*?)</tr>',m[0],re.S); out=[]
    G=[[conv(c,0).replace('\n',' ').replace('|','∣').strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)] for r in rows]
    if len(G)==2 and len(G[0])>7: G=[list(x) for x in zip(*G)]   # long two-row tables stand upright on a phone
    for cells in G:
        out.append('| '+' | '.join(c or ' ' for c in cells)+' |')
    return '\n'+'\n'.join(out)+'\n'
def conv(h,top=1):
    if h is None: return ''
    s=h
    s=re.sub(r'</?(i|b|u)>','',s)
    s=re.sub(r'<table.*?</table>',table,s,flags=re.S)
    s=re.sub(r'<span class="sqrt">((?:(?!<span).)*?)</span>',lambda m:(lambda t:'√'+(t if re.fullmatch(r'[\w.]+',t) else f'({t})'))(conv(m[1],0)),s)
    for _ in range(4): s=re.sub(r'<span class="frac"><span>((?:(?!<span).)*?)</span><span>((?:(?!<span).)*?)</span></span>',frac,s)
    s=re.sub(r'<sub>((?:(?!<sub>).)*?)</sub>(?=(.?))',lambda m:SB(m,s),s) if '<sub>' in s else s
    s=re.sub(r'<sup>((?:(?!<sup>).)*?)</sup>',lambda m:m[1].translate(SUPD) if simple(m[1]) else f'⟦sup⟧{m[1]}⟦/sup⟧',s)
    s=re.sub(r'<br\s*/?>','\n',s); s=re.sub(r'</p>|</li>|</ul>','\n',s); s=re.sub(r'<p>|<ul>|<li>','',s)
    assert not re.search(r'<[a-z/]',s),s[:300]
    s=html.unescape(s)
    if top:
        s=s.replace('⟦','<').replace('⟧','>'); s=re.sub(r'[ \t]*\n[ \t]*','\n',s); s=re.sub(r'\n{2,}','\n',s).strip()
    return s
def SB(m,s):
    t=re.sub(r'<sup>(.*?)</sup>',lambda k:k[1].translate(SUPD),m[1]); prev=s[max(0,m.start()-1):m.start()]; nxt=m[2] if m.lastindex>=2 else ''
    if simple(t): return t.translate(SUBD)
    if re.fullmatch(r'[A-Za-z0-9]+',t):
        if prev=='Δ' and t in('fus','vap','sub','mix','f','r','c') and nxt in 'HGSU': return '_'+t
        if re.match(r'[A-Za-zΔ°)\]]',prev or ' ') and not re.match(r'[A-Za-z0-9+\-{},_]',nxt or ' '): return '_'+t
    return f'⟦sub⟧{t}⟦/sub⟧'
OUT={}; PICS={}
LV=lambda t,old=0:({3:'medium',4:'hard',5:'hard'} if old else {3:'easy',4:'medium',5:'hard'})[t]
def lists(l1,l2):   # [(label,text)]
    return '\nList-I\n'+'\n'.join(f'{a}. {t}' for a,t in l1)+'\nList-II\n'+'\n'.join(f'{a}. {t}' for a,t in l2)
def rng(ans,given):
    v=float(ans.replace('−','-'))
    if given: return [float(x) for x in given]
    if '.' not in ans: return [v-1,v+1] if v>=100 else [v,v]
    d=max(0.01 if len(ans.split('.')[1])>1 else 0.1, 0.005*abs(v)); return [round(v-d,4),round(v+d,4)]
def add(ch,code,n,tier,topic,topics,q,opts,ans,ex,traps=(),mis=None,given=None,img=None,aimg=None,lettered=0,old=0):
    o=dict(id=f'JA-{code}-{n:02d}',level=LV(tier,old),time=210 if tier>3 else 180,topic=topic)
    if topics:o['topics']=topics
    o['q']=q
    if img:o['img']=img
    ans=ans.strip()
    if opts:
        assert len(opts)==4,(code,n); o['options']=opts; o['fixed']=True
        if lettered:o['lettered']=True
        letters=[x for x in ans if x in 'ABCD']; a=[ 'ABCD'.index(x) for x in letters]
        if MULTI: o['type']='multi';o['answer']=a
        else: assert len(a)==1,(code,n,ans);o['answer']=a[0]
        if mis and not MULTI: o['mistakes']={str(k):v for k,v in mis.items() if k!=a[0] and v}
    else: o['type']='num';o['answer']=ans;o['range']=rng(ans,given)
    o['explain']=ex
    if aimg:o['aimg']=aimg
    tr=[t for t in traps if t]
    if tr:o['traps']=tr
    o['exam']='Adv'; o['tier']=tier; OUT.setdefault(ch,[]).append(o)
def chem(t):   # notes written as plain text in the source files
    for a,b in [('(HO)3Z','(HO)₃Z'),('10^-7','10⁻⁷'),('10^−3','10⁻³'),('[H+]^2','[H⁺]²'),('√(KaC)','√(K_a × C)'),('pKa1','pK_a1'),('pKa3','pK_a3'),('Ka2','K_a2'),('Zeff','Z_eff'),('Ksp1','K_sp1'),('Ksp2','K_sp2'),('Mole of','mole of')]: t=t.replace(a,b)
    t=re.sub(r'(?<![_A-Za-z])(p?)K(a|sp)\b',r'\1K_\2',t)
    t=re.sub(r'\b(HPO4|SO4|PO4) ([23])−',lambda m:m[1][:-1]+'₄'+m[2].translate(SUPD)+'⁻',t)
    t=re.sub(r'\b([2-5][spdf]|ns)(\d{1,2})\b',lambda m:m[1]+m[2].translate(SUPD),t)
    t=re.sub(r'\b(O|S)2−',r'\1²⁻',t); t=re.sub(r'\b([½]?[A-Z][a-z])([23])\+',lambda m:m[1]+m[2].translate(SUPD)+'⁺',t)
    t=re.sub(r'(?<=½)([A-Z][a-z])2\+',r'\1²⁺',t)
    t=re.sub(r'(_(?:a|sp)\d)|(?<=[A-Za-z)])(\d{1,2})(?![\d.])',lambda m:m[1] or m[2].translate(SUBD),t)
    return re.sub(r'(?<=[A-Za-z₀-₉])([+−])(?=[\s,.;:\])]|$)',lambda m:m[1].translate(SUPD),t)
cap=lambda t:t[:1].upper()+t[1:] if re.match(r'[a-z]{2,}\b',t or '') and not re.match(r'(pH|pK|ns|np|nd|ln|sp)\b',t) and not t.startswith('d-') else t
dot=lambda t:t if not t or t[-1] in '.?!)' else t+'.'
MULTI=0
# ---------- Atomic Structure
import openpyxl
W=openpyxl.load_workbook(A+'in/atom.xlsx',data_only=True)['Question list']; M={int(r[0]):(r[1],int(r[3])) for r in list(W.iter_rows(values_only=True))[1:]}
AT={'Bohr model: radius, speed':'Bohr model','Bohr model: energies':'Bohr model','Hydrogen spectrum':'Atomic spectra & hydrogen spectrum','de Broglie wavelength':'de Broglie wavelength','Uncertainty principle':'Heisenberg uncertainty','Quantum numbers':'Quantum numbers','Orbital energies and degeneracy':'Orbital energies','Radial plots and probability':'Radial plots & probability','Nodes':'Nodes','Shapes of orbitals':'Shapes of orbitals','Aufbau principle':'Aufbau principle','Pauli principle and Hund’s rule':"Hund's rule"}
K={k['no']:k for k in L('atom_k')}; par={}
for q in L('atom_q'):
    n=q['no'];k=K[n];MULTI=q['type']=='MSQ' or (q['type']=='PARA')
    if q.get('para_text_html'): par[q['para_id']]=conv(q['para_text_html'])
    t=(par[q['para_id']]+'\n\n' if q['para_id'] else '')+conv(q['stem_html'])
    if q['type']=='MATCH': t=re.sub(r'\nThe correct option is$','',t)+lists([(a,conv(x)) for a,x in q['list1'].items()],[(a,conv(x)) for a,x in q['list2'].items()])+'\nChoose the correct option.'
    img=None
    if q['figures']: img=[f'JA-ATM-{n:02d}']; PICS[img[0]]=f'<img src="data:image/png;base64,{base64.b64encode(open(A+f"in/atom{n}.png","rb").read()).decode()}" style="width:{ {13:300,24:400,27:430,28:460,31:330}[n]}px">'
    tol=re.findall(r'[\d.]+',k['tolerance'] or ''); tol=[tol[0],tol[-1]] if tol else None
    add('a02-atom','ATM',n,M[n][1],AT[M[n][0]],['Pauli principle'] if 'Pauli' in M[n][0] else None,t,[conv(x).replace(' ;',',') for x in q['options'].values()] if q['options'] else None,k['answer'],conv(k['solution_html']),given=tol,img=img)
# ---------- Chemical Bonding
BT={'B1':'Valence bond theory','B2':'Lewis structures','B3':'Hybridisation','B4':'Hybridisation','B5':'VSEPR shapes','B6':'VSEPR shapes','B7':'Dipole moment','B8':'Dipole moment','B9':'MO theory (bond order & magnetism)','B10':'MO theory (bond order & magnetism)','B11':'MO theory (bond order & magnetism)','B12':'Hydrogen bonding'}
BS={'B1':['Sigma & pi bonds'],'B2':['Formal charge','Resonance','Octet rule exceptions'],'B4':['VSEPR shapes'],'B6':['Bond parameters']}
K={k['id']:k for k in L('bond_k')}
for q in L('bond_q'):
    n=q['id'];k=K[n];MULTI=q['format']=='MSQ'
    if q['para_html']: par[q['para_id']]=conv(q['para_html'])
    t=(par[q['para_id']]+'\n\n' if q['para_id'] else '')+conv(q['stem_html']); img=None
    if q['match']:
        sp=lambda x:re.match(r'\((\w+)\) (.*)',x,re.S).groups()
        l1=[sp(x) for x in q['match']['I']];l2=[(a,conv(b)) for a,b in map(sp,q['match']['II'])]
        if '<svg' in l1[0][1]:
            img=[f'JA-CBD-{n:02d}'];PICS[img[0]]='<div class="g">'+''.join(f'<div><b>({a})</b>{b}</div>' for a,b in l1)+'</div>'; l1=[(a,f'Picture ({a})') for a,b in l1]
        else: l1=[(a,conv(b)) for a,b in l1]
        t+=lists(l1,l2)+'\nChoose the correct option.'
    mis={}
    if not MULTI:
        for a,b in re.findall(r'<li>\((\w)\) (.*?)</li>',k['solution_html'],re.S): mis['ABCD'.index(a)]=conv(b)
    tw=conv(k['tempting_wrong_answer'])
    add('a03-bond','CBD',n,k['tier'],BT[q['topic']],BS.get(q['topic']),t,[conv(x).replace(';',',') if q['format']=='MATCH' else conv(x) for x in q['options'].values()] if q['options'] else None,k['answer'],conv(k['solution_html']),[dot(cap(tw))],mis,img=img)
# ---------- Equilibrium
ET={1:'Law of equilibrium',2:'Kc & Kp',3:'Law of equilibrium',7:'K and temperature',10:'K and temperature',8:'Gibbs energy & K',9:'Gibbs energy & K',11:'Gibbs energy & K',12:'Acid–base theories',13:'pH scale',14:'Weak acid ionisation',15:'Buffers',16:'Acid–base titrations & indicators',17:'Salt hydrolysis',18:'Solubility product',19:'Solubility product',20:'Precipitation',**{i:"Reaction quotient & Le Chatelier's principle" for i in(4,5,6)}}
ES={13:['Ionic product of water'],18:['Common ion effect'],19:['Salt hydrolysis'],20:['Solubility product']}
K={k['qno']:k for k in L('eq_k').values()}; pimg={}
RE={28:'Uranium turns into its solid hydride UH<sub>3</sub> when heated in hydrogen. Some UH<sub>3</sub>(s) is sealed in an evacuated tube and kept at 500 K. It decomposes partly, and the pressure of H<sub>2</sub>(g) becomes steady at 139 Pa while both U(s) and UH<sub>3</sub>(s) are still present. The value of Δ<sub>f</sub>G° of UH<sub>3</sub>(s) at 500 K (in kJ mol<sup>−1</sup>) is closest to<br>(Given: <i>R</i> = 8.314 J K<sup>−1</sup> mol<sup>−1</sup>; <i>p</i>° = 1 bar; ln(1.39 × 10<sup>−3</sup>) = −6.58)',
34:'Some liquid water is kept in a rigid vessel at 298 K, and CO, CO<sub>2</sub> and H<sub>2</sub> are let in until the partial pressure of each is 1.00 bar. On adding a catalyst, CO reacts with water vapour, CO(g) + H<sub>2</sub>O(g) ⇌ CO<sub>2</sub>(g) + H<sub>2</sub>(g), and equilibrium is reached at 298 K before all the liquid water is used up. If the partial pressure of CO is now <i>y</i> × 10<sup>−3</sup> bar, the value of <i>y</i> is ___.<br>(Δ<sub>f</sub>G° at 298 K, in kJ mol<sup>−1</sup>: CO(g) −137.17; CO<sub>2</sub>(g) −394.36; H<sub>2</sub>O(g) −228.57; H<sub>2</sub>O(l) −237.13. <i>R</i> = 8.314 J K<sup>−1</sup> mol<sup>−1</sup>; e<sup>8.1</sup> = 3.3 × 10<sup>3</sup>; neglect the solubility of the gases in water and the change in gas volume)'}
P32=('Pure CO<sub>2</sub> is heated at a constant total pressure of 1 bar, where 2CO<sub>2</sub>(g) ⇌ 2CO(g) + O<sub>2</sub>(g) reaches equilibrium. The equilibrium mixture contains 2.05 × 10<sup>−5</sup> mole % O<sub>2</sub> at 1000 K and 1.27 × 10<sup>−2</sup> mole % O<sub>2</sub> at 1400 K.','A stream of pure CO<sub>2</sub> at a total pressure of 1 bar is passed slowly through a hot tube, so that the gas leaving it has come to the equilibrium 2CO<sub>2</sub>(g) ⇌ 2CO(g) + O<sub>2</sub>(g) at the temperature of the tube. Analysis shows 2.05 × 10<sup>−5</sup> mole % O<sub>2</sub> when the tube is at 1000 K and 1.27 × 10<sup>−2</sup> mole % O<sub>2</sub> when it is at 1400 K.')
for q in L('eq_q'):
    n=q['qno'];k=K[n];MULTI=q['format']=='MSQ'
    if q.get('passage'):
        p=q['passage']
        if n==32: assert P32[0] in p; p=p.replace(*P32)
        par[q['group']]=conv(p)
    t=(par[q['group']]+'\n\n' if q['group'] else '')+conv(RE.get(n,q['stem']))
    if q['table']: 
        T=q['table']; h='<table>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in [T['head']]+T['rows'])+'</table>'; t+='\n'+conv(h)
    if q['format']=='MATCH': t+=lists([(a,conv(x)) for a,x in q['lists']['I'].items()],[(a,conv(x)) for a,x in q['lists']['II'].items()])+'\nChoose the correct option.'
    if q['answer_format']: t+='\n'+q['answer_format']
    if q['figure']:
        im=f'JA-EQM-{n:02d}'; sv=open(A+f'in/eq{n}.svg').read(); sv=sv[sv.index('<svg'):]
        PICS[im]=f'<img src="data:image/svg+xml;base64,{base64.b64encode(sv.encode()).decode()}" style="width:440px">'
        if q['group']: pimg[q['group']]=[im]
        img=[im]
    else: img=pimg.get(q['group'])
    mis={};tr=[]
    for a,b in k['distractors'].items():
        b=dot(cap(chem(conv(b))))
        if q['format'] in('SCQ','MATCH'): mis['ABCD'.index(a)]=b
        elif MULTI:
            if not b.startswith('True;') and a not in k['answer']: tr.append(f'Option {a}: {b}')
        else: tr.append(f'If you got {a}: {b}')
    add('a06-equil','EQM',n,k['target_tier'],ET[q['topic']],ES.get(q['topic']),t,[conv(x) for x in q['options'].values()] if q.get('options') else None,k['answer'],conv(k['solution']),tr,mis,k['accept_range'],img)
# ---------- Redox
RT={'R1':'Oxidation number','R2':'Balancing: ion–electron method','R3':'Oxidising & reducing agents','R4':'Redox titrations','R5':'Redox titrations','R6':'Oxidising & reducing agents','R7':'Oxidising & reducing agents','R8':'Disproportionation','R9':'Disproportionation','R10':'Oxidising & reducing agents','R11':'Electrochemical series','R12':'Oxidation & reduction','R13':'Redox titrations'}
K={k['no']:k for k in L('redox_k')};R=L('redox_q')
for q in R['questions']:
    n=q['no'];k=K[n];MULTI=q['format']=='MSQ'
    t=(conv(R['passages'][q['passage']])+'\n\n' if q['passage'] else '')+conv(q['stem'])
    if q['format']=='MATCH': t+=lists([('PQRSTU'[i],conv(x)) for i,x in enumerate(q['list1'])],[(str(i+1),conv(x)) for i,x in enumerate(q['list2'])])+'\nChoose the correct option.'
    if q['format']=='NUM' and 'decimal' not in t: t+='\nGive the answer to two decimal places.'
    add('a07-redox','RDX',n,k['tier'],RT[q['topic']],['Equivalent concept & n-factor'] if q['topic'] in('R4','R13') else None,t,[conv(x) for x in q['options']] if q['options'] else None,k['answer'],conv(k['solution']),[conv(k['traps'])])
# ---------- Periodic Properties
def PT(s):
    for a,b in [('Modern','Modern periodic table'),('Electronic conf','s, p, d, f blocks'),('Effective','Effective nuclear charge'),('atomic radius','Atomic radius'),('ionic radius','Ionic radius & isoelectronic species'),('ionisation','Ionisation enthalpy'),('electron gain','Electron gain enthalpy'),('electronegativity','Electronegativity'),('valence','Valence & oxidation states'),('reactivity','Nature of oxides')]:
        if a in s: return b
K={k['no']:k for k in L('per_k')}
for q in L('per_q'):
    n=q['no'];k=K[n];MULTI=q['format']=='Multiple correct' or (q['format']=='Paragraph' and bool(q['options']))
    if q['para_html']: par['per'+q['para_id']]=conv(q['para_html'])
    t=(par['per'+q['para_id']]+'\n\n' if q['para_id'] else '')+conv(q['stem_html'])
    if q['list1']: t+=lists([(a,conv(x)) for a,x in q['list1']],[(a,conv(x)) for a,x in q['list2']])+'\nChoose the correct option.'
    mis={};tr=[dot(cap(chem(conv(k['tempting_wrong']))))]
    for a,b in (k['distractors'] or {}).items():
        b=dot(cap(chem(conv(b))))
        if a in 'ABCD' and not MULTI: mis['ABCD'.index(a)]=b
        elif a in 'ABCD' and a in k['answer']: pass
        elif a in 'ABCD': tr.append(f'Option {a}: {b}')
        else: tr.append(f'If you got {a}: {b}')
    if len(tr)>1 or mis: tr=tr[1:]
    tp=PT(k['topic_name'])
    add('a09-period','PER',n,k['tier'],tp,['Anomalous second-period behaviour'] if tp=='Nature of oxides' else None,t,[conv(x) for a,x in q['options']] if q['options'] else None,k['answer'],conv(k['solution_html']),tr,mis)
# ---------- Alcohols, phenols, ethers
idx={p['smiles']:p['picture'] for p in json.load(open(A+'alczip/picture_index.json'))}
AO={1:'Oxidation of alcohols',2:'Alcohol physical properties',3:'Phenol substitution',4:'Dehydration',5:'Dehydration',6:'Dehydration',7:'Alcohol reactions',8:'Phenol esterification & aspirin',9:'Phenol substitution',10:'Phenol esterification & aspirin',11:'Phenol substitution',12:'Alcohol reactions',13:'Alcohol reactions',14:'Alcohol reactions',15:'Alcohol reactions',16:'Oxidation of alcohols',17:'Oxidation of alcohols',18:'Oxidation of alcohols',19:'Dehydration',20:'Phenol preparation',21:'Phenol preparation',22:'Phenol preparation',23:'Phenol substitution',24:'Phenol substitution',25:'Phenol substitution',26:'Phenol substitution',27:'Phenol substitution',28:'Oxidation & reduction of phenol',29:'Oxidation & reduction of phenol',30:'Ether reactions',31:'Ether preparation',32:'Ether preparation',33:'Ether preparation',34:'Ether reactions',35:'Ether preparation',36:'Ether reactions',37:'Ether reactions',38:'Ether reactions',39:'Tests for oxygen compounds',40:'Tests for oxygen compounds',41:'Tests for oxygen compounds',42:'Tests for oxygen compounds'}
def svg(sm,cls=''):
    s=open(A+f'alczip/svg/{idx[sm]}.svg').read(); s=s[s.index('<svg'):]
    w,h=(float(re.search(rf"\b{x}=['\"]([\d.]+)",s)[1]) for x in('width','height')); f=SC
    return f'<img class="st {cls}" style="width:{w*f:.0f}px" src="data:image/svg+xml;base64,{base64.b64encode(s.encode()).decode()}">'
SC=1
nw=lambda h:re.sub(r'(\([ivx]+\)) (<img [^>]*>)',r'<span style="white-space:nowrap">\1 \2</span>',h)
tx=lambda t:re.sub(r'\{\{(.*?)\}\}',lambda m:svg(m[1]),html.escape(t,quote=False)) if 0 else nw(''.join(svg(p) if i%2 else html.escape(p,quote=False) for i,p in enumerate(re.split(r'\{\{(.*?)\}\}',t))))
def node(x):
    if isinstance(x,str): return svg(x[2:]) if x.startswith('s:') else f'<span class="nd">{tx(x)}</span>'
    return f'<span class="ar"><i>{tx(x[0])}</i><u></u><i>{tx(x[1]) if x[1] else ""}</i></span>'
def rich(parts):
    o=''
    for p in parts:
        if isinstance(p,str): o+=f'<p>{tx(p)}</p>'
        elif 'scheme' in p: o+='<div class="sch">'+''.join(node(x) for x in p['scheme'])+'</div>'
        else:
            a,b=p['lists']; o+='<table><tr><th>List-I</th><th>List-II</th></tr>'+''.join(f'<tr><td>{tx(a[i]) if i<len(a) else ""}</td><td>{tx(b[i]) if i<len(b) else ""}</td></tr>' for i in range(max(len(a),len(b))))+'</table>'
    return o
K={k['no']:k for k in L('alc_k')};TI={x['no']:x['tier'] for x in L('alc_s')};sh={}
for q in L('alc_q'):
    n=q['no'];k=K[n];MULTI=q['format']=='multi'
    if q['shared_stem']: sh[q['group']]=q['shared_stem']
    parts=(sh[q['group']] if q['group'] else [])+q['stem']; op=q['options']; js=json.dumps([parts,op])
    img=None;let=0
    os_=op and any('{{' in o for o in op)
    if '{{' in json.dumps(parts) or any(isinstance(p,dict) for p in parts) or os_:
        nm=f'JA-APE-{n:02d}';img=[nm];h=rich(parts)
        if os_: let=1;h+=''.join(f'<div class="op"><b>({"ABCD"[i]})</b><span>{tx(o)}</span></div>' for i,o in enumerate(op))
        PICS[nm]='<div class="doc">'+h+'</div>'; t=''
    else: t='\n'.join(parts)
    sol=k['solution']; orr=k['option_reasons'] or []
    aimg=None
    if '{{' in sol+' '.join(orr):
        nm=f'JA-APE-{n:02d}-sol';aimg=[nm]
        PICS[nm]='<div class="doc">'+''.join(f'<p>{tx(x)}</p>' for x in sol.split('\n'))+'</div>'
        ex='The worked solution with structures is in the picture below.'
    else: ex=sol
    if orr and not any('{{' in x for x in orr): ex=ex+'\n'+'\n'.join(f'({"ABCD"[i]}) {x}' for i,x in enumerate(orr))
    mis={i:re.sub(r'^Wrong\. ','',x) for i,x in enumerate(orr) if '{{' not in x}
    if '{{' in (k['common_mistake'] or ''): print('SMILES in mistake',n)
    add('a17-oxy','APE',n,TI[n],AO[n],None,t,(list('ABCD') if let else [x.replace(';',',') if q['format']=='match' else x for x in op]) if op else None,k['answer'],ex,[k['common_mistake']],mis,img=img,aimg=aimg,lettered=let,old=1)
for ch,l in OUT.items():
    for o in l:
        for f in('img','aimg'):
            if f in o:o[f]=[f'img/jee/{x}.webp' for x in o[f]]
json.dump(OUT,open('questions.json','w'),ensure_ascii=False,indent=1);json.dump(PICS,open(A+'pics.json','w'))
from collections import Counter
print({c:(len(l),dict(Counter(o['level'] for o in l)),dict(Counter(o.get('type','single') for o in l))) for c,l in OUT.items()},len(PICS),'pics')
T=json.dumps(OUT,ensure_ascii=False)
print('SMILES left',len(re.findall(r'\{\{',T)),'plain formulas',set(re.findall(r'\b(?:H2O|CO2|O2|H2|SO4|NH3|N2)\b',T)),'tags',Counter(re.findall(r'<\w+>[^<]*',T)).most_common(60))
print('underscore',sorted(set(re.findall(r'[^\s_"]{0,3}_[A-Za-z0-9]+',T)))[:80])
