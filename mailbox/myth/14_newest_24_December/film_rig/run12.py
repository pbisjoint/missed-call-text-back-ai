# the tower until he lives through it, then the ending
from reshoot2x import *
g=Ashen(12); g.fast()
for a in range(1,5):
    print(f'=== 12 try {a} {time.strftime("%H:%M:%S")}',flush=True)
    scene12(g)
    ok=not getattr(g,'died',False)
    if ok: ok=g.until(lambda: g.sc('st')==13,900)
    print(f'=== tried {a} ok {ok} st {g.sc("st")} hp {g.me["hp"]}',flush=True)
    if ok: break
else: raise SystemExit('tower never survived')
g.fast(); g.wear(); kit(g,13); c13(g); print('ALL DONE',flush=True)
