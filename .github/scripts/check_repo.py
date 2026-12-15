#!/usr/bin/env python3
"""Repository checks run in CI for the creativemyntra-linkedin marketplace.

The plugin itself lives in creativemyntra/linkedin-content-workflow; this
repository only lists it.

1. No credentials or private state files are tracked.
2. The marketplace file parses and points every plugin at a GitHub repo.
3. Every relative link in a Markdown file points at a file that exists.

Run from the repository root: python3 .github/scripts/check_repo.py
Exits 1 and lists every problem when a check fails.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),              # OpenAI-style keys
    re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}"),          # Anthropic keys
    re.compile(r"apify_api_[A-Za-z0-9]{20,}"),         # Apify tokens
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),         # GitHub tokens
    re.compile(r"AKIA[0-9A-Z]{16}"),                   # AWS access keys
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]
PRIVATE_PATHS = re.compile(r"(^|/)(\.env|linkedin-state/|approvals\.jsonl$|denylist\.txt$)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def tracked_files() -> list[pathlib.Path]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [ROOT / p for p in out.decode().split("\0") if p]


def check_secrets(files) -> list[str]:
    problems = []
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        if PRIVATE_PATHS.search(rel) and "/templates/" not in rel and not rel.endswith(".example"):
            problems.append(f"{rel}: private file is tracked")
            continue
        if f.suffix.lower() in {".png", ".jpg", ".ttf", ".otf", ".mp4", ".pdf", ".woff2"}:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                problems.append(f"{rel}: looks like a credential ({pat.pattern[:20]})")
    return problems


def check_marketplace() -> list[str]:
    try:
        data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        return [f".claude-plugin/marketplace.json: {exc}"]
    problems = []
    for key in ("name", "owner", "plugins"):
        if key not in data:
            problems.append(f"marketplace.json: missing {key}")
    for plugin in data.get("plugins", []):
        src = plugin.get("source")
        if not (isinstance(src, dict) and src.get("source") == "github"
                and re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", str(src.get("repo", "")))):
            problems.append(f"marketplace.json: plugin {plugin.get('name')} needs a github source with owner/repo")
        for key in ("name", "description", "version"):
            if not plugin.get(key):
                problems.append(f"marketplace.json: plugin {plugin.get('name')} has no {key}")
    return problems


def check_links(files) -> list[str]:
    problems = []
    for f in files:
        if f.suffix != ".md":
            continue
        text = re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)  # links shown as code are examples, not links
        for target in LINK.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            if not (f.parent / path).exists():
                problems.append(f"{f.relative_to(ROOT)}: broken link {target}")
    return problems


def main() -> int:
    files = [f for f in tracked_files() if f.exists()]
    checks = {
        "no credentials or private files": check_secrets(files),
        "marketplace file": check_marketplace(),
        "relative Markdown links": check_links(files),
    }
    failed = False
    for name, problems in checks.items():
        if problems:
            failed = True
            print(f"FAIL  {name}")
            for p in problems:
                print(f"      {p}")
        else:
            print(f"PASS  {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
