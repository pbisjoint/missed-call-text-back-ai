import only,sys,time,traceback
from ep5 import *
a,b=int(sys.argv[1]),int(sys.argv[2]); g=Ashen(int(sys.argv[3]))
g.cmd(f'execute as AshenTheFox run trigger director set {100+a}'); g.until(lambda: g.sc('st')==a,120); g.step(100)
if a>=5:
    rep=lambda slot,item: g.cmd(f'item replace entity AshenTheFox {slot} with {item}')
    SW='minecraft:diamond_sword[enchantments={"minecraft:sharpness":4,"minecraft:unbreaking":3,"minecraft:sweeping_edge":2}]'
    CH='minecraft:diamond_chestplate[enchantments={"minecraft:protection":3,"minecraft:unbreaking":3},trim={material:"minecraft:resin",pattern:"minecraft:coast"}]'
    if a<=7:
        for k,it in enumerate([SW,'minecraft:bow[enchantments={"minecraft:power":1}]','minecraft:iron_axe','minecraft:iron_pickaxe','minecraft:water_bucket','minecraft:golden_apple 8','minecraft:cooked_beef 32','minecraft:splash_potion[potion_contents={potion:"minecraft:strong_healing"}]','minecraft:torch 32']): rep(f'hotbar.{k}',it)
        rep('armor.chest',CH); [rep('armor.'+sl,CH.replace('_chestplate','_'+pc)) for sl,pc in(('head','helmet'),('legs','leggings'),('feet','boots'))]; rep('weapon.offhand','minecraft:totem_of_undying')
    else:
        if not g.inv('diamond_sword'): rep('hotbar.1',SW)
        if not g.inv('wind_charge'): rep('hotbar.2','minecraft:wind_charge 48')
    if a==12: g.cmd('give AshenTheFox firework_rocket 64'); g.cmd('give AshenTheFox elytra')
    g.step(10)
print('jumped to',g.sc('st'),[(i[0],i[1]) for i in g.me['inv'] if i[0]<9 or i[0]>=36],flush=True)
for c in range(a,b+1):
    t=time.time(); print(f'=== chapter {c} st {g.sc("st")}',flush=True)
    try:
        g.until(lambda: g.sc('st')==c,600); g.fast(); globals()['c'+str(c)](g)
    except Exception:
        traceback.print_exc(); g.name and g.cut(); print('STOPPED in',c,flush=True); sys.exit(1)
    print(f'=== done {c} st {g.sc("st")} hp {g.me["hp"]} dead {g.me["dead"]} {round(time.time()-t)} s',flush=True)
print('ALL DONE')
