exec(open('/home/claude/film/wp/plate.py').read())
W=(-606.9,68,46.5)
for c,T in (('08a',12700),('08d',12900)):
    p,r=pose(c,*WIN[c]); setup(p,r,T); shot(c+'_no'); print(watch(g,*W)); g.step(40); shot(c+'_w'); print(g.cmd('data get entity @e[tag=watcher,limit=1] Pos')); gone(g)
