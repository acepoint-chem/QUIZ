import sys; from crop import *
from PIL import ImageDraw
L=[a.rsplit(':',1) for a in sys.argv[2:]]; I=[]
import glob
for k,n in L:
    b=os.path.basename(glob.glob('pdf/%s*.pdf'%k)[0])[:-4]; im=crop(b,int(n),'x.png')
    if im: im=im.copy(); ImageDraw.Draw(im).text((5,2),k+' Q'+n,fill=0); I.append(im)
cols=2; W=max(i.width for i in I); rows=[I[i:i+cols] for i in range(0,len(I),cols)]
H=sum(max(i.height for i in r)+8 for r in rows); o=Image.new('L',(W*cols+10,H),200); y=0
for r in rows:
    for j,i in enumerate(r): o.paste(i,(j*(W+10),y))
    y+=max(i.height for i in r)+8
o.save('crop/'+sys.argv[1]); print(o.size)
