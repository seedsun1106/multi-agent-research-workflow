#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static release checks for the multi-agent research workflow repository."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".txt", ".html", ".py", ".js", ".mjs", ".json", ".yaml", ".yml", ".gitignore"}
EXCLUDED_DIRS = {".git", "node_modules", "out", "__pycache__", ".venv", "venv"}
SKIP_NAMES = {".env", ".env.local"}

REQUIRED = [
    "README.md",
    "STATUS.md",
    "LICENSE",
    ".gitignore",
    "docs/README.md",
    "docs/architecture/project-overview-v1.0.md",
    "docs/evidence/research-verification-v1.0.md",
    "docs/evidence/frontend-delivery-verification-v1.0.md",
    "docs/quality/badcase-review-v1.0.md",
    "docs/proposals/visualization-bridge-v0.1.md",
    "docs/roles/README.md",
    "docs/contracts/json-field-contract-v1.0.md",
    "docs/templates/competitive-analysis-template-v1.0.md",
    "docs/planning/material-completion-checklist.md",
    "docs/planning/material-completion-checklist.docx",
    "docs/legacy/2026-11-04/README.md",
    "docs/legacy/2026-11-04/swimlane-refactor-report.html",
    "docs/legacy/2026-11-04/three-chains-report.html",
    "assets/legacy/original-workflow-v1.0.png",
    "assets/legacy/swimlane-refactored-v2.png",
    "assets/legacy/chain-1-single-product.png",
    "assets/legacy/chain-2-comparison.png",
    "assets/legacy/chain-3-interface.png",
    "tools/swimlane/swimlib.py",
    "tools/swimlane/gen_swimlane.py",
    "tools/swimlane/gen_chains.py",
    "tools/swimlane/build_report.py",
    "tools/swimlane/build_report2.py",
    "tools/swimlane/package.json",
    "tools/swimlane/render.mjs",
    "tools/verify_repo.py",
]

SENSITIVE_PATTERNS = [
    re.compile(r"(?i)(?<![A-Za-z0-9])[A-Za-z]:[\\/]"),
    re.compile(r"(?i)/U[s]ers/"),
    re.compile(r"(?i)clipboard[-_]images"),
    re.compile(r"蓝[\s]*天[\s]*白[\s]*云"),
    re.compile(r"(?i)\b(?:ghp_|github_pat_|sk-)[A-Za-z0-9_-]{16,}\b"),
    re.compile(r"(?i)\b(?:password|passwd|api[_-]?key|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}"),
    re.compile(r"\b(?:10|172|192|127)\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
]

LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(ROOT).parts):
            continue
        if path.name in SKIP_NAMES or path.name.startswith(".env."):
            continue
        files.append(path)
    return files


def check_required() -> list[str]:
    issues: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            issues.append(f"missing required file: {rel}")
    return issues


def check_sensitive(files: list[Path]) -> list[str]:
    issues: list[str] = []
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name != ".gitignore":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in SENSITIVE_PATTERNS:
            match = pattern.search(text)
            if match:
                line = text[: match.start()].count("\n") + 1
                issues.append(
                    f"sensitive pattern {pattern.pattern!r} in {path.relative_to(ROOT)}:{line}"
                )
                break
    return issues


def check_links(files: list[Path]) -> list[str]:
    issues: list[str] = []
    for path in files:
        if path.suffix.lower() != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                line = text[: match.start()].count("\n") + 1
                issues.append(
                    f"broken relative link {target!r} in {path.relative_to(ROOT)}:{line}"
                )
    return issues


def check_generated_placeholders(files: list[Path]) -> list[str]:
    issues: list[str] = []
    for path in files:
        if path.suffix.lower() not in {".md", ".html"}:
            continue
        text = path.read_text(encoding="utf-8")
        if "{{SVG}}" in text or "{{L1}}" in text or "{{STEPS}}" in text:
            issues.append(f"unresolved template placeholder in {path.relative_to(ROOT)}")
    return issues


def main() -> int:
    files = iter_files()
    issues = check_required()
    issues += check_sensitive(files)
    issues += check_links(files)
    issues += check_generated_placeholders(files)
    if issues:
        print(f"FAIL: {len(issues)} issue(s) found.")
        for issue in issues:
            print(f" - {issue}")
        return 1
    print(f"PASS: repository checks passed. Scanned {len(files)} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
