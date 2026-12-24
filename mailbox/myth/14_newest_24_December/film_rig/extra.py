import sys
sys.path.insert(0,'/home/claude/film')
from clipinfo import load
import glob,os,json
out={}
for p in sorted(glob.glob('raw/old/v2/*.jsonl')):
    n=os.path.basename(p)[:-6]
    if n in('10a','tr1') or not os.path.exists(f'raw/{n}.jsonl'): continue
    o=load(p)[0]; s=load(f'raw/{n}.jsonl')[0]
    new={t:f for f,w,t,i in s}
    for f,w,t,i in o:
        if t in new: continue
        prev=[(of,oi) for of,_,oi,_ in o if of<f and oi in new]
        if prev: of,oi=prev[-1]; nf=new[oi]+f-of
        else: nf=f
        out.setdefault(n,[]).append((nf,w,t,i))
        print(n,'old',f,'-> new',nf,w,i,t[:40])
json.dump(out,open('cut/extra.json','w'))
