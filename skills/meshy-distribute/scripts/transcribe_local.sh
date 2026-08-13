#!/usr/bin/env bash
# transcribe_local.sh — 本地视频/音频「旁白」转写（faster-whisper）
# 当视频有口播/旁白（但不是 YouTube、拿不到现成字幕）时用。
# 用法：transcribe_local.sh <video-or-audio-file> [model]   # model 默认 base，可 tiny/small
set -uo pipefail
F="${1:?用法: transcribe_local.sh <file> [model=base]}"
MODEL="${2:-base}"
command -v ffmpeg >/dev/null 2>&1 || { echo "需要 ffmpeg"; exit 3; }
[ -f "$F" ] || { echo "找不到文件: $F"; exit 3; }
python3 -c "import faster_whisper" 2>/dev/null || { echo "缺 faster-whisper → pip install --user faster-whisper"; exit 3; }

WORK_DIR=$(mktemp -d "${TMPDIR:-/tmp}/meshy-transcribe.XXXXXX")
trap 'rm -rf "$WORK_DIR"' EXIT
WAV="$WORK_DIR/audio.wav"
ffmpeg -i "$F" -vn -ac 1 -ar 16000 "$WAV" -y 2>/dev/null
python3 - "$WAV" "$MODEL" <<'PY'
import sys
from faster_whisper import WhisperModel
wav, model = sys.argv[1], sys.argv[2]
m = WhisperModel(model, device="cpu", compute_type="int8")
segs, info = m.transcribe(wav, beam_size=5)
sys.stderr.write(f"# lang={info.language} p={info.language_probability:.2f} dur={info.duration:.0f}s\n")
print(" ".join(s.text.strip() for s in segs).strip())
PY
