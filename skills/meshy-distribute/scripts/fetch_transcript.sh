#!/usr/bin/env bash
# fetch_transcript.sh — 视频字幕抓取，分级兜底
# 用法：fetch_transcript.sh <youtube-url>
# 优先级：① youtube-transcript-api(python) → ② yt-dlp 自动字幕 → ③ oEmbed 标题/频道兜底
# 退出码：0=拿到字幕；2=仅拿到标题(兜底)；3=完全失败
set -uo pipefail
URL="${1:?用法: fetch_transcript.sh <youtube-url>}"

VID=$(python3 - "$URL" <<'PY'
import sys,urllib.parse as u
q=u.urlparse(sys.argv[1]); qs=u.parse_qs(q.query)
print(qs['v'][0] if 'v' in qs else q.path.rstrip('/').split('/')[-1])
PY
)

# ① youtube-transcript-api
if python3 -c "import youtube_transcript_api" 2>/dev/null; then
  if python3 - "$VID" <<'PY'
import sys
from youtube_transcript_api import YouTubeTranscriptApi
vid=sys.argv[1]; langs=['en','en-US','zh-Hans','zh-Hant','zh']
try:
    txt=None
    api=YouTubeTranscriptApi()
    if hasattr(api,"fetch"):                                 # v1.x 新 API（实例式）
        txt=" ".join(s.text for s in api.fetch(vid, languages=langs))
    elif hasattr(YouTubeTranscriptApi,"get_transcript"):     # 旧 API（classmethod）
        txt=" ".join(x["text"] for x in YouTubeTranscriptApi.get_transcript(vid, languages=langs))
    txt=(txt or "").strip()
    if not txt: raise RuntimeError("empty transcript")
    print(txt); sys.exit(0)
except Exception as e:
    sys.stderr.write(f"[transcript-api 无字幕] {e}\n"); sys.exit(3)
PY
  then exit 0; fi
fi

# ② yt-dlp 自动字幕
if command -v yt-dlp >/dev/null 2>&1; then
  tmp=$(mktemp -d)
  yt-dlp --skip-download --write-auto-sub --write-sub --sub-lang "en.*,zh.*" \
         --sub-format vtt -o "$tmp/%(id)s.%(ext)s" "$URL" >/dev/null 2>&1 || true
  f=$(ls "$tmp"/*.vtt 2>/dev/null | head -1 || true)
  if [ -n "${f:-}" ]; then
    python3 - "$f" <<'PY'
import sys,re
out=[]
for ln in open(sys.argv[1],encoding='utf-8',errors='replace'):
    ln=ln.strip()
    if not ln or ln=="WEBVTT" or "-->" in ln or ln.isdigit(): continue
    ln=re.sub(r"<[^>]+>","",ln)
    if ln and (not out or out[-1]!=ln): out.append(ln)
print(" ".join(out))
PY
    rm -rf "$tmp"; exit 0
  fi
  rm -rf "$tmp"
fi

# ③ oEmbed 兜底（标题+频道，无字幕）
echo "[无字幕可用 → 退回标题/频道；可手填要点]" >&2
curl -s "https://www.youtube.com/oembed?url=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$URL")&format=json" --max-time 15 \
  | python3 -c "import sys,json
try:
    d=json.load(sys.stdin)
    print('TITLE:',d.get('title','')); print('CHANNEL:',d.get('author_name',''))
except Exception: sys.stderr.write('[oEmbed 失败]\n'); raise SystemExit(3)" && exit 2
exit 3
