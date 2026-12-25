# chapter nine again: the death is filmed by a camera of its own, at four times the frame rate
from reshoot2x import *
g=Ashen(9); g.put(rec=''); g.step(3); g.fast(); g.cmd('reload'); g.step(60)
for it in ('splash_potion','potion','ender_pearl'): g.cmd(f'clear AshenTheFox minecraft:{it}')
g.cmd('kill @e[type=item]'); jump(g,9); g.cmd('vexbot follow notpip stop'); g.wear(); kit(g,9); armor(g); myth(g)
belt(g); g.fast(); g.eat(); g.go(-530,68,66); g.until(lambda: g.sc('ph')==0,100)
def still():
    for c in('vexbot follow notpip stop','vexbot path stop notpip','vexbot attack stop notpip'): g.cmd(c)
still(); g.cmd('tp notpip -482 70 47 0 0'); g.step(12)
def top(x,z,lo=68,hi=84):
    X,Z=x-g.nav.X0,z-g.nav.Z0; q=[g.nav.Y0+int(k)+1 for k in np.nonzero(g.nav.stand[X,Z])[0]]
    return max([v for v in q if lo<=v<=hi],default=None)
for x,z in((-474,50),(-473,48),(-475,52),(-490,50),(-491,48),(-472,44),(-493,44)): print('  roof',x,z,top(x,z),flush=True)
W=next(((x,top(x,z),z) for x,z in((-473,48),(-474,50),(-491,48),(-490,50),(-472,44),(-493,44)) if top(x,z) and top(x,z)>=71),(-477,68,40))
watch(g,W[0]+.5,W[1],W[2]+.5); print('  watcher at',W,flush=True)
g.rec('09a'); g.go(-484,68,61.5,hop=True,stop=1.2,until=lambda: g.p[0]>-494); g.go(-483,68,60.5,sprint=False,stop=1.0,look=lambda: (-481.5,71.4,47))
still(); g.watch('notpip',1.3,om=6)
done=set()
def scene():
    v=g.voices[-1][2]
    if g.t<g.talkend+3 and v not in done:
        done.add(v)
        if v.startswith('Yes. Let him'): g.shot('KingVarro',g.talkend-g.t+22,d0=3.4,d1=2.6,h=1.5,turn=8)
        elif v.startswith('This one hid'): g.shot('notpip',g.talkend-g.t+10,d0=3.2,d1=2.4,h=1.0,th=1.0,turn=10)
        elif v.startswith('One mace.'): g.shot('KingVarro',g.talkend-g.t+14,d0=2.8,d1=2.2,h=1.2,turn=6)
        elif v=='Ashen.': g.shot('notpip',g.talkend-g.t+12,d0=2.4,d1=2.1,h=1.1,th=1.1,turn=4)
        elif v=='Check the chat.': g.watch('notpip',1.1,om=5); return True
        g.watch('notpip',1.2,om=9); g.step(1)
    return False
g.until(scene,1500); g.step(14,**({'ent':g.ent('notpip')[0],'ey':1.1,'om':6} if g.ent('notpip') else {})); g.cut()
# the camera: low, close, a little to one side, looking past him at what is coming down
n=g.ent('notpip'); P=(n[3],n[4],n[5]) if n else (-481.5,70,47.5); T=(P[0],P[1]+1.55,P[2])
import math
def clearline(c):
    for e in g.s.get('e',[]):
        if len(e)<7 or e[1]=='notpip' or e[1].startswith('item:'): continue
        q=(e[3],e[4]+1.2,e[5]); ab=[T[i]-c[i] for i in range(3)]; L=sum(v*v for v in ab) or 1
        u=max(0,min(1,sum((q[i]-c[i])*ab[i] for i in range(3))/L))
        if math.dist(q,[c[i]+ab[i]*u for i in range(3)])<1.4 and u<.85: return False
        if math.dist(q,c)<2.6: return False
    return True
spots=[(P[0]+r*math.sin(math.radians(an)),P[1]+dy,P[2]+r*math.cos(math.radians(an))) for r in(3.4,3.0,3.9) for an in(35,-35,50,-50,20,-20,70,-70,0,95,-95) for dy in(.6,1.1,1.7)]
ok=lambda c: g.clear(c,T) and g.clear(c,(P[0],P[1]+.4,P[2])) and g.clear(c,(P[0],P[1]+4,P[2]))
C=next((c for c in spots if ok(c) and clearline(c)),None) or next((c for c in spots if ok(c)),spots[0])
print('  camera',[round(v,1) for v in C],'on',[round(v,1) for v in P],flush=True)
def view(k):
    c=[C[i]+(T[i]-C[i])*.14*k for i in range(3)]
    g.put(cam=dict(p=c,a=[yawto(c,T),pitchto(c,T)]))
g.put(fps=120,hud=False,fov=62); view(0); g.rec('09p')
dead=lambda: g.ent('notpip') is None or g.ent('notpip')[6]<=0
k=0.0
for i in range(1400):
    if dead(): break
    k=min(1,k+1/500); view(k); g.step(1)
g.mark('pip')
for i in range(170): k=min(1,k+1/400); view(k); g.step(1)
g.cut(); g.put(fps=30,fov=75); g.camoff()
g.rec('09b'); g.put(shake=.15); g.step(46)
g.shot('me',70,d0=3.4,d1=2.5,h=1.6,turn=8); g.lookat(-481.5,70.2,47,om=3); g.step(60); g.cut(); g.put(shake=.35); gone(g)
print('NINE DONE',flush=True)
