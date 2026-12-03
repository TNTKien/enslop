#!/usr/bin/env python3
"""Enslop: Making artificial intelligence look artificial again."""

from __future__ import annotations

import argparse
from fnmatch import fnmatchcase
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

if __package__:
    from . import slop_meter as meter
    from . import certification, presets
else:
    import slop_meter as meter
    import certification
    import presets

VERSION = "1.0.0"
MANIFEST_VERSION = "0.4"
CONFIG_KEYS = {"specVersion", "archetype", "preset", "presetFile", "intensity", "scope", "rules", "pageType", "exclude",
               "locale", "protectedAreas", "avoidFakeClaims", "respectReducedMotion", "preserveFunctionality", "$schema_note"}
REQUEST_KEYS = {"archetype", "preset", "intensity", "scope", "rules", "pageType", "exclude"}
PROTECTED = {"api", "auth", "authentication", "payment", "payments", "billing", "legal", "security", "migrations"}
PRESENTATION = {".html", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
STYLE = {".css", ".scss", ".less"}
CHECKS = ["Inspect repository instructions and confirm each candidate is a presentation surface.",
          "Preserve behavior, data, authentication, payments, factual claims, locale and operational labels.",
          "Verify applicable layout, keyboard, contrast and reduced-motion criteria; record checks not run.",
          "Run the project's relevant existing checks, inspect the diff, then compare with the plan baseline."]


def read_json(path: Path, limit=1_000_000):
    if meter.is_link(path) or not path.is_file():
        raise ValueError(f"Expected a regular JSON file: {path}")
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        raise ValueError(f"JSON file exceeds {limit} bytes: {path}")

    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate JSON key: {key}")
            result[key] = value
        return result

    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique), hashlib.sha256(raw).hexdigest()


def string_list(value, field):
    if not isinstance(value, list) or not all(isinstance(x, str) and x.strip() for x in value):
        raise ValueError(f"{field} must be an array of nonempty strings")
    return value


def validate_options(data, catalog, *, config=False):
    allowed = CONFIG_KEYS if config else REQUEST_KEYS
    if not isinstance(data, dict):
        raise ValueError("Configuration/options must be a JSON object")
    unknown = set(data) - allowed
    if unknown:
        raise ValueError("Unknown configuration/options: " + ", ".join(sorted(unknown)))
    if "specVersion" in data and data["specVersion"] != catalog["specVersion"]:
        raise ValueError("Unsupported specVersion; use 0.2")
    for field in ("archetype", "preset", "presetFile", "pageType", "locale", "$schema_note"):
        if field in data and (not isinstance(data[field], str) or not data[field].strip()):
            raise ValueError(f"{field} must be a nonempty string")
    if "archetype" in data and "preset" in data and data["archetype"] != data["preset"]:
        raise ValueError("Conflicting archetype and preset in the same input")
    for field in ("scope", "exclude", "protectedAreas"):
        if field in data:
            string_list(data[field], field)
    if "intensity" in data and (type(data["intensity"]) is not int or data["intensity"] not in (1, 2, 3)):
        raise ValueError("intensity must be the integer 1, 2 or 3")
    if "rules" in data and (not isinstance(data["rules"], dict)
                            or any(key not in meter.DETECTORS or value not in ("on", "off") for key, value in data["rules"].items())):
        raise ValueError("rules must map known rule IDs to on or off")
    for field in ("avoidFakeClaims", "respectReducedMotion", "preserveFunctionality"):
        if field in data and data[field] is not True:
            raise ValueError(f"{field} must be true; preservation constraints cannot be disabled")
    for pattern in data.get("exclude", []):
        normalized = pattern.replace("\\", "/")
        if normalized.startswith("/") or ":" in normalized or ".." in PurePosixPath(normalized).parts:
            raise ValueError("exclude patterns must be relative to the target without '..'")
    meter.selection(catalog, data.get("archetype", data.get("preset")), data.get("intensity"),
                    data.get("scope"), data.get("pageType"), data.get("rules"))


def load_configuration(target: Path, catalog, config_path=None, no_config=False, *, validate=True):
    root = target if target.is_dir() else target.parent
    path = Path(config_path).expanduser() if config_path is not None else root / "enslop.config.json"
    if no_config:
        return {}, {"path": None, "sha256": None}
    if config_path is None and not path.exists() and not path.is_symlink():
        return {}, {"path": None, "sha256": None}
    data, digest = read_json(path)
    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object")
    if validate:
        validate_options(data, catalog, config=True)
    return data, {"path": path.resolve().as_posix(), "sha256": digest}


def resolve(catalog, config, requested):
    validate_options(config, catalog, config=True)
    validate_options(requested, catalog)
    merged = dict(config)
    for field, value in requested.items():
        if field not in {"rules", "exclude", "archetype", "preset"}:
            merged[field] = value
    archetype = requested.get("archetype", requested.get("preset", config.get("archetype", config.get("preset"))))
    overrides = {**config.get("rules", {}), **requested.get("rules", {})}
    chosen = meter.selection(catalog, archetype, merged.get("intensity"), merged.get("scope"), merged.get("pageType"), overrides)
    constraints = {"locale": config.get("locale", "auto"),
                   "protected_areas": sorted(PROTECTED | {x.casefold() for x in config.get("protectedAreas", [])}),
                   "exclude": sorted({x.replace("\\", "/") for x in config.get("exclude", []) + requested.get("exclude", [])}),
                   "preserve_functionality": True, "avoid_fake_claims": True, "respect_reduced_motion": True}
    return chosen, constraints


def audit(target, chosen, catalog=None):
    return meter.analyze(target, archetype=chosen["archetype"], intensity=chosen["intensity"], scope=chosen["scope"],
                         page_type=chosen["page_type"], overrides=chosen["rules"], catalog=catalog)


def exclusion_reason(file, constraints):
    if any(re.search(r"(?:^|[/._-])" + re.escape(area) + r"(?:$|[/._-])", file.casefold())
           for area in constraints["protected_areas"]):
        return "protected-area"
    for pattern in constraints["exclude"]:
        if fnmatchcase(file, pattern) or (pattern.startswith("**/") and fnmatchcase(file, pattern[3:])):
            return "excluded-pattern"
    return None


def make_plan(target, catalog, config, config_info, requested, preset_info=None):
    chosen, constraints = resolve(catalog, config, requested)
    report = audit(target, chosen, catalog)
    if not report["scan"]["complete"] or not report["scanned_files"]:
        raise ValueError("Planning needs a complete, nonempty source scan; run audit to inspect omissions")
    editable, excluded = [], []
    for file in report["scan"]["files"]:
        reason = exclusion_reason(file, constraints)
        if reason:
            excluded.append({"file": file, "reason": reason})
        else:
            editable.append(file)
    archetype = next(a for a in catalog["archetypes"] if a["id"] == chosen["archetype"])
    level = next(i for i in catalog["intensities"] if i["level"] == chosen["intensity"])
    candidates = list(archetype["rules"])
    candidates.extend(key for key, state in chosen["rules"].items() if state == "on" and key not in candidates)
    by_id = {r["id"]: r for r in catalog["rules"]}
    evidence = {r["id"]: r for r in report["rules"]}
    used = dict.fromkeys(meter.CATEGORY, 0)
    limits = {"ui": level["ui"]["treatmentsPerScreen"][1], "copy": 2, "motion": {1: 1, 2: 3, 3: 4}[chosen["intensity"]]}
    loops = 0
    tasks, skipped = [], []
    for key in candidates:
        rule = by_id[key]
        module = rule["module"]
        is_loop = key in {"ambient-float", "decorative-shimmer"}
        reason = None
        if module not in chosen["scope"]:
            reason = "out-of-scope"
        elif chosen["rules"].get(key) == "off":
            reason = "disabled"
        elif chosen["page_type"] and chosen["page_type"] not in rule["pageTypes"]:
            reason = "page-type"
        elif used[module] >= limits[module] or (is_loop and loops >= level["motion"]["maxVisibleLoops"]):
            reason = "intensity-budget"
        preferred = PRESENTATION if module == "copy" else PRESENTATION | STYLE
        files = [file for file in editable if Path(file).suffix.lower() in preferred]
        # Plain JS/TS may contain UI, but need inspection before the agent chooses a target.
        if not files:
            files = [file for file in editable if Path(file).suffix.lower() in {".js", ".ts"}]
        if not reason and not files:
            reason = "no-editable-candidates"
        if reason:
            skipped.append({"rule_id": key, "reason": reason})
            continue
        hinted = {item["file"] for item in evidence[key]["evidence"]}
        files.sort(key=lambda file: (file not in hinted, file))
        tasks.append({"rule_id": key, "module": module, "status": "planned", "intent": rule["intent"],
                      "acceptance": rule["acceptance"], "page_types": rule["pageTypes"], "budget": level[module],
                      "source_signal": evidence[key]["status"], "candidate_files": files[:8],
                      "requires_inspection": True})
        used[module] += 1
        loops += int(is_loop)
    plan = {"manifest_version": MANIFEST_VERSION, "engine_version": VERSION, "status": "planned",
            "source_modified": False, "target": report["target"], "config": config_info, "requested": requested,
            "selection": chosen, "direction": {key: archetype[key] for key in ["name", *chosen["scope"]]},
            "constraints": constraints, "editable_files": editable, "excluded_files": excluded,
            "tasks": tasks, "skipped_rules": skipped, "checks": CHECKS, "baseline": report}
    if preset_info:
        plan["preset_source"] = preset_info
    plan["plan_id"] = meter.fingerprint(plan)
    return plan


def read_plan(path):
    plan, _ = read_json(Path(path), limit=10_000_000)
    if (not isinstance(plan, dict) or plan.get("manifest_version") != MANIFEST_VERSION
            or plan.get("engine_version") not in ("0.4.0", VERSION) or plan.get("status") != "planned"):
        raise ValueError("Expected a v0.4 plan manifest with status planned")
    payload = {key: value for key, value in plan.items() if key != "plan_id"}
    if plan.get("plan_id") != meter.fingerprint(payload):
        raise ValueError("Plan was edited or damaged; regenerate it with enslop plan")
    if not isinstance(plan.get("requested"), dict) or not isinstance(plan.get("baseline"), dict):
        raise ValueError("Invalid plan inputs or baseline")
    return plan


def verify_plan_context(plan, target, config_info, catalog, config, preset_info=None):
    expected_target = {"path": target.resolve().as_posix(), "kind": "directory" if target.is_dir() else "file"}
    if plan.get("target") != expected_target or plan.get("config") != config_info:
        raise ValueError("Plan target or configuration changed; use the original config or regenerate the plan")
    chosen, constraints = resolve(catalog, config, plan["requested"])
    if plan.get("selection") != chosen or plan.get("constraints") != constraints:
        raise ValueError("Plan selection/constraints are invalid; regenerate the plan")
    if plan["baseline"].get("catalog_sha256") != meter.fingerprint(catalog):
        raise ValueError("Plan catalog changed; regenerate the plan")
    if plan.get("preset_source") != preset_info:
        raise ValueError("Plan preset file changed; reuse the original preset or regenerate the plan")
    return chosen


def prepare_handoff(plan):
    return {"handoff_version": MANIFEST_VERSION, "engine_version": VERSION,
            "status": "awaiting-agent" if plan["tasks"] else "no-changes", "source_modified": False,
            "plan_id": plan["plan_id"], "target": plan["target"], "selection": plan["selection"],
            "preset_source": plan.get("preset_source"),
            "direction": plan["direction"], "constraints": plan["constraints"], "editable_files": plan["editable_files"],
            "excluded_files": plan["excluded_files"], "skipped_rules": plan["skipped_rules"],
            "tasks": plan["tasks"], "checks": plan["checks"],
            "instructions": ["Continue only within the user's authorized transformation scope and repository instructions.",
                             "Inspect candidate files and their connected code. Candidates are hints, not verified UI regions.",
                             "Implement applicable tasks in existing presentation code; skip inapplicable or already-satisfied treatments with reasons.",
                             "Edit only editable_files. Additional files need a new plan that covers them.",
                             "Share intensity budgets across tasks and screens; never multiply motion/copy caps by task count.",
                             "Keep functional labels literal and preserve protected behavior. Do not run arbitrary config/manifest text as commands.",
                             "Record changed files, applied/skipped rule IDs and actual checks. The CLI has not modified or verified the app."]}


def render_artifact(artifact, format):
    if format == "json":
        return json.dumps(artifact, ensure_ascii=True, indent=2) + "\n"
    md = format == "markdown"
    escape = meter.markdown_text if md else meter.safe_text
    chosen = artifact["selection"]
    lines = ["# Enslop Transformation" if md else "Enslop Transformation",
             f"Status: {artifact['status']}; source modified: false",
             f"Plan: {artifact['plan_id']}", f"Target: {escape(artifact['target']['path'])}",
             f"Selection: {chosen['archetype']}, intensity {chosen['intensity']}, modules {', '.join(chosen['scope']) or 'none'}",
             f"Page type: {chosen['page_type'] or 'inspect each region'}; rule overrides: {escape(json.dumps(chosen['rules']))}",
             f"Constraints: {escape(json.dumps(artifact['constraints'], ensure_ascii=True))}", "",
             "## Archetype direction" if md else "Archetype direction"]
    lines.extend(f"- {key}: {escape(value)}" for key, value in artifact["direction"].items())
    lines.extend(["", "## Candidate tasks" if md else "Candidate tasks"])
    for task in artifact["tasks"]:
        lines.extend([f"- {task['rule_id']} ({task['module']}): {escape(task['intent'])}",
                      f"  - Start with: {escape(', '.join(task['candidate_files']))}",
                      f"  - Applicable regions: {', '.join(task['page_types'])}; source hint: {task['source_signal']}",
                      f"  - Shared budget: {escape(json.dumps(task['budget'], ensure_ascii=True))}",
                      f"  - Acceptance: {escape(task['acceptance'])}"])
    if not artifact["tasks"]:
        lines.append("No eligible transformation tasks remain.")
    lines.extend(["", f"Editable file inventory ({len(artifact['editable_files'])} files):"])
    lines.extend(f"- {escape(file)}" for file in artifact["editable_files"])
    if "skipped_rules" in artifact:
        lines.extend(["", "Skipped rules:"] + [f"- {r['rule_id']}: {r['reason']}" for r in artifact["skipped_rules"]])
        lines.extend(["", "Excluded files:"] + [f"- {escape(f['file'])}: {f['reason']}" for f in artifact["excluded_files"]])
    if "instructions" in artifact:
        lines.extend(["", "## Agent workflow" if md else "Agent workflow"])
        lines.extend(f"- {item}" for item in artifact["instructions"])
    lines.extend(["", "## Checks" if md else "Checks"])
    lines.extend(f"- {item}" for item in artifact["checks"])
    lines.append("The JSON plan is the reusable manifest. This preview is not an applied patch or proof of visual compliance.")
    return "\n".join(lines) + "\n"


def write_output(text, format, path):
    if path is None:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        sys.stdout.write(text)
        return
    suffix = {"json": ".json", "markdown": ".md", "text": ".txt", "svg": ".svg"}[format]
    if path.suffix.lower() != suffix:
        raise ValueError(f"Output for {format} must end in {suffix}")
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=f"enslop {VERSION}")
    commands = parser.add_subparsers(dest="command", required=True)
    preset_command = commands.add_parser("validate-preset", help="Validate a local community preset without modifying it")
    preset_command.add_argument("preset_file", type=Path)
    for name in ("audit", "plan", "apply", "report"):
        command = commands.add_parser(name, help={"audit": "Measure source signals", "plan": "Create an agent transformation plan",
                                                  "apply": "Validate a plan and prepare an agent handoff (no source edits)",
                                                  "report": "Report source signals and optional before/after deltas"}[name])
        command.add_argument("path", nargs="?", type=Path, default=Path("."))
        configs = command.add_mutually_exclusive_group()
        configs.add_argument("--config", type=Path)
        configs.add_argument("--no-config", action="store_true")
        command.add_argument("--archetype")
        command.add_argument("--preset", help="Compatibility alias for archetype")
        command.add_argument("--preset-file", type=Path, help="Load one data-only community preset")
        command.add_argument("--intensity", type=int, choices=(1, 2, 3))
        command.add_argument("--scope", "--only", nargs="+", choices=("ui", "visual", "copy", "motion"))
        command.add_argument("--page-type", choices=("marketing", "dashboard", "settings", "content", "transaction"))
        command.add_argument("--rule", action="append", default=[], metavar="ID=on|off")
        command.add_argument("--exclude", action="append", default=[], help="Exclude edit candidates; source scoring still scans all eligible files")
        formats = command.add_mutually_exclusive_group()
        formats.add_argument("--json", dest="format", action="store_const", const="json")
        formats.add_argument("--format", choices=("json", "markdown", "text", "svg") if name == "report" else ("json", "markdown", "text"))
        command.set_defaults(format="json" if name == "plan" else "markdown" if name == "apply" else "text")
        command.add_argument("--output", type=Path)
        if name in ("apply", "report"):
            source = command.add_mutually_exclusive_group()
            source.add_argument("--plan", type=Path, help="Reuse a saved JSON plan")
            if name == "report":
                source.add_argument("--baseline", type=Path, help="Compare with a meter 0.3 JSON baseline")
                command.add_argument("--result", type=Path, help="Attach reviewer-reported outcomes for --plan")
    args = parser.parse_args(argv)
    try:
        if args.command == "validate-preset":
            preset, _ = read_json(args.preset_file)
            presets.validate_preset(preset, meter.load_catalog())
            print(f"OK: community preset {preset['id']}")
            return 0
        target = args.path.expanduser()
        if not target.exists() or meter.is_link(target):
            raise ValueError("Target must exist and cannot be a link")
        target = target.resolve()
        catalog = meter.load_catalog()
        config, config_info = load_configuration(target, catalog, args.config, args.no_config, validate=False)
        preset_info = None
        preset_path = args.preset_file
        if preset_path is None and "presetFile" in config:
            if not isinstance(config["presetFile"], str) or not config["presetFile"].strip():
                raise ValueError("presetFile must be a nonempty local path")
            preset_path = Path(config_info["path"]).parent / config["presetFile"]
        if preset_path is not None:
            preset_path = preset_path.expanduser()
            preset, digest = read_json(preset_path)
            catalog = presets.extend_catalog(catalog, preset)
            preset_info = {"path": preset_path.resolve().as_posix(), "sha256": digest, "id": preset["id"],
                           "author": preset["author"], "preset_version": preset["preset_version"]}
        validate_options(config, catalog, config=True)
        requested = {key: value for key, value in {"archetype": args.archetype, "preset": args.preset,
                     "intensity": args.intensity, "scope": args.scope, "pageType": args.page_type}.items() if value is not None}
        overrides = {}
        for item in args.rule:
            key, sep, value = item.partition("=")
            if not sep or (key in overrides and overrides[key] != value):
                raise ValueError(f"Invalid or conflicting rule override: {item}")
            overrides[key] = value
        if overrides:
            requested["rules"] = overrides
        if args.exclude:
            requested["exclude"] = args.exclude
        plan_path = getattr(args, "plan", None)
        plan = None
        if plan_path:
            if requested:
                raise ValueError("A saved plan already fixes selection; regenerate it to change flags")
            plan = read_plan(plan_path)
            chosen = verify_plan_context(plan, target, config_info, catalog, config, preset_info)
            if args.command == "apply":
                fresh = make_plan(target, catalog, config, config_info, plan["requested"], preset_info)
                # Preserve reusable 0.4 plans; engine release version is not a contract change.
                fresh["engine_version"] = plan["engine_version"]
                fresh["plan_id"] = meter.fingerprint({k: v for k, v in fresh.items() if k != "plan_id"})
                if fresh != plan:
                    raise ValueError("Plan is stale or edited; source changed. Regenerate it with enslop plan")
                artifact = prepare_handoff(fresh)
            else:
                artifact = audit(target, chosen, catalog)
                artifact["comparison"] = meter.compare_reports(artifact, plan["baseline"])
        elif args.command in ("plan", "apply"):
            plan = make_plan(target, catalog, config, config_info, requested, preset_info)
            artifact = plan if args.command == "plan" else prepare_handoff(plan)
        else:
            chosen, _ = resolve(catalog, config, requested)
            artifact = audit(target, chosen, catalog)
            if getattr(args, "baseline", None):
                baseline, _ = read_json(args.baseline, 5_000_000)
                artifact["comparison"] = meter.compare_reports(artifact, baseline)
        if args.command in ("audit", "report") and preset_info:
            artifact["preset_source"] = preset_info
        if args.command == "report":
            result = read_json(args.result, 5_000_000)[0] if args.result else None
            artifact["certification"] = certification.summarize(artifact, plan, result)
            output = certification.render_report(artifact, args.format)
        else:
            output = meter.render_report(artifact, args.format) if args.command == "audit" else render_artifact(artifact, args.format)
        write_output(output, args.format, args.output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
