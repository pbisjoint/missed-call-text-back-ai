"""The three drills of "I Mastered The Minecraft Mace", and the fight against Grub that comes after them. Each drill goes wrong first and works then. Real inputs, real hits, no forced damage. Needs lesson.py beside it.
  RUN.py minecraft film drills.py up      raw/drill1_fail   "Uh."  the first wind charge hits the trainer, he flies and the fox stays down. "Knees."  jumped too early: 3 blocks
                                          raw/drill1_up     "Okay. Up."   thrown first, jumped a moment later: 9 to 11 blocks. From outside, 120 pictures a second
  RUN.py minecraft film drills.py still   raw/drill2_miss   "He wasn't even moving. Right there."  he flies over a man who stands still and hits the grass. Out of his own eyes
                                          raw/drill2_hit    the same man, the same spot, hit. From outside, 120 pictures a second
  RUN.py minecraft film drills.py moving  raw/drill3_miss   "Now it moves? Great."  he aims at the place where the man WAS
                                          raw/drill3_hit    "Okay."  now he follows him in the air
  RUN.py minecraft film drills.py grub    raw/grub_miss     "So I went up. I came down. I missed him. ... How."  Grub fights for real and is not there any more
                                          raw/grub_win      no voice. As many jumps as it needs, from outside, 120 pictures a second. raw/grub_win.json: the picture of the last launch and of the hit
                                          raw/grub_loot     out of his own eyes, directly after it: the game's line in the chat, OUR sword (name "My Sword") on the floor, one second of looking, picked up
  RUN.py minecraft film drills.py         all of them
Each clip has raw/<clip>.json: the picture numbers of launch, highest point, swing or hit, and the height. IsraelMe watches, nods with two sneaks when it worked, never talks."""
from lesson import *
import os
A='AshenTheFox'; PUPIL,RUNNER='Sir_Nugget','RustyPike'
def bag(g):
    kit(g); g.cmd(f'item replace entity {A} hotbar.1 with minecraft:mace'); g.cmd(f'item replace entity {A} hotbar.2 with minecraft:wind_charge 16'); g.step(2)
def scene(g,fox,yaw,tr,target=None,at=None):
    """fox, trainer and the man to hit, each on his place, nobody attacks"""
    g.fast(); g.cmd('time set 3000'); bag(g); wall(g,5); g.cmd('kill @e[type=item]'); g.cmd(f'tp {A} {fox[0]} {fox[1]} {fox[2]} {yaw} 0')
    if target: g.foe(target,'castle',*at); g.cmd(f'vexbot attack stop {target}')
    else: g.real_rules(X,Y,Z)
    trainer(g,*tr); g.cmd(f'tp {A} {fox[0]} {fox[1]} {fox[2]} {yaw} 0')
    if target: g.cmd(f'tp {target} {at[0]} {at[1]} {at[2]}'); g.cmd(f'vexbot lookat {target} {A}')
    g.cmd(f'vexbot lookat {T} {A}'); g.step(24,slot=g.hot('wind_charge'),keys='',ent=g.ent(T)[0],ey=1.4,om=9)
def nod(g):
    for i in range(2): g.cmd(f'vexbot control {T} sneak'); g.step(4); g.cmd(f'vexbot control {T} unsneak'); g.step(4)
def throw(g,yaw,pitch,how='good',run=True):
    """one wind charge. pitch 87 = under the feet, less = further away. how: 'good' = throw, jump one tick later (11 blocks from standing, 9 from running), 'early' = jumped too early (3 blocks), 'none' = no jump. Measured, 8 times each. Returns the picture number"""
    k='up sprint' if run else ''; g.step(8,slot=g.hot('wind_charge'),look=[yaw,pitch],hum=False,om=30,keys=k); g.until(lambda: g.me['g'],12); f=g.s['f']; j=lambda: g.step(1,tap='jump',keys=(k+' jump').strip())
    if how=='early': j(); g.step(2,keys=k)
    g.step(1,tap='use',keys=k)
    if how=='good': j()
    g.step(1,keys=k); return f
def fly(g,aim,swing,limit=90):
    """in the air: aim() gives the point he steers to, swing(e) says when he hits. Returns (highest, picture of the highest, picture of the swing)"""
    y0=g.p[1]; top=y0; ft=fs=None; g.step(1,slot=g.hot('mace')); low=0
    for i in range(limit):
        if g.p[1]>top: top=g.p[1]; ft=g.s['f']
        if g.me['g'] and i>6:
            low+=1
            if low>2: break
        a=aim(); dh=math.hypot(a[0]-g.p[0],a[2]-g.p[2]); vy=g.me['v'][1]; o=dict(at=[a[0],a[1]+1.0,a[2]],om=16 if vy>0 else 24,keys=g.steer(yawto(g.p,a)) if dh>.8 else '')
        if fs is None and vy<-.35 and swing(vy): o['tap']='attack'; fs=g.s['f']
        g.step(1,**o)
    return top-y0,ft,fs
def out(g,S,who=A,d0=4.6):
    """camera from outside: the fox and the trainer in one picture. mid: what stands in the middle. Goes up with whoever is higher"""
    p=g.p; b=S['mid']; e=g.ent(T); u=max(0,p[1]-b[1],(e[4]-b[1]) if e else 0); a=S['side']; d=d0+.62*u
    c=[b[0]+math.cos(a)*d,b[1]+1.25+.3*u,b[2]+math.sin(a)*d]; l=[b[0],b[1]+1.0+.55*u,b[2]]; k=1 if S.get('c') is None else .22
    S['c']=[(S.get('c') or c)[i]+(c[i]-(S.get('c') or c)[i])*k for i in range(3)]; S['l']=[(S.get('l') or l)[i]+(l[i]-(S.get('l') or l)[i])*k for i in range(3)]
    g.put(cam=dict(p=S['c'],a=[yawto(S['c'],S['l']),pitchto(S['c'],S['l'])]),hud=False)
def pair(g,who,S):
    """camera from the side for a jump on somebody. Close when they are close, looks 3 ticks ahead, so it is down there before the hit"""
    m=g.p; t=pos(g,who) or S.get('t') or m; S['t']=t; u=max(0,m[1]+3*g.me['v'][1]-Y) if not g.me['g'] else 0; u=max(u,0); sep=math.hypot(t[0]-m[0],t[2]-m[2]); a=S['side']; d=max(5.2,4+.4*u+.5*sep)
    b=[(t[0]+m[0])/2,Y,(t[2]+m[2])/2]; c=[b[0]+math.cos(a)*d,Y+1.25+.3*u,b[2]+math.sin(a)*d]; l=[b[0],Y+1.05+(.5*u if u<7 else 3.5+(u-7)*.9),b[2]]; k=1 if S.get('c') is None else .25
    S['c']=[(S.get('c') or c)[i]+(c[i]-(S.get('c') or c)[i])*k for i in range(3)]; S['l']=[(S.get('l') or l)[i]+(l[i]-(S.get('l') or l)[i])*k for i in range(3)]
    g.put(cam=dict(p=S['c'],a=[yawto(S['c'],S['l']),pitchto(S['c'],S['l'])]),hud=False)
def roll(g,name,h=None,fps=30,fov=75):
    g.put(virt=True,fps=fps,fov=fov)
    if h: h(g); g.hooks.append(h)
    g.rec(name)
def stop(g,name,h=None,**info):
    g.cut(); h and g.hooks.remove(h); g.put(virt=True,fps=30,fov=75); g.camoff(); g.step(3,hum=True,om=8); json.dump(info,open(f'raw/{name}.json','w')); print(name,info,flush=True)
def up(g):
    fox,tr,mid=(X-1.6,Y,Z),(X+1.4,Y,Z),[X-.1,Y,Z]; cam=lambda S,**k: (lambda q: out(q,S,**k))
    for n in range(4):
        scene(g,fox,-90,tr); S=dict(side=math.pi/2,mid=mid); h=cam(S); roll(g,'drill1_fail',h,30,62); g.step(8); e=g.ent(T); y0=e[4]; f1=throw(g,yawto(g.p,e[3:6]),pitchto(g.eye,[e[3],e[4]+.1,e[5]]),how='none',run=False); hit=0
        for i in range(60):
            g.step(1,ent=e[0],ey=1.2,om=9,keys=''); q=g.ent(T); hit=max(hit,q[4]-y0 if q else 0)
            if i>14 and q and q[4]-y0<.05: break
        g.cmd(f'vexbot lookat {T} {A}'); g.step(22,keys=''); f2=throw(g,-90,88,how='early',run=False); y=g.p[1]; top=0; g.step(1,slot=g.hot('mace'))      # he is back on his feet and looks at us. Then our own try
        for i in range(50):
            g.step(1,keys='',look=[-90,30],om=12); top=max(top,g.p[1]-Y)
            if i>6 and g.me['g']: break
        g.step(5,keys='sneak'); g.step(14,keys='',ent=g.ent(T)[0],ey=1.4,om=7); stop(g,'drill1_fail',h,first=f1,trainer_flew=round(hit,1),second=f2,fox_flew=round(top,1))
        if hit>1.5 and 1<top<5: break
    else: return False
    for n in range(4):
        scene(g,fox,-90,tr); S=dict(side=math.pi/2,mid=mid); h=cam(S); roll(g,'drill1_up',h,120,62); g.step(6); f=throw(g,-90,88,run=False); hi,ft,_=fly(g,lambda: [fox[0]+.2,Y,fox[2]],lambda v: False); land=g.s['f']; g.step(9,keys='',ent=g.ent(T)[0],ey=1.4,om=8); nod(g); g.step(6); stop(g,'drill1_up',h,launch=f,top=ft,land=land,high=round(hi,1))
        if hi>8: return True
    return False
def still(g):
    fox,at,tr=(X-5,Y,Z),(X,Y,Z),(X-2.4,Y,Z-4)
    for n in range(5):
        scene(g,fox,-90,tr,PUPIL,at); log=said(g); hp=g.ent(PUPIL)[6]; roll(g,'drill2_miss'); g.step(10,ent=g.ent(PUPIL)[0],ey=1.4,om=9); f=throw(g,-90,87)
        far=[X+3.2,Y-1,Z+.4]; hi,ft,fs=fly(g,lambda: far if g.me['v'][1]>-.2 else [X+2.6,Y-1.4,Z+.4],lambda v: g.p[1]-Y<2.4 and g.me.get('hite')!=PUPIL)      # keys held too long: over him and past him
        g.step(9,keys=''); g.step(18,ent=g.ent(PUPIL)[0],ey=1.45,om=7,keys=''); g.cmd(f'vexbot lookat {PUPIL} {A}'); g.step(14,keys=''); e=g.ent(PUPIL); ok=bool(e and e[6]>=hp and fs and g.me['hp']>0); stop(g,'drill2_miss',None,launch=f,top=ft,swing=fs,high=round(hi,1),his_health=[hp,e and e[6]],missed=ok)
        if ok: break
    else: return False
    return hit(g,'drill2_hit',PUPIL,fox,at,tr)
def run_him(g,name,x0,x1):
    """he runs up and down between two places on one line, with his own feet. (vexbot goto needs seconds to think, control starts at once)"""
    S={'to':None}
    def f(q):
        e=q.ent(name)
        if not e: return
        if S['to'] is None: q.cmd(f'vexbot lookat {name} stop'); q.cmd(f'vexbot control {name} move forward'); S['to']=1; q.cmd(f'vexbot control {name} look -90 0'); return
        if (S['to']==1 and e[3]>x1) or (S['to']==-1 and e[3]<x0): S['to']*=-1; q.cmd(f"vexbot control {name} look {-90*S['to']} 0")
    f.S=S; return f
def hit(g,name,who,fox,at,tr,runs=None,tries=8):
    for n in range(tries):
        scene(g,fox,-90,tr,who,at); log=said(g); r=runs and run_him(g,who,*runs)
        if r: g.hooks.append(r); g.until(lambda: r.S['to']==1 and g.ent(who)[3]<X+.5,120)
        S=dict(side=math.pi/2); h=lambda q: pair(q,who,S); roll(g,name,h,120,56); g.step(6,ent=g.ent(who)[0],ey=1.4,om=9); f=g.s['f']; H=[]
        w=lambda q: H.append((q.s['f'],(q.ent(who) or [0]*7)[6])); g.hooks.append(w); g.smash([who],chain=1,secs=6,high=True); g.step(5,keys='',ent=g.ent(T)[0],ey=1.3,om=9); g.hooks.remove(w)
        fh=next((H[i][0] for i in range(1,len(H)) if H[i][1]<H[i-1][1]-3),None); 
        if r: g.hooks.remove(r); g.cmd(f'vexbot control {who} stop')
        if fh: g.step(6); nod(g); g.step(8)
        dead=f'{who} was smashed by {A}' in log(); stop(g,name,h,launch=f,hit=fh,smashed_dead=dead,health_after=(g.ent(who) or [0]*7)[6])
        if fh: g.cmd(f'vexbot kill {who}'); return True
    return False
def moving(g):
    fox,at,tr=(X-5.5,Y,Z),(X-1,Y,Z),(X+1,Y,Z-4); way=(X-4,X+3.2)      # the stone floor ends at X+4: one step down, and he never comes back up
    for n in range(6):
        scene(g,fox,-90,tr,RUNNER,at); hp=g.ent(RUNNER)[6]; r=run_him(g,RUNNER,*way); g.hooks.append(r); S=dict(side=math.pi/2); h=lambda q: pair(q,RUNNER,S); g.until(lambda: r.S['to']==-1 and g.ent(RUNNER)[3]<X-1,160); roll(g,'drill3_miss',h,30,56)
        g.until(lambda: r.S['to']==1 and g.ent(RUNNER)[3]>X-.4,120,each=lambda i: g.put(ent=g.ent(RUNNER)[0],ey=1.4,om=12)); was=g.ent(RUNNER)[3:6]; f=throw(g,yawto(g.p,was),87); hi,ft,fs=fly(g,lambda: was,lambda v: g.p[1]-Y<2.4 and g.me.get('hite')!=RUNNER)      # he looks at the place, not at the man
        gap=round(g.d(g.ent(RUNNER)),1); g.step(8,keys=''); g.step(26,ent=g.ent(RUNNER)[0],ey=1.4,om=8,keys=''); g.hooks.remove(r); e=g.ent(RUNNER); ok=bool(e and e[6]>=hp and fs); stop(g,'drill3_miss',h,launch=f,top=ft,swing=fs,high=round(hi,1),beside_him=gap,his_health=[hp,e and e[6]],missed=ok); g.cmd(f'vexbot control {RUNNER} stop')
        if ok: break
    else: return False
    return hit(g,'drill3_hit',RUNNER,(X-5,Y,Z),at,tr,runs=(X-2,X+6))      # he runs AWAY from us in one line: 4 of 4 hit. Running towards us: 0 of 4, in the air nobody can turn round fast enough
MY='iron_sword[custom_name={text:"My Sword",italic:false}]'      # the sword he took from us in lesson.py lost
def grub(g,tries=6):
    def ready():
        g.fast(); g.cmd('time set 3000'); bag(g); wall(g,5,item='iron_sword'); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {T}'); g.cmd(f'tp {A} {X-5} {Y} {Z} -90 0'); g.foe(GRUB,'castle',X,Y,Z,bag=[MY]); g.cmd(f'item replace entity {A} hotbar.0 with minecraft:iron_sword'); [g.cmd(f'item replace entity {A} hotbar.{i} with minecraft:air') for i in (3,4,6,7,8)]; g.cmd(f'tp {A} {X-5} {Y} {Z} -90 0'); g.step(4,slot=0,ent=g.ent(GRUB)[0],ey=1.4,om=14); return dict(side=side_of(g,g.p,pos(g,GRUB)))
    for n in range(tries):
        S=ready(); h=lambda q: pair(q,GRUB,S); log=said(g); roll(g,'grub_miss',h,30,56); g.fight([GRUB],lambda: g.d(g.ent(GRUB))<4.5 if g.ent(GRUB) else True,60,force=False); e=g.ent(GRUB); hp=e[6]; was=e[3:6]; f=throw(g,yawto(g.p,was),87); hi,ft,fs=fly(g,lambda: was,lambda v: g.p[1]-Y<2.4 and g.me.get('hite')!=GRUB); g.step(10,keys=''); g.step(24,ent=(g.ent(GRUB) or [0])[0],ey=1.45,om=8,keys=''); e=g.ent(GRUB)      # one second of silence for "How"
        ok=bool(fs and hi>7 and e and g.me['hp']>0 and A+' was' not in log() and 'smashed' not in log()); stop(g,'grub_miss',h,launch=f,top=ft,swing=fs,high=round(hi,1),missed=ok); g.cmd(f'vexbot kill {GRUB}')
        if ok: break
    else: return False
    for n in range(tries):
        S=ready(); h=lambda q: pair(q,GRUB,S); log=said(g); H=[]; w=lambda q: H.append((q.s['f'],(q.ent(GRUB) or [0]*7)[6])); roll(g,'grub_win',h,120,56); g.hooks.append(w); g.step(3); f=0
        for k in range(7):
            f=g.s['f']; g.smash([GRUB],chain=1,secs=6,high=True)
            if not g.ents([GRUB]) or A+' was' in log(): break
            g.fight([GRUB],lambda: A+' was' in log() or not g.ents([GRUB]) or (g.ent(GRUB) and g.d(g.ent(GRUB))<3.6),50,low=8,force=False)
        g.step(8,keys=''); g.hooks.remove(w); fh=next((H[i][0] for i in range(len(H)-1,0,-1) if H[i][1]<=0<H[i-1][1]),None); won=f'{GRUB} was smashed by {A}' in log(); stop(g,'grub_win',h,last_launch=f,hit=fh,jumps=k+1,won=won)
        if not won: g.cmd(f'vexbot kill {GRUB}'); continue
        g.step(2,slot=g.hot('mace'),keys=''); g.rec('grub_loot'); q=g.spoils('iron_sword',named='My Sword',hold=22); m=next((i[0] for i in g.me['inv'] if i[3]=='My Sword'),None)
        if m is not None and m<9: g.step(26,slot=m,look=[g.me['r'][0],12],om=6)      # the mace goes down, our own sword is in the hand again, the game writes its name under it. The free places in the bar are there for this
        g.cut(); ours=m is not None; print('grub_loot','OUR SWORD IS BACK' if ours else 'our sword is not in the bag',q,flush=True)
        if ours: return True
    return False
if __name__=='__main__':
    W=sys.argv[1:] or ['up','still','moving','grub']; g=Ashen(7); g.fast(); g.cmd('weather clear'); g.cmd('gamerule spawn_mobs false')
    if g.sc('st')!=8: g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(60)
    belt(g); g.cmd('vexbot kill notpip'); g.cmd('tp @a[name=!AshenTheFox] -482 68 100')
    for w in W: print(w,'PASSED' if dict(up=up,still=still,moving=moving,grub=grub)[w](g) else 'FAILED',flush=True)
