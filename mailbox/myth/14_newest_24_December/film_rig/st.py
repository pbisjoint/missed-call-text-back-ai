from act import *
g=Ashen(); g.fast(); g.step(200)
print('st',g.sc('st'),'ph',g.sc('ph'),'k',g.sc('k'),'pos',[round(x) for x in g.p],'hp',g.me['hp'],'food',g.me['food'],'inv',sorted((i[0],i[1]) for i in g.me['inv']))
