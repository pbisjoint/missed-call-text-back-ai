from full import *
g=Ashen(10); g.fast()
for c in range(10,14):
    t=time.time(); print(f'=== chapter {c}  st {g.sc("st")}  {time.strftime("%H:%M:%S")}',flush=True)
    g.until(lambda: g.sc('st')==c,600); g.fast(); snap(g,c); g.wear(); g.step(1,slot=0); supply(g)
    try: globals()['c'+str(c)](g)
    except Exception:
        traceback.print_exc()
        if g.name: g.cut()
        print('STOPPED in',c,flush=True); sys.exit(1)
    if c<13:
        g.fast(); g.until(lambda: g.sc('st')==c+1,900)
        if g.sc('st')!=c+1: print('STORY DID NOT ADVANCE after',c,flush=True); sys.exit(2)
    print(f'=== done {c}  st {g.sc("st")} hp {g.me["hp"]} dead {g.me["dead"]} {round(time.time()-t)} s',flush=True)
g.fast(); snap(g,14); print('ALL DONE',flush=True)
