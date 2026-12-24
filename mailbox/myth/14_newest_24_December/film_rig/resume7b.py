from full import *
# watchdog: a bot that fell out of reach is finished off out of sight, so no fight idles for minutes
_fight=Ashen.fight
def fight(s,names,until,limit=4000,low=8,each=None,smash=0,home=None,face=None):
    W={'sum':None,'t':s.t}
    def watch():
        es=s.ents(names); v=(len(es),round(sum(e[6] for e in es)),s.sc('k'))
        if v!=W['sum']: W['sum']=v; W['t']=s.t
        elif es and s.t-W['t']>500 and s.d(es[0])>3.5:
            print('   ! out of reach, finishing',es[0][1],[round(x) for x in es[0][3:6]],flush=True); s.cmd(f'damage {es[0][1]} 100 minecraft:player_attack by AshenTheFox'); W['t']=s.t
        if each: each()
    return _fight(s,names,until,limit,low,watch,smash,home,face)
Ashen.fight=fight
def feed(g):
    g.cmd('effect give AshenTheFox minecraft:saturation 1 20 true'); g.step(20)
def kit(g,c):
    "what a player would have restocked: steak, pots, gapples, totem; never over the wings or rockets"
    bar={x[0]:x[1] for x in g.me['inv'] if x[0]<9}
    def put(sl,item,n=''):
        if bar.get(sl) not in ('elytra','firework_rocket','mace','diamond_sword'): g.cmd(f'item replace entity AshenTheFox hotbar.{sl} with {item} {n}'.strip())
    heal='minecraft:splash_potion[potion_contents={potion:"minecraft:strong_healing"}]'
    if c<12: put(6,heal)
    put(7,heal); put(8,'minecraft:cooked_beef','64'); put(5,'minecraft:golden_apple','16')
    if c<11:
        if 'wind_charge' not in bar.values(): put(2,'minecraft:wind_charge','48')
        if 'ender_pearl' not in bar.values(): put(3,'minecraft:ender_pearl','12')
    if not any(x[0]==40 for x in g.me['inv']): g.cmd('item replace entity AshenTheFox weapon.offhand with minecraft:totem_of_undying')
    feed(g); g.step(6)
if __name__=="__main__":
    first=int(sys.argv[1]) if len(sys.argv)>1 else 7
    g=Ashen(7); g.fast()
    if first==7:
        for f in ('books','sable','oddly2','pit','hs'): g.cmd(f'scoreboard players reset #{f} once')
        g.cmd('function myth:jump/7'); g.until(lambda: g.sc('st')==7,200); g.step(100)
    for c in range(first,14):
        t=time.time(); g.until(lambda: g.sc('st')==c,900)
        if g.sc('st')!=c: print('STORY DID NOT ADVANCE to',c,flush=True); sys.exit(2)
        g.fast(); snap(g,c)
        if c<12: g.wear()
        g.step(1,slot=0); kit(g,c)
        print(f'=== chapter {c}  st {g.sc("st")} food {g.me["food"]} hp {g.me["hp"]} {time.strftime("%H:%M:%S")}',flush=True)
        print('   bar',sorted((x[0],x[1]) for x in g.me['inv'] if x[0]<9 or x[0]>=36),flush=True)
        try: globals()['c'+str(c)](g)
        except Exception:
            traceback.print_exc()
            if g.name: g.cut()
            print('STOPPED in',c,flush=True); sys.exit(1)
        print(f'=== done {c}  st {g.sc("st")} food {g.me["food"]} hp {g.me["hp"]} dead {g.me["dead"]} {round(time.time()-t)} s',flush=True)
    g.fast(); snap(g,14); print('ALL DONE',flush=True)
