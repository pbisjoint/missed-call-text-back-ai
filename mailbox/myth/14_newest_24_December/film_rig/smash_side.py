"""The mace hit from OUTSIDE, in slow motion. From his own eyes one sees the enemy for 0.1 s and then only floor: the best moment of the fight is not in the picture.
  RUN.py minecraft film smash_side.py       films raw/side1, side2, ... until one of them is a real kill, with 120 pictures a second
  4 times slower:  ffmpeg -i raw/side3.mkv -vf "setpts=4*PTS,fps=30" -an side_slow.mp4
HURT=0, the normal case: nothing is forced. Full health, his apples, as many jumps in one take as it needs. For a fight that is shown as real.
  HURT=9: staged. He loses 9 health while we are in the air, so one hit can end it. For a story that says it is scripted.
  Given from outside: HURT=9 in the environment (Linux: HURT=9 python RUN.py ..., Windows: set HURT=9 first)
Same enemy, same armor, same place as your fight: set WHO, GEAR, PLACE and the armor line. The sound file fits the normal speed.
WHO, GEAR, PLACE and SWORDS below. The place needs 11 free blocks above it and 7 beside it."""
from ep5 import *
import os
from armor import armor
from grub_wall import wall
import math
WHO,GEAR,PLACE,SWORDS='GrubTheGrub','castle',(-614,69,62),5; HURT=int(os.environ.get('HURT','0'))      # SWORDS: how many already hang on his wall in the background
g=Ashen(7); g.fast(); g.cmd('weather clear'); g.cmd('gamerule spawn_mobs false')
if g.sc('st')!=8: g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(60)
belt(g); g.cmd('vexbot kill notpip'); g.cmd('tp @a[name=!AshenTheFox] -482 68 100'); x,y,z=PLACE; wall(g,SWORDS); S=dict(c=None,a=None)
def view(q):      # beside the two, a little low, looks at the middle between them. Soft, it never jumps
    e=q.ent(WHO); m=q.p; t=[e[3],e[4],e[5]] if e else S['t']; S['t']=t; u=max(0,m[1]-t[1])
    if HURT and e and u>2.5 and not S['hurt']: S['hurt']=True; q.cmd(f'damage {WHO} {HURT} minecraft:generic')      # as if out of the fight before, so that one hit ends it
    a=S['side']; d=5+.75*u; c=[t[0]+math.cos(a)*d,t[1]+1.2+.2*u,t[2]+math.sin(a)*d]; l=[(t[0]*2+m[0])/3,t[1]+1.0+.5*u,(t[2]*2+m[2])/3]
    k=1 if S['c'] is None else .22; S['c']=c if k==1 else [S['c'][i]+(c[i]-S['c'][i])*k for i in range(3)]; S['a']=l if k==1 else [S['a'][i]+(l[i]-S['a'][i])*k for i in range(3)]
    q.put(cam=dict(p=S['c'],a=[yawto(S['c'],S['a']),pitchto(S['c'],S['a'])]),hud=False)
for n in range(1,7):
    g.cmd('time set 3000'); g.cmd(f'tp AshenTheFox {x-5} {y} {z-2}'); g.foe(WHO,GEAR,x,y,z); armor(g,prot=1); g.cmd('effect give AshenTheFox minecraft:saturation 1 10 true')
    for s,i in ((0,'diamond_sword'),(1,'mace'),(2,'wind_charge 16'),(5,'golden_apple 5')): g.cmd(f'item replace entity AshenTheFox hotbar.{s} with minecraft:{i}')
    if HURT: g.cmd(f'clear {WHO} minecraft:golden_apple'); g.cmd(f'clear {WHO} minecraft:splash_potion')      # when he is hurt he runs away to eat, and the jump lands in nothing (six misses out of six)
    g.until(lambda: g.ent(WHO) and g.d(g.ent(WHO))<4.3,80); S['hurt']=False
    e=g.ent(WHO); m=g.p; S.update(c=None,a=None,t=None,side=math.atan2(e[5]-m[2],e[3]-m[0])+math.pi/2)
    if not g.clear([e[3]+math.cos(S['side'])*6,e[4]+2,e[5]+math.sin(S['side'])*6],[e[3],e[4]+1.2,e[5]]): S['side']+=math.pi
    view(g); g.put(virt=True,fps=120,fov=62)      # without virt=True the mod ignores fps and says nothing
    g.hooks.append(view); g.rec(f'side{n}'); 
    for k in range(1 if HURT else 7):
        g.smash([WHO],chain=1,secs=5)
        if not g.ents([WHO]) or g.me['hp']<=0: break
        g.fight([WHO],lambda: not g.ents([WHO]) or (g.ent(WHO) and g.d(g.ent(WHO))<3.6),50,low=8,force=False)      # come close again, then the next jump
    g.step(16,keys=''); g.cut(); g.hooks.remove(view); g.put(virt=True,fps=30,fov=75); g.camoff(); g.step(3)
    dead=not g.ents([WHO]); print(f'side{n}:','KILL' if dead else 'missed or alive, again',flush=True); g.cmd(f'vexbot kill {WHO}'); g.step(5)
    if dead: break
