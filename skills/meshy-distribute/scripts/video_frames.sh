#!/usr/bin/env bash
# video_frames.sh — 本地/无声视频的「视觉识别」预处理
# 当视频没有字幕/音轨时（如 Meshy 那种纯视觉展示），用画面理解内容。
# 抽关键帧 + 合成一张缩略图墙，供多模态模型读图识别。
# 用法：video_frames.sh <video-file> [outdir]
set -uo pipefail
V="${1:?用法: video_frames.sh <video-file> [outdir]}"
OUT="${2:-}"
command -v ffmpeg >/dev/null 2>&1 || { echo "需要 ffmpeg"; exit 3; }
[ -f "$V" ] || { echo "找不到视频: $V"; exit 3; }
if [ -z "$OUT" ]; then
  OUT=$(mktemp -d "${TMPDIR:-/tmp}/meshy-frames.XXXXXX")
elif [ -d "$OUT" ] && [ -n "$(find "$OUT" -mindepth 1 -maxdepth 1 -print -quit)" ]; then
  echo "输出目录必须为空，避免覆盖已有文件: $OUT" >&2
  exit 3
else
  mkdir -p "$OUT"
fi

# 每 2 秒一帧，缩到 512 宽（便于快速读图）
ffmpeg -i "$V" -vf "fps=1/2,scale=512:-1" -q:v 3 "$OUT/f_%03d.jpg" -y 2>"$OUT/_info.txt"
# 缩略图墙：每 8 秒采一帧、拼成 4x4，一张图浏览全片
ffmpeg -i "$V" -vf "fps=1/8,scale=360:-1,tile=4x4" -frames:v 1 "$OUT/_contact_sheet.jpg" -y 2>/dev/null

n=$(ls "$OUT"/f_*.jpg 2>/dev/null | wc -l | tr -d ' ')
echo "✓ 帧目录: $OUT （$n 帧）"
echo "✓ 缩略图墙: $OUT/_contact_sheet.jpg"
grep -E "Duration|Stream #0" "$OUT/_info.txt" | sed 's/^/  /'
echo ">> 下一步：多模态读 _contact_sheet.jpg 看全貌 → 按需读单帧 f_NNN.jpg 抠细节/文字 → 进②选词③生成。"
