import cv2,numpy as np,json,math,subprocess,sys,os
sys.path.insert(0,'/home/claude/film/wp'); from poses import pose,WIN
W,H=1920,1080; k=540/math.tan(math.radians(37))
K=np.array([[k,0,960],[0,k,540],[0,0,1]],np.float64); Ki=np.linalg.inv(K)
def R(yaw,pi):
    y,p=math.radians(yaw),math.radians(pi)
    fw=(-math.sin(y)*math.cos(p),-math.sin(p),math.cos(y)*math.cos(p))
    rt=(-math.cos(y),0,-math.sin(y))
    dn=(math.sin(y)*math.sin(p),-math.cos(p),-math.cos(y)*math.sin(p))
    return np.array([rt,dn,fw])
def run(c,a,b,test=False):
    _,r0=pose(c,*WIN[c])
    pw=cv2.imread(f'/home/claude/film/wp/{c}_w.png'); pn=cv2.imread(f'/home/claude/film/wp/{c}_no.png')
    d=(cv2.absdiff(pw,pn).max(axis=2)>14).astype(np.uint8)*255
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    n,lab,st,_c=cv2.connectedComponentsWithStats(d); big=1+np.argmax(st[1:,4]); x,y,w,h=st[big,:4]
    m=np.zeros_like(d); m[y:y+h,x:x+w]=d[y:y+h,x:x+w]
    print(c,'watcher box',x,y,w,h,'pixels',int((m>0).sum()))
    pose_f={}
    for l in open(f'/home/claude/film/raw/{c}.jsonl'):
        j=json.loads(l)
        if 'p' in j: pose_f.setdefault(j['f'],j['r'])
    fs=sorted(pose_f); xs=np.array(fs,float); ya=np.unwrap(np.radians([pose_f[f][0] for f in fs])); pc=np.array([pose_f[f][1] for f in fs])
    at=lambda f:(math.degrees(np.interp(f,xs,ya)),float(np.interp(f,xs,pc)))
    Rr=R(*r0)
    def warp(img,f,flags=cv2.INTER_NEAREST):
        M=K@R(*at(f))@Rr.T@Ki; return cv2.warpPerspective(img,M,(W,H),flags=flags)
    src=f'/home/claude/film/raw/{c}_orig.mkv'
    if not os.path.exists(src): os.rename(f'/home/claude/film/raw/{c}.mkv',src)
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    enc=None
    if not test: enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','12','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'/home/claude/film/raw/{c}.mkv'],stdin=subprocess.PIPE)
    i=0; shown=0; total=0
    test_=test
    while True:
        buf=dec.stdout.read(W*H*3)
        if len(buf)<W*H*3: break
        if a<=i<b:
            wm=warp(m,i)
            bx,by,bw,bh=cv2.boundingRect(wm)
            if bw and bh:
                fr=np.frombuffer(buf,np.uint8).reshape(H,W,3).copy()
                wn=warp(pn,i,cv2.INTER_LINEAR); ww=warp(pw,i)
                # fine alignment: best small shift of the empty plate against the footage around him
                pad,se=60,24
                x0,y0=max(bx-pad,se),max(by-pad,se); x1,y1=min(bx+bw+pad,W-se),min(by+bh+pad,H-se)
                if x1-x0>40 and y1-y0>40:
                    res=cv2.matchTemplate(cv2.cvtColor(fr[y0-se:y1+se,x0-se:x1+se],cv2.COLOR_BGR2GRAY),cv2.cvtColor(wn[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY),cv2.TM_SQDIFF_NORMED)
                    mn,_,loc,_=cv2.minMaxLoc(res); dx,dy=loc[0]-se,loc[1]-se
                    T=np.float32([[1,0,dx],[0,1,dy]])
                    wm,wn,ww=(cv2.warpAffine(z,T,(W,H),flags=cv2.INTER_NEAREST) for z in (wm,wn,ww))
                    bx,by,bw,bh=cv2.boundingRect(wm)
                if bw and bh:
                    sl=(slice(by,by+bh),slice(bx,bx+bw))
                    # keep whatever is in front of him (players, name tags, hand, hud, menus)
                    diff=cv2.blur(cv2.absdiff(fr[sl],wn[sl]),(5,5)).max(axis=2)
                    use=((wm[sl]>0)&(diff<26)).astype(np.uint8)
                    use=cv2.morphologyEx(use,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)).astype(bool)
                    area=int((wm[sl]>0).sum())
                    if area and use.sum()>0.12*area:
                        fr[sl][use]=ww[sl][use]; buf=fr.tobytes(); shown+=1
                    if test and i%50==0: cv2.imwrite(f'/home/claude/film/wp/t_{c}_{i:04d}.jpg',cv2.resize(fr,(384,216)))
        if enc: enc.stdin.write(buf)
        i+=1
    if enc: enc.stdin.close(); enc.wait()
    print(c,'frames',i,'with watcher visible',shown)
    if test: os.rename(src,f'/home/claude/film/raw/{c}.mkv')
if __name__=='__main__':
    t=len(sys.argv)>1
    run('08a',104,940,t); run('08d',0,324,t)
