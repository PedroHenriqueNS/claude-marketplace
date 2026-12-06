"""The read-only data scripts of agent-operating-model, project-initializer and skill-auditor."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGINS = Path(__file__).resolve().parent.parent / "plugins"
SIGNALS = PLUGINS / "agent-operating-model" / "scripts" / "repo_signals.py"
INVENTORY = PLUGINS / "project-initializer" / "scripts" / "docs_inventory.py"
SKILLS = PLUGINS / "skill-auditor" / "scripts" / "check_skills.py"


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(script), *map(str, args)], capture_output=True, text=True,
                       timeout=60)
    return r.returncode, json.loads(r.stdout)


def write(root, rel, text):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


class RepoSignals(unittest.TestCase):
    def test_areas_volume_and_signals(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "package.json", '{"workspaces": ["apps/*"]}')
            write(d, "apps/web/src/a.ts", "1\n2\n3\n")
            write(d, "apps/api/main.py", "x = 1")
            write(d, "apps/web/node_modules/dep/i.js", "skipped\n" * 50)
            write(d, "infra/main.tf", "")
            write(d, "docs/PRD.md", "# PRD\n")
            write(d, ".claude/agents/lead-web.md", "x")
            code, out = run(SIGNALS, d)
        self.assertEqual(code, 0)
        self.assertEqual(out["code_volume_by_area"], {"apps/api": {"files": 1, "lines": 1},
                                                      "apps/web": {"files": 1, "lines": 3}})
        self.assertEqual(out["workspace_manifests"], ["package.json"])
        self.assertEqual(out["app_dirs"], ["apps/api", "apps/web"])
        self.assertEqual(out["docs_present"], ["docs/PRD.md"])
        self.assertEqual(out["delivery_present"], ["infra"])
        self.assertTrue(out["agent_setup"]["update_mode"])
        self.assertFalse(out["git"])
        self.assertIsNone(out["commits_last_8_weeks"])

    def test_not_a_directory(self):
        code, out = run(SIGNALS, "/no/such/dir")
        self.assertEqual(code, 2)
        self.assertIn("error", out)


class DocsInventory(unittest.TestCase):
    def test_docs_imports_and_broker(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "CLAUDE.md", "@AGENTS.md\n- @docs/CONVENTIONS.md\nmail me@x.md is not an import\n")
            write(d, "AGENTS.md", "line\n" * 201)
            write(d, "docs/CONVENTIONS.md", "a\nb\n")
            write(d, "api/docs/CONVENTIONS.md", "a\n")
            write(d, "api/package.json", '{"dependencies": {"kafkajs": "2"}}')
            write(d, "node_modules/x/package.json", '{"dependencies": {"amqplib": "1"}}')
            code, out = run(INVENTORY, d)
        self.assertEqual(code, 0)
        self.assertEqual(out["claude_md_imports"], ["AGENTS.md", "docs/CONVENTIONS.md"])
        self.assertEqual(out["event_broker_dependencies"], ["api/package.json"])
        self.assertEqual(out["imported_over_200_lines"], ["AGENTS.md"])
        docs = {x["path"]: x["lines"] for x in out["living_docs"]}
        self.assertEqual(docs, {"CLAUDE.md": 3, "AGENTS.md": 201, "docs/CONVENTIONS.md": 2,
                                "api/docs/CONVENTIONS.md": 1})


class CheckSkills(unittest.TestCase):
    def test_reports_only_broken_skills(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "good/SKILL.md", "---\nname: good\ndescription: >-\n  Use when testing.\n---\nBody\n")
            write(d, "bad/SKILL.md", "---\nname: other\ndescription: Use when: things break\n---\n")
            write(d, "open/SKILL.md", "---\nname: open\n")
            write(d, "long/SKILL.md", "---\nname: long\ndescription: ok\n---\n" + "x\n" * 501)
            code, out = run(SKILLS, d)
        self.assertEqual(code, 0)
        self.assertEqual(out["checked"], 4)
        problems = {Path(r["skill"]).parent.name: r["problems"] for r in out["with_problems"]}
        self.assertEqual(sorted(problems), ["bad", "long", "open"])
        self.assertTrue(any("differs from its folder" in p for p in problems["bad"]))
        self.assertTrue(any("holds" in p for p in problems["bad"]))
        self.assertEqual(problems["open"], ["frontmatter never closed with ---", "missing `name`",
                                            "missing or empty `description`"])
        self.assertTrue(problems["long"][0].startswith("SKILL.md has 505 lines"))

    def test_this_repo_skills_pass(self):
        code, out = run(SKILLS, PLUGINS)
        self.assertEqual(out["with_problems"], [])
        self.assertGreater(out["checked"], 60)


class ScriptFiles(unittest.TestCase):
    def test_skill_commands_resolve(self):
        command = re.compile(r'python3 -I "\$\{CLAUDE_PLUGIN_ROOT\}/(scripts/[^"]+\.py)"')
        for script in (SIGNALS, INVENTORY, SKILLS):
            plugin = script.parent.parent
            found = [p for p in (plugin / "skills").rglob("SKILL.md") if script.name in p.read_text(encoding="utf-8")]
            with self.subTest(script=script.name):
                self.assertTrue(found)
                for skill in found:
                    for rel in command.findall(skill.read_text(encoding="utf-8")):
                        self.assertTrue((plugin / rel).is_file(), rel)

    def test_ascii(self):
        for script in (SIGNALS, INVENTORY, SKILLS):
            with self.subTest(script=script.name):
                self.assertTrue(script.read_bytes().isascii())


if __name__ == "__main__":
    unittest.main()
