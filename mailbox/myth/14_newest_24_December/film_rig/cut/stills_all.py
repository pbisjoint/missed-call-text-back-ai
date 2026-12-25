# a still from the middle of every shot, to check the cut before rendering
from epi import *
import eng, sys, numpy as np, cv2
tiles=[]
for k,s in enumerate(SEG):
    for frac in (.15,.7):
        t=s['dur']*frac; kk=int(t*30); d=eng.Dec(s['c'],min(s['b']-1,s['a']+int(kk/30*30*s['sp']+1e-6))); 
        try: im=eng.frame(s,int(t*30),d,eng.caps(s))
        except AttributeError: print('NO FRAME',k,s['c'],s['a'],s['b'],round(t,2)); im=np.zeros((1080,1920,3),np.uint8)
        d.close()
        im=cv2.resize(im,(384,216),interpolation=cv2.INTER_AREA); T0=s['t0']+t
        cv2.putText(im,f"{k} {s['c']} {int(T0//60)}:{int(T0%60):02d}",(4,16),0,.5,(0,0,0),4); cv2.putText(im,f"{k} {s['c']} {int(T0//60)}:{int(T0%60):02d}",(4,16),0,.5,(0,255,255),1)
        tiles.append(im)
os_=__import__('os'); os_.makedirs('/tmp/s',exist_ok=True)
for n in range(0,len(tiles),30):
    g=tiles[n:n+30]; g+=[np.zeros((216,384,3),np.uint8)]*(30-len(g))
    cv2.imwrite(f'/tmp/s/cut{n//30:02d}.jpg',np.vstack([np.hstack(g[i:i+5]) for i in range(0,30,5)]),[cv2.IMWRITE_JPEG_QUALITY,85])
print(len(tiles)//30+1,'sheets')
