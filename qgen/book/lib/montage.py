# python3 lib/montage.py ch out.png name1 name2 ... (shot names without .png)
import sys; from PIL import Image
ch,out,*n=sys.argv[1:]; I=[Image.open(f'/home/claude/shots/{ch}/{ch}-{x}.png').convert('RGB') for x in n]; h=1500
I=[i.resize((int(i.width*.62),int(i.height*.62))).crop((0,0,int(i.width*.62),min(h,int(i.height*.62)))) for i in I]
W=Image.new('RGB',(sum(i.width+10 for i in I),max(i.height for i in I)),'red'); x=0
for i in I: W.paste(i,(x,0)); x+=i.width+10
W.save(out)
