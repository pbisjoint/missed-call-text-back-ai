import json,sys
def load(base,n):
    say=[];smash=[];drop=[];marks=[];N=0;hp=None
    for l in open(f'../raw/{base}{n}.jsonl'):
        o=json.loads(l)
        if 'say' in o: say.append((o['f'],o['say'][0],o['id']))
        elif 'mark' in o: marks.append((o['f'],o['mark']))
        else:
            N=o['f']
            for q in o.get('snd') or []:
                f,k=q.split(' ')[:2]
                if 'smash' in k and (not smash or int(f)-smash[-1]>5): smash.append(int(f))
            h=o.get('hp')
            if hp is not None and h is not None and h<hp-1.5: drop.append(o['f'])
            hp=h
    return N,say,smash,drop,marks
for n in sys.argv[1:]:
    for base in('r4/',''):
        try: N,say,sm,dr,mk=load(base,n)
        except FileNotFoundError: continue
        print(f"{'old' if base else 'NEW'} {n} N={N} say={[(f,w[:3],i[-6:]) for f,w,i in say]}")
        print(f"      smash={sm} hpdrop={dr[:30]} marks={mk[:40]}")
