from full import *
from resume7b import kit, feed
g=Ashen(7); g.put(rec=''); g.step(3); g.fast()
print('k',g.sc('k'),'st',g.sc('st'),'pos',[round(x) for x in g.p],'hp',g.me['hp'],flush=True)
assert g.sc('st')==7
g.cmd('tp AshenTheFox -590 66 66 90 0'); g.step(20); kit(g,7); g.pat=2 if g.sc('k')>=4 else 1
print('pat',g.pat,flush=True)
c7(g)
print('=== done 7  st',g.sc('st'),'hp',g.me['hp'],flush=True)
if g.sc('st')!=8: print('STORY DID NOT ADVANCE after 7',flush=True); sys.exit(2)
