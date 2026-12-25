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
watch(g,-551.5,58,-67.5,up=34)
g.rec('tc1'); g.go(-549,58,-62,sprint=True,until=lambda: g.p[1]<59,tilt=16); g.lookat(-548.5,52.8,-64.5,om=4); g.step(34); g.cut(); gone(g)
