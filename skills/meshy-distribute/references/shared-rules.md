# Shared content rules

## Evidence contract

Classify every claim:

| Status | Meaning | May appear as fact? |
|---|---|---|
| `source-backed` | Directly visible, audible, quoted, or stated in the supplied source | Yes, within the source's scope |
| `brand-verified` | Confirmed by a current official Meshy source | Yes, with scope and date respected |
| `inference` | Plausible interpretation of the visual or context | No; keep in review notes |
| `unverified` | Needs confirmation or authoritative sourcing | No |

Keep a source string for every ledger item. A filename, URL, transcript timestamp, page section, or user-provided brief is sufficient.

## Content shape

Use this order:

1. Hook grounded in the asset.
2. Concrete value or observed transformation.
3. Meshy named as the tool when supported.
4. One audience-appropriate identity or use-case anchor.
5. One low-effort CTA that matches the available deliverable.

Do not promise a prompt, link, file, settings screenshot, tutorial, or download unless it is actually included or the user confirms it will be supplied.

## Keywords

- `core`: precise subject and intent, such as `image to 3D`.
- `adjacent`: a relevant use case, such as `indie game asset workflow`.
- `framing`: a hook concept, not a search claim.

Place core terms naturally in search-facing titles or opening lines. Use adjacent terms only when the source genuinely serves that audience. Do not repeat phrases mechanically or stuff alt text.

`scripts/keyword_research.sh` can collect autocomplete suggestions. Suggestions indicate query phrasing, not search volume, ranking difficulty, endorsement, or guaranteed demand.

## Rights and safety

- Confirm or flag rights to source media, music, fonts, logos, models, likenesses, and user-generated work.
- Do not remove or obscure a third-party watermark merely to make reuse look original. Select another frame or get permission.
- Treat real people, teams, leagues, characters, and trademarks conservatively. Genericize only when that does not misrepresent the source.
- For sponsored, affiliate, contest, or partnership content, preserve required disclosure language.
- For medical, health, safety, legal, financial, or regulated claims, use authoritative current sources and keep a human review note.

## Alt text

Describe what a screen-reader user needs: subject, action, relevant layout, and meaningful visible text. Do not add invisible product claims or a list of SEO keywords.

## Hard versus heuristic rules

Treat official character limits, supported formats, aspect ratios, and upload requirements as hard constraints only when current official documentation supports them. Treat hook formulas, preferred lengths, hashtag counts, posting times, and algorithm theories as testable heuristics.
