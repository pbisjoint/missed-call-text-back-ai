from epi import *
from mix import mix, master
import sys
if sys.argv[1]=='audio':
    mix('mix.wav',stems='stem'); master('mix.wav','final.wav')
else:
    print(render('video.mp4'),'frames'); print('RENDER-DONE')
