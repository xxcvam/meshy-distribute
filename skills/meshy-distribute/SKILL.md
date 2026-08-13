---
name: meshy-distribute
description: Use when repurposing Meshy blog posts, videos, transcripts, images, or campaign briefs into publish-ready content for X, Instagram, YouTube, or Xiaohongshu, especially when brand claims, source provenance, platform-native copy, alt text, cover specifications, or preview packaging matter.
---

# Meshy Distribute

Turn a source into native social deliverables without inventing facts or results.

## Required reading

1. Read [references/brand-facts.md](references/brand-facts.md) and [references/shared-rules.md](references/shared-rules.md).
2. Read only requested platform cards:
   - [references/platforms/x.md](references/platforms/x.md)
   - [references/platforms/instagram.md](references/platforms/instagram.md)
   - [references/platforms/youtube.md](references/platforms/youtube.md)
   - [references/platforms/xiaohongshu.md](references/platforms/xiaohongshu.md)
3. For files, covers, or previews, read [references/output-contract.md](references/output-contract.md).

## Workflow

### 1. Inspect the source

- URL: retain title, date, author, body, and canonical URL.
- Video: inspect metadata, transcript, and representative frames. Use `scripts/video_frames.sh`, `scripts/transcribe_local.sh`, or `scripts/fetch_transcript.sh` when useful.
- Images: inspect every image, visible text, aspect ratio, and hero candidate.
- Brief: preserve wording and distinguish requirements from claims.

Do not infer features, identities, endorsements, dates, safety claims, or results from plausible visuals.

### 2. Build the brief and provenance ledger

Record the message, audience, evidence, risks, and claims as `source-backed`, `brand-verified`, `inference`, or `unverified`. Keep a source for each. Never publish inference or unverified text as fact.

Verify health, safety, legal, financial, or regulated guidance with authoritative current sources. If verification is unavailable, summarize the supplied material without endorsing its claims and add a review note.

### 3. Refresh volatile facts

Treat pricing, credits, model names, beta status, features, formats, integrations, event dates, platform limits, and UI behavior as volatile. Browse official sources when accuracy matters; otherwise omit the claim. Never convert `upcoming`, `beta`, `preview`, or limited availability into general availability.

### 4. Draft native deliverables

Choose one message, then adapt rather than translate. Classify terms as `core`, `adjacent`, or hook-only `framing`; never manufacture relevance.

Default to English for X, Instagram, and YouTube and Simplified Chinese for Xiaohongshu unless the user specifies otherwise. Follow each platform card. Include:

- one recommended publishable version;
- one alternate hook when useful;
- separate keywords or hashtags;
- source-grounded alt text;
- format and cover recommendations;
- unresolved notes outside publishable copy.

Do not invent testimonials, metrics, timestamps, benchmarks, quotes, or promised resources. Confirm media, music, font, logo, model, likeness, and user-generated-work rights. Do not conceal attribution.

### 5. Validate and package

When files are requested:

1. Copy `assets/content-template.json` and fill it without renaming fields.
2. Run `python3 scripts/validate_content.py <content.json>`; fix every error.
3. For covers, copy `assets/cover-config-template.json`, set real paths and copy, then run `python3 scripts/render_covers.py <cover-config.json> --output-dir <covers-dir>`.
4. For a preview, run `python3 scripts/render_preview.py <content.json> --covers-dir <covers-dir> --output <preview.html>`.
5. Inspect every cover and preview for crop, overflow, watermark, readability, missing media, and copy accuracy.

Pillow is required. Text covers also need Playwright and Chromium. Media helpers may need `ffmpeg`, `faster-whisper`, `youtube-transcript-api`, or `yt-dlp`; report unavailable inspection steps.

Prepare only drafts and assets by default. Do not post, schedule, upload, message, or modify a live account without explicit user authorization.

## Final review

Confirm provenance, high-risk verification, platform constraints, honest alt text, rights/disclosures, passing validation, and visual inspection.
