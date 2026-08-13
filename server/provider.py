"""OpenAI-compatible multimodal provider adapter.

Configuration comes only from environment variables. The module never writes
credentials, uploaded media, prompts, or generated content to disk.
"""

import os

from openai import OpenAI

from parse import parse_result
from prompts import system_prompt


class ConfigurationError(RuntimeError):
    """Raised when required local model configuration is absent."""


class GenerationError(RuntimeError):
    """Raised when the configured upstream model cannot produce a result."""


def _cfg() -> tuple[str, str, str]:
    return (
        os.environ.get("AI_API_KEY", "").strip(),
        os.environ.get("AI_BASE_URL", "").strip(),
        os.environ.get("AI_MODEL", "").strip(),
    )


def _client(api_key: str, base_url: str) -> OpenAI:
    kwargs = {"api_key": api_key}
    if base_url:
        kwargs["base_url"] = base_url
    return OpenAI(**kwargs)


def generate(image_b64: str, mime: str, context: str) -> dict:
    """Generate structured drafts from one image and optional user context."""
    api_key, base_url, model = _cfg()
    if not api_key or not model:
        raise ConfigurationError("Set AI_API_KEY and AI_MODEL in server/.env before generating.")

    user_content = [
        {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{image_b64}"}},
        {
            "type": "text",
            "text": (context or "").strip()
            or "No additional context was provided. Describe only what the source visibly supports.",
        },
    ]
    try:
        response = _client(api_key, base_url).chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt()},
                {"role": "user", "content": user_content},
            ],
            temperature=0.6,
            max_tokens=4000,
            response_format={"type": "json_object"},
        )
        return parse_result(response.choices[0].message.content or "")
    except ConfigurationError:
        raise
    except Exception as exc:
        raise GenerationError("The configured model request failed.") from exc


def health() -> dict:
    """Report local configuration state without making an upstream request."""
    api_key, base_url, model = _cfg()
    configured = bool(api_key and model)
    return {
        "ok": configured,
        "configured": configured,
        "custom_base_url": bool(base_url),
        "model_configured": bool(model),
    }
