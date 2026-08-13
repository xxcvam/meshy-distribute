"""Parse and normalize structured model output for the Web UI."""

import json
import re


def _strip_fences(text: str) -> str:
    value = text.strip()
    if value.startswith("```"):
        value = re.sub(r"^```[a-zA-Z]*\n?", "", value)
        value = re.sub(r"\n?```$", "", value).strip()
    return value


def extract_json(text: str) -> dict:
    value = _strip_fences(text)
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        start, end = value.find("{"), value.rfind("}")
        if start != -1 and end > start:
            return json.loads(value[start : end + 1])
        raise


def _string(data: dict, key: str, default: str = "") -> str:
    value = data.get(key, default) if isinstance(data, dict) else default
    if value is None:
        return default
    return value if isinstance(value, str) else str(value)


def _list(data: dict, key: str) -> list[str]:
    value = data.get(key) if isinstance(data, dict) else None
    if not isinstance(value, list):
        return []
    return [str(item) for item in value if isinstance(item, (str, int, float))]


def normalize(data: dict) -> dict:
    x = data.get("x") or {}
    instagram = data.get("instagram") or {}
    youtube = data.get("youtube") or {}
    xiaohongshu = data.get("xiaohongshu") or {}
    return {
        "brief": _string(data, "brief"),
        "review_notes": _list(data, "review_notes"),
        "x": {
            "handle": "@MeshyAI",
            "body": _string(x, "body"),
            "hashtags": _string(x, "hashtags"),
            "alt": _string(x, "alt"),
            "badge": "",
            "reply_chip": _string(x, "reply_chip"),
            "counter_chip": _string(x, "counter_chip"),
        },
        "instagram": {
            "handle": "meshy.ai",
            "caption": _string(instagram, "caption"),
            "hashtags": _string(instagram, "hashtags"),
            "alt": _string(instagram, "alt"),
            "chips": _list(instagram, "chips"),
        },
        "youtube": {
            "title": _string(youtube, "title"),
            "channel": "Meshy",
            "desc": _string(youtube, "desc"),
            "alt": _string(youtube, "alt"),
            "badge": "",
            "chips": _list(youtube, "chips"),
        },
        "xiaohongshu": {
            "title": _string(xiaohongshu, "title"),
            "body": _string(xiaohongshu, "body"),
            "hashtags": _string(xiaohongshu, "hashtags"),
            "alt": _string(xiaohongshu, "alt"),
        },
    }


def parse_result(raw_text: str) -> dict:
    return normalize(extract_json(raw_text))
