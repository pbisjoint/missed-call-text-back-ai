# retakes: the house (Pip was left outside), the throne room, the flight to the tower
from reshoot2x import *
g=Ashen(5); g.fast()
def fresh(n):
    g.put(rec=''); g.step(3); g.fast()
    g.cmd('kill @e[type=item]'); g.cmd('clear AshenTheFox'); jump(g,n); g.cmd('clear AshenTheFox')
    for s,p in(('head','helmet'),('chest','chestplate'),('legs','leggings'),('feet','boots')): g.cmd(f'item replace entity AshenTheFox armor.{s} with minecraft:diamond_{p}[enchantments={{"minecraft:protection":3,"minecraft:unbreaking":3}}]')
def house():
    fresh(5); g.cmd('item replace entity AshenTheFox hotbar.4 with minecraft:water_bucket'); g.cmd('xp set AshenTheFox 1 levels')
    g.cmd('tp AshenTheFox -592 66 66'); g.cmd('tp notpip -606 68 38'); g.cmd('vexbot follow notpip AshenTheFox'); g.until(lambda: g.sc('ph')==0,100); g.step(10,slot=0)
    g.rec('05c'); g.go(-608,68,38,stop=1.1); g.listen(lambda: g.voices[-1][2]=='No.' and g.t>g.talkend+6,900,default='notpip',me=.5,cine=.5); g.cut()
    print('HOUSE',[v[2] for v in g.voices][-4:],flush=True)
def throne():
    fresh(11)
    g.cmd('item replace entity AshenTheFox hotbar.0 with minecraft:mace[custom_name="Myth"]'); g.cmd('item replace entity AshenTheFox hotbar.1 with minecraft:diamond_sword')
    g.cmd('item replace entity AshenTheFox hotbar.6 with minecraft:firework_rocket[fireworks={flight_duration:1}] 64'); g.cmd('item replace entity AshenTheFox weapon.offhand with minecraft:totem_of_undying')
    g.cmd('tp AshenTheFox -482 89 -30 180 0'); g.cmd('tp SableKnight -485 89 -33 -45 0'); g.cmd('vexbot path stop SableKnight'); g.cmd('vexbot follow SableKnight AshenTheFox')
    g.cmd('scoreboard players set #ph myth 5'); g.cmd('function myth:s11/won'); g.step(300)        # the leave messages fade
    g.cmd('scoreboard players set #t myth 8999'); g.cmd('scoreboard players set #ph myth 1')
    g.cmd('loot spawn -481.5 92.2 -50.5 loot myth:wings'); g.step(3,slot=1)
    g.rec('11e'); g.listen(lambda: g.voices[-1][2].startswith('His elytra') and g.t>g.talkend-30,600,default='SableKnight')
    g.go(-482,89,-44,sprint=True); e=next((q for q in g.items(60) if q[1]=='item:elytra'),None); print('   elytra',e)
    if e: g.go(*e[3:6],stop=.9,look=lambda:e[3:6]); g.take(3,rad=6)
    ep5.wing(g); g.listen(lambda: g.sc('st')==12,240,default='SableKnight',me=.9,cine=.4); g.cut()
    print('THRONE',[v[2] for v in g.voices][-4:],flush=True)
def flight():
    g.put(rec=''); g.step(3); g.fast(); g.cmd('clear AshenTheFox'); g.cmd('time set 13200'); g.cmd('tp AshenTheFox -482 89 -8')
    for s,p in(('head','helmet'),('legs','leggings'),('feet','boots')): g.cmd(f'item replace entity AshenTheFox armor.{s} with minecraft:diamond_{p}')
    g.cmd('item replace entity AshenTheFox armor.chest with minecraft:elytra'); g.cmd('item replace entity AshenTheFox hotbar.6 with minecraft:firework_rocket[fireworks={flight_duration:1}] 64')
    g.cmd('item replace entity AshenTheFox hotbar.0 with minecraft:mace[custom_name="Myth"]'); g.cmd('item replace entity AshenTheFox hotbar.1 with minecraft:diamond_sword'); g.cmd('item replace entity AshenTheFox weapon.offhand with minecraft:totem_of_undying'); g.step(40,slot=1)
    g.rec('12a'); print('FLIGHT landed',ep5.flyto(g,(-647.5,156,66.5)),g.p,flush=True); g.cut()
for name in sys.argv[1:]:
    print('==',name,time.strftime('%T'),flush=True); {'house':house,'throne':throne,'flight':flight}[name]()
print('SHOTS DONE',flush=True)
