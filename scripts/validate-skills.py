#!/usr/bin/env python3
"""Fail-closed, deterministic checks for the published skill backup."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "AGENTS.md", "CHANGELOG.md",
    "skills/self-check-validation/SKILL.md",
    "scripts/sync-notion.py", "scripts/validate-skills.py",
    ".github/workflows/validate.yml", ".github/workflows/sync-notion.yml",
    "tests/test_release_gate.py",
]
MANDATORY = [
    "## Mandatory Release Gate (Fail = Block Release)",
    "if any required test fails, is not run, or lacks valid evidence",
    "Release only after all required checks pass with evidence",
    "## Risk modes",
    "## Token efficiency",
    "Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b)",
]
def validate():
    errors = []
    for path in REQUIRED:
        if not (ROOT / path).is_file():
            errors.append(f"Missing required file: {path}")
    skill_file = ROOT / "skills/self-check-validation/SKILL.md"
    if skill_file.exists():
        content = skill_file.read_text(encoding="utf-8")
        for value in MANDATORY:
            if value not in content:
                errors.append(f"Missing mandatory skill clause: {value}")
        if "Reference: Untitled" in content:
            errors.append("Notion mention unresolved")
        if "notion.com/431edb2a848a81469e94c27dd4ca694f" not in content:
            errors.append("Missing canonical Notion source")
    return errors

if __name__ == "__main__":
    errors = validate()
    for error in errors:
        print(f"FAIL: {error}", file=sys.stderr)
    if errors:
        sys.exit(1)
    print("PASS: required files and release-gate clauses present")
