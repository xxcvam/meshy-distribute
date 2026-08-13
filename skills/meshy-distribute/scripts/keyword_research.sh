#!/usr/bin/env bash
# keyword_research.sh — 实时关键词研究
# 用真实「搜索下拉(autocomplete)」拉长尾词，喂给辐射关键词三层模型的 ①核心/②邻接 层。
# 数据源：YouTube 搜索下拉 + Google 网页下拉（CJK 种子自动切 zh-CN）。
#   ⚠️ 小红书/IG 没有公开下拉接口，这里用 Google zh-CN 作代理 + 需人工在 App 内复核。
# 用法：keyword_research.sh "text to 3d" "ai 3d model" "AI建模" ...
#       不传参数则用 Meshy 默认种子集。
set -uo pipefail

seeds=("$@")
if [ ${#seeds[@]} -eq 0 ]; then
  seeds=("text to 3d" "ai 3d model generator" "roblox ugc ai" "image to 3d" "AI建模" "文字生成3D")
fi

enc() { python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$1"; }

# $1 = 额外参数(如 &ds=yt) ; $2 = hl ; $3 = query
suggest() {
  curl -fsS "https://suggestqueries.google.com/complete/search?client=firefox&hl=${2}${1}&q=$(enc "$3")" --max-time 15 \
  | python3 -c "import sys,json
raw=sys.stdin.buffer.read()
for enc in ('utf-8','gb18030'):      # 英文走 utf-8；中文下拉是 GB18030
    try:
        s=raw.decode(enc)
        if '�' in s: continue
        print('\n'.join(json.loads(s)[1])); break
    except Exception: continue"
}

is_cjk() { python3 -c "import sys; s=sys.argv[1]; sys.exit(0 if any('一'<=c<='鿿' for c in s) else 1)" "$1"; }

echo "# 关键词研究结果（$(date +%Y-%m-%d)）"
echo "> 实时 autocomplete 长尾，用于②选词阶段。落位铁律：搜索版面只用①②，框架词③只进钩子/封面。"
for s in "${seeds[@]}"; do
  if is_cjk "$s"; then hl="zh-CN"; else hl="en"; fi
  echo
  echo "## 🌱 种子：$s   (hl=$hl)"
  echo "### ▶ YouTube 搜索下拉（真实搜索意图，喂 YT/IG/X 英文）"
  suggest "&ds=yt" "$hl" "$s" | sed 's/^/  - /'
  echo "### 🔎 Google 网页下拉（交叉验证 / 小红书代理）"
  suggest "" "$hl" "$s" | sed 's/^/  - /'
done
