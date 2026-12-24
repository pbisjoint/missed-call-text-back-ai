import json,collections,math,sys
for n in sys.argv[1:]:
    c=collections.Counter(); N=0; dmg=[]
    for l in open(f'raw/{n}.jsonl'):
        j=json.loads(l)
        if 'p' not in j: continue
        N+=1
        for q in j.get('snd') or []:
            s=q.split(' ')
            if ('player.attack' in s[1] or 'mace' in s[1]) and len(s)>=5 and math.dist([float(v) for v in s[2:5]],j['p'])<5: c[s[1].split('.')[-1]]+=1
    print(n,round(N/30,1),'s',dict(c))
