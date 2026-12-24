from ep5 import *
g=Ashen(); H=(-620,69,59); g.log=None
g.fast(); g.boss(lambda: g.sc('fight')==0 or g.sc('t')>2900,900,dodge=.62,low=4,home=H)
g.until(lambda: g.sc('fight')==0,600); g.step(60); print('fight',g.sc('fight'),'st',g.sc('st'),'hp',g.me['hp'])
g.fast(False); g.rec('05f'); g.near('notpip',3.0); g.listen(lambda: g.sc('st')==6,1200,default='notpip',me=.6,cine=.5); g.cut()
print('st',g.sc('st'))
