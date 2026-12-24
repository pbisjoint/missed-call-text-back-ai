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
# 1 ITEM: he is a thing in your inventory
b=Image.new("RGBA",(W,H),(198,198,198,255)); d=ImageDraw.Draw(b); s=330; x0=60
for r in range(-1,2):
    for c in range(-1,4):
        x=x0+c*s; y=(H-s)//2+r*s; d.rectangle([x,y,x+s-1,y+s-1],fill=(139,139,139)); q=s//18; d.rectangle([x,y,x+s-1,y+q],fill=(55,55,55)); d.rectangle([x,y,x+q,y+s-1],fill=(55,55,55)); d.rectangle([x,y+s-q,x+s-1,y+s-1],fill=(255,255,255)); d.rectangle([x+s-q,y,x+s-1,y+s-1],fill=(255,255,255))
g=Image.open("icon.png").convert("RGBA"); g=g.crop(g.getbbox()); k=300/g.height; g=g.resize((int(g.width*k),300),Image.LANCZOS)
gx,gy=x0+s//2-g.width//2-6,(H-300)//2-18; put(b,g,gx,gy); n=mc("64",px=13); put(b,n,x0+s-n.width+6,gy+300-50)
def tip(b,x,y,lines,px=9):
    im=[mc(t,c,px) for t,c in lines]; w=max(i.width for i in im)+px*6; h=sum(i.height for i in im)+px*6
    t=Image.new("RGBA",(w,h)); q=ImageDraw.Draw(t); q.rectangle([0,0,w,h],fill=(16,0,16,246)); q.rectangle([px,px,w-px-1,h-px-1],outline=(70,10,200,255),width=px//1); yy=px*3
    for i in im: t.alpha_composite(i,(px*3,yy)); yy+=i.height
    put(b,t,x,y)
tip(b,x0+s+14,190,[("Gerald",(85,255,255)),("does not exist",(170,170,170)),("+7 Damage",(0,190,0))])
b.convert("RGB").save("wild/1_item.jpg",quality=94)
# 2 BED: you wake up
b=Image.new("RGBA",(W,H),(9,11,20,255)); d=ImageDraw.Draw(b); random.seed(3)
for r in range(9):   # planks of the ceiling seen from the bed
    for c in range(-1,4):
        v=random.uniform(.75,1.1); x=c*400+(r%2)*190; d.rectangle([x,r*84,x+396,r*84+80],fill=(int(44*v),int(34*v),int(28*v)))
o=Image.open("over.png").convert("RGBA").resize((W,H),Image.LANCZOS); o=o.crop(o.getbbox()); o=o.resize((int(o.width*1.02),int(o.height*1.02)))
a=np.asarray(o).astype(np.float32); a[...,:3]=np.clip(a[...,:3]*np.array([1.45,1.62,1.95])+4,0,255); o=Image.fromarray(a.astype(np.uint8)); sh=Image.new("RGBA",(W,H)); k=Image.new("RGBA",o.size,(0,0,0,255)); k.putalpha(o.split()[3]); sh.paste(k,((W-o.width)//2+30,H-o.height+-95)); b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(38))); put(b,o,(W-o.width)//2,H-o.height-100)
d=ImageDraw.Draw(b); d.rectangle([0,560,W,H],fill=(128,18,20,255)); d.rectangle([0,560,W,592],fill=(206,206,206,255))
for i in range(0,W,160): d.rectangle([i,592,i+80,H],fill=(118,15,18,255))
t=mc("You may not rest now",px=8); put(b,t,(W-t.width)//2,625)
b.convert("RGB").save("wild/2_bed.jpg",quality=94)
# 3 LINE UP
b=bgw(1.1).filter(ImageFilter.GaussianBlur(3)); o=Image.open("row.png").convert("RGBA"); o=o.crop(o.getbbox()); k=W/o.width; o=o.resize((W,int(o.height*k)),Image.LANCZOS); put(b,o,0,H-o.height)
for i in range(6):
    t=mc("Gerald" if i!=3 else "real Gerald",(255,255,255) if i!=3 else (255,85,85),5); z=Image.new("RGBA",(t.width+12,t.height+6),(0,0,0,110)); z.alpha_composite(t,(8,6)); put(b,z,108+i*213-z.width//2,H-o.height-(75 if i%2 else 18)-(75 if i==3 else 20))
b.convert("RGB").save("wild/3_lineup.jpg",quality=94)
# 4 CHAT: almost nothing
b=bgw(.95); d=Image.new("RGBA",(W,H)); q=ImageDraw.Draw(d)
L=[("Gerald joined the game",(255,255,85)),("<Ashen> who is gerald",(255,255,255)),("<Gerald> dont look up",(255,255,255))]; px=10
for i,(t,c) in enumerate(L): y=330+i*108; q.rectangle([0,y,1190,y+104],fill=(0,0,0,150)); im=mc(t,c,px if len(t)<22 else 9); d.alpha_composite(im,(24,y+12))
b.alpha_composite(d); i=Image.open("icon.png").convert("RGBA").rotate(180); i=i.crop(i.getbbox()); i=i.resize((430,int(430*i.height/i.width)),Image.LANCZOS); put(b,i,800,0) if False else b.alpha_composite(i.crop((0,150,430,i.height)),(800,0))
b.convert("RGB").save("wild/4_chat.jpg",quality=94)
S=Image.new("RGB",(1300,870),"#111")
for i,f in enumerate(("1_item","2_bed","3_lineup","4_chat")):
    a=Image.open(f"wild/{f}.jpg"); S.paste(a.resize((640,360),Image.LANCZOS),(5+(i%2)*650,5+(i//2)*370)); S.paste(a.resize((168,94),Image.LANCZOS),(20+i*200,760))
S.save("/tmp/wild.jpg",quality=92)
