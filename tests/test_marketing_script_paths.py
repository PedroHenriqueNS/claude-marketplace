"""The commands in the marketing-skills Markdown must point at scripts that exist in an installed plugin."""

import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins" / "marketing-skills"
COMMAND = re.compile(r'python3 -I "(<this file\'s folder>|\$\{CLAUDE_PLUGIN_ROOT\})/([^"]+\.py)"')


class ScriptPaths(unittest.TestCase):
    def test_every_mention_of_a_script_is_a_command_that_resolves(self):
        users = {}
        for file in sorted((PLUGIN / "skills").rglob("*.md")):
            text = file.read_text(encoding="utf-8")
            mentions = len(re.findall(r"scripts/(?:calc|check_pages)\.py", text))
            commands = COMMAND.findall(text)
            with self.subTest(file=str(file.relative_to(PLUGIN))):
                self.assertEqual(len(commands), mentions)
                for root, path in commands:
                    # Claude Code replaces the variable in SKILL.md only; references are read as plain files.
                    self.assertEqual(root.startswith("$"), file.name == "SKILL.md")
                    base = PLUGIN if root.startswith("$") else file.parent
                    script = (base / path).resolve()
                    self.assertEqual(script.parent, PLUGIN / "scripts")
                    self.assertTrue(script.is_file())
                    users.setdefault(script.name, set()).add(file.relative_to(PLUGIN / "skills").parts[0])
        self.assertEqual(users, {
            "calc.py": {"ab-testing", "ads", "marketing-plan"},
            "check_pages.py": {"ai-seo", "programmatic-seo", "schema", "seo-audit", "site-architecture"},
        })


class ScriptFiles(unittest.TestCase):
    def test_scripts_are_ascii(self):
        # An editing tool once turned escapes like the BOM's into invisible characters (docs/PITFALLS.md).
        for script in (PLUGIN / "scripts").glob("*.py"):
            with self.subTest(script=script.name):
                self.assertTrue(script.read_bytes().isascii())


if __name__ == "__main__":
    unittest.main()
