from act import *
from ep4 import clean
g=Ashen(); g.fast()
g.cmd('reload'); g.step(20)
g.cmd('scoreboard players reset #pit once'); g.cmd('scoreboard players reset #hs once')
g.cmd('execute as AshenTheFox run trigger director set 106'); g.until(lambda: g.sc('st')==6,120); g.step(60)
g.cmd('scoreboard players set #re myth 0')
g.cmd('clear AshenTheFox minecraft:mace'); g.cmd('effect give AshenTheFox instant_health 1 3 true'); g.step(20)
clean(g); g.go(-448,68,66); g.step(40)
print('before: ph',g.sc('ph'),'t',g.sc('t'),'re',g.sc('re'),'fight',g.sc('fight'),'hp',g.me['hp'])
g.rec('06a'); g.go(-431,65,73); g.go(-428,65,96,sprint=False,stop=1.5); g.listen(lambda: g.voices[-1][2]=="Don't tell him that!" and g.t>g.talkend+4,900,default='notpip',me=.8,cine=.5); g.cut()
print('after: t',g.sc('t'),'k',g.sc('k'),'fight',g.sc('fight'),'hp',g.me['hp'])
