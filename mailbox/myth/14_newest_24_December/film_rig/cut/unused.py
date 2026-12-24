import subprocess,sys,json
from PIL import Image,ImageDraw
R={'06b':[(330,700),(1250,1420),(1540,1975)],'07a':[(520,900),(1300,1760)],'07b':[(0,300),(700,880),(1100,1450)],'08a':[(0,140)],'09a':[(0,200)],'11a':[(0,118)],'12b':[(1500,1600),(1960,2050)]}
rows=[]
for c,rr in R.items():
    for a,b in rr:
        n=8; fr=[a+int((b-a-1)*k/(n-1)) for k in range(n)]
        sel='+'.join(f'eq(n\\,{f})' for f in fr)
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'../raw/{c}.mkv','-vf',f"select='{sel}',scale=240:135,tile={n}x1",'-frames:v','1','/tmp/u.png'],check=True)
        im=Image.open('/tmp/u.png').convert('RGB'); ImageDraw.Draw(im).text((4,4),f'{c} {a}-{b}',fill=(255,255,0)); rows.append(im.copy())
o=Image.new('RGB',(1920,len(rows)*139),(255,0,0))
for i,r in enumerate(rows): o.paste(r,(0,i*139))
o.save('unused.jpg',quality=80); print(o.size)
