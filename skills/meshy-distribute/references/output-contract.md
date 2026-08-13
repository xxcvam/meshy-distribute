# Output contract

Use the bundled JSON templates when file-based delivery is requested.

## Content JSON

Copy `assets/content-template.json`. Keep all required objects and fields.

The `brief.claims` ledger is mandatory:

```json
{
  "text": "The supplied clip shows a model rotating in the Meshy interface.",
  "status": "source-backed",
  "source": "demo.mp4 at 00:12"
}
```

Allowed statuses: `source-backed`, `brand-verified`, `inference`, `unverified`.

Do not put inference or unverified claim text into platform copy. Add `brief.verification_note` whenever `brief.risks` contains `health`, `medical`, `safety`, `legal`, `financial`, or `regulated`.

Validate with:

`python3 scripts/validate_content.py <content.json>`

## Cover config

Copy `assets/cover-config-template.json`. Paths are resolved relative to the config file. Each platform may appear once.

- `pure_frame`: crop a source image without adding text.
- `text_cover`: render text over a source image with the bundled HTML template.
- `auto`: use `pure_frame` when the source and target aspect ratios are close; otherwise use `text_cover`.

Watermark metadata uses normalized coordinates `[left, top, right, bottom]`. Mark unknown watermarks for manual review. Never use the masking behavior to conceal attribution without rights.

## Output names

- Covers: `<platform>-cover.jpg`
- Preview: user-selected filename, normally `<slug>-preview.html`

The preview is self-contained and intentionally omits fake likes, comments, view counts, handles, and timestamps.
