def armor(g,mat='diamond',prot=3,skip=()):
    "the same trimmed set the good takes wear, undamaged"
    pr=f',"minecraft:protection":{prot}' if prot else ''      # level 0 does not exist: the game refused the command and he stood there naked
    for slot,p in (('head','helmet'),('chest','chestplate'),('legs','leggings'),('feet','boots')):
        if slot in skip: continue
        ff=',"minecraft:feather_falling":4' if p=='boots' else ''
        r=g.cmd(f'item replace entity AshenTheFox armor.{slot} with minecraft:{mat}_{p}[enchantments={{"minecraft:unbreaking":3{pr}{ff}}},trim={{pattern:"minecraft:coast",material:"minecraft:resin"}}]')
        if 'Replaced' not in r: raise RuntimeError('no armor: '+r)
    g.step(3)
def myth(g,charges=True):
    "Ashen keeps Myth: exactly one, in the first slot"
    g.cmd('clear AshenTheFox minecraft:mace'); g.cmd('loot replace entity AshenTheFox hotbar.0 loot myth:myth')
    if charges:
        g.cmd('item replace entity AshenTheFox hotbar.2 with minecraft:wind_charge 48'); g.cmd('item replace entity AshenTheFox hotbar.3 with minecraft:ender_pearl 16')
    g.step(3)
