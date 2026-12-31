#!/usr/bin/env bash
# MA-J201 v2 assembly: lossless concat of parts -> narration+SFX mix -> master mux -> QC probes.
# Run AFTER all three part renders exist. Requires: ffmpeg/ffprobe on PATH.
set -euo pipefail
FF=${FF:-ffmpeg}; FP=${FP:-ffprobe}
HERE="$(cd "$(dirname "$0")" && pwd)"
PV="$HERE/project_v3"
NARR="$HERE/../../09_Audio_Assets/MA-J201/narration/narration_full.mp3"
BUS="$HERE/sfx/sfx_bus_v3.wav"
cd "$PV"

echo "== 1/5 lossless concat (video only, -c copy) =="
printf "file 'renders_part1.mp4'\nfile 'renders_part2.mp4'\nfile 'renders_part3.mp4'\n" > concat_list.txt
"$FF" -y -v error -f concat -safe 0 -i concat_list.txt -c copy master_video.mp4
"$FP" -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames,duration -of csv=p=0 master_video.mp4

echo "== 2/5 audio mix: narration -0.8 dB + SFX bus, -3 dBFS ceiling =="
"$FF" -y -v error -i "$NARR" -i "$BUS" -filter_complex \
"[0:a]aresample=48000,volume=0.912[na];[1:a]aresample=48000[sb];[na][sb]amix=inputs=2:normalize=0,alimiter=limit=0.7079:attack=2:release=60:level=false[mix]" \
-map "[mix]" -c:a pcm_s16le mix_v3.wav
"$FF" -i mix_v3.wav -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume" || true

echo "== 3/5 mux master (video copy, AAC 192k, faststart) =="
"$FF" -y -v error -i master_video.mp4 -i mix_v3.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 192k -movflags +faststart MA-J201_TheDeathOfDragons_v3_MASTER.mp4

echo "== 4/5 verify: streams, full decode, loudness =="
"$FP" -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -show_entries format=duration,size -of default=noprint_wrappers=1 MA-J201_TheDeathOfDragons_v3_MASTER.mp4
"$FF" -v error -i MA-J201_TheDeathOfDragons_v3_MASTER.mp4 -f null - && echo "decode: OK (0 errors)"
"$FF" -i MA-J201_TheDeathOfDragons_v3_MASTER.mp4 -af loudnorm=print_format=json -f null - 2>&1 | tail -n 14 || true

echo "== 5/5 checksum + split for Drive (99,614,720-byte chunks) =="
md5sum MA-J201_TheDeathOfDragons_v3_MASTER.mp4
rm -rf drive_master && mkdir -p drive_master
split -b 99614720 -d -a 2 MA-J201_TheDeathOfDragons_v3_MASTER.mp4 drive_master/MA-J201_TheDeathOfDragons_v3_MASTER.mp4.
ls -lh drive_master/
echo "ASSEMBLY DONE"
