#!/usr/bin/env python3
"""Print a project's stack survey and living-docs inventory as one JSON object.

Usage: python3 -I docs_inventory.py [project-dir]   (default: the current directory)
Used by project-initializer (Steps 1, 1.5 and 5) and refresh-docs (finding the docs, line counts).
Read-only. Python 3.9+, standard library only.
"""
import json
import re
import sys
from pathlib import Path

SKIP = {"node_modules", "vendor", "dist", "build", ".git", ".next", "target", "coverage", ".venv", "venv",
        "__pycache__", ".turbo", "out"}
MANIFESTS = {"package.json", "go.mod", "pyproject.toml", "Gemfile", "pom.xml", "build.gradle", "build.gradle.kts",
             "Cargo.toml", "composer.json", "requirements.txt"}
# The event-broker libraries of project-initializer Step 1.5; a match is a dependency, not yet a call site.
BROKER = re.compile(r"kafkajs|@nestjs/microservices.*Kafka|node-rdkafka|confluent-kafka|@golevelup/nestjs-rabbitmq|"
                    r"amqplib|amqp-connection-manager|aio_pika|kombu|github\.com/segmentio/kafka-go|"
                    r"github\.com/streadway/amqp|github\.com/rabbitmq/amqp091-go")
BROKER_FILES = re.compile(r"package\.json|pyproject\.toml|requirements.*\.txt|go\.mod|Cargo\.toml")
IMPORT = re.compile(r"(?<!\S)@([\w./-]+\.md)\b")
IMPORTED_MAX = 200


def walk(root, depth=4):
    """Files up to `depth` levels down, never inside SKIP dirs."""
    out, level = [], [root]
    for _ in range(depth):
        nxt = []
        for d in level:
            try:
                entries = sorted(d.iterdir())
            except OSError:
                continue
            for e in entries:
                if e.is_dir() and e.name not in SKIP:
                    nxt.append(e)
                elif e.is_file():
                    out.append(e)
        level = nxt
    return out


def lines(path):
    data = path.read_bytes()
    return data.count(b"\n") + (0 if data.endswith(b"\n") or not data else 1)


def main(argv):
    root = Path(argv[1] if len(argv) > 1 else ".").resolve()
    if not root.is_dir():
        print(json.dumps({"error": "not a directory: %s" % root}))
        return 2
    found = walk(root)
    rel = lambda p: str(p.relative_to(root))
    incomplete = []

    broker = []
    for p in found:
        if BROKER_FILES.fullmatch(p.name):
            try:
                if BROKER.search(p.read_text(encoding="utf-8", errors="replace")):
                    broker.append(rel(p))
            except OSError:
                incomplete.append("%s: unreadable" % rel(p))

    docs = [root / n for n in ("CLAUDE.md", "AGENTS.md") if (root / n).is_file()]
    docs += sorted((root / "docs").glob("*.md"))
    docs += [p for p in found if p.name == "CONVENTIONS.md" and p.parent.name == "docs" and p.parent.parent != root]
    imports = []
    if (root / "CLAUDE.md").is_file():
        imports = list(dict.fromkeys(IMPORT.findall((root / "CLAUDE.md").read_text(encoding="utf-8",
                                                                                     errors="replace"))))
    living = []
    for p in docs:
        try:
            n = lines(p)
        except OSError:
            incomplete.append("%s: unreadable" % rel(p))
            continue
        living.append({"path": rel(p), "lines": n, "imported_by_claude_md": rel(p) in imports})

    print(json.dumps({
        "root": str(root),
        "manifests": [rel(p) for p in found if p.name in MANIFESTS or p.suffix == ".csproj"],
        "monorepo_dirs": [d for d in ("packages", "apps", "services") if (root / d).is_dir()],
        "event_broker_dependencies": broker,
        "living_docs": living,
        "claude_md_imports": imports,
        "imported_over_%d_lines" % IMPORTED_MAX: [d["path"] for d in living
                                                  if d["imported_by_claude_md"] and d["lines"] > IMPORTED_MAX],
        "incomplete": incomplete,
    }, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
