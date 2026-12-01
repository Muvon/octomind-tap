"""Exercise the message-based routing boundaries of the native Apple app skills."""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "agents"


class AppleSkillRouting(unittest.TestCase):
    def test_native_app_intents(self):
        skills = {
            "ios": ROOT / "developer/skills/programming-ios",
            "mac": ROOT / "developer/skills/programming-osx",
            "ux": ROOT / "designer/skills/design-apple-apps",
        }
        cases = [
            ("Build a native app for iOS", {"ios"}),
            ("Debug our iPad app after rotating mid-edit", {"ios"}),
            ("Bridge UIKit and SwiftUI views", {"ios"}),
            ("Profile an iPhone screen that stutters when scrolling", {"ios"}),
            ("Build a menu bar app for macOS", {"mac"}),
            ("Fix the focused document in our Mac desktop app", {"mac"}),
            ("Debug AppKit window restoration", {"mac"}),
            ("Review an iOS app and a macOS app side by side", {"ios", "mac", "ux"}),
            ("Adapt the iPad layout for smaller windows", {"ux"}),
            ("Critique the Mac toolbar with Apple HIG", {"ux"}),
            ("iPhone navigation design review", {"ux"}),
            ("Design a native app for iPhone", {"ux"}),
            ("Adapt our document toolbar for macOS", {"ux"}),
            ("Design a native iOS app for capturing notes", {"ux"}),
            ("Set up a macOS runner to build a Rust CLI", set()),
            ("Compare Swift on Linux and Go", set()),
            ("Review the iPhone advertising campaign", set()),
            ("Redesign the desktop website at mobile breakpoints", set()),
            ("Product brief: Mac owners and iPhone users", set()),
            ("Fix the build", set()),
        ]
        compiled = {}
        for key, directory in skills.items():
            header = (directory / "SKILL.md").read_text().split("---", 2)[1]
            rules = [line.strip() for line in header.split("rules:\n")[1].splitlines()]
            compiled[key] = []
            for line in rules:
                self.assertTrue(line.startswith("- match(") and line.endswith(")"), line)
                compiled[key].append(re.compile(line[len("- match("):-1]))
        for prompt, expected in cases:
            with self.subTest(prompt=prompt):
                self.assertEqual({k for k, rules in compiled.items() if any(r.search(prompt) for r in rules)}, expected)


if __name__ == "__main__":
    unittest.main()
