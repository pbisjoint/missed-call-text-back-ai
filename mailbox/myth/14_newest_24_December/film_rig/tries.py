"""The four words "Apple. Pearl. Running. Nope." of "I Mastered The Minecraft Mace": three more ways to lose against Grub, one second each, and the wall. Needs lesson.py beside it.
  RUN.py minecraft film tries.py apple    raw/apple   he looks into the camera and eats a golden apple. Behind him Grub comes running from his wall, jumps, hits. The apple is not finished
  RUN.py minecraft film tries.py pearl    raw/pearl   out of his own eyes: two hearts left, he throws an ender pearl. Cut by itself to the meadow: he lands, he has made it. Then Grub's OWN pearl lands behind him
  RUN.py minecraft film tries.py run      raw/run     he runs towards the camera, one short look back, stops because he thinks it is enough. It is not
  RUN.py minecraft film tries.py nope     raw/nope    the wall is nearly full. Grub looks at the empty place, turns to us and shakes his head
  RUN.py minecraft film tries.py          all of them, and at the end raw/four_words.mp4: the finished cut with the game's own sound, about 4.5 s
  RUN.py minecraft film tries.py cut      only the cut, from the clips that are there. Needs no new film
What is real: every hit, every death, Grub's chase and his pearl (the bot mod throws it by itself when we are far away). What you do not see: before the camera runs, Grub beats him down to one or two hearts, really, otherwise a fight in diamond takes half a minute.
raw/<clip>.json: the picture numbers of bite, throw, landing, Grub's arrival and every hit, and "use": the best second, from-to. "lost": true = Grub really won that fight, on camera or right after it. Is there a "dead" in it, never use a picture after it: there the game loads him anew ("Loading terrain")."""
from lesson import *
A='AshenTheFox'; WX=-621.5      # the middle of Grub's wall
def beat(g,n,hp,fox,yaw,grub,pearls=0,hand=None):
    """everybody on his place, n swords on the wall, the fox down to hp by Grub's real hits. First without armor (four hits), the last ones in diamond"""
    for k in range(6):
        g.fast(); g.cmd('time set 3000'); g.cmd('kill @e[type=item]'); g.cmd(f'vexbot kill {T}'); g.cmd(f'vexbot kill {GRUB}'); g.cmd(f'spawnpoint {A} {X} {Y} {Z+12}'); g.cmd('scoreboard players set #st myth 0'); g.cmd(f'tp {A} {WX} {Y} {Z+4} 0 0'); g.step(4); g.cmd(f'clear {A}'); g.cmd(f'effect give {A} minecraft:instant_health 1 20 true'); score(g,n); g.foe(GRUB,'castle',WX,Y,Z+1)
        for c in (f'item replace entity {GRUB} hotbar.2 with minecraft:air',f'clear {GRUB} minecraft:splash_potion',f'vexbot difficulty player {GRUB} preset hard'): g.cmd(c)
        log=said(g); dead=lambda: A+' was' in log(); g.cmd(f'vexbot attack {A} {GRUB}'); g.until(lambda: g.me['hp']<=10 or dead(),300); armor(g,prot=1); g.until(lambda: g.me['hp']<=hp or dead(),500); g.cmd(f'vexbot attack stop {GRUB}'); g.cmd(f'tp {GRUB} {X} {Y} {Z-3}'); g.step(12,keys='')
        g.cmd('kill @e[type=item]'); g.cmd(f'item replace entity {A} hotbar.0 with minecraft:iron_sword[custom_name={{text:"My Sword",italic:false}}]')
        if hand: g.cmd(f'item replace entity {A} hotbar.1 with minecraft:{hand} 1')
        if pearls: g.cmd(f'item replace entity {GRUB} hotbar.3 with minecraft:ender_pearl {pearls}')
        g.cmd(f'tp {A} {fox[0]} {fox[1]} {fox[2]} {yaw:.0f} 0'); g.step(14,slot=1 if hand else 0,keys='',look=[yaw,3],om=30); worn=[i for i in g.me['inv'] if i[1].startswith('diamond_')]
        if not dead() and .4<g.me['hp']<=hp+1 and len(worn)==4: g.cmd(f'tp {GRUB} {grub[0]:.2f} {grub[1]} {grub[2]:.2f} {yaw:.0f} 0'); g.step(2); return True      # he can die in the last moment: then he stood there naked with full health, and nobody saw it
        print('   beaten too hard, once more',flush=True)
    raise RuntimeError('he dies before the camera runs')
def look_from(g,S,c,l,k=.25):
    S['c']=c if S.get('c') is None else [S['c'][i]+(c[i]-S['c'][i])*k for i in range(3)]; S['l']=l if S.get('l') is None else [S['l'][i]+(l[i]-S['l'][i])*k for i in range(3)]
    g.put(cam=dict(p=S['c'],a=[yawto(S['c'],S['l']),pitchto(S['c'],S['l'])]),hud=False)
def go(g,name,h,fov,M,log):
    """camera on, every hit is written down"""
    S=dict(hp=g.me['hp']); M['hp']=round(S['hp'],1); M['hits']=[]
    def w(q):
        if q.me['hp']<S['hp']-.3: M['hits'].append(q.s['f'])
        S['hp']=q.me['hp']
        if 'dead' not in M and A+' was' in log(): M['dead']=q.s['f']
    h(g); g.put(virt=True,fps=30,fov=fov); g.hooks+=[h,w]; g.rec(name); return [h,w]
def end(g,name,H,M,log):
    """a good second more for the cut, camera off, and then without film until Grub has really won: the swords on the wall count only real defeats"""
    g.until(lambda: 'dead' in M or not g.ents([GRUB]),28,each=lambda i: g.put(keys='')); g.step(6 if 'dead' in M else 1,keys=''); g.cut(); [g.hooks.remove(h) for h in H]; g.put(virt=True,fps=30,fov=75); g.camoff(); g.fast(); g.step(3,hum=True,om=8)
    M['lost']=g.until(lambda: A+' was' in log(),1200,each=lambda i: g.put(keys='') if i%20 else g.cmd(f'vexbot attack {A} {GRUB}'))
    g.cmd('scoreboard players set #st myth 8'); g.cmd(f'spawnpoint {A} -482 68 90'); g.cmd(f'vexbot kill {GRUB}'); g.step(8)
def done(name,M,ok,use):
    M['use']=use; json.dump(M,open(f'raw/{name}.json','w')); print(name+':','PASSED' if ok else 'again',M,flush=True); return ok
def apple(g,tries=6):
    fox=(WX,Y,69.5)
    for n in range(tries):
        beat(g,2,2.2,fox,0,(WX-.4,Y,60),hand='golden_apple'); S={}; M={}; log=said(g)
        def h(q):
            if 'dead' not in M: S['m']=q.p
            m=S['m']; look_from(q,S,[m[0]+1.0,m[1]+1.5,m[2]+2.5],[m[0]-.1,m[1]+1.3,m[2]-1.2])
        H=go(g,'apple',h,60,M,log); g.cmd(f'vexbot attack {A} {GRUB}'); g.step(4,keys=''); g.until(lambda: g.ent(GRUB) and g.d(g.ent(GRUB))<5.3,60); M['bite']=g.s['f']
        for i in range(33):
            if 'dead' in M: break
            g.step(1,keys='use')
        end(g,'apple',H,M,log)      # with luck he dies before the apple is finished, otherwise the apple helps him for ten more seconds, and he loses all the same
        if done('apple',M,bool(M['lost'] and M['hits'] and 6<M['hits'][0]-M['bite']<40),[max(0,(M['hits'] or [0])[0]-14),(M['hits'] or [0])[0]+18]): return True
    return False
def pearl(g,tries=8):
    P=(-607.5,68,48.5); fox=(-616,Y,73); yw=yawto(fox,P); a=math.radians(yw); f=(-math.sin(a),math.cos(a)); r=(f[1],-f[0])
    for n in range(tries):
        beat(g,3,5.5,fox,yw,(fox[0]-f[0]*4,Y,fox[2]-f[1]*4),pearls=3,hand='ender_pearl'); S={}; M={}; log=said(g)
        def h(q):
            if 'dead' not in M: S['m']=q.p
            m=S['m']
            if 'land' not in M and math.dist(m,fox)>12: M['land']=q.s['f']
            if 'land' in M: look_from(q,S,[m[0]+f[0]*2.0+r[0]*2.0,m[1]+1.55,m[2]+f[1]*2.0+r[1]*2.0],[m[0]-f[0]*1.5-r[0]*.2,m[1]+1.25,m[2]-f[1]*1.5-r[1]*.2])
            if 'grub' not in M and 'land' in M and q.ent(GRUB) and q.d(q.ent(GRUB))<9: M['grub']=q.s['f']
        aim=g.pearl_aim(P); g.step(6,look=[aim[1],aim[2]],hum=False,om=60); H=go(g,'pearl',h,75,M,log); g.cmd(f'vexbot attack {A} {GRUB}'); g.step(5); M['throw']=g.s['f']; g.step(1,tap='use'); g.step(2,hum=True); g.until(lambda: 'land' in M or 'dead' in M,80); g.put(look=[yw-25,-3],om=9)      # he has made it, and looks round
        g.until(lambda: 'grub' in M or 'dead' in M,60); g.step(7,keys=''); g.step(12,ent=(g.ent(GRUB) or [0])[0],ey=1.45,om=13,keys=''); end(g,'pearl',H,M,log); L,G_=M.get('land',0),M.get('grub')
        if done('pearl',M,bool(M['lost'] and G_ and G_-L<60),dict(throw=[max(0,M['throw']-4),M['throw']+8],landed=[L+2,L+12],grub_lands=[(G_ or L)-5,(G_ or L)+22])): return True      # he came on foot: too late, again
    return False
def run(g,tries=6):
    fox,to=(-607,68,67),(-607,68,51)      # behind z 42 stands a house, he once ran into its library and died between the books
    for n in range(tries):
        beat(g,4,3.4,fox,180,(fox[0],fox[1]+1,fox[2]+4.2)); S={'d':(0,-1),'last':g.p}; M={}; log=said(g)
        def h(q):
            if 'dead' not in M: S['m']=q.p
            m=S['m']; v=(m[0]-S['last'][0],m[2]-S['last'][2]); s=math.hypot(*v); S['last']=m
            if s>.1 and -v[1]>.05: S['d']=tuple(S['d'][i]*.85+v[i]/s*.15 for i in (0,1))
            f=S['d']; r=(f[1],-f[0]); look_from(q,S,[m[0]+f[0]*3.0+r[0]*1.3,m[1]+1.6,m[2]+f[1]*3.0+r[1]*1.3],[m[0]-f[0]*1.6,m[1]+1.2,m[2]-f[1]*1.6],.45)
        H=go(g,'run',h,62,M,log); g.cmd(f'vexbot attack {A} {GRUB}')
        def eyes():      # one short look back over his shoulder, half way
            e=g.ent(GRUB); t=M.get('looks_back')
            if not e or g.p[2]>60 or t and g.s['f']-t>15: return None
            M.setdefault('looks_back',g.s['f']); return [e[3],e[4]+1.5,e[5]]
        g.go(*to,until=lambda: 'dead' in M or not g.ents([GRUB]),look=eyes,om=18); M['stops']=g.s['f']; g.put(look=[180,6],om=8); end(g,'run',H,M,log); k=next((x for x in M['hits'] if x>=M['stops']-4),None)
        if done('run',M,bool(M['lost'] and k and k-M['stops']<34),dict(running=[max(0,M['stops']-34),M['stops']],hit=[(k or 10)-8,(k or 10)+16])): return True
    return False
def nope(g,n=5):
    g.fast(); g.cmd('time set 3000'); g.cmd(f'vexbot kill {T}'); g.cmd(f'vexbot kill {GRUB}'); g.cmd(f'clear {A}'); armor(g,prot=1); g.cmd(f'tp {A} {WX+6} {Y} {Z+4} 180 0'); k=score(g,n); b=(WX-1.3,Y,57.1); g.foe(GRUB,'castle',*b); g.cmd(f'vexbot attack stop {GRUB}'); g.cmd('kill @e[type=item]'); g.cmd(f'effect clear {GRUB}'); g.cmd(f'tp {A} {WX+6} {Y} {Z+4} 180 0'); e=(WX-3.5+(1,3,5)[k%3]+.5,Y+(3.5 if k<3 else 1.5),53.1)
    c=[WX+.35,Y+1.65,59.2]; l=[WX-.35,Y+1.75,52]; o=(b[0],Y+1.62,b[2]); yw,pt=yawto(o,c),pitchto(o,c); turn=lambda y,p: g.cmd(f'vexbot control {GRUB} look {y:.0f} {p:.0f}'); turn(yawto(o,e),pitchto(o,e)); g.step(20,keys='')
    for i in range(3):      # foe() lets him attack for a moment, so he had walked off, once right in front of the camera
        g.cmd(f'tp {GRUB} {b[0]} {b[1]} {b[2]}'); turn(yawto(o,e),pitchto(o,e)); g.step(15,keys=''); q=pos(g,GRUB)
        if q and math.dist(q,b)<.4: break
    else: raise RuntimeError('Grub does not stay at his place: '+str(q))
    g.put(cam=dict(p=c,a=[yawto(c,l),pitchto(c,l)]),hud=False,virt=True,fps=30,fov=62); g.step(3); g.rec('nope'); g.step(10); M=dict(turns=g.s['f']); turn(yw,pt); g.step(9); M['shakes']=g.s['f']
    for d in (24,-24,20,-14,0): turn(yw+d,pt); g.step(4)
    g.step(8); f=g.s['f']; g.cut(); g.put(fov=75); g.camoff(); q=pos(g,GRUB); g.cmd(f'vexbot kill {GRUB}'); return done('nope',M,bool(q) and math.dist(q,b)<.6,[max(0,M['turns']-6),f-1])
def cut():
    """the four clips one behind the other, cut by the numbers the takes wrote down themselves. The word stands at the start of its piece: lay the voice there"""
    import subprocess
    J={n:json.load(open(f'raw/{n}.json')) for n in ('apple','pearl','run','nope')}; a,p,r,n=J['apple'],J['pearl'],J['run'],J['nope']; P=p['use']; hit=lambda j,f: next((x for x in j['hits'] if x>=f),f); gh=hit(p,p['grub']-6); rh=hit(r,r['stops']-4)
    parts=[('apple',a['hits'][0]-15,a['hits'][0]+16),('pearl',p['throw']-8,p['throw']+5),('pearl',max(p['land']+14,gh-18),gh+15),('run',r['stops']-16,r['stops']),('run',rh-8,rh+13),('nope',n['turns']-2,n['turns']+36)]
    parts=[(c,max(0,x),min(y,J[c].get('dead',1e9))) for c,x,y in parts]; I=[]; F=''; t=0
    for k,(c,x,y) in enumerate(parts):
        I+=['-i',f'raw/{c}.mkv','-f','s16le','-ar','44100','-ac','2','-i',f'raw/{c}.s16']; F+=f'[{2*k}:v]trim=start_frame={x}:end_frame={y},setpts=PTS-STARTPTS[v{k}];[{2*k+1}:a]atrim={x/30:.4f}:{y/30:.4f},asetpts=PTS-STARTPTS,apad=whole_dur={(y-x)/30:.4f}[a{k}];'
        print(f'   {t:.2f} s  {c}  pictures {x} to {y}',flush=True); t+=(y-x)/30
    F+=''.join(f'[v{k}][a{k}]' for k in range(len(parts)))+f'concat=n={len(parts)}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',F,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','raw/four_words.mp4'],check=True); print(f'raw/four_words.mp4, {t:.2f} s',flush=True); return True
if __name__=='__main__':
    W=sys.argv[1:] or ['apple','pearl','run','nope','cut']; g=start() if W!=['cut'] else None
    for w in W: print(w,'PASSED' if (cut() if w=='cut' else dict(apple=apple,pearl=pearl,run=run,nope=nope)[w](g)) else 'FAILED',flush=True)
