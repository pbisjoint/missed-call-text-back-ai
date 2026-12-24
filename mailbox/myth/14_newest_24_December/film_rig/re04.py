from ep5 import *
g=Ashen(); g.cmd('effect give AshenTheFox saturation 5 10 true'); g.cmd('effect give AshenTheFox instant_health 1 10 true')
g.cmd('execute as AshenTheFox run trigger director set 104'); g.until(lambda: g.sc('st')==4,80); g.step(100); print('st',g.sc('st'))
g.fast(); g.go(-520,68,66); g.go(-543,68,30,hop=True,until=lambda: g.p[2]<34 and g.p[0]<-540); g.go(-549,71,-52)
for y in (68,75): print(g.cmd(f'fill -560 {y} -70 -540 {y+6} -40 air replace #minecraft:leaves')[:80])
print(g.cmd('time set 9000')[:60]); g.cmd('gamerule advance_time false'); g.step(40); g.fast(False); g.step(60)
g.rec('04b'); g.go(-549,58,-62,sprint=True,until=lambda: g.p[1]<59,tilt=16); g.cut()
print(g.cmd('gamerule advance_time true'))
