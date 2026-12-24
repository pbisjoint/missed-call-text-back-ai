from ep5 import *
g=Ashen()
g.cmd('execute as AshenTheFox run trigger director set 104'); g.until(lambda: g.sc('st')==4,80); g.step(60)
g.cmd('gamerule spawn_mobs false'); g.cmd('kill @e[type=#myth:hostile]'); print(g.cmd('data merge block -583 -5 -52 {server_data:{state_updating_resumes_at:0L}}'))
g.fast(); g.eat(); arrange(g); g.cmd('give AshenTheFox trial_key'); g.step(15); print(tobar(g,'trial_key',7)); g.step(5)
g.cmd('tp AshenTheFox -582.5 -5 -48.5 180 5')
for i in range(30):
    g.step(10); v=g.blocks('vault',-586,-6,-55,-579,-3,-50)[0]
    if 'INACTIVE' not in v: break
print(i,v,g.hot('trial_key'))
g.fast(False); g.step(12)
g.rec('04e'); g.lookat(-582.5,-4.4,-51.5); g.go(-582.5,-5,-49.6,sprint=False,stop=.4,look=lambda:(-582.5,-4.4,-51.5)); g.step(10,slot=7); g.step(6); g.step(2,tap='use'); g.lookat(-582.5,-4.0,-51,om=5); g.step(120); g.take(4,skip=()); g.cut()
g.fast(); print(g.inv('trial_key'))
