import json,math,sys
for n in sys.argv[1:]:
    print('=====',n); last=None; fight=None
    rows=[json.loads(l) for l in open(f'raw/{n}.jsonl')]
    N=max(r['f'] for r in rows if 'p' in r)
    for r in rows:
        if 'say' in r: print(f"  {r['f']:5d} say {r['say'][0]}: {r['say'][1][:50]}")
        elif 'mark' in r: print(f"  {r['f']:5d} mark {r['mark']}")
        else:
            k=(r['sc'].get('st'),r['sc'].get('fight'),r['sc'].get('k'),r.get('scr'))
            if k!=last: print(f"  {r['f']:5d} st={k[0]} fight={k[1]} k={k[2]} scr={k[3]}"); last=k
    print('  end',N)
