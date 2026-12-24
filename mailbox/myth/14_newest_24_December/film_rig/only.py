# film only the clips named in $WANT; everything else is played through without recording
import os
from act import Ashen
WANT=set(os.environ.get('WANT','').split())
_rec,_cut=Ashen.rec,Ashen.cut
def rec(s,name):
    if name in WANT: return _rec(s,name)
    s.name=name; s.log=None; s.fast(True)
def cut(s):
    if s.name in WANT: return _cut(s)
    s.name=None
Ashen.rec,Ashen.cut=rec,cut
