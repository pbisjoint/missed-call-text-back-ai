"""Renders the staple film, resumable, any part of it. python staple_render.py <source.py> <out folder> W H SPP base|half <threads> <part> <parts> [ids file]
base picture i = f_%04d (i+1), half picture i = h_%04d at (i-.5)/30. Finished pictures are skipped, a picture appears only when it is complete."""
import sys,os,time,json
from pathlib import Path
src,out,W,H,spp,kind,thr,part,parts=sys.argv[1:10];ids=open(sys.argv[10]).read().split() if len(sys.argv)>10 else None
thr,part,parts=int(thr),int(part),int(parts);src=Path(src).resolve();text=src.read_text(encoding='utf-8');cut=text.index('# Explicit bounded durable batches')
D=Path(out).resolve();G=D/f'geo_{kind}_{part}';G.mkdir(parents=True,exist_ok=True)
sys.argv=[str(src),'x',str(G),W,H,spp];ns={'__file__':str(src),'__name__':'film'}
exec(compile(text[:cut].replace("s.render.threads=8",f"s.render.threads={thr}"),str(src),'exec'),ns)
import bpy
ns['mask_for']=lambda *a,**k:None
frame=ns['frame'];s=ns['s'];CUT={69,108,141,166,264,288,306,348,403}
R=[*range(1,13),*range(57,69),*range(112,140),*range(207,225),*range(290,306),*range(307,343),*range(349,364),*range(371,375),*range(391,397)]
todo=[float(x) for x in ids] if ids else (list(range(405)) if kind=='base' else R);assert kind=='base' or len(R)==147
import builtins;P=builtins.print;ns['print']=lambda *a,**k:None if a and a[0]=='GEOMETRY' else P(*a,**k)
todo=todo[part::parts];t0=time.time();n=0
for i in todo:
    i=int(i) if float(i).is_integer() else i
    fn=D/(f'f_{i+1:04d}.png' if kind=='base' else f'h_{i:04d}.png')
    if fn.exists():continue
    frame(i if kind=='base' else i-.5);tmp=D/f'tmp_{kind}_{part}.png';s.render.filepath=str(tmp);bpy.ops.render.render(write_still=True);os.replace(tmp,fn);n+=1
    P(kind,i,round((time.time()-t0)/n,2),'s each',flush=True)
P('DONE',kind,part,n,flush=True)
