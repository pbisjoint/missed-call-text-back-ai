from reshoot2x import *
g=Ashen(12); jump(g,12); armor(g); myth(g,False)
g.cmd('item replace entity AshenTheFox hotbar.3 with minecraft:ender_pearl 16'); g.step(5)
def fall(pos):
    g.fast(); g.cmd(f'tp AshenTheFox {pos[0]} {pos[1]} {pos[2]} -90 0'); g.step(1)
    for i in range(40):
        g.step(1)
        if g.p[1]<157.6 and g.me['v'][1]<-.12 and not g.me['g']: break
    o=g.s.get
    q=g.pearl_aim((max(-646.0,min(-628.0,g.p[0])),156,66.5),(64,69),ahead=3); print('  eye',[round(v,2) for v in g.eye],'v',[round(v,2) for v in g.me['v']],'aim',q and [round(v,1) for v in q])
    print('from',pos,'now',[round(v,1) for v in g.p],'ground',g.me['g'])
g.rec('tpearl')
for pos in ((-640,157.8,70.5),(-634,157.8,62),(-642,157.8,61),(-628,157.8,70.5),(-646,157.8,72)):
    fall(pos); ok=g.pearl((max(-646.0,min(-628.0,g.p[0])),156,66.5),lip=(64,69)); g.cmd('tp AshenTheFox -644 157 66.5 -90 0'); print('ok',ok,[round(v,1) for v in g.p],g.me['hp']); g.step(20)
g.cut()
