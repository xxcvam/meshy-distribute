#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_frame_cover.py — FrameRenderer：CoverSpec → 选帧 + 焦点裁切 → 纯帧 PNG。

纯帧分支（X 1:1 默认预设 / Instagram Reels 9:16 母版）。视频帧可能已带
屏幕钩子文字，故 X/IG 走"纯帧"——不再叠字，只做选帧 + 焦点裁切 + 水印安全处理。

选帧：人工挑选或由上游给 candidate["score"] 打分，
本类按策略过滤 + 取高分，并保留 override（--frame 方向盘）。
水印：第三方=避开该帧；贴边水印仅在有权处理时可裁；内部水印 reject 则抛错交人工。

用法（库）：
  from render_frame_cover import FrameRenderer
  FrameRenderer().render(spec, "out.png")
依赖：Pillow。
"""
import os

from PIL import Image

from cover_spec import DEFAULT_WATERMARK_POLICY

FRAMES = os.getcwd()


class FrameRenderer:
    """CoverSpec(pure_frame) → 纯帧 PNG。frames 目录可注入便于测试。"""

    def __init__(self, frames_dir=FRAMES):
        self.frames_dir = frames_dir

    def _resolve(self, name):
        if os.path.isabs(name) or os.path.exists(name):
            return name
        return os.path.join(self.frames_dir, name)

    def crop_to(self, img, size, focal=(0.5, 0.5)):
        """等比放大覆盖 size，再按焦点(0-1)定位裁切窗口。focal=(.5,.5) 即居中裁切。"""
        tw, th = size
        w, h = img.size
        r = max(tw / w, th / h)
        nw, nh = round(w * r), round(h * r)
        img = img.resize((nw, nh), Image.LANCZOS)
        fx, fy = focal
        left = min(max(round(fx * nw - tw / 2), 0), nw - tw)
        top = min(max(round(fy * nh - th / 2), 0), nh - th)
        return img.crop((left, top, left + tw, top + th))

    # ---------- 选帧 ----------
    def select_frame(self, candidates, override=None):
        """从候选帧选一张。override（名字/索引）= 方向盘，强制选定即便带水印；
        否则过滤掉"第三方水印 + reject"帧，再取最高 score。"""
        if override is not None:
            for c in candidates:
                if c.get("name") == override or c.get("index") == override:
                    return c
            raise ValueError(f"--frame override 未命中候选：{override!r}")
        usable = [c for c in candidates if not self._rejected(c)]
        pool = usable or candidates   # 全被拒 → 退回全集交人工
        return max(pool, key=lambda c: c.get("score", 0))

    @staticmethod
    def _rejected(c):
        wm = c.get("watermark")
        if not wm:
            return False
        policy = c.get("watermark_policy", DEFAULT_WATERMARK_POLICY)
        return policy.get(wm.get("kind", "unknown")) == "reject_frame"

    # ---------- 水印安全处理 ----------
    def _apply_watermark_policy(self, img, wm, policy):
        if not wm:
            return img
        action = policy.get(wm.get("kind", "unknown"), "manual_review")
        box = wm.get("box")
        if action == "manual_review":
            print(f"⚠️ 水印需人工复核：{wm}")
            return img
        if box is None:
            return img
        if self._is_edge_box(box):
            return self._crop_edge(img, box)          # 贴边水印带 → 裁掉
        if action == "reject_frame":
            raise ValueError(f"第三方水印在画面内部、无法安全裁切，应改选帧：{wm}")
        return self._mask_box(img, box)               # crop_or_mask 内部 → 纯色盖

    @staticmethod
    def _is_edge_box(box):
        l, t, r, b = box
        return b >= 0.98 or t <= 0.02 or r >= 0.98 or l <= 0.02

    @staticmethod
    def _crop_edge(img, box):
        """裁掉贴边水印带，保留主体一侧（优先处理上下边，再左右边）。"""
        w, h = img.size
        l, t, r, b = box
        if b >= 0.98:
            return img.crop((0, 0, w, round(t * h)))
        if t <= 0.02:
            return img.crop((0, round(b * h), w, h))
        if r >= 0.98:
            return img.crop((0, 0, round(l * w), h))
        if l <= 0.02:
            return img.crop((round(r * w), 0, w, h))
        return img

    @staticmethod
    def _mask_box(img, box):
        from PIL import ImageDraw
        w, h = img.size
        l, t, r, b = box
        out = img.copy()
        ImageDraw.Draw(out).rectangle([round(l * w), round(t * h), round(r * w), round(b * h)],
                                      fill=(10, 10, 12))
        return out

    # ---------- 渲染 ----------
    def render(self, spec, out_path):
        """选定帧 → 水印安全处理 → 焦点裁切到 output_size → 写图。返回 out_path。"""
        spec.validate()
        img = Image.open(self._resolve(spec.source_frame)).convert("RGB")
        img = self._apply_watermark_policy(img, spec.watermark, spec.watermark_policy)
        img = self.crop_to(img, spec.output_size, spec.focal_point)
        img.save(out_path, quality=92)   # quality 对 PNG 无效、对 JPG 生效
        return out_path
