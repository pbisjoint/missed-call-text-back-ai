from act import *
g=Ashen(); g.cmd('time set 6000'); g.cmd('tp AshenTheFox -482 68 80 180 5'); g.step(40)
g.cmd('tp AshenTheFox -482 68 96 180 8'); g.step(10)
L=[('g1','guard'),('g2','guard_elite'),('g3','nobody_fight'),('g4','varro'),('g5','sable'),('g6','pip'),('g7','castle_elite'),('g8','rebel_1')]
import glob,os
r=sorted(os.path.basename(f)[:-11] for f in glob.glob('game/saves/Kingsfall SMP/datapacks/myth/data/myth/function/gear/rebel_*'))
L[-1]=('g8',r[0])
for i,(n,k) in enumerate(L):
    x=-489+i*2; g.cmd(f'vexbot spawn {n} {x} 68 90'); g.step(6); g.cmd(f'execute as {n} run function myth:gear/{k}'); g.cmd(f'tp {n} {x} 68 90 0 0')
g.step(40)
g.rec('zz'); g.fly([[-482,70.5,97],[-482,70.5,96.9]],20,look=[-482,68.9,90]); g.fly([[-486,69.8,93.2],[-485.9,69.8,93.2]],20,look=[-486,69,90]); g.fly([[-478,69.8,93.2],[-478.1,69.8,93.2]],20,look=[-478,69,90]); g.cut()
for n,k in L:
    print(n,k,g.cmd(f'data get entity {n} Health'),g.cmd(f'attribute {n} minecraft:armor get'))
for n,k in L: g.cmd(f'kill {n}')
print(g.cmd('save-all flush'))
