from act import *
from armor import armor
g=Ashen(); g.fast()
g.cmd('reload'); g.step(20)
g.cmd('scoreboard players reset #pit once'); g.cmd('execute as AshenTheFox run trigger director set 106'); g.until(lambda: g.sc('st')==6,120); g.step(40)
g.cmd('tp notpip -482 68 100'); armor(g); g.go(-428,65,96,sprint=False,stop=1.5); g.step(10)
g.cmd('function myth:s6/t440'); g.cmd('tp notpip -482 68 100'); g.cmd('effect give AshenTheFox instant_health 1 10 true'); g.step(2)
g.fast(False); g.rec('thum')
n=[0]; hits=[]; prev=[g.me['hp']]
def each():
    n[0]+=1
    if g.me['hp']<prev[0]-4: hits.append((g.s['f'],round(prev[0]-g.me['hp'],1)))
    prev[0]=g.me['hp']
    if g.me['hp']<9: g.cmd('effect give AshenTheFox instant_health 1 10 true')
g.boss(lambda: n[0]>750,800,dodge=.5,low=8,home=(-428,65,97),each=each); g.cut(); g.cmd('vexbot attack stop Nobody'); print('big hits',hits)
