import re,subprocess,ast,sys
from PIL import Image,ImageDraw
kind=sys.argv[1]; T=[]
for l in open('scan.log'):
    c=l.split()[0]; m=re.match(r'\S+ dark (\[.*?\]) magenta (\[.*\])$',l.strip())
    R=ast.literal_eval(m.group(1 if kind=='dark' else 2))
    for a,b in R: T.append((c,a,b))
I=[]
for c,a,b in T:
    f=(a+b)//2
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'../raw/{c}.mkv','-vf',f"select='eq(n\\,{f})',scale=240:135",'-frames:v','1','-fps_mode','vfr','/tmp/e.png'],check=True)
    im=Image.open('/tmp/e.png').convert('RGB'); ImageDraw.Draw(im).text((3,3),f'{c} {a}-{b}',fill=(255,255,0)); I.append(im)
cols=8; o=Image.new('RGB',(cols*242,((len(I)+cols-1)//cols)*137),(255,255,255))
for i,im in enumerate(I): o.paste(im,(i%cols*242,i//cols*137))
o.save(f'ev_{kind}.jpg',quality=82); print(len(I))
