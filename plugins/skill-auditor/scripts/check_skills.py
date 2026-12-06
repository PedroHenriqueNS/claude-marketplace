#!/usr/bin/env python3
"""Check the mechanics of every SKILL.md under the given folders and print only the problems, as JSON.

Usage: python3 -I check_skills.py [folder ...]   (default: .claude/skills and ~/.claude/skills)
Checks: frontmatter present and closed; each top-level line is `key: value` (a plain value holding ": " or a tab
breaks YAML and silently disables the skill); `name` present, equal to the folder, 1-64 lowercase letters, digits
and single inner hyphens; `description` present and at most 1024 characters; SKILL.md at most 500 lines.
Read-only. Python 3.9+, standard library only. It does not judge whether a description triggers well.
"""
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
NAME_MAX, DESC_MAX, LINES_MAX = 64, 1024, 500
KEY = re.compile(r"([A-Za-z0-9_-]+):(.*)")


def frontmatter(text):
    """(fields, problems). Block scalars (`>-`, `|`) take their indented lines as the value."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, ["no frontmatter (first line is not ---)"]
    try:
        end = next(i for i, l in enumerate(lines[1:], 1) if l.strip() == "---")
    except StopIteration:
        return {}, ["frontmatter never closed with ---"]
    fields, problems, key = {}, [], None
    for n, line in enumerate(lines[1:end], 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\t" in line:
            problems.append("line %d: tab character (YAML refuses tabs in indentation)" % n)
        if line[0] in " \t":
            if key:
                fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        m = KEY.fullmatch(line)
        if not m:
            problems.append("line %d: not `key: value`, YAML may not parse" % n)
            key = None
            continue
        key, value = m.group(1), m.group(2).strip()
        if value[:1] in ("'", '"', ">", "|", "[", "{"):
            fields[key] = "" if value[:1] in (">", "|") else value.strip("'\"")
        else:
            if ": " in value or value.endswith(":"):
                problems.append("line %d: unquoted `%s` value holds \": \", YAML will not parse it; quote it" % (n, key))
            fields[key] = value
    return fields, problems


def check(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    fields, problems = frontmatter(text)
    name, desc = fields.get("name"), fields.get("description")
    if not name:
        problems.append("missing `name`")
    elif name != path.parent.name:
        problems.append("`name` %r differs from its folder %r" % (name, path.parent.name))
    elif len(name) > NAME_MAX or not NAME_RE.fullmatch(name):
        problems.append("`name` must be 1-%d lowercase letters, digits and single inner hyphens" % NAME_MAX)
    if not desc:
        problems.append("missing or empty `description`")
    elif len(desc) > DESC_MAX:
        problems.append("`description` is %d characters (max %d)" % (len(desc), DESC_MAX))
    n = len(text.splitlines())
    if n > LINES_MAX:
        problems.append("SKILL.md has %d lines (keep it under %d; move detail to references/)" % (n, LINES_MAX))
    return problems


def main(argv):
    roots = [Path(a).expanduser() for a in argv[1:]] or [Path(".claude/skills"), Path("~/.claude/skills").expanduser()]
    skills = sorted(p for r in roots if r.is_dir() for p in r.rglob("SKILL.md"))
    report, incomplete = [], []
    for p in skills:
        try:
            problems = check(p)
        except OSError:
            incomplete.append("%s: unreadable" % p)
            continue
        if problems:
            report.append({"skill": str(p), "problems": problems})
    print(json.dumps({"folders": [str(r) for r in roots if r.is_dir()],
                      "missing_folders": [str(r) for r in roots if not r.is_dir()],
                      "checked": len(skills), "with_problems": report, "incomplete": incomplete}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
