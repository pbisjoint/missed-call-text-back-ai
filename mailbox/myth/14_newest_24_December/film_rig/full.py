from ep5 import *
import traceback,shutil,sys
def snap(g,n):
    g.step(1,keys=''); d=f'/home/claude/film/snap/{n:02d}'; shutil.rmtree(d,ignore_errors=True); shutil.copytree('/home/claude/film/game/saves/Kingsfall SMP',d,ignore=shutil.ignore_patterns('session.lock'))
def supply(g):
    "a normal PvP belt before a fight: healing pots, gapples, one totem, all visible"
    for k in (6,7,8): g.cmd(f'item replace entity AshenTheFox hotbar.{k} with minecraft:splash_potion[potion_contents={{potion:"minecraft:strong_healing"}}]')
    g.cmd('item replace entity AshenTheFox hotbar.5 with minecraft:golden_apple 16')
    if not any(x[0]==40 for x in g.me['inv']): g.cmd('item replace entity AshenTheFox weapon.offhand with minecraft:totem_of_undying')
    g.step(4)
def main():
    a,b=int(sys.argv[1]),int(sys.argv[2]); g=Ashen(int(sys.argv[3]) if len(sys.argv)>3 else a)
    for c in range(a,b+1):
        t=time.time(); print(f'=== chapter {c}  st {g.sc("st")}  {time.strftime("%H:%M:%S")}',flush=True)
        try:
            if c==1: g.fast(); g.step(260); begin(g)
            else: g.until(lambda: g.sc('st')==c,600)
            if c>1:
                g.fast(); snap(g,c)
                if c==4:
                    for it in('splash_potion','potion'): g.cmd(f'clear AshenTheFox minecraft:{it}')
                    g.step(4)
                if c>=5: g.wear(); g.step(1,slot=0)
                if c>=6: supply(g)
            print('   offhand',[x[1] for x in g.me['inv'] if x[0]==40],end=' ')
            print('   worn',[x[1] for x in g.me['inv'] if 36<=x[0]<=39],flush=True)
            globals()['c'+str(c)](g)
        except Exception:
            traceback.print_exc()
            if g.name: g.cut()
            print('STOPPED in',c,flush=True); sys.exit(1)
        if 1<c<13 and c!=4 and g.sc('st')!=c+1: print('STORY DID NOT ADVANCE after',c,flush=True); sys.exit(2)
        print(f'=== done {c}  st {g.sc("st")} hp {g.me["hp"]} dead {g.me["dead"]} {round(time.time()-t)} s',flush=True)
    g.fast(); snap(g,b+1); print('ALL DONE',flush=True)
if __name__=="__main__": main()
