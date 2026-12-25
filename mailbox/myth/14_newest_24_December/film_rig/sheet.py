import sys,subprocess
for n in sys.argv[1:]:
    c=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'raw/{n}.mkv']).split()[0])
    st=max(1,c//16+(1 if c%16 else 0))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-threads','1','-i',f'raw/{n}.mkv','-vf',f"select='not(mod(n\\,{st}))',scale=384:216,drawtext=text='{n} %{{n}}x{st}':fontcolor=yellow:fontsize=18,tile=4x4",'-frames:v','1','-q:v','4',f'/tmp/s/t_{n}.jpg'])
    print(n,c,st)
