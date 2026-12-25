"""Staple Short V5: pictures + real in-between pictures + captions + sound = the finished file.
  python staple_finish.py <folder with f_*.png and h_*.png and geo_base_0/geometry.json> <voice folder: words.json timings.json> <sound.wav> <out.mp4>
Same chain and look as finish60_reconstructed_v3.py (ChatGPT). New: the cuts lie at 0 1.70 2.30 3.30 4.50 5.53 8.80 9.60 10.20 12.20 13.43 s, any number of real in-between pictures, a 720p copy under 10 MB.
V6: from the cut at 5.53 to the cut at 8.80 s the words stand above his eyes (CAP_Y_AT), and no card lives on behind the cuts at 8.80 and 13.43 s. In V5 they covered the plate and its grooves while the voice said "look at the little metal plate"."""
from pathlib import Path
import sys,os,subprocess as sp,tempfile,shutil,json,cv2
HERE=Path(__file__).resolve().parent/'Channel Kit/3 Engines/New film maker';END=13.5;N=405
FIRST=[0,51,69,99,135,166,264,288,306,366,403,N]
src,vo,mix,out=map(Path,sys.argv[1:5]);run=lambda *a,**k:sp.run(list(map(str,a)),check=True,**k)
miss=[i+1 for i in range(N) if not (src/f'f_{i+1:04d}.png').is_file()];assert not miss,('missing pictures',miss[:20])
geo={}
for g in sorted(src.glob('geo_base_*/geometry.json')):
    for r in json.loads(g.read_text()):geo[int(r['frame_i'])]=r
gap=[i for i in range(N) if i not in geo];assert not gap,('no geometry for',gap[:20])
def boxes(r):
    a={'hero':r['face']} if r['face_visible'] else {}
    for q in r.get('crowd_face_rectangles',[]):a[q['id']]=q['box']
    return a
F=[]
for j in range(2*N):                                       # 60 a second: an in-between picture gets the box around both neighbours
    i=j//2;a=boxes(geo[i])
    if j%2 and i+1<N and i+1 not in FIRST:
        for k,v in boxes(geo[i+1]).items():x=a.get(k,v);a[k]=[min(x[0],v[0]),min(x[1],v[1]),max(x[2],v[2]),max(x[3],v[3])]
    F.append(list(a.values()))
tmp=Path(tempfile.mkdtemp(prefix='staple_'));(tmp/'faces.json').write_text(json.dumps({'fps':60,'faces':F}))
try:
    L=[];used=0
    for k,(a,b) in enumerate(zip(FIRST,FIRST[1:])):
        n=b-a;c=tmp/f'c{k}.mkv'
        run('ffmpeg','-y','-loglevel','error','-framerate',30,'-start_number',a+1,'-i',src/'f_%04d.png','-frames:v',2*n,'-vf',f'trim=end_frame={n},'+('tpad=stop_mode=clone:stop=3,' if n<3 else '')+'minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=8','-c:v','libx264','-crf',6,'-preset','ultrafast','-pix_fmt','yuv444p',c)
        cap=cv2.VideoCapture(str(c));V=[]
        while True:
            ok,im=cap.read()
            if not ok:break
            V.append(im)
        cap.release();assert len(V)==2*n,(k,len(V),2*n);h,w=V[0].shape[:2]
        for q in range(n):
            i=a+q;V[2*q]=cv2.imread(str(src/f'f_{i+1:04d}.png'));hf=src/f'h_{i+1:04d}.png'
            if q+1==n:V[2*q+1]=V[2*q]                      # never blend over a cut
            elif hf.is_file():V[2*q+1]=cv2.imread(str(hf));used+=1
        d=tmp/f'r{k}.mkv';p=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','60','-i','-','-c:v','libx264','-crf','6','-preset','ultrafast','-pix_fmt','yuv444p',str(d)],stdin=sp.PIPE)
        for im in V:p.stdin.write(im.tobytes())
        p.stdin.close();assert p.wait()==0;L.append(f"file '{d}'\n")
    (tmp/'l.txt').write_text(''.join(L));caps=tmp/'caps'
    run(sys.executable,HERE/'captions.py',vo,caps,1080,1920,END,env=dict(os.environ,CAPFPS='60',CAP_Y='.70',CAP_Y_AT='5.53-8.80=0.215',CAP_FACES=str(tmp/'faces.json')))
    from PIL import Image
    for a,b in ((8.80,9.07),(13.43,END)):                  # "LINE UP" and "VISITING" must not stand over the next picture
        for q in range(round(a*60),round(b*60)):Image.new('RGBA',(1080,1920)).save(caps/f'cap_{q+1:04d}.png')
    run('ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',tmp/'l.txt','-framerate',60,'-i',caps/'cap_%04d.png','-i',mix,'-filter_complex',"[0:v]scale=1080:1920:flags=lanczos,eq=contrast=1.05:saturation=1.10,unsharp=5:5:0.45:5:5:0,split[a][b];[b]curves=all='0/0 0.78/0 1/1',scale=270:480,gblur=sigma=9,scale=1080:1920[h];[a]format=gbrp[a1];[h]format=gbrp[h1];[a1][h1]blend=all_mode=screen:all_opacity=0.35,format=yuv420p[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]",'-map','[o]','-map','2:a','-t',END,'-r',60,'-c:v','libx264','-crf',17,'-preset','medium','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',out)
    small=out.with_name(out.stem+' 720p.mp4');run('ffmpeg','-y','-loglevel','error','-i',out,'-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-crf',20,'-maxrate','5200k','-bufsize','9000k','-preset','slow','-c:a','copy','-movflags','+faststart',small)
    print('FINISHED',out,round(out.stat().st_size/1e6,1),'MB, small copy',round(small.stat().st_size/1e6,1),'MB, real in-between pictures',used)
finally:shutil.rmtree(tmp)
