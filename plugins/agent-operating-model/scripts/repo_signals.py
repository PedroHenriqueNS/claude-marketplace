#!/usr/bin/env python3
"""Print a repo's sizing signals as one JSON object (setup-operating-model, Step 1).

Usage: python3 -I repo_signals.py [repo-dir]   (default: the current directory)
Read-only. Python 3.9+, standard library only. Every signal is a path relative to the repo, so the
proposal can cite it. Risk signals (auth, personal data, payments, legal text) are judged by reading, not here.
"""
import json
import subprocess
import sys
from pathlib import Path

SKIP = {"node_modules", "vendor", "dist", "build", ".git", ".next", "target", "coverage", ".venv", "venv",
        "__pycache__", ".turbo", "out"}
CODE = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".go", ".rs", ".rb", ".java", ".kt", ".kts", ".cs",
        ".php", ".swift", ".scala", ".vue", ".svelte", ".astro", ".c", ".h", ".cpp", ".hpp", ".sql", ".sh", ".css",
        ".scss", ".html", ".dart", ".ex", ".exs", ".lua"}
MANIFESTS = {"package.json", "go.mod", "pyproject.toml", "Gemfile", "pom.xml", "build.gradle", "build.gradle.kts",
             "Cargo.toml", "composer.json"}
WORKSPACE = ["pnpm-workspace.yaml", "turbo.json", "nx.json", "go.work", "lerna.json"]
APP_PARENTS = ["apps", "packages", "services"]
DOCS = ["AGENTS.md", "CLAUDE.md", "docs/PRD.md", "docs/ROADMAP.md", "docs/CONVENTIONS.md", "docs/ARCHITECTURE.md"]
DELIVERY = [".github/workflows", ".gitlab-ci.yml", "Dockerfile", "infra", "terraform", "k8s", "helm", "fly.toml",
            "vercel.json", "wrangler.toml", "wrangler.jsonc"]
NON_CODE = ["marketing", "legal", "content", "design", "brand", "docs/marketing"]
MAX_BYTES = 2_000_000


def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout if r.returncode == 0 else None


def files(root):
    """Repo-relative paths: git's tracked and untracked-but-not-ignored files, else a walk. SKIP dirs never count."""
    listed = git(root, "ls-files", "--cached", "--others", "--exclude-standard")
    if listed is not None:
        paths = [Path(p) for p in listed.splitlines() if p]
    else:
        paths = [p.relative_to(root) for p in root.rglob("*") if p.is_file()]
    return sorted(p for p in paths if not SKIP.intersection(p.parts) and (root / p).is_file())


def area(path):
    parts = path.parts
    if len(parts) == 1:
        return "."
    if parts[0] in APP_PARENTS and len(parts) > 2:
        return parts[0] + "/" + parts[1]
    return parts[0]


def is_workspace_manifest(root, path):
    if path.name in WORKSPACE:
        return True
    try:
        text = (root / path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    if path.name == "package.json":
        try:
            return "workspaces" in json.loads(text)
        except ValueError:
            return False
    return path.name == "Cargo.toml" and "[workspace]" in text


def main(argv):
    root = Path(argv[1] if len(argv) > 1 else ".").resolve()
    if not root.is_dir():
        print(json.dumps({"error": "not a directory: %s" % root}))
        return 2
    paths = files(root)
    incomplete, volume = [], {}
    for p in paths:
        if p.suffix.lower() not in CODE:
            continue
        try:
            data = (root / p).read_bytes()
        except OSError:
            incomplete.append("%s: unreadable" % p)
            continue
        if len(data) > MAX_BYTES or b"\0" in data[:8192]:
            incomplete.append("%s: skipped (binary or over %d bytes)" % (p, MAX_BYTES))
            continue
        a = volume.setdefault(area(p), {"files": 0, "lines": 0})
        a["files"] += 1
        a["lines"] += data.count(b"\n") + (0 if data.endswith(b"\n") or not data else 1)
    manifests = [str(p) for p in paths if p.name in MANIFESTS or p.suffix == ".csproj"]
    commits = git(root, "rev-list", "--count", "--since=8 weeks ago", "HEAD")
    agents = sorted(str(p.relative_to(root)) for p in (root / ".claude" / "agents").glob("*.md"))
    operating_model = [str(p) for p in paths if p.name == "OPERATING-MODEL.md"]
    print(json.dumps({
        "root": str(root),
        "git": commits is not None,
        "manifests": manifests,
        "workspace_manifests": [str(p) for p in paths if is_workspace_manifest(root, p)],
        "app_dirs": sorted(str(d.relative_to(root)) for parent in APP_PARENTS
                           for d in (root / parent).glob("*") if d.is_dir() and d.name not in SKIP),
        "code_volume_by_area": dict(sorted(volume.items())),
        "code_volume_total": {"files": sum(a["files"] for a in volume.values()),
                              "lines": sum(a["lines"] for a in volume.values())},
        "docs_present": [d for d in DOCS if (root / d).is_file()],
        "delivery_present": [d for d in DELIVERY if (root / d).exists()]
                            + sorted(p.name for p in root.glob("docker-compose*.y*ml")),
        "non_code_present": [d for d in NON_CODE if (root / d).is_dir()],
        "agent_setup": {"agents": agents, "operating_model": operating_model,
                        "update_mode": bool(agents or operating_model)},
        "commits_last_8_weeks": int(commits) if commits and commits.strip().isdigit() else None,
        "incomplete": incomplete,
    }, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
