import json,sys,os
for n in sys.argv[1:]:
    for f in [f'raw/{n}.jsonl',f'raw/old/v2/{n}.jsonl']:
        if not os.path.exists(f): continue
        L=[json.loads(l) for l in open(f)]
        out=[]
        for i,r in enumerate(L):
            s=r.get('say')
            if s: out.append(f"{i} {s[0] if isinstance(s,list) else ''}:{s[1] if isinstance(s,list) and len(s)>1 else s}")
        print('##',f,len(L),'minhp',min(r.get('hp',20) for r in L)); print('  | '.join(out))
