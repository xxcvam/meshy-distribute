#!/usr/bin/env python3
"""Render platform covers from a portable JSON config."""

import argparse
import json
import os

from PIL import Image

from cover_spec import CoverSpec, recommend_mode
from render_frame_cover import FrameRenderer
from render_html_cover import HtmlCoverRenderer


def _resolve(path, base_dir):
    return path if os.path.isabs(path) else os.path.abspath(os.path.join(base_dir, path))


def render_config(
    config,
    config_dir,
    output_dir,
    frame_renderer=None,
    html_renderer=None,
):
    covers = config.get("covers")
    if not isinstance(covers, list) or not covers:
        raise ValueError("config.covers must be a non-empty list")
    platforms = [item.get("platform") for item in covers]
    if len(platforms) != len(set(platforms)):
        raise ValueError("duplicate platform in cover config")

    os.makedirs(output_dir, exist_ok=True)
    frame_renderer = frame_renderer or FrameRenderer(frames_dir=config_dir)
    html_renderer = html_renderer or HtmlCoverRenderer(frames_dir=config_dir)
    outputs = []
    for item in covers:
        raw = dict(item)
        raw["source_frame"] = _resolve(raw["source_frame"], config_dir)
        spec = CoverSpec.from_dict(raw)
        if spec.mode == "auto":
            with Image.open(spec.source_frame) as image:
                spec.mode = recommend_mode(image.size, spec.output_size)
        output_path = os.path.join(output_dir, f"{spec.platform}-cover.jpg")
        renderer = frame_renderer if spec.mode == "pure_frame" else html_renderer
        renderer.render(spec, output_path)
        outputs.append(output_path)
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cover_config")
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    config_path = os.path.abspath(args.cover_config)
    with open(config_path, encoding="utf-8") as handle:
        config = json.load(handle)
    for path in render_config(
        config,
        config_dir=os.path.dirname(config_path),
        output_dir=os.path.abspath(args.output_dir),
    ):
        print(path)


if __name__ == "__main__":
    main()
