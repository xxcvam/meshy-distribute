#!/usr/bin/env python3
"""Render a self-contained four-platform HTML preview from content JSON."""

import argparse
import base64
import html
import json
import os


PLATFORMS = ("x", "instagram", "youtube", "xiaohongshu")


def _image_data(path):
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    ext = os.path.splitext(path)[1].lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(path, "rb") as handle:
        encoded = base64.b64encode(handle.read()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def _copy_text(platform, block):
    if platform == "x":
        return "\n\n".join(filter(None, [block.get("body", ""), " ".join(block.get("hashtags", [])), block.get("link_reply", "")]))
    if platform == "instagram":
        return "\n\n".join(filter(None, [block.get("caption", ""), " ".join(block.get("hashtags", []))]))
    if platform == "youtube":
        return "\n\n".join(filter(None, [block.get("title", ""), block.get("description", "")]))
    return "\n\n".join(filter(None, [block.get("title", ""), block.get("body", ""), " ".join(block.get("hashtags", []))]))


def render_preview(data, output_path, covers_dir):
    cards = []
    labels = {"x": "X", "instagram": "Instagram", "youtube": "YouTube", "xiaohongshu": "小红书"}
    for index, platform in enumerate(PLATFORMS):
        block = data[platform]
        cover_path = os.path.join(covers_dir, f"{platform}-cover.jpg")
        cover = _image_data(cover_path)
        copy = html.escape(_copy_text(platform, block))
        alt = html.escape(str(block.get("alt_text", "")), quote=True)
        cards.append(
            f'<article class="card"><h2>{labels[platform]}</h2>'
            f'<img src="{cover}" alt="{alt}">'
            f'<pre id="copy-{index}">{copy}</pre>'
            f'<button type="button" data-target="copy-{index}">Copy</button></article>'
        )
    title = html.escape(str(data.get("page", {}).get("title", data.get("slug", "Preview"))))
    source = html.escape(str(data.get("page", {}).get("source", "")))
    document = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>
:root{{--bg:#f4f5f7;--card:#fff;--ink:#111;--line:#e5e7eb;--accent:#c8ff00}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,-apple-system,sans-serif;padding:28px}}
header,.grid{{max-width:1060px;margin:auto}}header{{margin-bottom:20px}}h1{{font-size:24px;margin:0 0 4px}}header p{{color:#667085;margin:0}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}.card{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;overflow:hidden}}
.card h2{{font-size:16px;margin:0 0 12px}}img{{display:block;width:100%;max-height:520px;object-fit:cover;border-radius:10px;background:#111}}
pre{{white-space:pre-wrap;word-break:break-word;font:inherit;margin:14px 0}}button{{border:0;border-radius:999px;background:#111;color:#fff;padding:8px 14px;cursor:pointer}}
button:focus-visible{{outline:3px solid var(--accent);outline-offset:2px}}@media(max-width:760px){{body{{padding:16px}}.grid{{grid-template-columns:1fr}}}}
</style></head><body><header><h1>{title}</h1><p>{source}</p></header><main class="grid">{''.join(cards)}</main>
<script>document.querySelectorAll('button[data-target]').forEach(function(b){{b.addEventListener('click',function(){{navigator.clipboard.writeText(document.getElementById(b.dataset.target).textContent);b.textContent='Copied';}});}});</script>
</body></html>"""
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(document)
    return output_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("content_json")
    parser.add_argument("--covers-dir", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    with open(args.content_json, encoding="utf-8") as handle:
        data = json.load(handle)
    print(render_preview(data, os.path.abspath(args.output), os.path.abspath(args.covers_dir)))


if __name__ == "__main__":
    main()
