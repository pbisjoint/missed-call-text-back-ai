# the walk out of town that was skipped the first time
from ep5 import *
import sys,math
g=Ashen(); g.cmd('effect give AshenTheFox saturation 5 10 true'); g.cmd('effect give AshenTheFox instant_health 1 10 true')
g.cmd('execute as AshenTheFox run trigger director set 104'); g.until(lambda: g.sc('st')==4,80); g.step(80); print('st',g.sc('st'))
from armor import armor
armor(g,'iron',2)
g.cmd('clear AshenTheFox minecraft:mace')
g.cmd('clear AshenTheFox')
armor(g,'iron',2)
g.cmd('item replace entity AshenTheFox hotbar.0 with minecraft:iron_sword')
g.cmd('item replace entity AshenTheFox hotbar.1 with minecraft:iron_axe')
g.cmd('item replace entity AshenTheFox hotbar.2 with minecraft:iron_pickaxe')
g.cmd('item replace entity AshenTheFox hotbar.3 with minecraft:bow')
g.cmd('item replace entity AshenTheFox hotbar.4 with minecraft:water_bucket')
g.cmd('item replace entity AshenTheFox hotbar.5 with minecraft:golden_apple 9')
g.cmd('item replace entity AshenTheFox hotbar.6 with minecraft:cooked_beef 32')
g.cmd('item replace entity AshenTheFox hotbar.7 with minecraft:torch 32')
g.cmd('item replace entity AshenTheFox hotbar.8 with minecraft:cobblestone 64')
g.cmd('xp set AshenTheFox 0 levels'); g.cmd('xp set AshenTheFox 0 points')
for c in('gamerule spawn_mobs false','time set 8000','gamerule advance_time false'): g.cmd(c)
g.fast(); g.go(-482,68,66); g.step(30); g.fast(False); g.step(30)
g.rec('tr1'); g.go(-520,68,66,sprint=False); g.step(8); g.cut()
g.cmd('gamerule advance_time true'); print('TRAVEL DONE',g.p)
