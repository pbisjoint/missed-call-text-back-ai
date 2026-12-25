"""Grub's wall: the counter of the long video as a real thing in the world. Every fight he wins, one more of our swords hangs on it.
  RUN.py minecraft film grub_wall.py        films raw/wall0 ... raw/wall3 (1.5 s each, camera pushes in) and raw/back (he comes back, the last picture)
wall(g, n) puts n swords up. Call it before each fight, then the wall behind the fight tells the score without a word"""
from ep5 import *
from armor import armor
X,Y,Z=-625,69,52      # lower left corner, the wall looks south (+z)
def wall(g,n,name='GRUB',me=0,item='iron_sword'):      # item: the sword you really lost with
    g.cmd(f'fill {X} {Y} {Z} {X+6} {Y+4} {Z} minecraft:dark_oak_planks'); g.cmd(f'fill {X} {Y+4} {Z} {X+6} {Y+4} {Z} minecraft:stripped_dark_oak_log[axis=x]')
    g.cmd(f'fill {X-1} {Y} {Z} {X-1} {Y+4} {Z} minecraft:stripped_dark_oak_log'); g.cmd(f'fill {X+7} {Y} {Z} {X+7} {Y+4} {Z} minecraft:stripped_dark_oak_log')
    g.cmd('kill @e[type=item_frame,tag=wall]')
    for i in range(6):
        it=',Item:{id:"minecraft:%s",count:1}'%item if i<n else ''
        q=(X+(1,3,5)[i%3],Y+(3 if i<3 else 1),Z+1); g.cmd('summon item_frame %d %d %d {block_pos:[I;%d,%d,%d],Facing:3b,Tags:["wall"],Fixed:1b,ItemRotation:7b%s}'%(*q,*q,it))
    g.cmd(f'setblock {X+3} {Y+2} {Z+1} minecraft:dark_oak_wall_sign[facing=south]{{front_text:{{color:"white",has_glowing_text:1b,messages:["","{name} {n}","ME {me}",""]}}}}')
    g.cmd(f'setblock {X-1} {Y+1} {Z+1} minecraft:lantern'); g.cmd(f'setblock {X+7} {Y+1} {Z+1} minecraft:lantern'); g.step(4)
def won():
    """1 if he really won the armor fight (lesson.py armor): then the sign says one point more for ME, like in the other scenes"""
    try: return int(__import__('json').load(open('raw/armor.json'))['won'])
    except (OSError,ValueError,KeyError): return 0
if __name__=='__main__':
    g=Ashen(7); g.fast(); g.cmd('weather clear'); g.cmd('gamerule spawn_mobs false')
    if g.sc('st')!=8: g.cmd('execute as AshenTheFox run trigger director set 108'); g.until(lambda: g.sc('st')==8,80); g.step(60)
    belt(g); armor(g,prot=1); g.cmd('tp @a[name=!AshenTheFox] -482 68 100')
    g.cmd(f'fill {X-1} {Y} {Z+1} {X+7} {Y+4} {Z+7} minecraft:air'); g.cmd(f'tp AshenTheFox {X+3.5} {Y} {Z+7} 180 0'); g.step(20)
    g.cmd('item replace entity AshenTheFox hotbar.0 with minecraft:iron_sword'); g.cmd('clear AshenTheFox minecraft:mace'); g.cmd('effect give AshenTheFox minecraft:saturation 1 10 true')
    g.cmd('time set 3000')
    for n in range(4):
        wall(g,n); g.cmd(f'tp AshenTheFox {X+3.5} {Y} {Z+6.5} 180 0'); g.step(20,at=[X+3.5,Y+2.2,Z],om=20,keys=''); g.rec(f'wall{n}'); g.step(30,keys='up sneak'); g.cut(); g.step(2,keys='')
    # the last picture. We have won and look at the wall. The game itself writes that he is back. We turn round
    g.cmd('time set 3000'); g.cmd('vexbot kill GrubTheGrub'); wall(g,0,me=1+won()); g.cmd(f'tp AshenTheFox {X+3.5} {Y} {Z+4.5} 180 0'); g.step(220,at=[X+3.5,Y+2.2,Z],om=20,keys='')      # 11 s, so that old chat lines are gone
    g.rec('back'); g.step(26); g.cmd(f'vexbot spawn GrubTheGrub {X+3.5} {Y} {Z+7.2}'); g.until(lambda: bool(g.ents(['GrubTheGrub'])),100)
    for c in ('execute as GrubTheGrub run function myth:gear/castle','vexbot attack stop GrubTheGrub','vexbot path stop GrubTheGrub',f'tp GrubTheGrub {X+3.5} {Y} {Z+7.2} 180 0'): g.cmd(c)
    g.cmd('tellraw @a {"text":"GrubTheGrub joined the game","color":"yellow"}')      # the game's own words. The bot mod does not always print them
    g.step(24); g.watch('GrubTheGrub',1.5,om=7); g.step(34); g.cut(); g.cmd('vexbot kill GrubTheGrub')
