#!/usr/bin/env python3
"""Validate Enslop's portable Agent Skills and Claude Code plugin manifests.

Uses only Python's standard library so contributors can run it on any system.
This is intentionally a focused repository check, not a full YAML parser.
"""

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
EXPECTED = {"enslop-ui", "enslop-copy", "enslop-motion", "enslop-max"}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PATH_REF_PATTERN = re.compile(r"(?<![\w/])(?:references|scripts|assets)/[\w.\-/]+")


def check() -> list[str]:
    errors: list[str] = []
    found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()} if SKILLS_DIR.is_dir() else set()
    if found != EXPECTED:
        errors.append(f"Expected exactly {sorted(EXPECTED)} skills; found {sorted(found)}")

    for name in sorted(found):
        folder = SKILLS_DIR / name
        entry = folder / "SKILL.md"
        if not entry.is_file():
            errors.append(f"Missing {entry.relative_to(ROOT)}")
            continue
        contents = entry.read_text(encoding="utf-8-sig")
        if not contents.startswith("---\n"):
            errors.append(f"{name}: SKILL.md must begin with YAML frontmatter")
            continue
        segments = contents.split("---\n", 2)
        if len(segments) < 3 or not segments[2].strip():
            errors.append(f"{name}: missing closing delimiter or instructions")
            continue
        frontmatter, body = segments[1], segments[2]
        # Portable subset for the four Enslop skills: flat, single-line name/description.
        fields = {}
        for line in frontmatter.splitlines():
            match = re.match(r"^([a-z][a-z-]*):\s*(.+?)\s*$", line)
            if match:
                fields[match.group(1)] = match.group(2).strip("\"'")
        if fields.get("name") != name or not NAME_PATTERN.fullmatch(name) or len(name) > 64:
            errors.append(f"{name}: name must match folder and Agent Skills slug rules")
        desc = fields.get("description", "")
        if not 1 <= len(desc) <= 1024:
            errors.append(f"{name}: description must be 1..1024 characters")
        if any(key not in {"name", "description"} for key in fields):
            errors.append(f"{name}: unsupported frontmatter keys in Enslop portable subset")
        if "/home/oai/" in contents:
            errors.append(f"{name}: environment-specific path in SKILL.md")
        for rel in PATH_REF_PATTERN.findall(body):
            candidate = (folder / rel).resolve()
            if not candidate.is_relative_to(folder.resolve()) or not candidate.is_file():
                errors.append(f"{name}: missing or unsafe relative reference {rel}")

    plugin_path = ROOT / ".claude-plugin/plugin.json"
    marketplace_path = ROOT / ".claude-plugin/marketplace.json"
    try:
        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
        if plugin.get("name") != "enslop":
            errors.append("Claude plugin name must be enslop")
        if marketplace.get("name") != "enslop":
            errors.append("Claude marketplace name must be enslop")
        if not any(p.get("name") == "enslop" and p.get("source", {}).get("repo") == "TNTKien/enslop" for p in marketplace.get("plugins", [])):
            errors.append("Claude marketplace must publish the Enslop GitHub plugin")
    except (OSError, ValueError, AttributeError) as exc:
        errors.append(f"Invalid Claude plugin metadata: {exc}")
    return errors


if __name__ == "__main__":
    issues = check()
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}", file=sys.stderr)
        sys.exit(1)
    print(f"OK: {len(EXPECTED)} Agent Skills are portable and distribution metadata is valid")
