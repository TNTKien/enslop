#!/usr/bin/env python3
"""Validate Enslop's portable Agent Skills and Claude Code plugin manifests.

Uses only Python's standard library so contributors can run it on any system.
This is intentionally a focused repository check, not a full YAML parser.
"""

import json
from pathlib import Path
import re
import sys

from sync_spec import SKILL_NAMES, sync

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/enslop-max/scripts"))
from enslop import read_json
from presets import validate_preset
from slop_meter import load_catalog
SKILLS_DIR = ROOT / "skills"
EXPECTED = set(SKILL_NAMES)
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PATH_REF_PATTERN = re.compile(r"(?<![\w/])(?:references|scripts|assets)/[\w.\-/]+")
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^\s)]+)\)")


def check_references(folder: Path) -> list[str]:
    """Check the whole skill, including resources reached after loading SKILL.md."""
    errors = []
    for path in folder.rglob("*"):
        if path.is_symlink():
            errors.append(f"{folder.name}: symlinks are not portable: {path.relative_to(folder)}")
            continue
        if not path.is_file() or path.suffix != ".md":
            continue
        contents = path.read_text(encoding="utf-8-sig")
        targets = [(folder / ref, ref) for ref in PATH_REF_PATTERN.findall(contents)]
        for ref in LINK_PATTERN.findall(contents):
            if ref.startswith(("https://", "http://", "mailto:", "#")):
                continue
            targets.append((path.parent / ref.split("#", 1)[0], ref))
        for target, ref in targets:
            if not target.resolve().is_relative_to(folder.resolve()) or not target.is_file():
                errors.append(f"{folder.name}: missing or unsafe reference {ref} in {path.relative_to(folder)}")
    return errors


def check() -> list[str]:
    errors: list[str] = sync(check_only=True)
    try:
        catalog = load_catalog()
        ids = set()
        for path in sorted((ROOT / "presets").glob("*.json")):
            preset, _ = read_json(path)
            validate_preset(preset, catalog)
            if preset["id"] in ids or path.stem != preset["id"]:
                errors.append(f"Preset file {path.name} must have a unique matching ID")
            ids.add(preset["id"])
    except (OSError, ValueError) as exc:
        errors.append(f"Invalid community preset: {exc}")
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
        errors.extend(check_references(folder))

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
