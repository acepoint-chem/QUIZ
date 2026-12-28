import subprocess,re,sys,os
TMP='crop/tmp%d'%os.getpid()
from PIL import Image
def page(b,n):
    # english page that contains question n
    f='ocr/%s.txt'%b; f=f if os.path.exists(f) else 'txt/%s.txt'%b
    P=open(f,encoding='utf8',errors='ignore').read().split('\f'); c=[]
    for i,p in enumerate(P):
        w=len(re.findall(r'\b(the|of|and|is|in|to|following|which|why|write|give|draw|reaction|compound)\b',p,re.I))
        m=re.search(r'(?m)^\W{0,3}\s{0,8}%d\s?[.,]'%n,p)
        if m and w>12: c.append(i+1)
    return c[-1] if c else None
def word_y(b,pg,n):
    x=subprocess.run(['pdftotext','-bbox','-f',str(pg),'-l',str(pg),'pdf/%s.pdf'%b,'-'],capture_output=True,text=True).stdout
    return [(float(m[1]),float(m[2]),m[3]) for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^<]*)<',x)]
def crop(b,n,out,dpi=110):
    pg=page(b,n); 
    if not pg: print('no page',b,n); return
    subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(pg),'-l',str(pg),'-png','-singlefile','pdf/%s.pdf'%b,TMP]); im=Image.open(TMP+'.png').convert('L')
    W=word_y(b,pg,n); y0=y1=None
    for x,y,t in W:
        if x<130 and t.strip('.')==str(n): y0=y
        if y0 and x<130 and t.strip('.')==str(n+1) and y>y0: y1=y
    if y0: im=im.crop((0,int(y0*dpi/72)-12,im.width,min(im.height,int((y1 or y0+330)*dpi/72))))
    im.save('crop/'+out); return im
