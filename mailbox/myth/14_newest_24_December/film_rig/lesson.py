"""The pictures for "I Mastered The Minecraft Mace" that need the trainer. Everything in them happens for real: no forced damage, no summoned items.
  RUN.py minecraft film lesson.py lost      raw/lost        a real loss: same iron sword and iron armor on both sides, no apples. The fox falls, his sword lies there, Grub walks over it and has it. "So now he's got my sword"
  RUN.py minecraft film lesson.py armor     raw/armor       the second fight: diamond armor, the same iron sword, one sword already on the wall. He wins or loses, both is real, raw/armor.json says which. "They didn't." or "I won. I don't know how."
  RUN.py minecraft film lesson.py demo      raw/demo_eyes   IsraelMe shows it once, seen by the fox: wind charge, about 9 blocks up, one smash, the guard is gone
                                            raw/demo_side   the same again from outside, 120 pictures a second (another real jump)
  RUN.py minecraft film lesson.py gift      raw/gift        he throws his mace at the fox's feet, the fox picks it up
  RUN.py minecraft film lesson.py cold      raw/cold        first picture of the film: our mace comes down on Grub, camera over our shoulder. raw/cold.json says at which picture it hits
  RUN.py minecraft film lesson.py final     raw/final       the harder proof: the fox beats IsraelMe himself. He gave his mace away, so he has only a sword now. From outside, 120 pictures a second
  RUN.py minecraft film lesson.py watch     raw/watch       one second for the FIRST sword fight: over the shoulder of somebody who stands on Grub's wall and looks down at the two. No name tag, no face, nobody says a word about it: only "comes" shows who it was
  RUN.py minecraft film lesson.py comes     raw/comes       "Then IsraelMe came down. He'd been watching. Rude."  out of the fox's eyes: he looks at the wall with the swords, IsraelMe drops from the top of it and stands in front of him
  RUN.py minecraft film lesson.py           all of them
trainer(g,x,y,z) brings him into any scene of your own: default Steve, copper armor, no helmet. Slow motion 4 times: ffmpeg -i raw/demo_side.mkv -vf "setpts=4*PTS,fps=30" -an x.mp4"""
from ep5 import *
from armor import armor
from grub_wall import wall
import sys,json,math
T,GUARD,GRUB='IsraelMe','RustyPike','GrubTheGrub'; X,Y,Z=-614,69,62
def trainer(g,x,y,z,mace=True,helmet=False):
    """IsraelMe, the owner's words: "default Steve skin". Copper armor on purpose: nobody else wears it, and the best player here looks like a beginner. No helmet: under it nobody on a phone sees that it is Steve"""
    g.cmd(f'vexbot kill {T}'); g.step(12); g.skin(T,'wide/steve'); g.cmd(f'vexbot spawn {T} {x} {y} {z}')
    if not g.until(lambda: bool(g.ents([T])),400): raise RuntimeError('the trainer did not come')
    g.step(8)
    for c in (f'tag {T} remove npc',f'gamemode survival {T}',f'team join pals {T}','team modify pals color reset','team modify foes color reset','team modify pals nametagVisibility always',f'clear {T}',f'item replace entity {T} hotbar.0 with minecraft:iron_sword'): g.cmd(c)
    if mace: g.cmd(f'item replace entity {T} hotbar.1 with minecraft:mace'); g.cmd(f'item replace entity {T} hotbar.2 with minecraft:wind_charge 16')
    for a,t in (('head','helmet'),('chest','chestplate'),('legs','leggings'),('feet','boots'))[0 if helmet else 1:]:
        g.cmd('item replace entity %s armor.%s with minecraft:copper_%s[enchantments={"minecraft:unbreaking":3%s},trim={material:"minecraft:emerald",pattern:"minecraft:wild"}]'%(T,a,t,',"minecraft:feather_falling":4' if t=='boots' else ''))
    g.cmd(f'vexbot difficulty player {T} preset hard'); g.cmd('vexbot settings targetplayers off'); g.cmd(f'vexbot attack stop {T}'); g.cmd(f'tp {T} {x} {y} {z}'); g.step(3)      # targetplayers off: otherwise he starts before the camera does
def score(g,n,me=0):
    """the wall, the same in every scene of the film: n = how many of our swords hang there if the armor fight was lost. raw/armor.json says he won it: one sword less, and his side of the sign says 1 more. Always iron swords, because that is what he loses"""
    try: w=int(json.load(open('raw/armor.json'))['won'])
    except (OSError,ValueError,KeyError): w=0
    k=max(0,n-w) if n>1 else n; wall(g,k,item='iron_sword',me=me+(w if n>1 or me else 0)); return k
def start():
    """story stands still, the town is away. Every film of this video begins with it"""
    g=Ashen(7); g.fast(); g.cmd('weather clear'); g.cmd('gamerule spawn_mobs false')
    if g.sc('st')!=8: g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(60)
    g.cmd('vexbot kill notpip'); g.cmd('tp @a[name=!AshenTheFox] -482 68 100'); return g
def pos(g,n): 
    if n==g.who: return list(g.p)
    e=g.ent(n); return e and e[3:6]
def beside(g,up,low,S):
    """camera beside the two, soft, never jumps. up: who flies, low: who stands"""
    t=pos(g,low) or S['t']; m=pos(g,up) or S['m']; S['t'],S['m']=t,m; u=max(0,m[1]-t[1]); a=S['side']; d=5+.75*u
    c=[t[0]+math.cos(a)*d,t[1]+1.2+.2*u,t[2]+math.sin(a)*d]; l=[(t[0]*2+m[0])/3,t[1]+1.0+.5*u,(t[2]*2+m[2])/3]
    k=1 if S['c'] is None else .22; S['c']=c if k==1 else [S['c'][i]+(c[i]-S['c'][i])*k for i in range(3)]; S['a']=l if k==1 else [S['a'][i]+(l[i]-S['a'][i])*k for i in range(3)]
    g.put(cam=dict(p=S['c'],a=[yawto(S['c'],S['a']),pitchto(S['c'],S['a'])]),hud=False)
def side_of(g,a,b):
    s=math.atan2(b[2]-a[2],b[0]-a[0])+math.pi/2
    return s if g.clear([b[0]+math.cos(s)*6,b[1]+2,b[2]+math.sin(s)*6],[b[0],b[1]+1.2,b[2]]) else s+math.pi
def said(g):
    f=open('client.log',errors='replace'); f.seek(0,2); b=[]; return lambda: b.append(f.read()) or ''.join(b)
def kit(g):
    g.cmd('clear AshenTheFox'); armor(g,prot=1); g.cmd('effect give AshenTheFox minecraft:saturation 1 10 true')      # only what he owns in this story: diamond armor, an iron sword, apples. The bag of the Myth story had two diamond swords and spare boots in it, one saw them in the bar
    for s,i in ((0,'iron_sword'),(5,'golden_apple 5')): g.cmd(f'item replace entity AshenTheFox hotbar.{s} with minecraft:{i}')
def demo(g,tries=4):
    for name in ('demo_eyes','demo_side'):
        az=Z+7.5 if name=='demo_eyes' else Z-6      # from outside the fox stands in the background and looks up
        for n in range(tries):
            g.fast(); g.cmd('time set 3000'); kit(g); score(g,5); g.cmd('kill @e[type=item]'); g.cmd(f'tp AshenTheFox {X-1} {Y} {az} {180 if az>Z else 0} 0'); g.foe(GUARD,'castle',X+3,Y,Z); g.cmd(f'vexbot attack stop {GUARD}'); trainer(g,X-4,Y,Z)
            g.cmd(f'tp AshenTheFox {X-1} {Y} {az} {180 if az>Z else 0} 0'); g.cmd(f'tp {GUARD} {X+3} {Y} {Z} 90 0'); g.cmd(f'vexbot lookat {T} {GUARD}'); g.step(24,slot=0,keys='',ent=g.ent(T)[0],ey=1.4,om=9); log=said(g); S=dict(c=None,a=None,t=None,m=None)
            if name=='demo_side': S['side']=math.pi/2; beside(g,T,GUARD,S); g.put(virt=True,fps=120,fov=62); h=lambda q: beside(q,T,GUARD,S); g.hooks.append(h)
            g.rec(name); g.step(16 if name=='demo_eyes' else 6); g.cmd(f'vexbot attack {GUARD} {T}'); done=False
            for t in range(260):
                e=g.ent(T); g.step(1,**(dict(ent=e[0],ey=1.2,om=11) if e else {}))
                if f'{GUARD} was smashed by {T}' in log(): done=True; g.mark('smash'); break
                if not g.ents([GUARD]) or not g.ents([T]): break
            g.step(34 if name=='demo_eyes' else 14); g.cut(); g.cmd(f'vexbot attack stop {T}')
            if name=='demo_side': g.hooks.remove(h); g.put(virt=True,fps=30,fov=75); g.camoff(); g.step(3)
            g.cmd(f'vexbot kill {GUARD}'); print(name,'SMASHED, the game says so' if done else 'no smash, again',flush=True)
            if done: break
    g.cmd('kill @e[type=item]')
def gift(g):
    """a real throw out of his own hand (control ... drop), lying on the floor, picked up by walking over it"""
    g.fast(); g.cmd('time set 3000'); kit(g); g.real_rules(X,Y,Z); g.cmd('kill @e[type=item]'); trainer(g,X,Y,Z)
    g.cmd(f'tp AshenTheFox {X} {Y} {Z+3.8} 180 0'); g.cmd(f'tp {T} {X} {Y} {Z} 0 20'); g.cmd(f'vexbot control {T} hotbar 2'); g.cmd(f'vexbot lookat {T} AshenTheFox'); g.step(215,slot=0,keys='',ent=g.ent(T)[0],ey=1.3,om=9)      # 215: old chat lines are gone
    if g.ent(T)[9]!='mace': raise RuntimeError('he does not hold the mace but '+g.ent(T)[9])
    g.rec('gift'); g.step(12); print('  ',g.cmd(f'vexbot control {T} drop once') or 'thrown'); g.until(lambda: bool([q for q in g.items(9) if q[1]=='item:mace']),20)
    r=g.spoils('mace',hold=16); m=g.hot('mace'); g.step(4)
    if m is not None: g.step(16,slot=m,ent=g.ent(T)[0],ey=1.45,om=7)      # the mace in our hand, eyes back to him
    g.cut(); h=g.cmd(f'data get entity {T} Inventory'); ok='mace' in r['got'] and 'minecraft:mace' not in h; print('gift','PASSED: out of his bag, into ours' if ok else 'FAILED',flush=True); g.cmd(f'vexbot control {T} release'); return ok
m_yaw=lambda q: q.me['r'][0]
CAMS=dict(top=(-.35,1.5,1.9,.35),side=(1.05,2.3,.3,.52),front=(1.9,1.3,-.2,.6))      # forward, to the right, up from his feet, and where to look: 1 = the mace, 0 = Grub's head
def cold(g,tries=6,mode=None):
    """1.5 s for the very start: the mace is in the first picture, large, on its way down to Grub. Camera over our right shoulder, so the mace is big and Grub below looks up at it"""
    import os; mode=mode or os.environ.get('CAM','side')
    for n in range(tries):
        g.fast(); g.cmd('time set 3000'); kit(g); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {T}'); score(g,5); g.cmd(f'tp AshenTheFox {X-5} {Y} {Z} -90 0'); g.foe(GRUB,'castle',X,Y,Z)
        g.cmd('item replace entity AshenTheFox hotbar.1 with minecraft:mace'); g.cmd('item replace entity AshenTheFox hotbar.2 with minecraft:wind_charge 16'); g.until(lambda: g.ent(GRUB) and g.d(g.ent(GRUB))<4.3,80); S=dict(c=None,t=None); log=said(g); H=[]
        def view(q):
            t=pos(q,GRUB) or S['t']; S['t']=t; m=q.p; dx,dz=t[0]-m[0],t[2]-m[2]; h=math.hypot(dx,dz); yw=math.radians(m_yaw(q)); a=math.atan2(math.cos(yw),-math.sin(yw)); a=S['a']=a if 'a' not in S else S['a']+math.remainder(a-S['a'],2*math.pi)*.25      # the side of his right hand, where the mace is
            f,r=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); F,Q,U,k=CAMS[mode]; c=[m[0]+f[0]*F+r[0]*Q,m[1]+U,m[2]+f[1]*F+r[1]*Q]; hd=[m[0]+r[0]*.35,m[1]+1.1,m[2]+r[1]*.35]; l=[hd[i]*k+(t[0],t[1]+1.5,t[2])[i]*(1-k) for i in range(3)]
            S['c']=c if S['c'] is None else [S['c'][i]+(c[i]-S['c'][i])*.8 for i in range(3)]; S['l']=l if 'l' not in S else [S['l'][i]+(l[i]-S['l'][i])*.35 for i in range(3)]; q.put(cam=dict(p=S['c'],a=[yawto(S['c'],S['l']),pitchto(S['c'],S['l'])]),hud=False)
            e=q.ent(GRUB); H.append((q.s['f'],e[6] if e else 0,m[1]-t[1],math.cos(math.remainder(math.atan2(math.cos(yw),-math.sin(yw))-a,2*math.pi))))
        view(g); g.put(virt=True,fps=240,fov=70); g.hooks.append(view); g.rec('cold'); g.smash([GRUB],chain=1,secs=5); g.step(6,keys=''); g.cut(); g.hooks.remove(view); g.put(virt=True,fps=30,fov=75); g.camoff(); g.step(3); g.cmd(f'vexbot kill {GRUB}')
        hit=next((H[i][0] for i in range(1,len(H)) if H[i][1]<H[i-1][1]-3),None)
        seen=[x[3] for x in H if hit and hit-47<=x[0]<=hit]
        if hit and hit>90 and min(seen)<.5: print('cold: he turned round, the mace is hidden behind him, again',flush=True); continue
        if hit and hit>90:
            json.dump(dict(hit=hit),open('raw/cold.json','w')); a=max(0,hit-47)/240
            print(f'cold: it hits at picture {hit}. Cut, 8 times slower, ends just before the hit:  ffmpeg -ss {a:.3f} -t 0.1875 -i raw/cold.mkv -vf "setpts=8*(PTS-STARTPTS),fps=30" -an cold_open.mp4',flush=True); return True
        print('cold: missed, again',flush=True)
    return False
def lost(g,tries=9,name='lost',mat='iron',swords=0,sword='My Sword',either=False):
    """he dies for real, so his things really fall. The story would send him back to the start of the chapter: #st 0 switches it off, the respawn point lies behind the camera"""
    for n in range(tries):
        g.fast(); kit(g); wall(g,swords,item='iron_sword'); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {T}'); g.cmd(f'tp AshenTheFox {X-5} {Y} {Z} -90 0'); g.foe(GRUB,'castle',X,Y,Z); g.cmd('scoreboard players set #st myth 0'); g.cmd(f'spawnpoint AshenTheFox {X} {Y} {Z+12}'); g.cmd('vexbot settings pickuploot on')
        g.cmd('clear AshenTheFox'); armor(g,mat,prot=0); g.cmd('item replace entity AshenTheFox hotbar.0 with minecraft:iron_sword[custom_name={text:"%s",italic:false}]'%sword); g.cmd(f'item replace entity {GRUB} hotbar.2 with minecraft:air'); g.cmd(f'clear {GRUB} minecraft:splash_potion'); g.cmd(f'vexbot difficulty player {GRUB} preset hard'); g.cmd(f'tp AshenTheFox {X-5} {Y} {Z} -90 0')
        g.step(6,slot=0,keys='',ent=g.ent(GRUB)[0],ey=1.3,om=9); log=said(g); S=dict(c=None,a=None,t=None,m=None,side=side_of(g,g.p,pos(g,GRUB))); beside(g,g.who,GRUB,S); gone=lambda: g.who+' was' in log()
        def h(q):
            if S.get('over'):      # he is dead and stands somewhere else now: the camera stays with Grub and the sword
                S['m']=pos(q,GRUB) or S['m']; t=S['w']; c=S['c']; d=math.hypot(c[0]-t[0],c[2]-t[2]) or 1; w=[t[0]+(c[0]-t[0])/d*3.3,t[1]+.9,t[2]+(c[2]-t[2])/d*3.3]; c=S['c']=[c[i]+(w[i]-c[i])*.07 for i in range(3)]; S['a']=[S['a'][i]+(t[i]-S['a'][i])*.12 for i in range(3)]; q.put(cam=dict(p=c,a=[yawto(c,S['a']),pitchto(c,S['a'])]),hud=False)
            else: beside(q,q.who,GRUB,S)
        g.hooks.append(h); g.rec(name); t0=g.t; g.fight([GRUB],lambda: gone() or not g.ents([GRUB]) or g.t-t0>500,800,low=0,force=False); ok=gone()
        if ok:
            S['w']=list(S['m']); S['over']=True; g.mark('dead'); g.step(14,keys=''); sw=lambda: next((q for q in g.s['e'] if q[1]=='item:iron_sword'),None); q=sw()
            if q:
                S['w']=q[3:6]; g.cmd(f'vexbot attack stop {GRUB}'); g.step(10); q=sw() or q; S['w']=[q[3],q[4]+.6,q[5]]
                for i in range(110):
                    if i%12==0: g.cmd(f'vexbot goto {GRUB} {q[3]:.2f} {q[4]:.2f} {q[5]:.2f}')
                    g.step(1); q=sw() or q
                    if sword in g.cmd(f'data get entity {GRUB} Inventory'): break
                has=sword in g.cmd(f'data get entity {GRUB} Inventory'); g.step(24)
            else: has=False
        else: has=False
        won=not ok and f'{GRUB} was ' in log(); won and g.step(20,keys=''); f=g.s['f']; g.cut(); g.hooks.remove(h); g.camoff(); g.step(3); g.cmd('vexbot settings pickuploot off'); g.cmd('scoreboard players set #st myth 8'); g.cmd('spawnpoint AshenTheFox -482 68 90'); g.cmd(f'vexbot kill {GRUB}'); g.step(10)
        print(name+':','he fell' if ok else 'he WON' if won else 'nobody fell, again','| Grub has our sword' if has else '',f'| {f/30:.1f} s',flush=True)
        if either and (won or ok and has): json.dump(dict(lost=ok,won=won),open(f'raw/{name}.json','w')); return True      # both ends are real, the voice has a line for each
        if ok and has: return True
    return False
TOP=(-621.5,74,52.5)      # on top of Grub's wall, in the middle
def on_the_wall(g):
    trainer(g,TOP[0],TOP[1],TOP[2],mace=False); g.cmd(f'tp {T} {TOP[0]} {TOP[1]} {TOP[2]} 0 25'); g.cmd(f'vexbot lookat {T} {g.who}'); g.step(12,keys='')
    if abs(pos(g,T)[1]-74)>.6: raise RuntimeError('he does not stand on the wall but at '+str(pos(g,T)))
def watch(g,tries=4):
    for n in range(tries):
        g.fast(); g.cmd('time set 3000'); kit(g); wall(g,0,item='iron_sword'); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {GRUB}'); g.cmd(f'tp {g.who} -623.5 {Y} 62 -90 0'); g.foe(GRUB,'castle',-619,Y,62); g.cmd(f'vexbot attack stop {GRUB}'); armor(g,'iron',prot=0); g.cmd(f'item replace entity {GRUB} hotbar.2 with minecraft:air'); on_the_wall(g)
        g.cmd(f'tp {g.who} -623.5 {Y} 62 -90 0'); g.cmd(f'tp {GRUB} -619 {Y} 62 90 0'); g.step(8,slot=0,keys='',ent=g.ent(GRUB)[0],ey=1.3,om=14); log=said(g); M={}; S={}
        def h(q):
            e=pos(q,g.who) or [-621,Y,61]; b=pos(q,GRUB) or e; m=[(e[i]+b[i])/2 for i in range(3)]; S['m']=m if 'm' not in S else [S['m'][i]+(m[i]-S['m'][i])*.12 for i in range(3)]; c=[TOP[0]+1.25,TOP[1]+2.15,TOP[2]-1.9]; l=[TOP[0]+.35+(S['m'][0]-TOP[0])*.35,TOP[1]-1.2,TOP[2]+4.5]; q.put(cam=dict(p=c,a=[yawto(c,l),pitchto(c,l)]),hud=False)
        h(g); g.put(fov=58); g.hooks.append(h); g.cmd('team modify pals nametagVisibility never'); g.rec('watch'); g.cmd(f'vexbot attack {g.who} {GRUB}'); t0=g.t; ok=lambda: g.who+' was' not in log() and bool(g.ents([GRUB]))      # his name would give it away
        g.fight([GRUB],lambda: g.t-t0>66 or not ok(),90,low=0,force=False); good=ok(); f=g.s['f']; M['use']=[max(0,f-60),f-30]; g.cut(); g.hooks.remove(h); g.put(fov=75); g.camoff(); g.cmd('team modify pals nametagVisibility always'); g.step(3); g.cmd(f'vexbot kill {GRUB}'); json.dump(M,open('raw/watch.json','w')); print('watch','PASSED' if good else 'again',M,flush=True)
        if good: return True
    return False
def comes(g):
    g.fast(); g.cmd('time set 3000'); kit(g); g.real_rules(X,Y,Z); score(g,5); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {GRUB}'); g.cmd(f'tp {g.who} {TOP[0]} {Y} 58 180 -4'); on_the_wall(g); g.cmd(f'tp {g.who} {TOP[0]} {Y} 58 180 -4'); g.step(215,slot=0,keys='',at=[TOP[0],Y+2.1,52.9],om=14); M={}      # 215: old chat lines are gone
    g.cmd(f'vexbot lookat {T} stop'); g.cmd(f'vexbot control {T} look 0 25'); g.rec('comes'); g.step(16); g.cmd(f'vexbot control {T} move forward'); M['steps_off']=g.s['f']; g.until(lambda: pos(g,T)[2]>52.95,40); g.put(ent=g.ent(T)[0],ey=1.3,om=16); g.until(lambda: pos(g,T)[2]>54.4,40); g.cmd(f'vexbot control {T} stop'); g.until(lambda: pos(g,T)[1]<69.2,40); M['lands']=g.s['f']; g.cmd(f'vexbot control {T} release'); g.cmd(f'vexbot lookat {T} {g.who}'); g.step(46,ent=g.ent(T)[0],ey=1.5,om=9); g.cut()
    e=pos(g,T); ok=bool(e) and e[1]<69.6 and 1.2<math.dist(e,g.p)<5; json.dump(M,open('raw/comes.json','w')); print('comes','PASSED' if ok else 'FAILED',M,[round(v,1) for v in e or []],flush=True); return ok
def final(g,tries=6):
    """nothing forced: both full health, he fights back on his hardest setting. A take in which the fox dies is a lost take, film again, never cut it into a win"""
    for n in range(tries):
        g.fast(); g.cmd('time set 3000'); kit(g); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {GRUB}'); g.real_rules(X,Y,Z); trainer(g,X,Y,Z,mace=False)
        score(g,0,me=1)
        for c in (f'team join foes {T}',f'item replace entity {T} hotbar.2 with minecraft:golden_apple 2',f'item replace entity AshenTheFox hotbar.1 with minecraft:mace','item replace entity AshenTheFox hotbar.2 with minecraft:wind_charge 16',f'tp AshenTheFox {X-5} {Y} {Z} -90 0'): g.cmd(c)
        g.step(24,slot=0,keys='',ent=g.ent(T)[0],ey=1.4,om=9); log=said(g); S=dict(c=None,a=None,t=None,m=None,side=side_of(g,g.p,pos(g,T))); beside(g,g.who,T,S); g.put(virt=True,fps=120,fov=62); h=lambda q: beside(q,q.who,T,S); g.hooks.append(h)
        g.rec('final'); g.cmd(f'vexbot attack {g.who} {T}'); low=20
        for k in range(8):
            g.smash([T],chain=1,secs=5); low=min(low,g.me['hp'])
            if not g.ents([T]) or g.who+' was' in log(): break
            g.fight([T],lambda: g.who+' was' in log() or not g.ents([T]) or (g.ent(T) and g.d(g.ent(T))<3.6),50,low=8,force=False)
        g.step(20,keys=''); won=f'{T} was ' in log() and g.who+' was' not in log(); f=g.s['f']; g.cut(); g.hooks.remove(h); g.put(virt=True,fps=30,fov=75); g.camoff(); g.step(3); line=[l.split('[CHAT] ')[-1].strip() for l in log().split('\n') if 'CHAT' in l and ' by ' in l][:1]; g.cmd(f'vexbot kill {T}')
        print('final:','WON' if won else 'LOST, again',line,f'{k+1} jumps, {f/120:.1f} s',flush=True)
        if won: return True
    return False
if __name__=='__main__':
    W=sys.argv[1:] or ['lost','watch','comes','demo','gift','cold','final']; g=start()
    for w in W: dict(lost=lost,armor=lambda g: lost(g,name='armor',mat='diamond',swords=1,sword='My Other Sword',either=True),watch=watch,comes=comes,demo=demo,gift=gift,cold=cold,final=final)[w](g)
