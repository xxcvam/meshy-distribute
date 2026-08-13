#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_html_cover.py — HtmlCoverRenderer：CoverSpec → HTML/CSS → Playwright 截图 → PNG。

文字封面分支（小红书 3:4 / YouTube 16:9）。把 CoverSpec 填进
assets/cover-templates/{text_cover,thumbnail}.html，再用 Playwright 以
device_scale_factor=2 截图出 2x 高清 PNG。

用法（库）：
  from render_html_cover import HtmlCoverRenderer
  HtmlCoverRenderer().render(spec, "out.png")
自检：python3 render_html_cover.py   # 用 f_001.jpg 出一张 demo
依赖：playwright（pip install playwright && python3 -m playwright install chromium）。
"""
import base64
import html as _html
import os
from string import Template

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(BASE, "assets", "cover-templates")
FRAMES = os.getcwd()


class HtmlCoverRenderer:
    """CoverSpec(text_cover) → 文字封面 PNG。模板与底帧目录可注入便于测试。"""

    def __init__(self, templates_dir=TEMPLATES, frames_dir=FRAMES):
        self.templates_dir = templates_dir
        self.frames_dir = frames_dir

    def _template_name(self, spec):
        """显式 template 优先；否则按比例：横版→thumbnail，竖版→text_cover。"""
        if spec.template in ("text_cover", "thumbnail"):
            return spec.template
        w, h = spec.output_size
        return "thumbnail" if w > h else "text_cover"

    def _resolve_frame(self, name):
        """绝对路径或已存在则直接用，否则拼到 frames 目录。"""
        if os.path.isabs(name) or os.path.exists(name):
            return name
        return os.path.join(self.frames_dir, name)

    def _img_data_uri(self, name):
        path = self._resolve_frame(name)
        mime = "image/png" if os.path.splitext(path)[1].lower() == ".png" else "image/jpeg"
        with open(path, "rb") as f:
            return "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode())

    def _headline_html(self, headline, highlight):
        """换行→<br>；highlight 片段包成荧光绿 <span class=hl>（先转义再包，防注入）。"""
        esc = _html.escape(headline).replace("\n", "<br>")
        if highlight:
            h = _html.escape(highlight)
            esc = esc.replace(h, '<span class="hl">%s</span>' % h, 1)
        return esc

    def fill_template(self, spec):
        """CoverSpec → 完整 HTML 字符串（纯函数，不起浏览器，便于单测）。"""
        name = self._template_name(spec)
        with open(os.path.join(self.templates_dir, name + ".html"), encoding="utf-8") as f:
            tpl = Template(f.read())
        return tpl.substitute(
            img=self._img_data_uri(spec.source_frame),
            headline_html=self._headline_html(spec.headline, spec.highlight),
            subline=_html.escape(spec.subline),
            tagbar=_html.escape(spec.tagbar),
        )

    def render(self, spec, out_path):
        """填模板 → Playwright 截图（device_scale_factor=2）→ 写 PNG。返回 out_path。"""
        spec.validate()
        page_html = self.fill_template(spec)
        w, h = spec.output_size
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            page.set_content(page_html, wait_until="networkidle")
            if os.path.splitext(out_path)[1].lower() in (".jpg", ".jpeg"):
                page.screenshot(path=out_path, type="jpeg", quality=92)
            else:
                page.screenshot(path=out_path)
            browser.close()
        return out_path
