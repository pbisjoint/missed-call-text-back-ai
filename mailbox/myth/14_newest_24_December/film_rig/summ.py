import json,sys,collections
def load(p):
    say=[];marks=[];snd=[];hp=[];last=0;prev=None
    for l in open(p):
        o=json.loads(l)
        if 'say' in o: say.append((o['f'],o['id'],o['say'][1][:14]))
        elif 'mark' in o: marks.append((o['mark'],o['f']))
        else:
            last=o['f']
            if prev is not None and o['hp']<prev-1.4: hp.append((o['f'],round(prev-o['hp'])))
            prev=o['hp']
            for q in o.get('snd') or []:
                f,k,*_=q.split(' ')
                if any(x in k for x in('smash','totem','pearl','teleport')): snd.append((int(f),k.split('.')[-1][:12]))
    return last,say,marks,snd,hp
def show(n,d):
    try: last,say,marks,snd,hp=load(f'{d}{n}.jsonl')
    except FileNotFoundError: print(n,d,'missing'); return
    print(f'  [{d[4:-1] or "new"}] {last}f  say',' '.join(f'{f}:{i}' for f,i,t in say)[:600])
    if marks: print('     marks',marks[:14])
    if snd: print('     snd',snd[:30])
    if hp: print('     hpdrop',hp[:30])
for n in sys.argv[1:]:
    print('==',n); show(n,'raw/r4/'); show(n,'raw/')
