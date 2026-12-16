#!/usr/bin/env bash
# Din 繪本動畫｜交付前自查：能播、沒有定格、音量不爆、抽幀總表
# 用法：bash check_film.sh 成片.mp4
set -euo pipefail
F="$1"; D="${F%.*}_check"; mkdir -p "$D"
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$F"
echo "--- 定格檢查（停超過 2 秒會列出來，沒列就是沒有）"
ffmpeg -hide_banner -i "$F" -vf "freezedetect=n=0.003:d=2" -map 0:v -f null - 2>&1 | grep -E "freeze_(start|duration)" || true
echo "--- 音量（max_volume 要小於 0 dB）"
ffmpeg -hide_banner -i "$F" -af volumedetect -vn -f null - 2>&1 | grep -E "mean_volume|max_volume"
echo "--- 抽幀總表：$D/sheet.jpg（看每頁角色數量、顏色、配件、字幕有沒有擋臉）"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")
ffmpeg -loglevel error -y -i "$F" -vf "fps=20/$DUR,scale=320:-1,tile=4x5" -frames:v 1 "$D/sheet.jpg"
