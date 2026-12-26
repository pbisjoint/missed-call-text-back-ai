# JUNO_V10.py -> JUNO_V10_1.py: Shorts need 6 GiB free instead of 20 (V8's fix, lost in V9/V10). RUN.py is not edited.
import sys
s=open(sys.argv[1],encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a));s=s.replace(a,b)
sub("GIB=1<<30\n","""GIB=1<<30
SHORT_MIN=6*GIB
def disk_only(rr,free):
    miss=[x for x in (rr.stdout or '').splitlines() if x.startswith('MISSING ')]
    return bool(miss) and free>=SHORT_MIN and all(x.startswith('MISSING 20 GiB free where the work goes') for x in miss)
""")
sub("""    reasons=[s.strip() for s in (rr.stdout or '').splitlines() if s.startswith('MISSING ')]
    if rr.returncode or 'READINESS PREFLIGHT: PASS' not in (rr.stdout or ''):""","""    reasons=[s.strip() for s in (rr.stdout or '').splitlines() if s.startswith('MISSING ')]
    waived=lane in ('ashen','shoebilly') and disk_only(rr,free)
    if waived:reasons=[]
    if not waived and (rr.returncode or 'READINESS PREFLIGHT: PASS' not in (rr.stdout or '')):""")
sub("""        if free<20*GIB:reasons.append('Need %.2f GiB more on the work drive to meet 20 GiB.'%((20*GIB-free)/GIB))""",
"""        if free<SHORT_MIN:reasons.append('Need %.2f GiB more on the work drive to meet 6 GiB.'%((SHORT_MIN-free)/GIB))""")
sub("""free<20*GIB and item['ready']:reasons.append('Work drive fell below 20 GiB. Recheck setup.')""",
"""free<SHORT_MIN and item['ready']:reasons.append('Work drive fell below 6 GiB. Recheck setup.')""")
sub("need=(20 if lane in ('ashen','shoebilly') else 2)*1024**3;","need=SHORT_MIN if lane in ('ashen','shoebilly') else 2*GIB;")
sub("need=20*GIB+max(10*GIB,footprint)","need=SHORT_MIN+max(10*GIB,footprint)")
sub("below 20 GiB. Need %.2f","below 6 GiB. Need %.2f")
sub("""    c(free>=20*GIB,'%.2f GiB free on the work drive. Shorts require 20 GiB.'%(free/GIB))""",
"""    c(free>=SHORT_MIN,'%.2f GiB free on the work drive. Shorts require 6 GiB.'%(free/GIB))""")
def gated(lane,interp):
    return "r=run_owner(['readiness',%s],env,interp=%s,check=False);item=assess(%s,r,{},shutil.disk_usage(ROOT).free);require(item['ready'],'Readiness failed: '+' | '.join(item['reasons']))"%(lane,interp,lane)
sub("run_owner(list(a),env,interp=EDIT if a[1]=='edit' else RENDER,check=True);return",gated('a[1]',"EDIT if a[1]=='edit' else RENDER")+";return")
sub("run_owner(['readiness',lane],env,interp=EDIT if lane=='edit' else RENDER)\n",gated('lane',"EDIT if lane=='edit' else RENDER")+"\n")
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(s)
