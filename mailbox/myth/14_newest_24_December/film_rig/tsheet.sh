# tsheet.sh clip step [start end] -> /tmp/s/ts_clip.jpg
n=$1; st=$2; a=${3:-0}; b=${4:-999999}
N=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 raw/$n.mkv); [ $b -gt $N ] && b=$N
c=$(( (b-a+st-1)/st )); r=$(( (c+5)/6 ))
ffmpeg -v error -y -i raw/$n.mkv -vf "select='between(n\,$a\,$b)*not(mod(n-$a\,$st))',scale=320:180,drawtext=text='%{eif\:n*$st+$a\:d}':x=4:y=4:fontsize=22:fontcolor=yellow:box=1:boxcolor=black,tile=6x$r" -frames:v 1 -q:v 3 /tmp/s/ts_$n.jpg
