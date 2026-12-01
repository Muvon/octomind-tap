"""Exercise the message-based routing boundaries of the native Apple app skills."""
import re
import subprocess
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "agents"


class AppleSkillRouting(unittest.TestCase):
    def test_roles_and_skill_scoped_tools(self):
        """Follow the declared handoff and resolve the real base manifests, not fixtures."""
        tap = ROOT.parent
        assistant = (ROOT / "assistant/default.toml").read_text()
        developer = (ROOT / "developer/default.toml").read_text()
        self.assertRegex(assistant, r"(?m)^# Uses: \*$")
        uses = re.search(r"(?m)^# Uses: (.*)$", developer)[1].split(", ")
        self.assertIn("designer", uses)
        fetch_tools = tomllib.loads((tap / "capabilities/webfetch/default.toml").read_text())["roles"]["mcp"]["allowed_tools"]
        swift_deps = tomllib.loads((tap / "capabilities/programming-swift/default.toml").read_text())["deps"]["require"]
        self.assertTrue(fetch_tools)
        self.assertTrue(swift_deps)
        for role, skills in {"developer": ["programming-ios", "programming-osx", "programming-swift"],
                             "designer": ["design-apple-apps"]}.items():
            manifest = tomllib.loads((ROOT / role / "default.toml").read_text())
            self.assertIn("webfetch", manifest["capabilities"])
            self.assertNotIn("programming-swift", manifest["capabilities"])
            resolved = tomllib.loads(subprocess.check_output([tap / "bin/load", role], text=True))
            self.assertTrue(set(fetch_tools) <= set(resolved["roles"][0]["mcp"]["allowed_tools"]))
            self.assertTrue(set(swift_deps).isdisjoint(resolved["deps"]["require"]))
            for skill in skills:
                front = (ROOT / role / "skills" / skill / "SKILL.md").read_text().split("---", 2)[1]
                self.assertNotRegex(front, r"(?m)^domains:")
                caps = re.search(r"(?m)^capabilities: (.+)$", front)
                self.assertEqual("programming-swift" in (caps[1].split() if caps else []), role == "developer")

    def test_native_app_intents(self):
        skills = {
            "ios": ROOT / "developer/skills/programming-ios",
            "swift": ROOT / "developer/skills/programming-swift",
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
            ("Compare Swift on Linux and Go", {"swift"}),
            ("Implement a Swift function", {"swift"}),
            ("Build an iOS app in Swift", {"ios", "swift"}),
            ("Review a macOS app using Swift", {"mac", "ux", "swift"}),
            ("Taylor Swift concert poster", set()),
            ("We need a swift response", set()),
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
                pattern, sep, guard = line.partition(") file(")
                if sep:
                    self.assertEqual(guard, "Package.swift)")
                    line = pattern + ")"
                self.assertTrue(line.startswith("- match(") and line.endswith(")"), line)
                compiled[key].append((re.compile(line[len("- match("):-1]), bool(sep)))
        for prompt, expected in cases:
            with self.subTest(prompt=prompt):
                self.assertEqual({k for k, rules in compiled.items()
                                  if any(r.search(prompt) for r, guarded in rules if not guarded)}, expected)
        for prompt, expected in [("Fix the build", True), ("Implement a parser", True),
                                 ("Suggest lunch nearby", False)]:
            with self.subTest(prompt=prompt, project="Package.swift"):
                self.assertEqual(any(r.search(prompt) for r, _ in compiled["swift"]), expected)


if __name__ == "__main__":
    unittest.main()
