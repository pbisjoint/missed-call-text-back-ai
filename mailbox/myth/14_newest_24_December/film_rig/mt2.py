# the test montage: what Myth does. Story time: after the anvil refuses, before Pip is taken
from ep5 import *
import sys,math
g=Ashen(); only=sys.argv[1:]
F='game/saves/Kingsfall SMP/datapacks/myth/data/myth/function/slow.mcfunction'
t=open(F).read(); open(F,'w').write('\n'.join(l for l in t.split('\n') if 'kill @e[type=#myth:hostile' not in l)); g.cmd('reload'); g.step(80)
g.cmd('effect give AshenTheFox saturation 5 10 true'); g.cmd('effect give AshenTheFox instant_health 1 10 true')
g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(80); print('st',g.sc('st'),'inv',[(i[0],i[1],i[2]) for i in g.me['inv']])
for c in('gamerule spawn_mobs false','gamerule fall_damage false','kill @e[type=#myth:hostile]','time set 8500','gamerule advance_time false'): print(g.cmd(c)[:70])
if not g.inv('wind_charge'): g.cmd('give AshenTheFox wind_charge 48')
if not g.inv('mace'): print('NO MYTH'); sys.exit()
from armor import myth
myth(g)
belt(g)
from armor import armor
armor(g); g.cmd('clear AshenTheFox minecraft:iron_helmet')
X,Y,Z=-620,69,59
print(g.cmd('gamerule show_death_messages false')[:80]); print(g.cmd('gamerule max_entity_cramming 0')[:80])
def away():
    # Pip and the others stayed behind: nobody else is allowed in these takes
    print(g.cmd('tp @a[name=!AshenTheFox] -482 68 100')[:80]); g.step(6)
def want(n): return not only or n in only
def zombies():
    for att in range(3):
        g.fast(); g.cmd('kill @e[type=zombie]'); g.cmd(f'tp AshenTheFox {X} {Y} {Z} 0 5'); g.cmd('effect give AshenTheFox instant_health 1 10 true'); g.step(20); away()
        import math as m
        for k in range(7):
            a=k/7*6.283; r=3.2+(k%2)*1.3; g.cmd(f'summon zombie {X+r*m.sin(a):.1f} {Y} {Z+r*m.cos(a):.1f} {{PersistenceRequired:1b,equipment:{{head:{{id:"minecraft:leather_helmet",count:1}}}},drop_chances:{{head:0.0f}}}}')
        g.step(8); print('   zombies now',len(g.ents(['zombie']))); g.fast(False); g.put(look=[0,28],om=30); g.rec('tm1'); g.step(20)
        for _ in range(4):
            if not g.ents(['zombie']): break
            ok=g.smash(['zombie'],until=lambda: not g.ents(['zombie']),chain=8,secs=9); g.step(14); print('   smash ran',ok,'left',len(g.ents(['zombie'])))
            if not ok: break
        left=len(g.ents(['zombie'])); print('   try',att,'zombies left',left); g.step(30); g.cut()
        if left<=3: break
    g.cmd('kill @e[type=zombie]')
def drop(name,mob,h=27,after=None):
    for tries in range(3):
        g.fast(); away(); g.cmd(f'kill @e[type={mob}]'); g.cmd(f'setblock {X} {Y+h-1} {Z} cobblestone'); g.cmd(f'tp AshenTheFox {X+.5} {Y+h} {Z+.5} 0 55')
        g.cmd(f'summon {mob} {X+.5} {Y} {Z+3.8} {{NoAI:1b,PersistenceRequired:1b,IsImmuneToZombification:1b,Rotation:[180f,0f]}}'); g.cmd('effect give AshenTheFox instant_health 1 10 true'); g.cmd('time set 6000'); g.cmd('effect clear AshenTheFox darkness'); g.cmd('weather clear'); g.step(50); g.step(2,slot=g.hot('mace')); g.fast(False)
        away(); g.cmd('time set 6000'); print('   time',g.cmd('time query daytime')[:60]); g.step(10); g.rec(name); e=g.ents([mob])[0]; g.put(ent=e[0],ey=1.4,om=6); g.step(34); hit=False
        g.step(6,keys='up'); 
        for i in range(70):
            es=g.ents([mob]); 
            if not es: g.step(1,keys=''); continue
            e=es[0]; dh=math.hypot(e[3]-g.p[0],e[5]-g.p[2])
            o=dict(ent=e[0],ey=1.2,om=30,keys=g.steer(yawto(g.p,e[3:6]),sprint=False) if dh>1.2 and not hit else '')
            if not hit and g.me['v'][1]<-.35 and g.me.get('hite')==e[1]: o['tap']='attack'; hit=True
            g.step(1,**o)
            if g.me['g'] and i>10: break
        g.step(24,keys=''); left=g.ents([mob]); print(f'   {mob}: hit {hit}, left {[x[6] for x in left]}')
        if after: after()
        g.cut(); g.cmd(f'setblock {X} {Y+h-1} {Z} air')
        if hit: break
    g.cmd(f'kill @e[type={mob}]')
def scared():
    e=g.ents(['warden'])
    if e: g.put(ent=e[0][0],ey=2.2,om=5); g.step(40); g.step(34,keys='down'); g.step(10,keys='')
if want('z'): zombies()
if want('r'): drop('tm2','ravager')
if want('g'): drop('tm3','hoglin')
if want('w'): drop('tm4','warden',after=scared)
for c in('gamerule fall_damage true','gamerule advance_time true'): g.cmd(c)
print('MONTAGE DONE')
