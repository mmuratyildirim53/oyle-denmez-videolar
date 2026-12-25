# 004: python3 tts.py minute && python3 minute_audio.py && bash go4.sh   (needs land-110m.json / land-50m.json from npm world-atlas, Natural Earth, public domain)
set -e
python3 minute.py r 0 2 & python3 minute.py r 1 2 & wait
printf "file 'minute_0.mp4'\nfile 'minute_1.mp4'\n">minute.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i minute.txt -i minute_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -movflags +faststart -shortest minute.mp4
