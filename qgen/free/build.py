"""Builds the free ladder: free/questions.js, one page per topic in free/, sitemap.xml.
Run from the repo root: python3 qgen/free/build.py   (reads qgen/free/picked.json, copied from CHAPTERS)"""
import json,re,html
from PIL import Image
SITE="https://acepoint-chemistry.com/"
O=json.load(open('qgen/free/picked.json',encoding='utf8'))
T=[
('carbonyl','aldehydes-ketones-questions','Aldehydes & Ketones','Organic Compounds Containing Oxygen',85,
 'Aldehydes and Ketones Questions for JEE Main and NEET','Aldol, Cannizzaro, iodoform and Tollens’ test questions with full solutions. 10 free questions for JEE Main, NEET and JEE Advanced, from easy to hard.',
 'Aldol condensation, the Cannizzaro reaction, the iodoform test, and Tollens’ and Fehling’s tests are the parts of this chapter that JEE Main and NEET return to most.',
 [('α-Hydrogen decides the path','An aldehyde with an α-H gives aldol with dilute NaOH. With no α-H and concentrated NaOH, it gives Cannizzaro.'),('Iodoform test','Look for CH₃–CO– or CH₃–CH(OH)–. Ethanal and ethanol both count.'),('Tollens’ and Fehling’s','Aromatic aldehydes such as benzaldehyde pass Tollens’ but fail Fehling’s.')]),
('alkenes','ozonolysis-markovnikov-questions','Alkenes','Hydrocarbons',61,
 'Ozonolysis and Markovnikov Rule Questions for JEE and NEET','Ozonolysis, Markovnikov, anti-Markovnikov and carbocation shift questions with full solutions. 10 free questions for JEE Main, NEET and JEE Advanced.',
 'Alkenes are the most asked organic topic in our JEE Main 2019–2026 analysis. Most questions come down to three ideas: Markovnikov addition, the peroxide effect, and ozonolysis.',
 [('Markovnikov','H⁺ adds first, to give the more stable carbocation. Then check for a hydride or methyl shift.'),('Peroxide effect','It works for HBr only. Br• adds first, so Br ends up on the less substituted carbon.'),('Ozonolysis','Cut the C=C and put =O on each side. To go backwards, join the two C=O carbons.')]),
('sn','sn1-and-sn2-questions','SN1 & SN2','Organic Compounds Containing Halogens',39,
 'SN1 and SN2 Reaction Questions for JEE Main and NEET','SN1 and SN2 reaction questions with answers: rate order, leaving groups and stereochemistry. 10 free questions for JEE Main, NEET, Class 12 and JEE Advanced.',
 'SN1 and SN2 questions usually ask one of three things: which halide reacts fastest, which mechanism runs, or what happens to the configuration.',
 [('SN2 order','CH₃X > 1° > 2° > 3°, because crowding blocks back-side attack.'),('SN1 order','It follows carbocation stability, so 3°, allylic and benzylic halides are fast.'),('Stereochemistry','SN2 inverts the carbon attacked. SN1 at a stereocentre gives mostly a racemic mixture.')]),
('amines','amines-basic-strength-questions','Amines','Organic Compounds Containing Nitrogen',30,
 'Amines Questions for JEE Main and NEET: Basic Strength and Tests','Basic strength of amines, carbylamine and Hinsberg test questions with full solutions. 10 free questions for JEE Main, NEET and JEE Advanced.',
 'Basic strength order, the carbylamine test and the Hinsberg test come up again and again in Amines. The order changes between gas phase and water, and that is where marks are lost.',
 [('Gas phase','3° > 2° > 1° > NH₃, because only the +I effect counts.'),('In water','Methyl: 2° > 1° > 3° > NH₃. Ethyl: 2° > 3° > 1° > NH₃.'),('Tests','Carbylamine is given by 1° amines only. In Hinsberg’s test, the 1° product dissolves in alkali and the 2° product does not.')]),
('goc','goc-acidic-strength-carbocation-questions','GOC','Some Basic Principles of Organic Chemistry',58,
 'GOC Questions: Acidic Strength and Carbocation Stability (JEE, NEET)','GOC questions on acidic strength order and carbocation stability with full solutions. 10 free questions for JEE Main, NEET and JEE Advanced.',
 'Acidic strength and carbocation stability are the base of all organic chemistry. If you can compare two ions, you can predict most reactions.',
 [('Acidic strength','Compare the anions left behind. The more stable the anion, the stronger the acid.'),('Carbocation stability','3° > 2° > 1° > methyl, then check for resonance and aromaticity.'),('Distance matters','The –I effect fades quickly along a chain. The –R effect works from ortho and para, not meta.')]),
]
def fx(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'S_N([12])',r'S<sub>N</sub>\1',s); s=re.sub(r'\bSN([12])\b',r'S<sub>N</sub>\1',s)
    return re.sub(r'([A-Za-zΔ])_([A-Za-z0-9]+)',r'\1<sub>\2</sub>',s)
def sol(s):
    s=re.sub(r'\s*\n?\s*(?=Step \d+\. )','\n',s).strip()
    s=re.sub(r'\s+(?=Option [A-D]: )','\n',s)
    s=re.sub(r'\s*\(NCERT § [\d.]+\)','',s)
    return ''.join(f'<p>{fx(x.strip())}</p>' for x in s.split('\n') if x.strip())
EX={'Main + NEET':'NEET and JEE Main level','Main':'JEE Main level','Adv':'JEE Advanced level',None:'JEE Advanced level'}
STEP=["Easy","Medium 1","Medium 2","Hard 1","Hard 2"]
data=[]
for key,slug,name,chap,nc,title,desc,lead,tips in T:
    qs=[]
    for q in O[key]:
        d={'id':q['id'],'step':int(q['rung'][1]),'exam':EX[q.get('exam')],'q':fx(q['q']).replace('\n','<br>'),'e':sol(q['explain'])}
        if q.get('type')=='num': d['type']='num';assert q['range'][0]==q['range'][1];d['a']=q['range'][0]
        else:
            assert len(q['options'])==4 and q['answer'] in(0,1,2,3)
            d['a']=q['answer'];d['o']=[fx(o) for o in q['options']];d['m']={k:fx(v) for k,v in (q.get('mistakes') or {}).items()}
        if q.get('img'):
            assert len(q['img'])==1;d['img']=q['img'][0];d['w'],d['h']=Image.open(q['img'][0]).size
            d['alt']=f'{html.escape(name)} question with structures and options A to D'
        qs.append(d)
    assert len(qs)==10 and [q['step'] for q in qs]==[1,1,2,2,3,3,4,4,5,5],slug
    data.append({'slug':slug,'name':name.replace('&','&amp;'),'chapter':chap,'concepts':nc,'qs':qs})
open('free/questions.js','w',encoding='utf8').write('/* Built by qgen/free/build.py. Do not edit by hand. */\nwindow.FREE_LADDERS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
def static(q,n):
    o=''
    if q['q']: o+=f'<div class="fl-q">{q["q"]}</div>'
    if q.get('img'): o+=f'<div class="fl-pic"><img src="../{q["img"]}" width="{q["w"]}" height="{q["h"]}" loading="lazy" alt="{q["alt"]}"></div>'
    elif 'o' in q: o+=''.join(f'<div class="fl-op"><b>{"ABCD"[i]}</b><span>{x}</span></div>' for i,x in enumerate(q['o']))
    a=q['a'] if q.get('type')=='num' else 'ABCD'[q['a']]
    return o+f'<details class="fl-sol"><summary><b>Solution</b></summary><p><b>Answer: {a}</b></p>{q["e"]}</details>'
for (key,slug,name,chap,nc,title,desc,lead,tips),d in zip(T,data):
    e=lambda s:html.escape(s)
    body=''
    for k in range(5):
        body+=f'<h2>Step {k+1} <small>{STEP[k]}</small></h2>'
        for j in(2*k,2*k+1): body+=f'<article class="fl-card"><h3>Question {j+1}</h3><div data-q="{j}">{static(d["qs"][j],j)}</div></article>'
    others=''.join(f'<li><a href="{t[1]}.html">{e(t[5])}</a></li>' for t in T if t[1]!=slug)
    open(f'free/{slug}.html','w',encoding='utf8').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | ACE POINT</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}free/{slug}.html">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}free/{slug}.html">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="ladder.css">
<style>*{{box-sizing:border-box}}body{{margin:0;font-family:Montserrat,system-ui,sans-serif;color:#0f2740;background:#f2f6fa;line-height:1.6}}
.w{{max-width:820px;margin:auto;padding:0 16px}}.top{{background:#fff;border-bottom:1px solid #dbe5ef}}.top .w{{display:flex;justify-content:space-between;align-items:center;min-height:62px;gap:12px}}
.top a{{color:#00427a;font-weight:800;text-decoration:none;letter-spacing:.05em}}.top a.in{{background:#00427a;color:#fff;border-radius:999px;padding:10px 18px;font-size:14px;font-weight:700;letter-spacing:0}}
.hd{{background:linear-gradient(135deg,#00427a,#0a5aa0);color:#fff;padding:38px 0}}h1{{font-size:clamp(27px,5vw,40px);line-height:1.15;margin:0 0 12px}}.hd p{{margin:0 0 8px;max-width:640px}}.hd .by{{font-size:14px;opacity:.88}}
h2{{color:#00427a;font-size:23px;margin:34px 0 12px}}h2 small{{font-size:15px;font-weight:600;color:#566b80;margin-left:6px}}article{{margin-bottom:16px}}article h3{{margin:0 0 8px;font-size:15px;color:#0a5aa0}}
.tips{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;padding:0;margin:0;list-style:none}}.tips b{{display:block;color:#00427a}}@media(max-width:700px){{.tips{{grid-template-columns:1fr}}}}
summary{{cursor:pointer;min-height:28px}}.end{{background:#00427a;color:#fff;border-radius:20px;padding:30px 22px;text-align:center;margin:34px 0}}.end h2{{color:#fff;margin:0 0 8px}}.end p{{max-width:520px;margin:0 auto 18px}}.end .fl-btn{{background:#fff;color:#00427a}}
.more a{{color:#0a5aa0;font-weight:600}}.more li{{margin:6px 0}}footer{{padding:24px 0;color:#566b80;font-size:14px}}</style></head>
<body><div class="top"><div class="w"><a href="../home.html">ACE POINT</a><a class="in" href="../?app=1">Student login</a></div></div>
<header class="hd"><div class="w"><h1>{e(title)}</h1><p>{e(lead)}</p><p>Try 10 questions free, no login needed. They start easy and end at JEE Advanced level.</p><p class="by">By Gunjan · IIT Madras alumna</p></div></header>
<main class="w fl"><h2>Remember these first</h2><ul class="tips">{''.join(f'<li><b>{fx(a)}</b>{fx(b)}</li>' for a,b in tips)}</ul>
{body}
<div class="end"><h2>Want the full ladder?</h2><p>The full {e(chap)} ladder has {nc} concepts, plus past papers, and your mistakes are saved so you can fix them. It’s free for early students.</p><a class="fl-btn" href="../?app=1">Start free →</a></div>
<div class="more"><h2>More free questions</h2><ul>{others}</ul></div></main>
<footer><div class="w">© 2026 ACE POINT Chemistry · <a href="../home.html">Home</a> · <a href="../pyq/index.html">Past-year questions</a> · <a href="../notes.html">Notes</a></div></footer>
<script src="questions.js"></script><script src="ladder.js"></script><script>FreeLadder.page("{slug}","../");</script></body></html>
''')
urls=['home.html','notes.html']+[f'free/{t[1]}.html' for t in T]
import glob
urls+=sorted(glob.glob('pyq/**/*.html',recursive=True))
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls)+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /qgen/\n\nSitemap: {SITE}sitemap.xml\n')
print('ok',[(d['slug'],len(d['qs'])) for d in data])
