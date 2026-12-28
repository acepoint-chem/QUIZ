/* Builds the open past-paper pages in /pyq from the questions already in the app.
   Run from the repo root: node qgen/pyq/build.mjs [jeem] [neet] [jee] [cbse12] [cbse10]   (no argument = all)
   Also rewrites sitemap.xml. A fix made to a question in index.html or data/jeem-pyq.js reaches these pages when this is run again. */
import fs from 'fs';import vm from 'vm';
const SITE='https://acepoint-chemistry.com/',only=process.argv.slice(2);
const src=fs.readFileSync('index.html','utf8'),SZ=JSON.parse(fs.readFileSync('qgen/pyq/sizes.json','utf8'));
const c0=src.indexOf('const CHAPTERS =')+16,C=vm.runInNewContext('('+src.slice(c0,src.indexOf('\n};',c0)+2)+')',{});
const w={window:{}};vm.runInNewContext(fs.readFileSync('data/jeem-pyq.js','utf8'),w);
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const a=src.indexOf('const fx = s =>'),b=src.indexOf('const LEVELS =',a);
const {fx,matchHTML}=vm.runInNewContext(src.slice(a,b)+';({fx,matchHTML})',{esc});
const has=/Alcohol|alcohol|Phenol|phenol|Ether |Dehydration/,acid=/^Carboxylic|Acid derivatives|carboxylic/;
/* slug, page name, chapter ids, ladder concepts are read from the app, optional topic filter, optional free ladder page */
const F={goc:['goc-acidic-strength-carbocation-questions','GOC'],hc:['ozonolysis-markovnikov-questions','Alkenes'],halo:['sn1-and-sn2-questions','SN1 and SN2'],am:['amines-basic-strength-questions','Amines'],ald:['aldehydes-ketones-questions','Aldehydes and Ketones']};
const P={
jeem:{dir:'jee-main',ex:'JEE Main',long:'JEE Main',key:'jpyq',pages:[
['amines','Amines',['m18-nitro'],,F.am],['goc','GOC',['m14-goc'],,F.goc],['coordination-compounds','Coordination Compounds',['m12-coord']],['aldehydes-and-ketones','Aldehydes and Ketones',['m17-oxy'],t=>!has.test(t)&&!acid.test(t),F.ald],['hydrocarbons','Hydrocarbons',['m15-hc'],,F.hc],['haloalkanes-and-haloarenes','Haloalkanes and Haloarenes',['m16-halo'],,F.halo],['alcohols-phenols-and-ethers','Alcohols, Phenols and Ethers',['m17-oxy'],t=>has.test(t)&&!acid.test(t)],['carboxylic-acids','Carboxylic Acids',['m17-oxy'],t=>acid.test(t)],['isomerism','Isomerism',['m14-iso']],['biomolecules','Biomolecules',['m19-bio']],
['chemical-bonding','Chemical Bonding',['m03-bond']],['d-and-f-block-elements','d and f Block Elements',['m11-dblock']],['p-block-elements','p Block Elements',['m10-pblock']],['periodic-table','Periodic Table and Periodicity',['m09-period']],['electrochemistry-and-redox','Electrochemistry and Redox Reactions',['m07-redox']],['solutions','Solutions',['m05-soln']],['chemical-kinetics','Chemical Kinetics',['m08-kin']],['thermodynamics','Thermodynamics (Chemistry)',['m04-thermo']],['equilibrium','Equilibrium',['m06-equil']],['atomic-structure','Atomic Structure',['m02-atom']],['mole-concept','Mole Concept',['m01-basic']],['purification-of-organic-compounds','Purification of Organic Compounds',['m13-purif']],['salt-analysis-and-practical-chemistry','Salt Analysis and Practical Chemistry',['m20-prac']]]},
neet:{dir:'neet',ex:'NEET',long:'NEET',key:'npyq',gap:'The 2024 paper is not on these pages yet.',pages:[
['aldehydes-ketones-alcohols-acids','Alcohols, Aldehydes, Ketones and Acids',['n17-oxy'],,F.ald],['hydrocarbons-and-haloalkanes','Hydrocarbons and Haloalkanes',['n15-hc','n16-halo'],,F.hc],['goc-and-purification','GOC and Purification',['n14-goc','n13-purif'],,F.goc],['amines','Amines',['n18-nitro'],,F.am],['biomolecules','Biomolecules',['n19-bio']],['coordination-compounds','Coordination Compounds',['n12-coord']],['chemical-bonding','Chemical Bonding',['n03-bond']],['d-and-f-block-elements','d and f Block Elements',['n11-dblock']],['p-block-elements','p Block Elements',['n10-pblock']],['periodic-table','Periodic Table and Periodicity',['n09-period']],['electrochemistry-and-redox','Electrochemistry and Redox Reactions',['n07-redox']],['solutions','Solutions',['n05-soln']],['chemical-kinetics','Chemical Kinetics',['n08-kin']],['thermodynamics','Thermodynamics (Chemistry)',['n04-thermo']],['equilibrium','Equilibrium',['n06-equil']],['atomic-structure','Atomic Structure',['n02-atom']],['mole-concept','Mole Concept',['n01-basic']]]},
jee:{dir:'jee-advanced',ex:'JEE Advanced',long:'JEE Advanced',key:'jpyq',pages:[
['hydrocarbons','Hydrocarbons',['a15-hc'],,F.hc],['oxygen-compounds','Alcohols, Phenols, Aldehydes, Ketones and Acids',['a17-oxy'],,F.ald],['goc','GOC and Isomerism',['a14-goc'],,F.goc],['amines','Amines',['a18-nitro'],,F.am],['haloalkanes-and-haloarenes','Haloalkanes and Haloarenes',['a16-halo'],,F.halo],['biomolecules','Biomolecules',['a19-bio']],['coordination-and-d-block','Coordination Compounds and d Block',['a12-coord','a11-dblock']],['p-block-elements','p Block Elements',['a10-pblock','a09-period']],['chemical-bonding','Chemical Bonding',['a03-bond']],['salt-analysis-and-practical-chemistry','Salt Analysis and Practical Chemistry',['a20-prac','a13-purif']],['electrochemistry-and-redox','Electrochemistry and Redox Reactions',['a07-redox']],['solutions','Solutions',['a05-soln']],['chemical-kinetics','Chemical Kinetics',['a08-kin']],['thermodynamics','Thermodynamics (Chemistry)',['a04-thermo']],['equilibrium','Equilibrium',['a06-equil']],['atomic-structure','Atomic Structure',['a02-atom']],['mole-concept','Mole Concept',['a01-basic']]]},
/* CBSE: repeats are clubbed (asked = every paper, ways = other forms) and most answers are written */
cbse12:{dir:'cbse-class-12',ex:'CBSE Class 12',key:'pyq',club:1,pages:[['solutions','Solutions',['c12-1']],['electrochemistry','Electrochemistry',['c12-2']],['chemical-kinetics','Chemical Kinetics',['c12-3']],['d-and-f-block-elements','d and f Block Elements',['c12-4']],['coordination-compounds','Coordination Compounds',['c12-5']],['haloalkanes-and-haloarenes','Haloalkanes and Haloarenes',['c12-6']],['alcohols-phenols-and-ethers','Alcohols, Phenols and Ethers',['c12-7']],['aldehydes-ketones-and-carboxylic-acids','Aldehydes, Ketones and Carboxylic Acids',['c12-8']],['amines','Amines',['c12-9']],['biomolecules','Biomolecules',['c12-10']]]},
cbse10:{dir:'cbse-class-10',ex:'CBSE Class 10',key:'pyq',club:1,pages:[['chemical-reactions-and-equations','Chemical Reactions and Equations',['c10-1']],['acids-bases-and-salts','Acids, Bases and Salts',['c10-2']],['metals-and-non-metals','Metals and Non-metals',['c10-3']],['carbon-and-its-compounds','Carbon and its Compounds',['c10-4']]]}};
/* In the app an Advanced question's topic holds only the first item of its syllabus line, so these pages head the questions by the whole line (q.syl) */
const AH=[
[/^Calculations \(based/,'Mole calculations and titrations'],
[/^Concentration in terms/,'Concentration terms'],
[/^Qualitative quantum/,'Quantum numbers, orbitals and wave functions'],
[/^Bohr model/,'Bohr model and hydrogen spectrum'],
[/^Molecular orbital energy/,'Molecular orbital theory'],
[/^Orbital overlap/,'Orbital overlap and covalent bond'],
[/^Polarity/,'Polarity and dipole moment'],
[/^Internal energy, work/,'Work, heat and internal energy'],
[/^Enthalpy, heat cap|^Enthalpy of reaction/,'Enthalpy, heat capacity and Hess’s law'],
[/^Significance of/,'ΔG and equilibrium'],
[/^Criteria of equil|^Gibbs energy/,'Gibbs energy and spontaneity'],
[/^Intensive and/,'State functions and first law'],
[/^Colligative/,'Colligative properties'],
[/^Solubility product/,'Solubility product, buffers and pH'],
[/^Equilibrium constant/,'Equilibrium constant and Le Chatelier’s principle'],
[/^Electrolytic cond/,'Conductivity and Kohlrausch’s law'],
[/^Electrochemical work/,'Nernst equation and electrical work'],
[/^Batteries/,'Batteries and fuel cells'],
[/^Standard electrode/,'Electrode potentials'],
[/^Differential and/,'Zero and first order reactions'],
[/^Rate law/,'Rate law, rate constant and half-life'],
[/^Order and mol/,'Order and molecularity'],
[/^Temperature dep/,'Arrhenius equation'],
[/^Periodic trends/,'Periodic trends'],
[/^Oxidation state and trends/,'Trends across groups 13 to 17'],
[/^Preparation, structure, and reactions of oxo/,'Dichromate, chromate and permanganate'],
[/^Oxidation states/,'Oxidation states of metals'],
[/^Nomenclature, cis/,'Naming, isomerism and hybridisation'],
[/^Ligands and/,'Ligands and spectrochemical series'],
[/^Magnetic prop/,'Magnetism and colour'],
[/^Bonding \[VBT/,'Bonding: VBT and crystal field theory'],
[/^Detection of elements/,'Detection of elements'],
[/^Stereoisomers/,'Stereoisomers and chirality'],
[/^Formation, structure and/,'Carbocations, carbanions and radicals'],
[/^Acidity and/,'Acid and base strength'],
[/^Structural and geo/,'Structural and geometrical isomerism'],
[/^Inductive,/,'Electronic effects'],
[/^IUPAC nom/,'IUPAC naming'],
[/^Reactions of alkenes with KMnO4/,'Alkenes with KMnO₄ and ozone'],
[/^Metal acet/,'Metal acetylides'],
[/^Cyclic poly/,'Cyclic polymerisation of alkynes'],
[/^Acid catalysed|^Electrophilic addition/,'Electrophilic addition to alkenes'],
[/^Reactions: combustion/,'Alkane reactions and halogenation'],
[/^Nucleophilic substitution reactions/,'SN1, SN2 and stereochemistry'],
[/^Grignard/,'Grignard reactions'],
[/^Reactions: reduction, halogenation/,'Carboxylic acid reactions'],
[/^Aldol/,'Aldol and Cannizzaro reactions'],
[/^Haloform/,'Haloform reaction'],
[/^Preparation, Electrophilic/,'Phenol preparation and substitution'],
[/^Preparation of: ald|^Benzaldehyde/,'Aldehyde and ketone preparation'],
[/^Etherif|^Preparation by Will/,'Ether preparation'],
[/^Preparation: from nit/,'Carboxylic acid preparation'],
[/^Reactions with: sod|^Reactions: ester/,'Alcohol reactions'],
[/^Reactions: oxidation, red/,'Aldehyde and ketone reactions'],
[/^Reimer/,'Reimer–Tiemann and Kolbe reactions'],
[/^Reaction with nitrous/,'Nitrous acid and azo coupling'],
[/^Reactions: Hoff/,'Hoffmann bromamide and Gabriel synthesis'],
[/^Preparation from nitro/,'Amine preparation'],
[/^Sandmeyer/,'Sandmeyer and related reactions'],
[/^Carbylamine/,'Carbylamine and Hinsberg tests'],
[/^Carbohydrates: Gly/,'Glycosides and hydrolysis'],
[/^Carbohydrates: Mono/,'Mono- and disaccharides'],
[/^Proteins/,'Amino acids and proteins'],
[/^Nucleic/,'DNA and RNA'],
[/^Carbohydrates: Ox/,'Oxidation of carbohydrates'],
[/^Groups I to V/,'Cation analysis'],
[/^Detection and ident/,'Functional group tests'],
[/^Nitrate, hal/,'Anion analysis']];
const head2=(p,q)=>{if(p!=='jee')return q;const m=AH.find(x=>x[0].test(q.syl||''));return m?{...q,topic:m[1]}:q};
const load=(p,id)=>{const h=C[p].find(h=>h.id===id);let q=(h[P[p].key]||[]).slice();if(p==='jeem'){const x=w.window.JEEM_PYQ_EXTRA[id]||[],k=new Set(q.map(z=>z.id));q=q.concat(x.filter(z=>!k.has(z.id)))}return{h,q:q.filter(z=>P[p].club||z.type!=='written').map(z=>head2(p,z))}};
const label=(p,q)=>P[p].ex+' '+q.year+(q.paper?' · '+q.paper.replace(/^(Main|Adv)\s+/,'').replace(/ · Chemistry$/,''):'');
const L='ABCD',para=s=>s.split(/\n+/).map(x=>x.trim()).filter(Boolean).map(x=>`<p>${fx(x)}</p>`).join('');
/* NEET solutions number the options 1-4; the pages letter them A-D */
const lett=(p,s)=>p!=='neet'?String(s):String(s).replace(/\b(Opts?|Options?|options?|opts?)\.? ?\(?([1-4])\)?(?![\d.]*\d)((?:(?:,| and|, and| or|\/| &) ?\(?[1-4]\)?(?![\d.]))*)/g,(_,w,d,rest)=>(/^[Oo]pts?$/.test(w)?(w[0]==='O'?'Option':'option')+(rest?'s':''):w)+' '+L[d-1]+rest.replace(/[1-4]/g,x=>L[x-1]));
function solution(p,q){
  let t=lett(p,q.explain),key='',slip='',m;
  if((m=t.match(/([\s\S]*)Key idea:\s*([\s\S]*)$/))){t=m[1].trim();key=m[2].trim()}
  let opts=[];
  if(p==='neet'&&/ \| /.test(t)){opts=t.split(/\s*\|\s*/);t=''}
  else if((m=t.match(/^([\s\S]*?)\n?Working:\s*([\s\S]*)$/))){slip=m[1].trim();t=m[2].trim()}
  const traps=(q.traps||[]).filter(Boolean).map(x=>lett(p,x));
  const ans=q.type==='num'?fx(q.answer):Array.isArray(q.answer)?q.answer.map(i=>L[i]).join(', ')+(q.alts?' (also accepted: '+q.alts.filter(x=>x.join()!==q.answer.join()).map(x=>x.map(i=>L[i]).join(', ')).join(' or ')+')':''):L[q.answer];
  return `<p><b>Answer: ${ans}</b></p>`+(t?para(t):'')+(opts.length?`<ul>${opts.map(x=>`<li>${fx(x)}</li>`).join('')}</ul>`:'')+(key?`<p class="key"><b>Key idea:</b> ${fx(key)}</p>`:'')+
   (slip||traps.length?`<div class="why"><b>Where students slip</b>${slip?para(slip):''}${traps.length?`<ul>${traps.map(x=>`<li>${fx(x)}</li>`).join('')}</ul>`:''}</div>`:'');
}
const times=n=>n===1?'once':n+' times',pics=(q,list,root)=>(list||[]).map(f=>{const s=SZ[f];if(!s)throw Error('size '+f);return`<div class="fl-pic"><img src="${root}${f}" width="${s[0]}" height="${s[1]}" ${s[0]<700?`style="max-width:${s[0]}px" `:''}loading="lazy" alt="${esc(q.topic)} drawing"></div>`}).join('');
const years=q=>{const m=new Map();q.asked.forEach(([y])=>m.set(y,(m.get(y)||0)+1));return[...m].map(([y,n])=>y+(n>1?' ×'+n:'')).join(', ')};
const ways=q=>`<div class="ways">${(q.ways||[]).length?`<b>Also asked in these ways</b><ul>${q.ways.map(x=>`<li>${fx(x)}</li>`).join('')}</ul>`:''}<p class="fl-meta">Papers: ${esc([...new Set(q.asked.map(x=>x[0]))].map(y=>y+': '+q.asked.filter(x=>x[0]===y).map(x=>x[1]).join(', ')).join(' · '))}</p></div>`;
function clubbed(p,q,n,root){
  const wr=q.type==='written',multi=Array.isArray(q.answer),txt=matchHTML(q.q)||`<div class="pre">${fx(q.q)}</div>`;
  const top=`<p class="fl-meta"><b>Q${n}</b> · ${q.marks} mark${q.marks>1?'s':''} · <span class="askd">🔁 Asked ${times(q.asked.length)}: ${years(q)}</span></p><div class="fl-q">${txt}</div>${pics(q,q.img,root)}`;
  if(wr)return`<article class="fl-card pq wr" id="${esc(q.id)}">${top}<details class="fl-sol"><summary>Show the answer</summary><p><b>Model answer</b></p><div class="pre">${fx(q.answer)}</div>${pics(q,q.aimg,root)}${q.explain?`<p class="key">${fx(q.explain)}</p>`:''}${ways(q)}</details></article>`;
  const d=multi?`data-m='${JSON.stringify([q.answer])}'`:`data-a="${q.answer}"`;
  return`<article class="fl-card pq" id="${esc(q.id)}" ${d}>${top}${multi?'<p class="fl-meta">One or more options may be correct. Tap all of them, then Check.</p>':''}<div class="fl-ops">${q.options.map((o,i)=>`<button type="button" class="fl-op"><b>${L[i]}</b><span>${fx(o)}</span></button>`).join('')}</div>${multi?'<button type="button" class="fl-btn chk">Check</button>':''}<details class="fl-sol"><summary>Show the solution</summary><div class="v" aria-live="polite"></div>${solution(p,q)}${pics(q,q.aimg,root)}${ways(q)}</details></article>`;
}
function question(p,q,n,name,root){
  if(P[p].club)return clubbed(p,q,n,root);
  const num=q.type==='num',multi=Array.isArray(q.answer),let_=q.lettered||(!q.options&&!num);
  const d=num?`data-r='${JSON.stringify(q.ranges||[q.range])}'`:multi?`data-m='${JSON.stringify(q.alts||[q.answer])}'`:`data-a="${q.answer}"`;
  const im=(q.img||[]).map(f=>{const s=SZ[f];if(!s)throw Error('size '+f);return`<div class="fl-pic"><img src="${root}${f}" width="${s[0]}" height="${s[1]}" ${s[0]<700?`style="max-width:${s[0]}px" `:""}loading="lazy" alt="${esc(label(p,q))} ${esc(q.topic)} question"></div>`}).join('');
  const txt=q.q?(matchHTML(q.q)||`<div class="pre">${fx(q.q)}</div>`):'';
  const op=num?`<div class="fl-num"><input type="text" autocomplete="off" aria-label="Your answer (a number)" placeholder="Number"><button type="button" class="fl-btn">Check</button></div>`
   :`${multi?'<p class="fl-meta">One or more options may be correct. Tap all of them, then Check.</p>':''}<div class="fl-ops${let_?' let':''}">${[0,1,2,3].map(i=>`<button type="button" class="fl-op"><b>${L[i]}</b>${let_?'':`<span>${fx(q.options[i])}</span>`}</button>`).join('')}</div>${multi?'<button type="button" class="fl-btn chk">Check</button>':''}`;
  return `<article class="fl-card pq" id="${esc(q.id)}" ${d}><p class="fl-meta"><b>Q${n}</b> · ${esc(label(p,q))}</p><div class="fl-q">${txt}</div>${im}${op}<details class="fl-sol"><summary>Show the solution</summary><div class="v" aria-live="polite"></div>${solution(p,q)}</details></article>`;
}
const sl=s=>'t-'+s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const head=(title,desc,url,root)=>`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)} | ACE POINT</title><meta name="description" content="${esc(desc)}"><link rel="canonical" href="${SITE}${url}">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="${SITE}${url}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="${root}free/ladder.css"><link rel="stylesheet" href="${root}pyq/pyq.css"></head>
<body><div class="top"><div class="w"><a href="${root}home.html">ACE POINT</a><a class="in" href="${root}?app=1">Student login</a></div></div>`;
const foot=root=>`<footer><div class="w">© 2026 ACE POINT Chemistry · <a href="${root}home.html">Home</a> · <a href="${root}pyq/index.html">All PYQs</a> · <a href="${root}notes.html">Notes</a></div></footer>`;
const sum={};let total=0;
for(const p in P){const E=P[p];
  const info=E.pages.map(([slug,name,ids,flt,free])=>{const hs=ids.map(i=>load(p,i));let qs=hs.flatMap(x=>x.q);if(flt)qs=qs.filter(q=>flt(q.topic));
    const g={};qs.forEach(q=>(g[q.topic]=g[q.topic]||[]).push(q));
    const wt=l=>E.club?l.reduce((n,q)=>n+q.asked.length,0):l.length,T=Object.entries(g).sort((x,y)=>wt(y[1])-wt(x[1])||x[0].localeCompare(y[0]));T.forEach(t=>t[1].sort((x,y)=>E.club?y.asked.length-x.asked.length:y.year-x.year||x.qno-y.qno));
    const Y=E.club?qs.flatMap(q=>q.asked.map(z=>z[0])).filter(y=>y>2021):qs.map(q=>q.year);return{slug,name,qs,T,free,y0:Math.min(...Y),y1:Math.max(...Y),lad:hs.reduce((n,x)=>n+((x.h.ladder||[]).length),0)}});
  sum[p]=info;
  if(only.length&&!only.includes(p))continue;
  fs.mkdirSync('pyq/'+E.dir,{recursive:true});
  for(const I of info){const {slug,name,qs,T,free,y0,y1,lad}=I,url=`pyq/${E.dir}/${slug}.html`,root='../../',title=`${name} ${E.ex} PYQs with Solutions (${y0}–${y1})`;
    const top=T.slice(0,3).map(t=>t[0].toLowerCase()===t[0]?t[0]:t[0]),desc=`${qs.length} ${name} previous year questions from ${E.ex} ${y0}–${y1}, sorted by topic, each with a full solution. Practise free, no login.`;const D=E.club?`${qs.length} ${name} questions from the official ${E.ex} board papers ${y0}–${y1}, topic wise, with model answers. See how many times each was asked. Free, no login.`:desc;
    let n=0;const body=T.map(([t,L2])=>`<section id="${sl(t)}"><h2>${fx(t)} <small>${L2.length} question${L2.length>1?'s':''}</small></h2>${L2.map(q=>question(p,q,++n,name,root)).join('\n')}</section>`).join('\n');
    const wt=l=>E.club?l.reduce((n,q)=>n+q.asked.length,0):l.length,mx=wt(T[0][1]),rec=y1-2;
    const html=head(title,D,url,root)+`
<header class="hd"><div class="w"><p class="cr"><a href="../index.html">PYQs</a> › <a href="index.html">${E.ex}</a></p><h1>${esc(name)} ${E.ex} PYQs</h1><p>${E.club?`${qs.length} questions from the official CBSE papers of ${y0} to ${y1}, sorted topic by topic, with model answers. A question that came more than once is shown once, with the years it came in. Free, no login needed.`:`${qs.length} past-paper questions from ${E.ex} ${y0} to ${y1}, sorted topic by topic, with full solutions${qs.some(q=>q.traps?.length)?' and the slips to watch for':''}. Free, no login needed.`}</p><p class="by">Solutions by ACE POINT · Gunjan, IIT Madras alumna</p></div></header>
<main class="w fl"><section class="what"><h2>What gets asked most</h2><p>Questions on this page, by topic. Tap a topic to jump to it.</p><ol class="bars">${T.map(([t,l])=>{const r=l.filter(q=>q.year>=rec).length;return`<li><a href="#${sl(t)}"><span>${fx(t)}</span><i style="width:${Math.max(4,Math.round(wt(l)/mx*100))}%"></i><b>${l.length}</b><small>${E.club?`asked ${times(wt(l))}`:r?`${r} since ${rec}`:`none since ${rec}`}</small></a></li>`}).join('')}</ol>${E.gap?`<p class="fl-meta">${E.gap}</p>`:''}</section>
${body}
<div class="end"><h2>Next: fix the ones you got wrong</h2><p>${lad?`In the app, the ${esc(name)} ladder takes you from easy to exam level, one concept at a time.`:E.club?'In the app you can type your answer and see which key points you missed.':'In the app you can practise this chapter in exam mode.'} Your mistakes are saved so you can redo them. It’s free for early students.</p><a class="fl-btn" href="${root}?app=1">${lad?'Climb the ladder':'Practise in the app'} →</a>${free?`<p class="alt"><a href="${root}free/${free[0]}.html">Or try 10 free ${free[1]} ladder questions, no login</a></p>`:''}</div>
<nav class="more"><h2>More ${E.ex} chapters</h2><ul>${info.filter(x=>x!==I).map(x=>`<li><a href="${x.slug}.html">${esc(x.name)}</a> <small>${x.qs.length}</small></li>`).join('')}</ul>${(()=>{const o=Object.keys(P).filter(k=>k!==p&&fs.existsSync('pyq/'+P[k].dir)).flatMap(k=>P[k].pages.filter(z=>z[0]===slug).map(z=>`<a href="../${P[k].dir}/${slug}.html">${esc(z[1])} ${P[k].ex} PYQs</a>`));return o.length?`<p>Same chapter, other exams: ${o.join(' · ')}</p>`:''})()}</nav></main>
<div class="bar" hidden><div class="w"><span id="sc"></span><a href="${root}?app=1">Sign in to save mistakes</a></div></div>
${foot(root)}<script src="${root}pyq/pyq.js"></script></body></html>
`;
    fs.writeFileSync(url,html);total+=qs.length;console.log(E.dir,slug,qs.length,Math.round(html.length/1024)+'KB');}
  const N=info.reduce((n,x)=>n+x.qs.length,0),y0=Math.min(...info.map(x=>x.y0)),y1=Math.max(...info.map(x=>x.y1)),t=`${E.ex} Chemistry PYQs Chapter Wise with Solutions (${y0}–${y1})`;
  fs.writeFileSync(`pyq/${E.dir}/index.html`,head(t,`${N} ${E.ex} Chemistry previous year questions, chapter wise and topic wise, with full solutions. Practise free, no login.`,`pyq/${E.dir}/index.html`,'../../')+`
<header class="hd"><div class="w"><p class="cr"><a href="../index.html">PYQs</a></p><h1>${E.ex} Chemistry PYQs, chapter wise</h1><p>${N.toLocaleString('en-IN')} past-paper questions from ${y0} to ${y1}. Pick a chapter; inside, the questions are sorted topic by topic with full solutions.</p></div></header>
<main class="w"><ul class="chs">${info.map(x=>`<li><a href="${x.slug}.html"><b>${esc(x.name)}</b><span>${x.qs.length} questions</span><small>Most asked: ${fx(x.T[0][0])}</small></a></li>`).join('')}</ul><p>Topics that have left the current syllabus are not on these pages.${E.gap?' '+E.gap:''}</p></main>${foot('../../')}</body></html>
`);
}
/* main PYQ page: lists only exams that are already built */
const live=Object.keys(P).filter(p=>fs.existsSync(`pyq/${P[p].dir}/index.html`));
fs.writeFileSync('pyq/index.html',head('Chemistry PYQs with Solutions: '+live.map(p=>P[p].ex).join(', '),'Chapter-wise Chemistry previous year questions for '+live.map(p=>P[p].ex).join(', ')+', with full solutions. Practise free, no login.','pyq/index.html','../')+`
<header class="hd"><div class="w"><h1>Chemistry PYQs with solutions</h1><p>Past-paper questions, chapter by chapter and topic by topic. Answer them here and see the full solution. Free, no login needed.</p></div></header>
<main class="w">${live.map(p=>`<h2>${P[p].ex}</h2><ul class="chs">${sum[p].map(x=>`<li><a href="${P[p].dir}/${x.slug}.html"><b>${esc(x.name)}</b><span>${x.qs.length} questions</span></a></li>`).join('')}</ul>`).join('')}</main>${foot('../')}</body></html>
`);
const fr=fs.readdirSync('free').filter(f=>f.endsWith('.html')).map(f=>'free/'+f),py=['pyq/index.html',...live.flatMap(p=>[`pyq/${P[p].dir}/index.html`,...sum[p].map(x=>`pyq/${P[p].dir}/${x.slug}.html`)])];
fs.writeFileSync('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+['home.html','notes.html',...fr,...py].map(u=>`  <url><loc>${SITE}${u}</loc></url>\n`).join('')+'</urlset>\n');
console.log('questions built',total,'| urls',2+fr.length+py.length);
