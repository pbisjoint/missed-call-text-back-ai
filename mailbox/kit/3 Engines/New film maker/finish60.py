"""finish60.py <frames folder> <half frames folder> <voice folder> <mix.wav> <cuts, seconds with commas> <seconds> <out.mp4>
Like finish.py, but where a really rendered in-between picture exists (h_0007.png between f_0007 and f_0008, film_half.py makes them) it is used instead of a smoothed one."""
import sys, os, subprocess
if len(sys.argv) != 8: sys.exit(__doc__)
a = sys.argv[1:]; sys.exit(subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "finish.py"), a[0], *a[2:]], env=dict(os.environ, HALF=a[1])).returncode)
