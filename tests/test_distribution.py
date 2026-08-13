import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DistributionContract(unittest.TestCase):
    def test_mit_license_is_shipped_with_repo_and_skill(self):
        for relative in ("LICENSE", "skills/meshy-distribute/LICENSE"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertTrue(text.startswith("MIT License\n"), relative)
            self.assertIn("Copyright (c) 2026 xxcvam", text)
            self.assertIn("Permission is hereby granted, free of charge", text)
            self.assertIn('THE SOFTWARE IS PROVIDED "AS IS"', text)

    def test_required_portable_files_exist(self):
        for relative in (
            "README.md",
            "skills/meshy-distribute/SKILL.md",
            "web/package.json",
            "server/provider.py",
            "server/.env.example",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_generated_and_private_paths_are_absent(self):
        forbidden = {
            ".claude", ".venv", "__pycache__", "dist", "docs",
            "examples", "input", "logs", "node_modules", "uploads", "outputs",
        }
        for path in ROOT.rglob("*"):
            relative = path.relative_to(ROOT)
            if relative.parts[0] == ".git":
                continue
            if relative.parts[:2] == ("tests", "__pycache__"):
                continue
            self.assertFalse(set(relative.parts) & forbidden, str(path))
            self.assertNotIn(".git", relative.parts[1:], str(path))
            self.assertNotEqual(path.name, ".env", str(path))
            self.assertNotEqual(path.name, ".DS_Store", str(path))

    def test_text_does_not_contain_common_secret_or_private_path_patterns(self):
        patterns = (
            re.compile(r"\b(?:sk|pk)-[A-Za-z0-9_-]{16,}\b"),
            re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
            re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
            re.compile("/" + "Users/[^/\\s]+/"),
            re.compile("/" + "home/[^/\\s]+/"),
            re.compile("K" + "IMI_(?:API_KEY|BASE_URL|MODEL)"),
        )
        suffixes = {".css", ".html", ".json", ".md", ".py", ".sh", ".ts", ".tsx", ".yaml", ".yml"}
        for path in ROOT.rglob("*"):
            relative = path.relative_to(ROOT)
            if relative.parts[0] == ".git":
                continue
            if not path.is_file() or path.suffix.lower() not in suffixes:
                continue
            text = path.read_text(encoding="utf-8")
            for pattern in patterns:
                self.assertIsNone(pattern.search(text), str(path))

    def test_skill_frontmatter_is_portable(self):
        text = (ROOT / "skills/meshy-distribute/SKILL.md").read_text(encoding="utf-8")
        frontmatter = text.split("---", 2)[1]
        self.assertRegex(frontmatter, r"(?m)^name:\s*meshy-distribute\s*$")
        self.assertRegex(frontmatter, r"(?m)^description:\s*.+$")
        self.assertNotIn("allowed-tools:", frontmatter)


if __name__ == "__main__":
    unittest.main()
