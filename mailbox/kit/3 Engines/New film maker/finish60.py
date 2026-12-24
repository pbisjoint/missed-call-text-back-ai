"""finish60.py <frames> <half frames> <out.mp4>: like finish.py, but fast moments use truly rendered in-between pictures (h_NNNN = between f_NNNN and f_NNNN+1)"""
import sys, re
fr, hf, out = sys.argv[1:4]; s = open('/home/claude/film/finish.py').read()
s = s.replace('src, out = sys.argv[1], sys.argv[2]; step = int(sys.argv[3]) if len(sys.argv) > 3 else 1', f'src, out, HF = {fr!r}, {out!r}, {hf!r}; step = 1')
s = s.replace('''L.append(f"file '{c}'\\n")''', '''fix(c, ids); L.append(f"file '{c}'\\n")''')
s = s.replace('import math\n', '''import math, cv2, numpy as np
def fix(c, ids):
    cap = cv2.VideoCapture(c); a = []
    while True:
        ok, im = cap.read()
        if not ok: break
        a.append(im)
    n = 0
    for k, i in enumerate(ids):
        a[2 * k] = cv2.imread(f"{src}/f_{i + 1:04d}.png"); h = f"{HF}/h_{i + 1:04d}.png"
        if k + 1 < len(ids) and os.path.exists(h): a[2 * k + 1] = cv2.imread(h); n += 1
    h, w = a[0].shape[:2]; q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "60", "-i", "-", "-c:v", "libx264", "-crf", "6", "-preset", "ultrafast", "-pix_fmt", "yuv444p", c], stdin=subprocess.PIPE)
    for im in a: q.stdin.write(im.tobytes())
    q.stdin.close(); q.wait(); print("real in-betweens", n, "of", len(ids))
''')
exec(compile(s, 'finish60', 'exec'))
