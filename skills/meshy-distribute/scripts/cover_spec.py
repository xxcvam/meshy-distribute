# -*- coding: utf-8 -*-
"""cover_spec.py — 封面渲染统一规格（CoverSpec）。

内容分析与渲染解耦：管线先为每个平台产出一个 CoverSpec，再分发到
  · FrameRenderer（PIL 裁帧，X / IG 纯帧）                      mode = "pure_frame"
  · HtmlCoverRenderer（HTML+Playwright，小红书 / YT 文字封面）   mode = "text_cover"
The configuration is portable and independent from the renderer.

用法（库）：
  from cover_spec import CoverSpec
  spec = CoverSpec.from_dict({...})   # 含校验，违规抛 ValueError
"""
from dataclasses import dataclass, field
from typing import Optional, Tuple

VALID_MODES = {"text_cover", "pure_frame", "auto"}  # auto：渲染前按图片长宽比落为前两者

# 水印安全策略：不要让程序默认“看到水印就裁”。
DEFAULT_WATERMARK_POLICY = {
    "third_party": "reject_frame",      # 第三方/来源标记（豆包等）→ 避开该帧
    "owned_removable": "crop_or_mask",  # 确认本项目可移除 → 裁/遮
    "unknown": "manual_review",         # 拿不准 → 标记人工
}


@dataclass
class CoverSpec:
    platform: str                                   # x / instagram / youtube / xiaohongshu
    mode: str                                       # text_cover | pure_frame
    output_size: Tuple[int, int]                    # (w, h) 逻辑像素；实际出图 = ×device_scale_factor
    source_frame: Optional[str] = None              # 背景或纯帧底图路径
    focal_point: Tuple[float, float] = (0.5, 0.5)   # 裁切重心（0-1），偏离中心时保住主体
    headline: str = ""                              # 文字封面主标题
    highlight: str = ""                             # 主标题里高亮成荧光绿的片段
    subline: str = ""                               # 副标题
    tagbar: str = ""                                # 底部标签条
    template: str = ""                              # text_cover | thumbnail（空 → 按比例自动选）
    safe_zone: str = "center"
    content_type: str = ""
    watermark: Optional[dict] = None                # {"kind": third_party|owned|unknown, "box":[l,t,r,b](0-1)}
    watermark_policy: dict = field(default_factory=lambda: dict(DEFAULT_WATERMARK_POLICY))

    @classmethod
    def from_dict(cls, d):
        """从 JSON-like dict 构造并校验。list→tuple；未知键忽略；缺省补默认。"""
        size = d["output_size"]
        focal = d.get("focal_point", (0.5, 0.5))
        spec = cls(
            platform=d["platform"],
            mode=d["mode"],
            output_size=(int(size[0]), int(size[1])),
            source_frame=d.get("source_frame"),
            focal_point=(float(focal[0]), float(focal[1])),
            headline=d.get("headline", ""),
            highlight=d.get("highlight", ""),
            subline=d.get("subline", ""),
            tagbar=d.get("tagbar", ""),
            template=d.get("template", ""),
            safe_zone=d.get("safe_zone", "center"),
            content_type=d.get("content_type", ""),
            watermark=d.get("watermark"),
            watermark_policy={**DEFAULT_WATERMARK_POLICY, **d.get("watermark_policy", {})},
        )
        spec.validate()
        return spec

    def validate(self):
        """违规抛 ValueError，否则返回自身（便于链式）。"""
        if self.mode not in VALID_MODES:
            raise ValueError(f"mode 非法：{self.mode!r}（应为 {sorted(VALID_MODES)}）")
        w, h = self.output_size
        if w <= 0 or h <= 0:
            raise ValueError(f"output_size 必须为正整数二元组，得到 {self.output_size}")
        if self.mode == "pure_frame" and not self.source_frame:
            raise ValueError("pure_frame 模式必须指定 source_frame（无底帧可裁）")
        if self.mode == "text_cover" and not self.headline.strip():
            raise ValueError("text_cover 模式必须有 headline")
        if self.mode == "auto" and not self.source_frame:
            raise ValueError("auto 模式必须指定 source_frame（要读图比例定 mode）")
        if self.mode == "auto" and not self.headline.strip():
            raise ValueError("auto 模式必须有 headline（可能落为 text_cover）")
        return self


def recommend_mode(image_size, output_size, threshold=1.35):
    """按长宽比接近度选封面模式（图片输入用，纯逻辑无 PIL）。

    image_size / output_size = (w, h)。两者长宽比的倍数 max/min ≤ threshold → "pure_frame"
    （纯图裁切损失可接受）；超阈值 → "text_cover"（图当底图 center/cover + 大字，避开方图裁竖版的尴尬）。
    """
    iw, ih = image_size
    ow, oh = output_size
    img_ar = iw / ih
    tgt_ar = ow / oh
    ratio = max(img_ar, tgt_ar) / min(img_ar, tgt_ar)
    return "pure_frame" if ratio <= threshold else "text_cover"
