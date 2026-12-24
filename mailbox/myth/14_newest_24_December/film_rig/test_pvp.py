from ep5 import *
import json,collections,math
g=Ashen(5)
F='game/saves/Kingsfall SMP/datapacks/myth/data/myth/function/slow.mcfunction'
t_=open(F).read(); open(F,'w').write('\n'.join(l for l in t_.split('\n') if 'kill @e[type=#myth:hostile' not in l)); g.cmd('reload'); g.step(80)
def S(): 
    pass
g.cmd('effect give AshenTheFox saturation 5 10 true'); g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(60)
g.cmd('gamerule spawn_mobs false'); belt(g)
print([(i[0],i[1]) for i in g.me['inv'] if i[0]<9])
g.cmd('tp @a[name=!AshenTheFox] -482 68 100'); g.cmd('tp AshenTheFox -620 69 59'); g.step(20); g.fast(False)
for k in range(4): print(g.cmd(f"summon husk {-620+4*math.cos(k*1.6):.1f} 69 {59+4*math.sin(k*1.6):.1f}")[:90])
g.step(20); print("ents",[(e[1],e[2],e[6],round(g.d(e),1)) for e in g.ents(["husk"])], g.p)
g.rec('pvptest'); t=g.t; g.fight(['husk'],lambda: not g.ents(['husk']) or g.t-t>900,1000,low=8,home=(-620,69,59)); g.cut()
g.cmd('kill @e[type=husk]')
c=collections.Counter()
for l in open('raw/pvptest.jsonl'):
    j=json.loads(l)
    for q in j.get('snd') or []:
        if 'player.attack' in q: c[q.split(' ')[1].split('.')[-1]]+=1
print(c,'ticks',g.t-t,'hp',g.me['hp'])
