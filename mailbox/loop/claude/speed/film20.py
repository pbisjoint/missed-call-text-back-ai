import sys,time; from act import *; from ep1 import begin
dry='dry' in sys.argv; g=Ashen()
if dry: g.rec=lambda n: (g.fast(True), print('rehearse',n)); g.cut=lambda: None; g.fast()
T=time.time(); begin(g); g.put(rd=12); g.step(60)
t=time.time(); n0=g.n
g.rec('f1'); g.fly([[-440,118,150],[-470,104,120],[-481,92,92]],170,look=[[-482,92,0],[-482,100,-40],[-482,104,-60]]); g.cut()
g.put(rd=9); g.rec('f2'); g.fly([[-486.4,81.2,-48.6],[-484.0,80.4,-47.6]],100,look=[-481.5,80.1,-47.5]); g.cut()
g.rec('f3'); g.step(1); g.go(-482,68,101.6,sprint=False,stop=.8,tilt=2); g.put(keys=''); g.step(60); g.cut()
print('RESULT','dry' if dry else 'film','shots',round(time.time()-t,1),'s with setup',round(time.time()-T,1),'s ticks',g.n-n0,'pos',[round(v,1) for v in g.p],flush=True)
