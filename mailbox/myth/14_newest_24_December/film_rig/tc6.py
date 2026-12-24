from ep5 import *
g=Ashen()
g.fast(); g.cmd('clear AshenTheFox trial_key'); g.cmd('give AshenTheFox trial_key'); g.step(10); tobar(g,'trial_key',7); g.step(5)
g.cmd('tp AshenTheFox -582.5 -5 -49.0 180 10')
for i in range(30):
    g.step(10); v=g.blocks('vault',-586,-6,-55,-579,-3,-50)[0]
    if v.endswith('ACTIVE]') and 'INACTIVE' not in v: break
print(i,v,g.hot('trial_key'))
g.fast(False); g.step(12)
g.rec('tc5'); g.lookat(-582.5,-4.4,-51.5); g.go(-582.5,-5,-49.6,sprint=False,stop=.4,look=lambda:(-582.5,-4.4,-51.5)); g.step(10,slot=7); g.step(6); g.step(2,tap='use'); g.lookat(-582.5,-4.0,-51,om=5); g.step(130); g.take(4,skip=()); g.cut()
g.fast(); print(g.inv('trial_key'), g.blocks('vault',-586,-6,-55,-579,-3,-50)); print([i[3] for i in g.me['inv']][-8:])
