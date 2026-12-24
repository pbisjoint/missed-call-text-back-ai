"""selfie_and_caption.py "i made him up" "emojis" out.jpg   puts g.png (from cursed_gerald.py), his selfie, name tags (tags.txt: x, y, size) and the Snapchat bar together"""
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os; os.chdir(os.path.dirname(os.path.abspath(__file__))); W,H=1280,720
import glob
bg=Image.open("his world backgrounds.jpg").convert("RGB"); bw=bg.width//4; bg=bg.crop((0,0,640-2,360-2)).resize((1420,800),Image.LANCZOS).crop((60,40,60+W,40+H))   # his real world
a=np.asarray(bg).astype(np.float32); hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,1]=np.clip(hsv[...,1]*1.35,0,255); hsv[...,2]=np.clip(hsv[...,2]*1.15+6,0,255); bg=Image.fromarray(cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB)).filter(ImageFilter.GaussianBlur(1.2)).convert("RGBA")
g=Image.open("g.png").convert("RGBA"); sh=Image.new("RGBA",g.size,(0,0,0,0)); sh.putalpha(g.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5))); bg.alpha_composite(sh,(8,10)) if False else None; bg.alpha_composite(g)
A=Image.open("ashen selfie.png").convert("RGBA").resize((900,900),Image.LANCZOS); al=A.split()[3]; rim=Image.new("RGBA",A.size,(255,255,255,255)); rim.putalpha(al.filter(ImageFilter.MaxFilter(11))); s=Image.new("RGBA",A.size,(0,0,0,255)); s.putalpha(al.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.55)))
e=np.asarray(A).astype(np.float32); m=((e[...,1]-np.maximum(e[...,0],e[...,2])>60)|(e[...,:3].min(2)>200))[...,None]; e[...,:3]=np.where(m,np.clip(e[...,:3]*1.08,0,255),np.clip(e[...,:3]*1.0,0,255)); A=Image.fromarray(e.astype(np.uint8),"RGBA")
pos=(-70,40); L=Image.new("RGBA",(W,H)); 
for lay in (s,rim,A): q=Image.new("RGBA",(W,H)); q.paste(lay,pos,lay); L.alpha_composite(q)
bg.alpha_composite(L)
F="/tmp/mc.ttf"
def tag(t,cx,cy,px):
    # simple pixel letters drawn small and blown up
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",11); im=Image.new("L",(int(f.getlength(t))+2,12)); ImageDraw.Draw(im).text((1,-1),t,font=f,fill=255); im=im.point(lambda v:255 if v>110 else 0); im=im.resize((im.width*px,im.height*px),Image.NEAREST); b=Image.new("RGBA",(im.width+px*3,im.height+px*2),(0,0,0,105)); w=Image.new("RGBA",im.size,(255,255,255,255)); b.paste(w,(px+px//2,px),im); bg.alpha_composite(b,(int(cx-b.width/2),int(cy)))
TAGS=eval(open("tags.txt").read())
for t in TAGS: tag("Gerald",*t)
y,hh=596,124; d=Image.new("RGBA",(W,H)); ImageDraw.Draw(d).rectangle([0,y,W,H],fill=(0,0,0,150)); bg.alpha_composite(d)
cap,emo=sys.argv[1],sys.argv[2]; f=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",80); d=ImageDraw.Draw(bg); w=d.textlength(cap+" ",font=f); es=88; x=(W-w-es*len(emo))/2; d.text((x,y+hh/2),cap,font=f,fill="white",anchor="lm"); x+=w; E=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
for c in emo: q=Image.new("RGBA",(136,128)); ImageDraw.Draw(q).text((0,0),c,font=E,embedded_color=True); bg.alpha_composite(q.resize((es,int(es*128/136)),Image.LANCZOS),(int(x),int(y+hh/2-44))); x+=es
bg.convert("RGB").save(sys.argv[3],quality=94)
