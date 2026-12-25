import sys
from PIL import Image,ImageDraw
# strip.py dir out from step count cols [crop x y w h]
D,o,a,s,n,c=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); cr=list(map(int,sys.argv[7:11])) or None
I=[]
for i in range(n):
    f=a+i*s
    try: im=Image.open(f'{D}/{f:03d}.jpg')
    except Exception: continue
    if cr: im=im.crop((cr[0],cr[1],cr[0]+cr[2],cr[1]+cr[3]))
    ImageDraw.Draw(im).text((4,4),str(f),fill='red'); I.append(im)
w,h=I[0].size; W=Image.new('RGB',(c*(w+4),-(-len(I)//c)*(h+4)),'white')
for i,m in enumerate(I): W.paste(m,((i%c)*(w+4),(i//c)*(h+4)))
W.save(o)
