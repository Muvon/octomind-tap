#!/usr/bin/env python3
"""Check that both skill linters reject source lists, and live pages that are dated or lack a trigger."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
DESCRIPTION = (
    "Checks a skill body for source lists and for live pages that never say when to open them, so that every line "
    "sent to the model is useful."
)
LINK = "- Prices: https://example.com/prices\n"


sys.path.insert(0, str(ROOT / "scaffolds/tap/root/scripts"))
import check


class SkillSources(unittest.TestCase):
    def lint(self, body, error=None):
        with TemporaryDirectory() as tmp:
            skill = Path(tmp) / "agents/writer/skills/sample/SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text(
                f"---\nname: sample\ntitle: Sample Skill\ndescription: {DESCRIPTION}\nlicense: Apache-2.0\n---\n\n{body}"
            )
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/lint-skills.py"), str(skill), tmp], text=True, capture_output=True
            )
            scaffold_errors = []
            check.validate_skill(skill, Path(tmp), scaffold_errors)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, int(error is not None), output)
        if error:
            self.assertIn(error, output)
            self.assertIn(error, "\n".join(scaffold_errors))
        else:
            self.assertEqual(scaffold_errors, [])

    def test_source_lists_fail(self):
        for heading in ("## References", "## Composition / References", "## Sources", "## Further reading"):
            with self.subTest(heading):
                self.lint(f"## Overview\n\nText.\n\n{heading}\n\n{LINK}", "BODY_HAS_SOURCE_LIST")

    def test_headings_about_sources_pass(self):
        self.lint("## Overview\n\nText.\n\n### Sources\n\nSearch complaint threads first, then reviews.\n")

    def test_heading_inside_code_passes(self):
        self.lint("## Overview\n\n```markdown\n## References\n```\n")

    def test_live_pages_need_a_trigger(self):
        self.lint(f"## Overview\n\nText.\n\n## Live pages\n\n{LINK}", "LIVE_PAGES_NO_TRIGGER")
        self.lint(f"## Overview\n\nText.\n\n## Live pages\n\nOpen the page before you quote a price.\n\n{LINK}")

    def test_live_pages_reject_articles(self):
        intro = "## Overview\n\nText.\n\n## Live pages\n\nOpen the page before you quote a limit.\n\n"
        for url in ("https://example.com/blog/new-limit", "https://blog.example.com/limit", "https://example.com/news/limit"):
            with self.subTest(url):
                self.lint(f"{intro}- [Limit]({url})\n", "LIVE_PAGES_ARTICLE")
        for url in ("https://www.irs.gov/newsroom/limits", "https://news.ycombinator.com/newsguidelines.html"):
            with self.subTest(url):
                self.lint(f"{intro}- [Limit]({url})\n")


if __name__ == "__main__":
    unittest.main()
