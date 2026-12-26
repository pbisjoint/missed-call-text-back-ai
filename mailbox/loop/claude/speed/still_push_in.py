import cv2,time,subprocess,numpy as np
t=time.time(); c=cv2.VideoCapture('T/rig/raw/f2.mkv'); c.set(cv2.CAP_PROP_POS_FRAMES,10); ok,im=c.read(); assert ok
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','vault push in.mp4'],stdin=subprocess.PIPE)
rgb=cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
for i in range(150):
    u=i/149; u=u*u*(3-2*u); M=cv2.getRotationMatrix2D((960,560),0,1+0.14*u)
    ff.stdin.write(cv2.warpAffine(rgb,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
ff.stdin.close(); ff.wait(); print('5 s shot made from one picture in',round(time.time()-t,1),'s')
