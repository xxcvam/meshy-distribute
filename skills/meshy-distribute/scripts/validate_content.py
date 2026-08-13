#!/usr/bin/env python3
"""Validate a meshy-distribute content JSON before rendering or handoff."""

import argparse
import json
import re


PLATFORMS = ("x", "instagram", "youtube", "xiaohongshu")
CLAIM_STATUSES = {"source-backed", "brand-verified", "inference", "unverified"}
HIGH_RISK = {"health", "medical", "safety", "legal", "financial", "regulated"}
LANDING_WORDS = {
    "zero modeling skills",
    "print-ready",
    "perfect every time",
    "flawless",
    "unlimited free",
}


def _text_values(data):
    fields = {
        "x": ("body",),
        "instagram": ("caption",),
        "youtube": ("title", "description"),
        "xiaohongshu": ("title", "body"),
    }
    values = []
    for platform, names in fields.items():
        block = data.get(platform, {})
        values.extend(str(block.get(name, "")) for name in names)
    return values


def validate_document(data):
    issues = []
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(data.get("slug", ""))):
        issues.append("slug must use lowercase letters, digits, and hyphens")

    for key in ("page", "brief", *PLATFORMS):
        if not isinstance(data.get(key), dict):
            issues.append(f"missing object: {key}")

    brief = data.get("brief", {}) if isinstance(data.get("brief"), dict) else {}
    claims = brief.get("claims", [])
    if not isinstance(claims, list) or not claims:
        issues.append("brief.claims must contain at least one provenance record")
        claims = []

    publish_text = "\n".join(_text_values(data)).casefold()
    for index, claim in enumerate(claims):
        if not isinstance(claim, dict):
            issues.append(f"claim {index} must be an object")
            continue
        text = str(claim.get("text", "")).strip()
        status = claim.get("status")
        source = str(claim.get("source", "")).strip()
        if not text:
            issues.append(f"claim {index} text is required")
        if status not in CLAIM_STATUSES:
            issues.append(f"claim {index} status must be one of {sorted(CLAIM_STATUSES)}")
        if not source:
            issues.append(f"claim source is required at index {index}")
        if status in {"inference", "unverified"} and text and text.casefold() in publish_text:
            issues.append(f"unqualified inference appears in publish copy: {text}")

    risks = {str(item).casefold() for item in brief.get("risks", [])}
    if risks & HIGH_RISK and not str(brief.get("verification_note", "")).strip():
        issues.append("brief.verification_note is required for high-risk content")

    x = data.get("x", {}) if isinstance(data.get("x"), dict) else {}
    if len(str(x.get("body", ""))) > 280:
        issues.append(f"X body exceeds 280 characters: {len(str(x.get('body', '')))}")

    required = {
        "x": ("body", "alt_text"),
        "instagram": ("format", "caption", "alt_text"),
        "youtube": ("title", "description", "thumbnail_text", "alt_text"),
        "xiaohongshu": ("title", "body", "cover_text", "alt_text"),
    }
    for platform, fields in required.items():
        block = data.get(platform, {}) if isinstance(data.get(platform), dict) else {}
        for field in fields:
            if not str(block.get(field, "")).strip():
                issues.append(f"{platform}.{field} is required")

    for word in LANDING_WORDS:
        if word in publish_text:
            issues.append(f"unsupported or landing-page claim in copy: {word}")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("content_json")
    args = parser.parse_args()
    with open(args.content_json, encoding="utf-8") as handle:
        data = json.load(handle)
    issues = validate_document(data)
    if issues:
        for issue in issues:
            print(f"ERROR: {issue}")
        raise SystemExit(1)
    print("OK: content JSON passed validation")


if __name__ == "__main__":
    main()
