import sys,time,subprocess; sys.path.insert(0,'/home/claude/film'); sys.path.insert(0,'/home/claude/film/wp')
from drv import Game
from poses import *
from watcher import watch,gone
g=Game(30); g.put(virt=True,fps=30,noswap=True,hum=False,shake=0,look=None,keys='',cam=None,hud=False)
def setup(p,r,T):
    gone(g); g.cmd(f'time set {T}'); g.cmd('weather clear'); g.cmd(f'tp AshenTheFox {p[0]} {p[1]} {p[2]} {((r[0]+180)%360)-180} {r[1]}')
    g.put(norender=False); g.step(70)
def shot(name):
    g.put(rec=f'/home/claude/film/wp/{name}'); g.step(4); g.put(rec=''); g.step(1)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/claude/film/wp/{name}.mkv','-vf','select=eq(n\\,2)','-frames:v','1',f'/home/claude/film/wp/{name}.png'])
