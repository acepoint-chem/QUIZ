# python3 lib/figs.py c11-1 [name ...]  renders FIG of <ch>/figs_n.py and figs_e.py to img/cbse/<name>.webp
import sys,os,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from common import *; from fig import render
ch=sys.argv[1]
for f in('figs_n','figs_e'):
    p=f'{BOOK}/{ch}/{f}.py'
    if not os.path.exists(p): continue
    sp=importlib.util.spec_from_file_location(f,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    only=[n for n in sys.argv[2:] if n in m.FIG]
    if sys.argv[2:] and not only: continue
    assert all(n.startswith(ch+'-') for n in m.FIG); render(m.FIG,ROOT+'img/cbse',only or None); print(f,len(only or m.FIG),'rendered')
