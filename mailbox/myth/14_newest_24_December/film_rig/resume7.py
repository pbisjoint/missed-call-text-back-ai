from full import *
g=Ashen(9); g.fast()
g.wear(); g.step(1,slot=0); supply(g); g.cmd('effect give AshenTheFox instant_health 1 3 true'); g.step(10)
g.go(-590,66,66); g.step(10)
x,y,z=g.p; y2=g.ground(x+7,z,y,3); tx,tz=x+7,z
if y2 is None: tx=x-7; y2=g.ground(tx,z,y,3)
g.cmd(f'tp Thaddeuss {tx:.1f} {y2 if y2 is not None else y:.1f} {tz:.1f}'); g.step(4)
print('pos',[round(v) for v in g.p],'guard',[[round(v) for v in e[3:6]] for e in g.ents(GUARDS)][:1],'k',g.sc('k'),flush=True)
g.rec('07b2'); g.fight(GUARDS,lambda: g.sc('k')>=4,900,low=8,smash=.12); g.step(8); g.take(6,rad=14); g.cut()
if g.sc('k')<4: print('PATROL NOT FINISHED',g.sc('k')); sys.exit(3)
g.pat=2; c7(g)
if g.sc('st')!=8: print('STORY DID NOT ADVANCE after 7',flush=True); sys.exit(2)
print('=== done 7',flush=True)
for c in range(8,14):
    t=time.time(); print(f'=== chapter {c}  st {g.sc("st")}  {time.strftime("%H:%M:%S")}',flush=True)
    g.until(lambda: g.sc('st')==c,600); g.fast(); snap(g,c); g.wear(); g.step(1,slot=0); supply(g)
    try: globals()['c'+str(c)](g)
    except Exception:
        traceback.print_exc()
        if g.name: g.cut()
        print('STOPPED in',c,flush=True); sys.exit(1)
    if c<13 and g.sc('st')!=c+1: print('STORY DID NOT ADVANCE after',c,flush=True); sys.exit(2)
    print(f'=== done {c}  st {g.sc("st")} hp {g.me["hp"]} dead {g.me["dead"]} {round(time.time()-t)} s',flush=True)
g.fast(); snap(g,14); print('ALL DONE',flush=True)
