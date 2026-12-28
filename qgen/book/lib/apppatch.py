# small app changes needed by the book questions (safe to run again): homework typing S1.1 / I1.1, "Solved example 1.1" label
from common import ROOT
p=ROOT+'index.html'; s=open(p,encoding='utf8').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
if 'const hwKey' not in s:
    rep('q.src === "ncert" && q.paper && q.paper !== "Exercise" ? q.paper + " Q" + q.qno : String(q.qno);',
 '''q.src === "ncert" && q.paper && q.paper !== "Exercise" ? q.paper + (q.paper === "Solved example" ? " " : " Q") + q.qno : String(q.qno);
// Typed numbers in the homework picker: 1.1 = exercise, S1.1 = solved example, I1.1 = intext question
const hwKey = q => (q.paper === "Solved example" ? "S" : q.paper === "Intext" ? "I" : "") + q.qno;''')
    rep('const at = n => list.findIndex(q => String(q.qno) === n), out = [], bad = [];','const at = n => list.findIndex(q => hwKey(q).toUpperCase() === n.toUpperCase()), out = [], bad = [];')
    rep('const [a, b] = t.split("-"), i = at(a), j = b === undefined ? i : at(b);','const [a, b] = t.split("-"), pre = /^[SI](?=\\d)/i.exec(a), i = at(a), j = b === undefined ? i : at(pre && /^\\d/.test(b) ? pre[0] + b : b);')
    rep('typed = !PYQ_PFX[src] && new Set(list.map(q => String(q.qno))).size === list.length, tops =','typed = !PYQ_PFX[src] && new Set(list.map(hwKey)).size === list.length, ex = list.filter(q => hwKey(q) === String(q.qno)), sm = ex.length > 6 ? ex : list, has = p => list.some(q => q.paper === p), tops =')
    rep('placeholder="${esc(`${list[0].qno}, ${list[Math.min(3, list.length-1)].qno}-${list[Math.min(6, list.length-1)].qno}`)}"','placeholder="${esc(`${hwKey(sm[0])}, ${hwKey(sm[Math.min(3, sm.length-1)])}-${hwKey(sm[Math.min(6, sm.length-1)])}`)}"')
    rep('<div class="err" id="hwNumErr"></div>` : ""}','<div class="err" id="hwNumErr"></div>${has("Solved example") || has("Intext") ? `<p class="muted small">Exercise: just the number (${esc(ex.length ? ex[0].qno : "1.1")}). ${has("Solved example") ? "Solved example: put S in front (S" + esc(list.find(q => q.paper === "Solved example").qno) + "). " : ""}${has("Intext") ? "Intext: put I in front (I" + esc(list.find(q => q.paper === "Intext").qno) + ")." : ""}</p>` : ""}` : ""}')
    rep('(q.qno ? " Q" + q.qno : "") : "")','(q.qno ? (q.paper === "Solved example" ? " " : " Q") + q.qno : "") : "")')
    open(p,'w',encoding='utf8').write(s); print('app patched')

s=open(p,encoding='utf8').read()
if 'an.length < 2 && /[a-z]/' not in s:   # a single letter must not count as a key point when other wordings exist
    rep('const an = normTxt(a); return an && ','const an = normTxt(a); if (an.length < 2 && /[a-z]/.test(an) && alts.length > 1) return false; return an && ')
    open(p,'w',encoding='utf8').write(s); print('kwCheck patched')

s=open(p,encoding='utf8').read()
if '/\\d/.test(w) ? 0' not in s:   # but-1-ene must not pass for but-2-ene
    rep('const wordOk = w => { const tol = w.length >= 9','const wordOk = w => { const tol = /\\d/.test(w) ? 0 : w.length >= 9')
    open(p,'w',encoding='utf8').write(s); print('digit words exact')
