from fig import *
H=lambda h,label='': ('h',h,label)
T=lambda x,y,s,a='middle',f='#111',w=400,z=14: f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{f}" font-family="DejaVu Sans,Arial">{s}</text>'
def beaker(x,col): return f'<rect x="{x}" y="165" width="120" height="85" fill="{col}"/><path d="M{x-4},128 L{x},132 V250 H{x+120} V132 L{x+124},128" fill="none" stroke="#333" stroke-width="2"/>'
cell=('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="335" viewBox="0 0 360 335">'
 '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0L8,4L0,8Z" fill="#c0392b"/></marker></defs>'
 +beaker(20,'#e8f1fa')+beaker(220,'#e8f1fa')
 # salt bridge
 +'<path d="M112,205 V120 Q112,108 124,108 H236 Q248,108 248,120 V205" fill="none" stroke="#333" stroke-width="18"/><path d="M112,203.5 V120 Q112,108 124,108 H236 Q248,108 248,120 V203.5" fill="none" stroke="#fbe6a8" stroke-width="14"/>'
 # electrodes
 +'<rect x="50" y="90" width="20" height="135" fill="#9aa5b1" stroke="#333"/><rect x="290" y="90" width="20" height="135" fill="#d9dee3" stroke="#333"/>'
 # wire + meter
 +'<path d="M60,90 V45 H300 V90" fill="none" stroke="#333" stroke-width="2"/><circle cx="180" cy="45" r="17" fill="#fff" stroke="#333" stroke-width="2"/>'+T(180,50,'V',w=700)
 +'<path d="M85,33 H140" stroke="#c0392b" stroke-width="2" marker-end="url(#ah)"/>'+T(110,24,'electrons',f='#c0392b')
 +'<path d="M220,33 H275" stroke="#c0392b" stroke-width="2" marker-end="url(#ah)"/>'
 +T(180,90,'salt bridge')
 +T(38,100,'Zn',w=700)+T(324,100,'Ag',w=700)+T(38,120,'–',w=700,z=20)+T(324,120,'+',w=700,z=20)
 +T(80,244,'Zn²⁺(aq)')+T(280,244,'Ag⁺(aq)')
 +T(80,274,'Anode (–)',w=700)+T(280,274,'Cathode (+)',w=700)+T(80,295,'oxidation')+T(280,295,'reduction')
 +T(80,318,'Zn → Zn²⁺ + 2e⁻',z=13)+T(280,318,'2Ag⁺ + 2e⁻ → 2Ag',z=13)+'</svg>')
FIG={
 'c11-7-N05s':[[S('O=S(=O)(O)OO','H<sub>2</sub>SO<sub>5</sub>: S = +6, one O–O bond',bl=44)],[S('[O-][Cr](=O)(=O)O[Cr](=O)(=O)[O-]','Cr<sub>2</sub>O<sub>7</sub><sup>2–</sup>: each Cr = +6',bl=46)],[S('[O-][N+](=O)[O-]','NO<sub>3</sub><sup>–</sup>: N = +5 (one resonance form)',bl=44)]],
 'c11-7-N30s':[[H(cell,'')]],
}
