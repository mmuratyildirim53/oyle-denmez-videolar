set -e
for v in $@; do rm -f $v.mp4; python3 $v.py r 0 2 & python3 $v.py r 1 2 & wait
printf "file '${v}_0.mp4'\nfile '${v}_1.mp4'\n">$v.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $v.txt -i ${v}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -movflags +faststart -shortest $v.tmp.mp4; mv $v.tmp.mp4 $v.mp4; echo $v done; done
