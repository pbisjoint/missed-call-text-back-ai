exec(open('/home/claude/film/wp/plate.py').read())
for c,T in (('09a',23300),('08a',12700),('08d',12900)):
    p,r=pose(c,*WIN[c]); print(c,p,r); setup(p,r,T); shot(c+'_no')
    print(g.cmd('data get entity AshenTheFox Pos'))
