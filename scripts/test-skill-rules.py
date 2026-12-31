#!/usr/bin/env python3
"""Check that both skill linters reject activation rules that never fire or miss capital letters."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
DESCRIPTION = (
    "Checks the activation rules of a skill, so that a rule Octomind cannot use fails in the lint and not silently "
    "at runtime."
)

sys.path.insert(0, str(ROOT / "scaffolds/tap/root/scripts"))
import check


class SkillRules(unittest.TestCase):
    def lint(self, rules, error=None):
        with TemporaryDirectory() as tmp:
            skill = Path(tmp) / "agents/writer/skills/sample/SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text(
                f"---\nname: sample\ntitle: Sample Skill\ndescription: {DESCRIPTION}\nlicense: Apache-2.0\n"
                + "rules:\n" + "".join(f"  - {rule}\n" for rule in rules) + "---\n\n## Overview\n\nText.\n",
                encoding="utf-8",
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

    def reject(self, error, *rules):
        for rule in rules:
            with self.subTest(rule):
                self.lint([rule], error)

    def accept(self, *rules):
        for rule in rules:
            with self.subTest(rule):
                self.lint([rule])

    def test_patterns_rust_cannot_compile_fail(self):
        self.reject(
            "RULE_BAD_PATTERN",
            r"match((?i)stl to step(?!\s+through))",
            r"match((?i)(?=deploy)app)",
            r"match((?i)(?<=the )app)",
            r"match((?i)(?<!the )app)",
            r"match((?i)(?>deploy)app)",
            r"match((?i)(deploy) \1)",
            r"match((?i)deploy\Z)",
            r"match((?i)deploy {name})",
            r"match((?i)deploy{})",
            r"match((?i)deploy\0)",
            r"match((?i)deploy[)",
            r"match((?i)[[(]deploy)",
            r"match((?i)*deploy)",
            r"match((?i)deploy{3,2})",
            r"content(deploy) grep(tokio(?!-util), Cargo.toml)",
        )

    def test_patterns_that_only_look_unsupported_pass(self):
        self.accept(
            r"match((?i)\(\?=deploy\))",
            r"match((?i)[(?=]deploy)",
            r"match((?i)[^]]deploy|\[deploy)",
            r"match((?i)[[:alpha:]]+ deploy)",
            r"match((?i)(\w?=deploy))",
            r"match((?i)deploy\\1)",
            r"match((?i)deploy \{name\})",
            r"match((?i)o{2}|o{2,}|o{2,3})",
            r"match((?i)\p{L}+ deploy)",
            r"match((?i)(?<verb>deploy))",
            r"match(\b(?i)deploy)",
            r'content(react) grep("react"\s*:, package.json)',
            r"content(rust) grep(a{1,2}, src/**/*.rs)",
        )

    def test_lower_case_patterns_need_a_case_flag(self):
        self.reject("RULE_CASE", r"match(\breview this\b)", r"match(\b(US|USA) law\b)", r"match(закон)")
        self.accept(
            r"match((?i)\breview this\b)",
            r"match((?is)review.this)",
            r"match(\bSTRIDE\b)",
            r"match(\bAIR\s+\d{4}\b)",
            r"match((?i)\b(?-i:US) law\b)",
            r"match((?-i:ReAct))",
            r"match(กฎหมาย)",
        )

    def test_unreadable_rules_fail(self):
        self.reject("RULE_UNPARSED", "deploy", "content(deploy", "content(deploy) file", "content()", "match( )")
        self.accept("content(deploy)", "content(c++)", "content(deploy) file(*.tf)", "content(deploy)  # the usual word")

    def test_workspace_only_and_unknown_checks_fail(self):
        self.reject("RULE_NO_INTENT", "file(Cargo.toml)")
        self.reject("RULE_UNKNOWN_CHECK", "contents(deploy)")
        self.accept("session(nightly)", "file(Cargo.toml) content(rust)")

    def test_every_bad_line_is_reported(self):
        self.lint(["content(deploy)", r"match((?i)a(?!b))"], "RULE_BAD_PATTERN")
        self.lint([r"match((?i)a(?!b))", "match(deploy)"], "RULE_CASE")


if __name__ == "__main__":
    unittest.main()
