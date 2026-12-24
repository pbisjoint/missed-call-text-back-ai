"""Staple Short, sound of V5 = the G48 mix, word for word and cue for cue, plus two recorded sounds: he slides out (11.56-12.00 s) and pops free (12.00 s, in the silence of the 't' of 'out'). The leg curls with the spring at 3.58 instead of 4.00 s, on 'curl in'. In the hook the feet give way on 'bend' (small creak, 1.15 s) and snap out on 'outward' (1.80 s). The tick of the blinking spectator goes from 12.40 to 12.78 s, into the pause before 'just visiting'.
The last two words are a new take of the same narrator (Chatterbox, seed 7, the usual settings): in the old one two listening models heard 'just listening' instead of 'just visiting'.
  python staple_sound.py <folder with A_trim_V5.wav press.mp3 spring.mp3 paper.mp3 tick.mp3 release.mp3> <out.wav> [old|new]
All sounds are the five CC0 recordings of G48 (sources.json there). Nothing is synthesised."""
import subprocess as sp,json,re,sys
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfiltfilt
D=Path(sys.argv[1]);out=Path(sys.argv[2]);new=(sys.argv[3:] or ['new'])[0]=='new';S=48000
dec=lambda p:np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(S),'-ac','1','-f','f32le','-']),np.float32).astype(np.float64)
m=dec(D/('A_trim_V5.wav' if new else 'A_trim.wav')).copy();assert len(m)==648000
def fades(x,a,b):
    a,b=round(a*S),round(b*S);x=x.copy();x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b);return x
def put(x,start):
    i=round(start*S);m[i:i+len(x)]+=x
for name,a,b,t,pm,db in [('press',.235,.37,.20,.27,-16),('spring',12.90,13.78,3.58 if new else 4.00,13.17,-26 if new else -28),('spring',13.12,13.48,6.20,13.17,-30),('paper',8.84,9.02,7.19,8.88,-19),('tick',7.10,7.19,12.78 if new else 12.40,7.13,-26 if new else -32),('release',.355,.455,13.433,.39,-23)]:
    x=dec(D/(name+'.mp3'))[round(a*S):round(b*S)];x=x*10**(db/20)/max(abs(x));f=min(round(.008*S),len(x)//3);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);put(x,t-(pm-a))
if new:
    hp=lambda x,f:sosfiltfilt(butter(4,f,'hp',fs=S,output='sos'),x)
    def glide(x,r0,r1,n):                                   # pitch rises from r0 to r1 while he comes up
        r=np.linspace(r0,r1,n);p=np.cumsum(r)-r[0];assert p[-1]<len(x)-1;return np.interp(p,np.arange(len(x)),x)
    n=round(.44*S);sp_=glide(hp(dec(D/'spring.mp3')[round(13.22*S):],1800),.92,1.38,n);pa=hp(dec(D/'paper.mp3')[round(1.52*S):round(1.52*S)+n],1500)
    env=np.linspace(0,1,n)**.8;sl=sp_/max(abs(sp_))*env+.35*pa/max(abs(pa))*(1-env*.7);sl=fades(sl,.05,.012);put(sl*10**(-21/20)/max(abs(sl)),11.56)
    c=dec(D/'spring.mp3')[round(12.98*S):round(13.16*S)];c=fades(hp(c,900),.02,.05);put(c*10**(-30/20)/max(abs(c)),1.13)
    z=dec(D/'press.mp3')[round(.235*S):round(.40*S)];z=fades(hp(z,500),.004,.07);put(z*10**(-13/20)/max(abs(z)),1.80-int(np.argmax(abs(z)))/S)
    k=dec(D/'tick.mp3');c=round(7.13*S);c=c-round(.004*S)+int(np.argmax(abs(k[c-round(.004*S):c+round(.03*S)])));k=k[c-round(.003*S):c+round(.055*S)];k=np.interp(np.arange(0,len(k)-1,.72),np.arange(len(k)),k)
    r=dec(D/'press.mp3')[round(.262*S):round(.262*S)+len(k)];q=k/max(abs(k))+.45*r/max(abs(r));q=fades(q,.0015,.045);j=int(np.argmax(abs(q)));put(q*10**(-14.5/20)/max(abs(q)),12.00-j/S)
raw=out.with_suffix('.f32');raw.write_bytes(m.astype('<f4').tobytes());I=['-f','f32le','-ar','48000','-ac','1','-i',str(raw)]
t=sp.run(['ffmpeg','-hide_banner',*I,'-af','loudnorm=I=-16:TP=-1.8:LRA=7:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr;l=json.loads(re.findall(r'\{\s*"input_i".*?\}',t,re.S)[-1])
af='loudnorm=I=-16:TP=-1.8:LRA=7:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true:print_format=json'.format(**l)
sp.run(['ffmpeg','-v','error','-y',*I,'-af',af,'-ar','48000','-ac','1','-c:a','pcm_s16le','-t','13.5',str(out)],check=True);raw.unlink()
q=sp.run(['ffmpeg','-hide_banner','-i',str(out),'-af','ebur128=peak=true,silencedetect=n=-40dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
print(out.name,len(dec(out)),re.findall(r'I:\s+(-[\d.]+) LUFS',q)[-1],'LUFS, peak',re.findall(r'Peak:\s+(-?[\d.]+)',q)[-1],'dBFS, silences',q.count('silence_start'))
