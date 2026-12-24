# Draws ACE POINT structure pictures: rows of molecules (Kekule SMILES), text and arrows -> img/cbse/*.webp
import sys,math,html,io,re
from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image
rdDepictor.SetPreferCoordGen(True)
def mol(smi,arr=(),bl=30,num=False,rot=0,methyl=True,like=None,lab=None,txt=()):
    m=Chem.MolFromSmiles(smi,sanitize=False)
    Chem.SanitizeMol(m,Chem.SANITIZE_ALL^Chem.SANITIZE_SETAROMATICITY^Chem.SANITIZE_KEKULIZE)
    Chem.AssignStereochemistry(m,cleanIt=True,force=True)
    rdDepictor.Compute2DCoords(m)
    if like:
        t=Chem.MolFromSmiles(like,sanitize=False); Chem.SanitizeMol(t,Chem.SANITIZE_ALL^Chem.SANITIZE_SETAROMATICITY^Chem.SANITIZE_KEKULIZE); rdDepictor.Compute2DCoords(t)
        assert t.GetNumAtoms()==m.GetNumAtoms(),(smi,like)
        for i in range(t.GetNumAtoms()): m.GetConformer().SetAtomPosition(i,t.GetConformer().GetAtomPosition(i))
    for i,(e,w) in (lab or {}).items(): m.GetAtomWithIdx(i).SetProp('_displayLabel',e); m.GetAtomWithIdx(i).SetProp('_displayLabelW',w)
    for a in m.GetAtoms():
        ch,rd,n,sy=a.GetFormalCharge(),a.GetNumRadicalElectrons(),a.GetTotalNumHs(),a.GetSymbol()
        if a.HasProp('_displayLabel') or a.GetDegree()>2 or sy=='N' or not(ch or (sy=='C' and rd)): continue
        q={1:'<sup>+</sup>',-1:'<sup>-</sup>',0:'<sup>•</sup>'}[ch]; h='' if not n else 'H' if n==1 else f'H<sub>{n}</sub>'
        a.SetProp('_displayLabel',sy+h+q); a.SetProp('_displayLabelW',q+(h+sy if n==1 else sy+h))
    m=rdMolDraw2D.PrepareMolForDrawing(m,kekulize=False,addChiralHs=True,wedgeBonds=True)
    d=rdMolDraw2D.MolDraw2DSVG(-1,-1); o=d.drawOptions()
    o.useBWAtomPalette(); o.scalingFactor=bl/1.5; o.bondLineWidth=1.7; o.explicitMethyl=methyl; o.padding=0.12 if arr else 0.04
    o.clearBackground=False; o.prepareMolsBeforeDrawing=False; o.fixedFontSize=14; o.rotate=rot; o.addAtomIndices=num
    d.DrawMolecule(m); P=lambda i:(d.GetDrawCoords(i).x,d.GetDrawCoords(i).y); d.FinishDrawing(); s=d.GetDrawingText()
    s=s[s.index('<svg'):]; ex=''
    def pt(x):
        if isinstance(x,tuple) and x[0]=='o': return (P(x[1])[0]+x[2],P(x[1])[1]+x[3])
        return P(x) if isinstance(x,int) else tuple((a+b)/2 for a,b in zip(P(x[0]),P(x[1])))
    for a,b,k,*hf in arr:  # curved arrow a->b with bend k
        (x1,y1),(x2,y2)=pt(a),pt(b); dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
        off=(9 if isinstance(a,int) else 5)*(1 if k>0 else -1); x1+=nx*off;y1+=ny*off;o2=0 if isinstance(b,tuple) and b[0]=='o' else (3 if isinstance(b,tuple) else 8)*(1 if k>0 else -1); x2+=nx*o2;y2+=ny*o2
        cx,cy=(x1+x2)/2+nx*k,(y1+y2)/2+ny*k; a_=math.atan2(y2-cy,x2-cx)
        h=''.join(f'L{x2-7*math.cos(a_+t):.1f},{y2-7*math.sin(a_+t):.1f}' for t in((.45,0) if hf else (.45,-.45)))
        ex+=f'<path d="M{x1:.1f},{y1:.1f}Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="#c0392b" stroke-width="1.8"/><path d="M{x2:.1f},{y2:.1f}{h}Z" fill="#c0392b"/>'
    for i,dx,dy,t in txt: ex+=f'<text x="{P(i)[0]+dx}" y="{P(i)[1]+dy}" font-size="15" font-family="DejaVu Sans">{t}</text>'
    return s.replace('</svg>',ex+'</svg>')
WM='url("data:image/svg+xml,'+__import__('urllib.parse').parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="130" height="80"><text x="8" y="62" font-family="Arial" font-size="13" font-weight="700" fill="#00427a" fill-opacity=".07" transform="rotate(-24 60 45)">ACE POINT</text></svg>')+'")'
def S(smi,label='',arr=(),**k): return ('m',smi,label,arr,k)
def page(rows,w=390):
    out=''
    for r in rows:
        if isinstance(r,str): out+=f'<div class="t">{r}</div>'; continue
        out+='<div class="r">'
        g=False
        for x in r:
            if x=='↔': out+='<div class="g"><span class="x">↔</span>'; g=True; continue
            if isinstance(x,str): out+=f'<span class="x">{x}</span>'
            elif x[0]=='h': out+=f'<div class="m">{x[1]}<div class="l">{x[2]}</div></div>'
            else: out+=f'<div class="m">{mol(x[1],x[3],**x[4])}<div class="l">{x[2]}</div></div>'
            if g: out+='</div>'; g=False
        out+='</div>'
    return f'<html><body style="margin:0"><div id="f" style="width:{w}px"><style>*{{box-sizing:border-box}}#f{{background:{WM},#fff;padding:46px 10px 12px;font:15px Arial,"DejaVu Sans",sans-serif;color:#111}}.r{{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px 14px;margin:6px 0}}  .g{{display:flex;align-items:center;gap:14px}}.m{{text-align:center}}svg{{overflow:visible;display:block;margin:0 auto}}.l{{font-weight:600;margin-top:3px;font-size:14px}}.x{{font-size:19px;font-weight:600}}.t{{text-align:center;margin:8px 0 2px;font-weight:600;color:#00427a}}sub,sup{{font-size:.7em}}</style>{out}</div></body></html>'
def render(figs,out,only=None):
    from playwright.sync_api import sync_playwright
    import os; os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':420,'height':800},device_scale_factor=2.5)
        for n,r in figs.items():
            if only and n not in only: continue
            pg.set_content(r if isinstance(r,str) else page(r)); png=pg.locator('#f').screenshot()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{out}/{n}.webp',quality=88,method=6)
        b.close()
