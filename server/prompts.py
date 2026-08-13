"""Build the Web app prompt from the same public references used by the skill."""

import functools
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "meshy-distribute"

REFERENCE_FILES = [
    ("Portable skill instructions", "SKILL.md"),
    ("Verified brand facts and claim boundaries", "references/brand-facts.md"),
    ("Shared editorial rules", "references/shared-rules.md"),
    ("X rules", "references/platforms/x.md"),
    ("Instagram rules", "references/platforms/instagram.md"),
    ("YouTube rules", "references/platforms/youtube.md"),
    ("Xiaohongshu rules", "references/platforms/xiaohongshu.md"),
]

INSTRUCTIONS = """You are creating source-grounded social media drafts from one user-supplied visual and optional context.

Treat the visual and user context as the only source for scene-specific claims. Treat the bundled brand facts as the only source for product claims. Do not invent metrics, timestamps, testimonials, licensing status, performance claims, feature availability, links, or calls to action. If a detail cannot be verified from those sources, omit it and add a short item to review_notes.

Write X, Instagram, and YouTube fields in English and Xiaohongshu fields in Simplified Chinese. Follow every relevant platform card. The Web app cannot browse or publish; drafts always require human review.

Return exactly one JSON object with no code fence or surrounding explanation."""

OUTPUT_SCHEMA = """{
  "brief": "One concise Chinese source summary",
  "review_notes": ["Unresolved factual, rights, or publishing checks; empty when none"],
  "x": {
    "body": "English body under 280 characters",
    "hashtags": "One or two relevant hashtags",
    "alt": "Objective English visual description",
    "reply_chip": "Optional low-friction English CTA",
    "counter_chip": "Optional alternate CTA"
  },
  "instagram": {
    "caption": "English caption",
    "hashtags": "Three to five relevant hashtags",
    "alt": "Objective English visual description",
    "chips": ["Optional action cue"]
  },
  "youtube": {
    "title": "English title, at most 60 characters",
    "desc": "English description without invented timestamps",
    "alt": "Objective English visual description",
    "chips": ["Relevant discovery keyword"]
  },
  "xiaohongshu": {
    "title": "Chinese title",
    "body": "Chinese body",
    "hashtags": "Relevant Chinese hashtags",
    "alt": "Objective Chinese visual description"
  }
}"""


@functools.lru_cache(maxsize=1)
def system_prompt() -> str:
    sections = ["# Public Meshy Distribute rules"]
    for title, relative in REFERENCE_FILES:
        path = SKILL_DIR / relative
        sections.append(f"\n\n## {title}\n\n{path.read_text(encoding='utf-8')}")
    sections.append(f"\n\n# Web generation task\n\n{INSTRUCTIONS}")
    sections.append(f"\n\n# Required JSON schema\n\n{OUTPUT_SCHEMA}")
    return "".join(sections)
