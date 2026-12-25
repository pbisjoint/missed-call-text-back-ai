# someone invisible in netherite with amethyst flow trim. Only the armour shows.
def watch(g,x,y,z,up=0):
    a=lambda p:f'{{id:"minecraft:netherite_{p}",count:1,components:{{"minecraft:trim":{{material:"minecraft:amethyst",pattern:"minecraft:flow"}},"minecraft:enchantment_glint_override":false}}}}'
    pose=f',Pose:{{Head:[{-up}f,0f,0f]}}' if up else ''
    return g.cmd(f'summon minecraft:armor_stand {x} {y} {z} {{Tags:["watcher"],Invisible:1b,NoGravity:1b,Invulnerable:1b,NoBasePlate:1b,equipment:{{head:{a("helmet")},chest:{a("chestplate")},legs:{a("leggings")},feet:{a("boots")}}}{pose}}}')
def gone(g): return g.cmd('kill @e[type=minecraft:armor_stand,tag=watcher]')
