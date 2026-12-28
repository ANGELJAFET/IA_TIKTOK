cd ~/g/out/bri; for i in $(seq -f 'B%02g' 1 45); do echo "file '$PWD/$i.mkv'"; done > l.txt
cd ~/g/src; ffmpeg -v error -y -r 24 -f concat -safe 0 -i ~/g/out/bri/l.txt -i mezcla.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv444p,unsharp=5:5:.40:5:5:0,vignette=PI/11,ass=subs.ass:fontsdir=.,format=yuv420p" -map 0:v -map 1:a -r 24 -c:v libx264 -preset medium -crf 17 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 81.25 -movflags +faststart ~/g/out/final.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames,r_frame_rate -of csv=p=0 ~/g/out/final.mp4
ffmpeg -hide_banner -i ~/g/out/final.mp4 -af loudnorm=print_format=summary -vn -f null - 2>&1 | grep Input
