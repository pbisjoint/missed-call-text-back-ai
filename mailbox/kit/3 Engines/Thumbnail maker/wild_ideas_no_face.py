import numpy as np, cv2, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
T="/home/claude/kits/mace/07_thumbnails/"; X=T+"myth/tx/"; W,H=1280,720
_a=np.array(Image.open(X+'ascii.png').convert('RGBA'))[...,3]
if _a.shape[0]!=128: _a=cv2.resize(_a,(128,128),interpolation=cv2.INTER_NEAREST)
def mc(t,col=(255,255,255),px=6,sh=True):
    g=[]
    for c in t:
        o=ord(c); q=_a[(o//16)*8:(o//16)*8+8,(o%16)*8:(o%16)*8+8]>0
        g.append((q,4 if c==' ' else np.where(q.any(0))[0].max()+2))
    w=sum(k for _,k in g)+2; m=np.zeros((10,w),bool); x=0
    for q,k in g:
        n=min(8,k); m[:8,x:x+n]|=q[:,:n]; x+=k
    o=np.zeros((10,w,4),np.uint8)
    if sh: s=np.zeros_like(m); s[1:,1:]=m[:-1,:-1]; o[s]=(*[c//4 for c in col],255)
    o[m]=(*col,255); return Image.fromarray(o).resize((w*px,10*px),Image.NEAREST)
def put(b,i,x,y): b.alpha_composite(i,(int(x),int(y)))
def bgw(k=1.):
    b=Image.open(T+"dia/bgs.jpg").convert("RGB").crop((0,0,638,358)).resize((1420,800),Image.LANCZOS).crop((60,40,1340,760)); return ImageEnhance.Brightness(ImageEnhance.Color(b).enhance(1.35)).enhance(k).convert("RGBA")

def tag(b,t,cx,y,px,col=(255,255,255),a=95):
    i=mc(t,col,px,False); z=Image.new("RGBA",(i.width+px*2,i.height+px),(0,0,0,a)); z.alpha_composite(i,(px*3//2,px)); put(b,z,cx-z.width//2,y)
# 5 NOBODY: a name tag over nothing, footprints in the grass
b=bgw(1.12); tag(b,"Gerald",650,150,17)
b.convert("RGB").save("wild/5_nobody.jpg",quality=94)
# 6 SIGN
b=bgw(1.05).filter(ImageFilter.GaussianBlur(5)); d=ImageDraw.Draw(b); random.seed(5); X0,Y0,WW,HH=150,60,980,490; d.rectangle([590,550,690,720],fill=(98,74,42)); d.rectangle([590,550,612,720],fill=(120,92,54))
P=[(188,152,98),(175,140,88),(196,160,104),(162,130,79),(184,148,94)]; c=35
for r in range(HH//c):
    x=0
    while x<WW:
        l=c*random.choice((1,2,3,4,6)); d.rectangle([X0+x,Y0+r*c,X0+min(WW,x+l)-1,Y0+r*c+c-1],fill=P[random.randrange(5)] if r%4!=3 else (140,110,66)); x+=l
d.rectangle([X0,Y0,X0+WW,Y0+8],fill=(214,180,124))
for i,t in enumerate(("stop telling","people about me","","- Gerald")):
    if t: k=mc(t,(20,14,8),11,False); put(b,k,X0+(WW-k.width)//2,Y0+42+i*108)
b.convert("RGB").save("wild/6_sign.jpg",quality=94)
# 7 DEATH SCREEN
b=bgw(.9); r=Image.new("RGBA",(W,H),(150,0,0,130)); b.alpha_composite(r)
k=mc("You Died!",px=17); put(b,k,(W-k.width)//2,90); k=mc("Ashen was slain by nobody",px=8); put(b,k,(W-k.width)//2,300)
d=ImageDraw.Draw(b)
for y,t in ((420,"Respawn"),(560,"ask Gerald")):
    d.rectangle([240,y,1040,y+104],fill=(110,110,110),outline=(0,0,0),width=6); d.rectangle([246,y+6,1034,y+14],fill=(170,170,170)); k=mc(t,px=8); put(b,k,(W-k.width)//2,y+16)
b.convert("RGB").save("wild/7_died.jpg",quality=94)
# 8 MISSING PICTURE: the slot where he should be
b=Image.new("RGBA",(W,H),(24,24,24,255)); d=ImageDraw.Draw(b)
for i,(n,c) in enumerate((("Ashen",(255,255,255)),("Sable",(255,255,255)),("Oddly",(255,255,255)),("Gerald",(255,85,85)))):
    y=28+i*170; d.rectangle([40,y,1240,y+152],fill=(52,52,52))
    if i==3:
        for a in range(2):
            for e in range(2): d.rectangle([58+e*66,y+10+a*66,58+e*66+65,y+10+a*66+65],fill=(248,0,248) if (a+e)%2==0 else (0,0,0))
    else: d.rectangle([58,y+10,189,y+141],fill=((40,90,50),(120,70,60),(70,80,150))[i]); d.rectangle([76,y+72,110,y+92],fill=(240,240,240)); d.rectangle([138,y+72,172,y+92],fill=(240,240,240)); d.rectangle([94,y+72,110,y+92],fill=(20,20,20)); d.rectangle([138,y+72,154,y+92],fill=(20,20,20))
    k=mc(n,c,11); put(b,k,230,y+24); k=mc(("online","online","online","behind you")[i],((85,255,85),)*3 and ((85,255,85) if i<3 else (255,85,85)),6); put(b,k,(900 if i<3 else 850),y+48)
b.convert("RGB").save("wild/8_list.jpg",quality=94)
S=Image.new("RGB",(1300,870),"#111")
for i,f in enumerate(("5_nobody","6_sign","7_died","8_list")):
    a=Image.open(f"wild/{f}.jpg"); S.paste(a.resize((640,360),Image.LANCZOS),(5+(i%2)*650,5+(i//2)*370)); S.paste(a.resize((168,94),Image.LANCZOS),(20+i*200,760))
S.save("/tmp/wild2.jpg",quality=92)
