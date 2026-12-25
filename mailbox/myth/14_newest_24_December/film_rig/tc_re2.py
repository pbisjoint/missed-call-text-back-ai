# the supply run: after the chat log, before the rally. Back to the trial chamber for one more round
import only
from ep5 import *
from watcher import watch,gone
import sys,math
g=Ashen(); g.cmd('reload'); g.step(60)
g.cmd('effect give AshenTheFox saturation 5 10 true'); g.cmd('effect give AshenTheFox instant_health 1 10 true')
g.cmd('execute as AshenTheFox run trigger director set 110'); g.until(lambda: g.sc('st')==10,80); g.step(80); print('st',g.sc('st'),[(i[0],i[1],i[2]) for i in g.me['inv']])
print(g.cmd('gamerule show_death_messages false')[:80]); print(g.cmd('gamerule max_entity_cramming 0')[:80])
def away(): g.cmd('tp @a[name=!AshenTheFox] -482 68 100')
for c in('gamerule spawn_mobs false','time set 6000','gamerule advance_time false'): g.cmd(c)
from armor import myth
g.cmd('clear AshenTheFox')
myth(g)
for sl,v in (('hotbar.1','diamond_sword[enchantments={"minecraft:sharpness":4,"minecraft:unbreaking":3}]'),('hotbar.4','water_bucket'),('hotbar.5','golden_apple 16'),('hotbar.7','splash_potion[potion_contents={potion:"minecraft:strong_healing"}]'),('hotbar.8','cooked_beef 58'),('weapon.offhand','totem_of_undying')): g.cmd(f'item replace entity AshenTheFox {sl} with minecraft:{v}')
g.step(4)
belt(g)
from armor import armor
armor(g); g.cmd('clear AshenTheFox minecraft:iron_helmet')
g.fast(); away(); g.go(-549,71,-52)
for y in (68,75): g.cmd(f'fill -560 {y} -70 -540 {y+6} -40 air replace #minecraft:leaves')
g.step(40); g.fast(False); g.step(20)
watch(g,-548.5,52,-64.5,up=38)
g.rec('tc1'); g.go(-549,58,-62,sprint=True,until=lambda: g.p[1]<59,tilt=16); g.lookat(-548.5,52.8,-64.5,om=4); g.step(34); g.cut(); gone(g)
H=(-585,-1,-46); face=(-587.5,-.3,-44.5)
WAVES=[('tc2',['breeze','breeze','breeze']),('tc3',['bogged','bogged','skeleton','skeleton','breeze']),('tc4',['husk','husk','husk','breeze','breeze','bogged'])]
for name,mobs in WAVES:
    g.fast(); away(); g.cmd('kill @e[type=#myth:hostile]'); g.cmd('effect give AshenTheFox instant_health 1 10 true'); g.cmd('tp AshenTheFox -582.5 -1 -46 90 5'); g.step(20)
    for k,m in enumerate(mobs):
        a=k/len(mobs)*5.0; g.cmd(f'summon {m} {H[0]-1.5+1.6*math.sin(a):.1f} {H[1]} {H[2]+1.6*math.cos(a):.1f} {{PersistenceRequired:1b}}')
    g.step(3); print(name,'mobs',len(g.ents(MOBS))); g.fast(False)
    g.rec(name); t=g.t; k=[g.t]
    def seen():
        if [e for e in g.ents(MOBS) if g.d(e)<14]: k[0]=g.t
        return g.t-t>1000 or g.t-t>120 and g.t-k[0]>40
    g.fight(MOBS,seen,low=10,home=H,face=face); g.take(3); g.cut(); print('   hp',g.me['hp'],'left',len(g.ents(MOBS)),'ticks',g.t-t)
g.fast(); g.cmd('kill @e[type=#myth:hostile]')
g.cmd('item replace entity AshenTheFox hotbar.6 with minecraft:trial_key'); g.step(4); g.cmd('tp AshenTheFox -582.5 -5 -48.5 180 5'); g.step(25); g.cmd('data remove block -583 -5 -52 server_data.rewarded_players'); g.step(10); g.fast(False)
g.rec('tc5'); g.lookat(-582.5,-4.4,-51.5); g.go(-582.5,-5,-49.6,sprint=False,stop=.4,look=lambda:(-582.5,-4.4,-51.5)); g.step(10,slot=g.hot('trial_key') if g.hot('trial_key') is not None else 6); g.step(6); g.step(2,tap='use'); g.lookat(-582.5,-4.0,-51,om=5); g.step(120); g.take(4,skip=()); g.cut()
g.cmd('gamerule advance_time true'); print('SUPPLY DONE',g.me['inv'][:12])
