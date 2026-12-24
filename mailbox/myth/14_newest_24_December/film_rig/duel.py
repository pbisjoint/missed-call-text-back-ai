"""duel.py - one real fight, one on one. The quickest test of the fighting. RUN.py minecraft film duel.py  (clip: raw/duel.mkv, numbers: raw/duel.off.json)
change the opponent: gear/castle (iron, red trim), gear/castle_elite, gear/sable, gear/nobody_fight ... The place is flat ground beside the forge"""
from ep5 import *
import json,math
g=Ashen(5); g.fast(); g.cmd('time set 3000'); g.cmd('weather clear'); g.cmd('gamerule spawn_mobs false')
F='game/saves/Kingsfall SMP/datapacks/myth/data/myth/function/slow.mcfunction'; t_=open(F).read(); n_='\n'.join(l for l in t_.split('\n') if 'kill @e[type=#myth:hostile' not in l)
if n_!=t_: open(F,'w').write(n_); g.cmd('reload'); g.step(80)
if g.sc('st')!=8: g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(60)
belt(g); g.cmd('tp @a[name=!AshenTheFox] -482 68 100'); g.cmd('tp AshenTheFox -620 69 59'); g.step(10)
print('opponent, damage proven both ways:',g.foe('Duelist','castle',-614,69,62)); g.cmd('tp AshenTheFox -620 69 59')
OFF=[]; HP=[]
def log(q):
    e=q.ent('Duelist')
    if e: OFF.append((wrap(yawto(q.eye,e[3:6])-q.me['r'][0]),q.d(e))); HP.append((q.me['hp'],e[6]))
g.hooks.append(log); g.rec('duel'); t=g.t; g.fight(['Duelist'],lambda: not g.ents(['Duelist']) or g.t-t>700,1500,low=8,home=(-620,69,59)); g.step(12,keys=''); g.cut()
g.cmd('vexbot kill Duelist'); json.dump(dict(off=OFF,hp=HP),open('raw/duel.off.json','w')); a=sorted(abs(o[0]) for o in OFF); w=g.__dict__.get('_w',{})
print('%.1f s | aim error median %.1f deg (the old machine aim had 2.0) | lowest hearts: mine %.1f his %.1f | hits %s misses %s'%((g.t-t)/20,a[len(a)//2],min(h[0] for h in HP),min(h[1] for h in HP),w.get('hits'),w.get('misses')))
