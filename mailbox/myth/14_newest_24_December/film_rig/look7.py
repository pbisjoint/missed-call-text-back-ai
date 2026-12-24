from act import *
g=Ashen(); g.put(rec=''); g.step(3)
print('pos',[round(x,1) for x in g.p],'k',g.sc('k'),'st',g.sc('st'),'t',g.sc('t'))
for e in g.ents(GUARDS): print(e[1],[round(x,1) for x in e[3:6]],'hp',e[6],round(g.d(e),1))
g.fast(); g.step(5)
