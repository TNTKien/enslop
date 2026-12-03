#!/usr/bin/env python3
"""Validate and bundle the canonical Slop Specification into each standalone skill."""

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/enslop-max/scripts"))
from presets import validate_preset
SKILL_NAMES = ("enslop-ui", "enslop-copy", "enslop-motion", "enslop-max")
SPEC_FILES = ("slop-specification.md", "slop-catalog.json", "community-presets.md", "certification.md")
MODULES = {"ui", "copy", "motion"}
PAGE_TYPES = {"marketing", "dashboard", "settings", "content", "transaction"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def validate_catalog(data) -> list[str]:
    """Check the IDs, references and budgets agents depend on, without dependencies."""
    errors = []
    if not isinstance(data, dict):
        return ["Catalog must be a JSON object"]
    if data.get("specVersion") != "0.2":
        errors.append("Catalog specVersion must be 0.2")

    def records(field):
        items = data.get(field)
        if not isinstance(items, list) or not items or not all(isinstance(x, dict) for x in items):
            errors.append(f"{field} must be a nonempty list of objects")
            return []
        ids = [item.get("id") for item in items]
        if any(not isinstance(key, str) or not SLUG.fullmatch(key) for key in ids):
            errors.append(f"{field} require kebab-case IDs")
        elif len(ids) != len(set(ids)):
            errors.append(f"{field} contain duplicate IDs")
        return items

    def text_fields(item, fields, label):
        for field in fields:
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{label}: {field} must be nonempty text")

    def string_list(value):
        return isinstance(value, list) and bool(value) and all(isinstance(x, str) for x in value)

    rules = records("rules")
    rule_ids = {r["id"] for r in rules if isinstance(r.get("id"), str)}
    for rule in rules:
        label = f"Rule {rule.get('id')}"
        text_fields(rule, ("intent", "acceptance"), label)
        if rule.get("module") not in ("ui", "copy", "motion"):
            errors.append(f"{label}: unknown module")
        pages = rule.get("pageTypes")
        if not string_list(pages) or not set(pages) <= PAGE_TYPES or len(pages) != len(set(pages)):
            errors.append(f"{label}: invalid pageTypes")

    archetypes = records("archetypes")
    archetype_ids = {a["id"] for a in archetypes if isinstance(a.get("id"), str)}
    for archetype in archetypes:
        label = f"Archetype {archetype.get('id')}"
        text_fields(archetype, ("name", "ui", "copy", "motion"), label)
        refs = archetype.get("rules")
        if not string_list(refs) or not set(refs) <= rule_ids or len(refs) != len(set(refs)):
            errors.append(f"{label}: rules must be unique known IDs")
        else:
            modules = {r.get("module") for r in rules if r.get("id") in refs and isinstance(r.get("module"), str)}
            if modules != MODULES:
                errors.append(f"{label}: needs rules for ui, copy and motion")

    intensities = data.get("intensities")
    if not isinstance(intensities, list) or not all(isinstance(x, dict) for x in intensities):
        intensities = []
    levels = [x.get("level") for x in intensities]
    if levels != [1, 2, 3] or any(type(level) is not int for level in levels):
        errors.append("Intensities must be ordered integer levels 1, 2, 3")
    budgets = []
    for intensity in intensities:
        label = f"Intensity {intensity.get('level')}"
        text_fields(intensity, ("name",), label)
        ui, copy, motion = (intensity.get(key) for key in ("ui", "copy", "motion"))
        if not all(isinstance(x, dict) for x in (ui, copy, motion)):
            errors.append(f"{label}: requires ui, copy and motion budgets")
            continue
        text_fields(copy, ("direction",), label)
        text_fields(motion, ("direction",), label)
        ui_range = ui.get("treatmentsPerScreen")
        caps = [copy.get("maxBuzzwordsPerSection"), motion.get("maxVisibleLoops"), motion.get("maxHoverLiftPx")]
        if (not isinstance(ui_range, list) or len(ui_range) != 2
                or any(type(x) is not int or x < 0 for x in ui_range + caps)
                or ui_range[0] > ui_range[1]):
            errors.append(f"{label}: budgets must be nonnegative integers with an ordered UI range")
        else:
            budgets.append(ui_range + caps)
    if any(any(a > b for a, b in zip(before, after)) for before, after in zip(budgets, budgets[1:])):
        errors.append("Intensity budgets must not decrease at higher levels")
    if budgets and budgets[0][3] != 0:
        errors.append("Intensity 1 must not enable ambient loops")

    defaults = data.get("defaults")
    if not isinstance(defaults, dict):
        errors.append("Catalog requires defaults")
    elif (not isinstance(defaults.get("archetype"), str) or defaults["archetype"] not in archetype_ids
            or type(defaults.get("intensity")) is not int or defaults["intensity"] not in (1, 2, 3)):
        errors.append("Defaults must select a known archetype and intensity")
    return errors


def load_sources(root: Path) -> dict[str, str]:
    sources = {name: (root / "spec" / name).read_text(encoding="utf-8") for name in SPEC_FILES}
    sources["community-preset.example.json"] = (root / "presets/paperclip-productivity.json").read_text(encoding="utf-8")
    errors = validate_catalog(json.loads(sources["slop-catalog.json"]))
    if not errors:
        validate_preset(json.loads(sources["community-preset.example.json"]), json.loads(sources["slop-catalog.json"]))
    if not sources["slop-specification.md"].strip():
        errors.append("Specification instructions must not be empty")
    if errors:
        raise ValueError("; ".join(errors))
    return sources


def sync(root: Path = ROOT, *, check_only: bool = False) -> list[str]:
    try:
        sources = load_sources(root)
    except (OSError, ValueError) as exc:
        return [f"Invalid canonical specification: {exc}"]
    errors = []
    for skill in SKILL_NAMES:
        folder = root / "skills" / skill
        if not (folder / "SKILL.md").is_file():
            errors.append(f"Missing skill {skill}")
            continue
        for name, contents in sources.items():
            target = folder / "references" / name
            if target.is_symlink() or not target.resolve().is_relative_to(folder.resolve()):
                errors.append(f"{skill}: unsafe specification bundle {name}")
                continue
            if check_only:
                if not target.is_file() or target.read_text(encoding="utf-8") != contents:
                    errors.append(f"{skill}: missing or stale {name}; run python scripts/sync_spec.py")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(contents, encoding="utf-8", newline="\n")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check bundled copies without writing files")
    args = parser.parse_args()
    problems = sync(check_only=args.check)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        sys.exit(1)
    print("OK: Slop Specification 0.2 is valid and bundled in all four skills")
