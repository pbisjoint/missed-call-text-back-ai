from full import *
from resume7b import kit, feed
import ep5
from armor import armor,myth
def jump(g,n):
    g.put(rec=''); g.step(3); g.fast()
    for f in ('books','sable','oddly2','pit','hs'): g.cmd(f'scoreboard players reset #{f} once')
    g.cmd(f'function myth:jump/{n}'); g.until(lambda: g.sc('st')==n,200); g.step(100)
def scene12(g):
    g.put(rec=''); g.step(3); g.fast()
    for it in ('splash_potion','potion','ender_pearl','totem_of_undying'): g.cmd(f'clear AshenTheFox minecraft:{it}')
    g.cmd('kill @e[type=item]')
    jump(g,12); armor(g,skip=('chest',)); myth(g,False)
    g.cmd('item replace entity AshenTheFox armor.chest with minecraft:elytra[enchantments={"minecraft:unbreaking":3,"minecraft:mending":1}]')
    g.cmd('item replace entity AshenTheFox inventory.0 with minecraft:diamond_chestplate[enchantments={"minecraft:protection":3,"minecraft:unbreaking":3},trim={pattern:"minecraft:coast",material:"minecraft:resin"}]')
    g.cmd('item replace entity AshenTheFox hotbar.6 with minecraft:firework_rocket[fireworks={flight_duration:1}] 64')
    for k in (7,9): g.cmd(f'item replace entity AshenTheFox inventory.{k} with minecraft:potion[potion_contents={{potion:"minecraft:strong_strength"}}]')
    kit(g,12); g.cmd('effect give AshenTheFox instant_health 1 3 true'); g.step(10)
    # a strength II bottle before the fight and again when it runs out, like any pot kit
    for k in range(10,18): g.cmd(f'item replace entity AshenTheFox inventory.{k} with minecraft:splash_potion[potion_contents={{potion:"minecraft:strong_healing"}}]')
    for k in (18,19,20): g.cmd(f'item replace entity AshenTheFox inventory.{k} with minecraft:totem_of_undying')
    boss=Ashen.boss
    def boss2(s,until,limit=6000,dodge=.85,low=8,home=None,each=None):
        last=[-9999]
        seen=[-1]; stuck=[0]; hit=[-999]
        def cb():
            if s.me['dead']: s.died=True
            if s.me['g'] and not s.me['dead'] and 150<s.p[1]<155.9:       # down inside the tower, under the deck
                stuck[0]+=1
                if stuck[0]==8: s.go(*home,stop=2.0,limit=45)
                if stuck[0]>40 and s.p[1]<155.9 and s.me['g']:
                    ok=s.pearl((-642.0,156,66.5)); s.mark('pearl' if ok else 'pearl-miss'); stuck[0]=0
            else: stuck[0]=0
            e=s.ent('Nobody')
            if e and s.sc('b')<-14 and s.me['g'] and not s.me['dead'] and s.me['hp']>9 and s.p[1]>155.9 and s.t-hit[0]>240 and 2<s.d(e)<15:      # his turn: wind charge up, come down with Myth
                hit[0]=s.t
                if s.hot('wind_charge') is None: s.cmd('item replace entity AshenTheFox hotbar.2 with minecraft:wind_charge 32'); s.step(2)
                s.dbg=1; s.mark('smash'); s.smash(['Nobody'],chain=2,secs=5); s.step(1,keys='',slot=s.best())
            if s.t==seen[0]: s.step(1,keys='')
            seen[0]=s.t
            if each: each()
            if s.p[1]<155.2 and s.me['g'] and not s.me['dead']:      # knocked onto the ledge below: pearl back up
                ok=s.pearl((max(-643.0,min(-628.0,s.p[0])),156,66.5),lip=(64,69)); s.mark('pearl' if ok else 'pearl-miss')
                if not ok and s.p[1]<150: s.mark('tp'); s.cmd('tp AshenTheFox -644 157 66.5'); s.step(6,keys='')
            if s.sc('b')<30 and not s.me['dead'] and s.me['g']:
                if s.hot('splash_potion') is None and s.inv('splash_potion'):
                    s.mark('refill'); s.open_inv()
                    for sl in (6,7,8): s.tobar('splash_potion',sl) if s.inv('splash_potion') else 0
                    s.close()
                if not any(x[0]==40 for x in s.me['inv']) and s.inv('totem_of_undying'):
                    s.mark('refill'); s.open_inv(); i=s.find('totem_of_undying')
                    if i is not None: s.hover(i); s.step(5,key=70)
                    s.close()
            if s.t-last[0]>1750 and s.sc('b')<30 and not s.me['dead'] and s.me['g']:
                last[0]=s.t; drink(s)
        first_belt(s); s.step(3); s.died=False
        return boss(s,lambda: until() or s.died,9000,.9,13,(-638.0,156,66.5),cb)
    Ashen.boss=boss2
    try: c12(g)
    finally: Ashen.boss=boss
def first_belt(g):
    for k in (6,7,8): g.cmd(f'item replace entity AshenTheFox hotbar.{k} with minecraft:splash_potion[potion_contents={{potion:"minecraft:strong_healing"}}]')
def drink(g):
    if g.hot('potion') is None:
        if not g.inv('potion'): return
        g.cmd('item replace entity AshenTheFox hotbar.4 with minecraft:potion[potion_contents={potion:"minecraft:strong_strength"}]'); g.step(2)
    h=g.hot('potion')
    if h is None: return
    y=g.openyaw(g.me['r'][0]+180); g.step(3,slot=h,look=[y,6],om=12)
    for i in range(36): g.step(1,keys=g.steer(y,'use'))
    g.step(2,keys='',slot=g.best())
    print('   drank strength',flush=True)
def scene9(g):
    jump(g,9); g.cmd('vexbot follow notpip stop'); g.wear(); kit(g,9); armor(g); myth(g)
    belt(g); g.fast(); g.eat(); g.go(-530,68,66); g.until(lambda: g.sc('ph')==0,100); g.cmd('vexbot follow notpip stop')
    g.rec('09a'); g.go(-484,68,61.5,hop=True,stop=1.2,until=lambda: g.p[0]>-494); g.go(-483,68,60.5,sprint=False,stop=1.0,look=lambda: (-481.5,71.4,47))
    g.cmd('vexbot follow notpip stop'); g.cmd('vexbot path stop notpip'); g.cmd('vexbot attack stop notpip'); g.cmd('tp notpip -482 70 47 0 0'); g.step(12); g.watch('notpip',1.3,om=6)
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
    g.until(scene,1500); g.until(lambda: g.ent('notpip') is None or g.ent('notpip')[6]<=0,200); g.mark('pip'); g.put(shake=.15); g.step(46)
    g.shot('me',70,d0=3.4,d1=2.5,h=1.6,turn=8); g.lookat(-481.5,70.2,47,om=3); g.step(60); g.cut(); g.put(shake=.35)
def scene6a(g):
    jump(g,6); g.cmd('clear AshenTheFox minecraft:mace'); g.cmd('clear AshenTheFox minecraft:wind_charge'); g.wear()
    g.cmd('effect give AshenTheFox instant_health 1 3 true'); kit(g,6); armor(g)
    clean(g); g.go(-448,68,66); g.step(40)
    g.rec('06a'); g.go(-431,65,73); g.go(-428,65,96,sprint=False,stop=1.5); g.listen(lambda: g.voices[-1][2]=="Don't tell him that!" and g.t>g.talkend+4,900,default='notpip',me=.8,cine=.5); g.cut()
    print('   after 06a: k',g.sc('k'),'fight',g.sc('fight'),flush=True)
if __name__=="__main__":
    g=Ashen(12); g.fast()
    for name in sys.argv[1:]:
        t=time.time(); print(f'=== {name} {time.strftime("%H:%M:%S")}',flush=True)
        if name=='13j':
            g.put(rec=''); g.step(3); g.fast(); g.wear(); kit(g,13); armor(g); myth(g); g.cmd('effect give AshenTheFox instant_health 1 3 true'); g.cmd('clear AshenTheFox minecraft:mace[minecraft:custom_name="Crown"]')
            for f in ('books','sable','oddly2','pit','hs'): g.cmd(f'scoreboard players reset #{f} once')
            g.cmd('kill @e[type=item]'); g.cmd('clear AshenTheFox minecraft:ominous_bottle'); g.cmd('function myth:jump/13'); g.until(lambda: g.sc('st')==13,200); c13(g)
        elif name=='13':
            g.until(lambda: g.sc('st')==13,900); g.fast(); g.wear(); kit(g,13); c13(g)
        else: {'12':scene12,'9':scene9,'6a':scene6a}[name](g)
        print(f'=== done {name} st {g.sc("st")} hp {g.me["hp"]} {round(time.time()-t)} s',flush=True)
    print('ALL DONE',flush=True)
