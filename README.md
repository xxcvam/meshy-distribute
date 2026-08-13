# Meshy Distribute

A portable Agent Skill that turns an image or video into source-grounded social copy and executable cover plans for X, Instagram, YouTube, and Xiaohongshu. The repository also includes an optional local Web UI.

The skill follows the [Agent Skills specification](https://agentskills.io/specification) and the common `skills/<skill-name>/SKILL.md` repository layout. Runtime-specific metadata is optional, so its core instructions work in both Claude Code and Codex.

## Install the skill

With the open-source Skills CLI:

```bash
npx -y skills add xxcvam/meshy-distribute --skill meshy-distribute -g -a claude-code -a codex --copy -y
```

This installs a global copy for both Claude Code and Codex. Omit either `-a` option if you only use one Agent. You can also copy `skills/meshy-distribute` into the skills directory used by your Agent. The skill has no bundled credentials and does not require the Web app.

To inspect the repository before installing:

```bash
npx -y skills add xxcvam/meshy-distribute --list
```

## Claude Desktop / Claude.ai

Claude Desktop does not install a local CLI skill merely because a terminal command is pasted into chat. Download the skill-only ZIP from the [latest GitHub release](https://github.com/xxcvam/meshy-distribute/releases/latest), then:

1. Enable **Code execution and file creation** in **Settings → Capabilities**.
2. Open **Customize → Skills**.
3. Select **+ → Create skill → Upload a skill**.
4. Upload `meshy-distribute-skill.zip` and enable it.

After installation, ask Claude to use the Meshy Distribute skill or describe a matching social-distribution task naturally.

Maintainers can also validate the repository layout with `gh skill publish --dry-run` before creating a release.

## Optional Web app

The Web UI sends an uploaded image—or one extracted frame from a video—to an OpenAI-compatible vision model and previews platform-specific drafts. Uploaded files are processed in memory or a temporary directory and are not intentionally persisted by the application.

Requirements: Python 3.10+, Node.js 20+, and `ffmpeg` for video uploads.

```bash
cd server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Fill AI_API_KEY, AI_MODEL, and optionally AI_BASE_URL.
uvicorn main:app --reload --port 8000
```

In another terminal:

```bash
cd web
npm ci
npm run dev
```

The server never falls back to fabricated demo content. If model configuration is missing, the API returns a configuration error.

## Validate locally

```bash
python3 -m unittest discover -s server -p 'test_*.py'
python3 skills/meshy-distribute/scripts/validate_content.py path/to/content.json
cd web && npm ci && npm run build
```

## Privacy and publishing checklist

- Keep `.env`, credentials, uploads, generated outputs, caches, and build artifacts out of version control.
- Review model-generated claims, product names, rights, disclosures, and platform rules before posting.
- Do not publish the parent workspace, test media, old examples, local settings, reports, or operation history.
- Preserve the included MIT license and copyright notice when redistributing substantial portions.

## Repository layout

```text
skills/meshy-distribute/  Portable Agent Skill
web/                      Optional React/Vite interface
server/                   Optional FastAPI model adapter
```

## License

MIT © 2026 xxcvam. See [LICENSE](LICENSE).
