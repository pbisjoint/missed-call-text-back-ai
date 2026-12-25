from reshoot2x import *
g=Ashen(12); g.fast(); jump(g,12); armor(g); myth(g,False)
g.cmd('item replace entity AshenTheFox hotbar.2 with minecraft:wind_charge 32'); g.cmd('item replace entity AshenTheFox hotbar.0 with minecraft:mace[custom_name="Myth"]')
g.listen(lambda: g.sc('k')==1,900,default='Nobody',me=.7,cine=0)
g.cmd('vexbot attack stop Nobody'); g.cmd('vexbot path stop Nobody'); g.cmd('tp Nobody -636 156 66.5'); g.cmd('tp AshenTheFox -642 156 66.5 -90 0'); g.step(20)
g.dbg=1; g.rec('tsmash')
print(g.smash(['Nobody'],chain=1,secs=5),g.p)
g.step(20); g.cut()
