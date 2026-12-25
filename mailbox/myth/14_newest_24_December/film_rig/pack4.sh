set -e
cd /home/claude/film/out
rm -f "Myth episode.mp4"
ffmpeg -v error -y -i ../cut/video.mp4 -i ../cut/final_tp.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "Myth episode.mp4"
ffmpeg -v error -y -i "Myth episode.mp4" -c:v libx264 -preset fast -b:v 2400k -pass 1 -passlogfile p4 -an -f null -
ffmpeg -v error -y -i "Myth episode.mp4" -c:v libx264 -preset fast -b:v 2400k -maxrate 6000k -bufsize 12000k -pass 2 -passlogfile p4 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -movflags +faststart "Myth episode upload.mp4"
echo UPLOAD-DONE
for f in ../raw/*.mkv; do
  n=$(basename "$f" .mkv); case $n in 07b2|11b|*_orig) continue;; esac
  ffmpeg -nostdin -v error -y -i "$f" -f s16le -ar 44100 -ac 2 -i "../raw/$n.s16" -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 128k -movflags +faststart "raw_small/$n.mp4"
  echo raw $n
done
echo RAW-DONE
python3 - <<'P'
import zipfile,glob,os
files=sorted(glob.glob('raw_small/*.mp4')); groups=[[]]; size=0
for f in files:
    s=os.path.getsize(f)
    if size+s>385*1048576: groups.append([]); size=0
    groups[-1].append(f); size+=s
for i,g in enumerate(groups,1):
    with zipfile.ZipFile(f'Myth raw footage {i}.zip','w',zipfile.ZIP_STORED) as z:
        for f in g: z.write(f,os.path.basename(f))
    print('zip',i,len(g),'clips',g[0],g[-1],os.path.getsize(f'Myth raw footage {i}.zip')//1048576,'MiB')
P
rm -f p4-0.log*
echo ALLPACKED
