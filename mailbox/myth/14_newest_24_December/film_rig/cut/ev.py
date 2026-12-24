import sys,json,os
sys.path.insert(0,'.')
from eng import *
for c in sys.argv[1:]:
    q=C=clip(c); L=sorted([(f,'%s: %s'%(w[:6],t[:60])) for f,w,t,i in q.say]+[(f,'## '+m) for m,f in q.marks.items()]); print(f'[{c}] {q.N}f {q.N/30:.0f}s | '+' | '.join(f'{f} {t}' for f,t in L))
    hp=[(f,o['hp']) for f,o in sorted(q.tick.items())]; low=[f'{f}:{h:.0f}' for (f0,h0),(f,h) in zip(hp,hp[1:]) if h<h0-5]; print('   big hits taken',low[:14]); print('   mace hits',[f for f,k,_ in q.snd if 'mace.smash' in k][:40],'totem',[f for f,k,_ in q.snd if 'totem' in k])
