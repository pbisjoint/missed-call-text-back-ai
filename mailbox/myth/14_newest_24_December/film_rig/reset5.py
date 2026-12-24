from act import *
g=Ashen(); g.fast()
g.cmd('reload'); g.step(20)
g.cmd('data remove block -605 68 39 Items'); g.cmd('scoreboard players reset #hut once')
for i in ['totem_of_undying','potion','splash_potion','golden_apple','arrow','ender_pearl','cooked_beef','lapis_lazuli','experience_bottle','enchanted_book','iron_ingot','diamond']: g.cmd(f'clear AshenTheFox minecraft:{i}')
g.cmd('give AshenTheFox minecraft:golden_apple 5'); g.cmd('give AshenTheFox minecraft:cooked_beef 16')
g.cmd('execute as AshenTheFox run trigger director set 105'); g.until(lambda: g.sc('st')==5,120); g.step(100)
print('st',g.sc('st'),'ph',g.sc('ph'),'pos',[round(x) for x in g.p],sorted((i[0],i[1]) for i in g.me['inv']))
