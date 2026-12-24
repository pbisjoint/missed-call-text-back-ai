# real visible armour, 20 HP for everyone, no hidden buffs, Nobody keeps fighting
import re,glob,os,sys
def ench(p,feet=False):
    e=[f'"minecraft:protection":{p}'] if p else []
    e+=['"minecraft:unbreaking":3']
    if feet: e.append('"minecraft:feather_falling":4')
    return ','.join(e)
def armor(mat,trim=None,prot=0,who='@s'):
    out=[]
    for slot,piece in (('head','helmet'),('chest','chestplate'),('legs','leggings'),('feet','boots')):
        c=[f'enchantments={{{ench(prot,slot=="feet")}}}']
        if trim: c.append(f'trim={{material:"minecraft:{trim[0]}",pattern:"minecraft:{trim[1]}"}}')
        out.append(f'item replace entity {who} armor.{slot} with minecraft:{mat}_{piece}[{",".join(c)}]')
    return out
GUARD=armor('iron',('redstone','sentry'))
ELITE=armor('diamond',('gold','silence'),1)
NOBODY=armor('netherite',('quartz','silence'),4)
SETS={'guard':GUARD,'guard_myth':GUARD,'guard_show':GUARD,'patrol_a':GUARD,'patrol_b':GUARD,'patrol_c':GUARD,'castle':GUARD,'castle_myth':GUARD,
      'guard_elite':ELITE,'castle_elite':ELITE,'nobody':NOBODY,'nobody_fight':NOBODY,'nobody_final':NOBODY,
      'sable':armor('netherite',('amethyst','sentry'),3),'varro':armor('netherite',('gold','silence'),4),
      'pip':armor('diamond',('lapis','wild'),2)}
def patch(root):
    F=root+'/data/myth/function/'
    for f in glob.glob(F+'gear/*.mcfunction'):
        n=os.path.basename(f)[:-11]; L=open(f).read().splitlines(); mat=None
        if n.startswith('rebel_'):
            m=re.search(r'armor\.chest with (?:minecraft:)?(\w+)_chestplate',open(f).read()); mat=m and m[1]
        L=[l for l in L if not re.search(r'attribute @s (?:minecraft:)?(armor|armor_toughness|max_health|knockback_resistance) base',l)]
        keep=SETS.get(n) or (armor(mat) if mat else None)
        if keep: L=[l for l in L if not re.search(r'item replace entity @s armor\.',l)]
        i=next((k for k,l in enumerate(L) if l.startswith('item replace') or l.startswith('effect give')),len(L))
        base=['attribute @s minecraft:armor base set 0','attribute @s minecraft:armor_toughness base set 0','attribute @s minecraft:max_health base set 20','attribute @s minecraft:knockback_resistance base set 0']
        L[i:i]=base+(keep or [])
        if n in('nobody_fight','nobody_final'):
            mace=next(l for l in L if 'hotbar.0 with minecraft:mace' in l)
            L=[l for l in L if not re.search(r'hotbar\.\d with|weapon\.offhand',l)]
            L+=['item replace entity @s hotbar.0 with minecraft:netherite_sword[enchantments={"minecraft:sharpness":4,"minecraft:unbreaking":3}]',
                mace.replace('hotbar.0','hotbar.1'),'item replace entity @s hotbar.2 with minecraft:wind_charge 64','item replace entity @s hotbar.3 with minecraft:golden_apple 3',
                'item replace entity @s weapon.offhand with minecraft:totem_of_undying']
        open(f,'w').write('\n'.join(L)+'\n')
    def edit(rel,fn):
        p=F+rel+'.mcfunction'; s=open(p).read(); t=fn(s); assert t!=s,(p,'unchanged'); open(p,'w').write(t)
    drop=lambda pat: (lambda s: re.sub(r'(?m)^.*%s.*\n'%pat,'',s))
    for r in ('s5/t1613','s5/t1636'): edit(r,drop(r'effect give Nobody (?:minecraft:)?(?:resistance|regeneration)'))
    for r in ('s6/t430','s6/t440','s6/t459'): edit(r,lambda s: re.sub(r'effect give notpip (?:minecraft:)?resistance.*','item replace entity notpip weapon.offhand with minecraft:totem_of_undying',s))
    edit('s11/t5000',lambda s: re.sub(r'effect give SableKnight (?:minecraft:)?resistance.*','item replace entity SableKnight weapon.offhand with minecraft:totem_of_undying',s))
    # visible totems instead of invisible immunity, only where the story needs someone to stay alive
    def keep_totem(st,who): return f'execute if score #st myth matches {st} as @a[name={who}] unless items entity @s weapon.offhand minecraft:totem_of_undying run item replace entity @s weapon.offhand with minecraft:totem_of_undying\n'
    edit('tick',lambda s: s.replace('execute if score #st myth matches 1 run return',keep_totem(5,'Nobody')+keep_totem(6,'notpip')+keep_totem(11,'SableKnight')+'execute if score #st myth matches 1 run return',1))
    mace=next(l for l in open(F+'gear/nobody_fight.mcfunction') if 'with minecraft:mace' in l).split(' with ',1)[1].strip()
    SW='item replace entity Nobody weapon.mainhand with minecraft:netherite_sword[enchantments={"minecraft:sharpness":4,"minecraft:unbreaking":3}]'
    edit('boss/leap',lambda s: s.rstrip('\n')+f'\nitem replace entity Nobody weapon.mainhand with {mace}\n')
    edit('boss/hit',lambda s: s.replace('scoreboard players set #b myth -25',f'{SW}\nvexbot attack @a Nobody\nscoreboard players set #b myth -20'))
    edit('boss/miss',lambda s: re.sub(r'(?m)^effect give Nobody (?:minecraft:)?slowness.*\n','',s).replace('scoreboard players set #b myth -42',f'{SW}\nvexbot attack @a Nobody\nscoreboard players set #b myth -28'))
    edit('s5/mercy',lambda s: re.sub(r'(?m)^vexbot attack stop Nobody\n','',s).replace('#b myth -130','#b myth -40'))
    edit('setup',lambda s: s.replace('execute unless score #start once matches 1 run item replace entity @s armor.chest','execute unless score #start once matches 1 run item replace entity @s armor.head with minecraft:iron_helmet[enchantments={"minecraft:protection":2,"minecraft:unbreaking":2},trim={material:"minecraft:resin",pattern:"minecraft:coast"}]\nexecute unless score #start once matches 1 run item replace entity @s armor.chest',1))
    import json
    def loot(f,items):
        p=root+'/data/myth/loot_table/'+f+'.json'; d=json.load(open(p)); d['pools']=[{"rolls":1,"entries":[{"type":"minecraft:item","name":'minecraft:'+n,"functions":[{"function":"minecraft:set_components","components":c}]}]} for n,c in items]; json.dump(d,open(p,'w'),indent=1)
    T={"minecraft:trim":{"material":"minecraft:resin","pattern":"minecraft:coast"}}
    A=lambda **x: dict(T,**{"minecraft:enchantments":{"minecraft:protection":3,"minecraft:unbreaking":3,**x}})
    loot('pip',[('diamond_helmet',A()),('diamond_chestplate',A()),('diamond_leggings',A()),('diamond_boots',A(**{"minecraft:feather_falling":4})),('diamond_sword',{"minecraft:enchantments":{"minecraft:sharpness":4,"minecraft:unbreaking":3,"minecraft:sweeping_edge":2}})])
    p=root+'/data/myth/loot_table/sable.json'; s=open(p).read().replace('netherite_chestplate','diamond_chestplate'); open(p,'w').write(s)
for r in sys.argv[1:]: patch(r); print('patched',r)
