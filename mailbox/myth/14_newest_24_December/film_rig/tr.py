# the walk out of town that was skipped the first time
from ep5 import *
import sys,math
g=Ashen(); g.cmd('effect give AshenTheFox saturation 5 10 true'); g.cmd('effect give AshenTheFox instant_health 1 10 true')
g.cmd('execute as AshenTheFox run trigger director set 104'); g.until(lambda: g.sc('st')==4,80); g.step(80); print('st',g.sc('st'))
for c in('gamerule spawn_mobs false','time set 8000','gamerule advance_time false'): g.cmd(c)
g.fast(); g.go(-482,68,66); g.step(30); g.fast(False); g.step(30)
g.rec('tr1'); g.go(-520,68,66,sprint=False); g.step(8); g.cut()
g.cmd('gamerule advance_time true'); print('TRAVEL DONE',g.p)
