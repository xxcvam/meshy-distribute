"""Convert uploaded media to an image payload for a vision model.

Images are normalized to JPEG. Videos are processed in a temporary directory;
ffmpeg extracts a single frame and the upload is removed automatically.
"""
import base64
import io
import os
import subprocess
import tempfile

from PIL import Image

MAX_DIM = 4096
VIDEO_EXTS = (".mp4", ".mov", ".webm", ".m4v", ".avi", ".mkv")


def is_video(filename: str, content_type: str) -> bool:
    if content_type and content_type.startswith("video"):
        return True
    return filename.lower().endswith(VIDEO_EXTS)


def image_to_b64(data: bytes) -> tuple[str, str]:
    img = Image.open(io.BytesIO(data))
    img = img.convert("RGB")
    if max(img.size) > MAX_DIM:
        img.thumbnail((MAX_DIM, MAX_DIM))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return base64.b64encode(buf.getvalue()).decode(), "image/jpeg"


def video_frame_to_b64(data: bytes) -> tuple[str, str]:
    """抽取第 ~1 秒的一帧；取不到就退到第 0 帧。返回 (b64, 'image/jpeg')。"""
    with tempfile.TemporaryDirectory() as d:
        vp = os.path.join(d, "in.bin")
        fp = os.path.join(d, "frame.jpg")
        with open(vp, "wb") as f:
            f.write(data)
        scale = "scale='min(1920,iw)':-2"
        cmds = [
            ["ffmpeg", "-y", "-ss", "1", "-i", vp, "-frames:v", "1", "-vf", scale, fp],
            ["ffmpeg", "-y", "-i", vp, "-frames:v", "1", "-vf", scale, fp],
        ]
        for cmd in cmds:
            subprocess.run(cmd, capture_output=True)
            if os.path.exists(fp) and os.path.getsize(fp) > 0:
                with open(fp, "rb") as f:
                    return base64.b64encode(f.read()).decode(), "image/jpeg"
    raise RuntimeError("ffmpeg 没能从视频抽出帧")


def to_b64(data: bytes, filename: str, content_type: str) -> tuple[str, str]:
    if is_video(filename, content_type):
        return video_frame_to_b64(data)
    return image_to_b64(data)
