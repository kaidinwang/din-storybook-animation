#!/usr/bin/env bash
# 把一頁場景分成幾段平行算圖（4 核心的雲端電腦大約 13 秒一格，寬 960、14 samples）
# 用法：bash render_scene.sh 場景.py 輸出資料夾 總格數 [平行數=2] [samples=14] [寬=960]
set -euo pipefail
SCENE="$1"; OUTDIR="$2"; NF="$3"; JOBS="${4:-2}"; SAMP="${5:-14}"; W="${6:-960}"
PY="${BLENDER_PY:-python3}"
mkdir -p "$OUTDIR"
STEP=$(( (NF + JOBS - 1) / JOBS ))
for ((j=0; j<JOBS; j++)); do
  A=$(( j * STEP )); B=$(( A + STEP - 1 )); (( B >= NF )) && B=$(( NF - 1 ))
  (( A > B )) && continue
  "$PY" "$SCENE" -- "$OUTDIR/f_" "$A:$B" "$SAMP" "$W" "$NF" > "$OUTDIR/log_$j.txt" 2>&1 &
done
wait
echo "done: $(ls "$OUTDIR"/f_*.png | wc -l) / $NF frames"
