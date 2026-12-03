"""Data-only community archetypes; no imports, hooks, or remote fetching."""

from copy import deepcopy
import re

FIELDS = {"preset_version", "specVersion", "id", "name", "author", "description", "ui", "copy", "motion", "rules"}


def validate_preset(data, catalog):
    if not isinstance(data, dict) or set(data) != FIELDS:
        raise ValueError("Preset must contain exactly: " + ", ".join(sorted(FIELDS)))
    if data["preset_version"] != "1.0" or data["specVersion"] != catalog["specVersion"]:
        raise ValueError("Preset requires preset_version 1.0 and specVersion 0.2")
    for field in FIELDS - {"rules"}:
        value = data[field]
        if not isinstance(value, str) or not value.strip() or len(value) > 4000:
            raise ValueError(f"Preset {field} must be nonempty text, at most 4000 characters")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", data["id"]) or len(data["id"]) > 64:
        raise ValueError("Preset ID must be a kebab-case slug of at most 64 characters")
    if data["id"] in {a["id"] for a in catalog["archetypes"]}:
        raise ValueError("Community presets cannot replace a built-in archetype")
    rules = data["rules"]
    known = {r["id"]: r["module"] for r in catalog["rules"]}
    if (not isinstance(rules, list) or not rules or not all(isinstance(r, str) for r in rules)
            or len(rules) != len(set(rules)) or not set(rules) <= set(known)):
        raise ValueError("Preset rules must be a nonempty list of unique known IDs")
    if {known[r] for r in rules} != {"ui", "copy", "motion"}:
        raise ValueError("Preset must describe rules for ui, copy and motion; scope narrows their use")


def extend_catalog(catalog, data):
    validate_preset(data, catalog)
    extended = deepcopy(catalog)
    extended["archetypes"].append({key: data[key] for key in ("id", "name", "ui", "copy", "motion", "rules")})
    extended["defaults"]["archetype"] = data["id"]
    return extended
