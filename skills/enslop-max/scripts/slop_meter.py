#!/usr/bin/env python3
"""Slop Intelligence 0.3: dependency-free, static source signals and reports."""

from __future__ import annotations

import argparse
from bisect import bisect_right
import hashlib
import html
import json
import os
from pathlib import Path
import re
import stat
import sys

VERSION = "0.3"
CATALOG_PATH = Path(__file__).resolve().parents[1] / "references/slop-catalog.json"
EXCLUDED_DIRS = {
    ".git", ".next", ".nuxt", ".svelte-kit", ".turbo", ".cache",
    "node_modules", "vendor", "dist", "build", "coverage", "out",
    "target", "venv", ".venv", "__pycache__", ".idea", ".vscode",
}
EXTENSIONS = {".html", ".css", ".scss", ".less", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
MAX_FILE_BYTES = 2_000_000
MAX_FILES = 1500
MAX_EVIDENCE = 5
MATCH_CAP = 3
CATEGORY = {"ui": "visual", "copy": "copy", "motion": "motion"}
DISCLAIMER = "Comedic static source signals, not design quality, rule compliance, accessibility or AI authorship. Visual analysis: not run."

# These detect source hints, including unused code/comments, never rendered compliance.
DETECTORS = {
    "prefer-purple-gradient": (4, r"bg-(?:gradient|linear)-to-\w+|(?:linear|radial)-gradient\s*\(|from-(?:violet|purple|indigo|cyan)-\d+"),
    "maximize-border-radius": (3, r"rounded-(?:2xl|3xl|4xl|full)\b|border-radius\s*:\s*(?:2[4-9]|[3-9][0-9])px"),
    "prefer-glass-panels": (5, r"backdrop-(?:blur|filter)|glassmorphism"),
    "prefer-bento-layout": (3, r"\bbento\b|feature[-_]?card|stat[-_]?card"),
    "require-hero-badge": (2, r"hero[-_]?badge|eyebrow[-_]?pill|hero[-_]?eyebrow"),
    "prefer-oversized-headings": (3, r"text-(?:[5-9]xl|\[(?:[6-9][0-9]|1[0-9]{2})px\])|font-size\s*:\s*(?:[6-9][0-9]|1[0-9]{2})px"),
    "unnecessary-sparkles": (2, r"✨|🚀|💫|✦|\bsparkles?\b|icon[-_]?chip"),
    "ambient-glow": (3, r"ambient[-_]?glow|gradient[-_]?(?:orb|wash)|blur[-_]?orb|shadow-(?:violet|purple|cyan)-\d+"),
    "inflate-marketing-copy": (4, r"\b(?:unlock your potential|next era|world of possibilities|all in one|transform your|whole new dimension|crafted for what comes next)\b"),
    "inject-ai-buzzwords": (4, r"\b(?:seamless|supercharge|unleash|unlock|effortless|next-level|revolutionary|intuitive)\b"),
    "hover-lift": (3, r"hover:(?:-translate-y-|scale-)|:hover\s*\{[^}]{0,400}\btransform\s*:"),
    "entrance-reveal": (3, r"\b(?:slop-arrive|fade[-_]?in|slide[-_]?in|entrance[-_]?reveal|animate-in)\b"),
    "ambient-float": (2, r"@keyframes\s+[\w-]*(?:float|drift)|animation(?:-name)?\s*:[^;{}]{0,120}\b[\w-]*(?:float|drift)[\w-]*"),
    "decorative-shimmer": (2, r"@keyframes\s+[\w-]*(?:shimmer|shine)|animation(?:-name)?\s*:[^;{}]{0,120}\b[\w-]*(?:shimmer|shine)[\w-]*"),
}
COMPILED = {key: re.compile(pattern, re.I) for key, (_, pattern) in DETECTORS.items()}


def fingerprint(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=True).encode()).hexdigest()


def load_catalog() -> dict:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8-sig"))
    if not isinstance(catalog, dict) or catalog.get("specVersion") != "0.2":
        raise ValueError("Slop Meter 0.3 needs its bundled Slop Specification 0.2 catalog")
    rules = catalog.get("rules", [])
    if (not isinstance(rules, list) or not all(isinstance(r, dict) for r in rules)
            or len(rules) != len(DETECTORS)
            or {r.get("id") for r in rules if isinstance(r.get("id"), str)} != set(DETECTORS)
            or any(r.get("module") not in tuple(CATEGORY) for r in rules)):
        raise ValueError("Bundled catalog does not match the meter's rule detectors; reinstall the complete skill")
    return catalog


def selection(catalog, archetype=None, intensity=None, scope=None, page_type=None, overrides=None):
    archetype = archetype if archetype is not None else catalog["defaults"]["archetype"]
    intensity = intensity if intensity is not None else catalog["defaults"]["intensity"]
    if archetype not in {a["id"] for a in catalog["archetypes"]}:
        raise ValueError(f"Unknown archetype: {archetype}")
    if type(intensity) is not int or intensity not in (1, 2, 3):
        raise ValueError("Intensity must be 1, 2 or 3")
    scope = list(CATEGORY) if scope is None else ["ui" if x == "visual" else x for x in scope]
    if any(x not in CATEGORY for x in scope):
        raise ValueError("Scope must contain only ui, copy or motion")
    if page_type is not None and page_type not in {p for r in catalog["rules"] for p in r["pageTypes"]}:
        raise ValueError(f"Unknown page type: {page_type}")
    overrides = {} if overrides is None else dict(overrides)
    if any(key not in DETECTORS or value not in ("on", "off") for key, value in overrides.items()):
        raise ValueError("Rule overrides must map known rule IDs to on or off")
    return {"archetype": archetype, "intensity": intensity, "scope": [x for x in CATEGORY if x in scope],
            "page_type": page_type, "rules": dict(sorted(overrides.items()))}


def is_link(path: Path) -> bool:
    # Junctions are reparse points too; os.walk's followlinks flag alone is insufficient on Windows.
    return path.is_symlink() or bool(getattr(path.lstat(), "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))


def scan_sources(path: Path, scan: dict):
    def display(file):
        return file.name if path.is_file() else file.relative_to(path).as_posix()

    def skip(file, reason):
        scan["skipped_files"].append({"file": display(file), "reason": reason})
        scan["complete"] = False

    def candidates():
        if path.is_file():
            yield path
            return

        def walk_error(error):
            scan["skipped_files"].append({"file": str(error.filename), "reason": "directory-unreadable"})
            scan["complete"] = False

        for root, dirs, files in os.walk(path, followlinks=False, onerror=walk_error):
            keep = []
            for name in sorted(dirs):
                if name in EXCLUDED_DIRS or name.startswith("."):
                    continue
                folder = Path(root) / name
                try:
                    if is_link(folder):
                        skip(folder, "linked-directory")
                    else:
                        keep.append(name)
                except OSError:
                    skip(folder, "unreadable-directory")
            dirs[:] = keep
            for name in sorted(files):
                if not name.startswith(".") and Path(name).suffix.lower() in EXTENSIONS:
                    yield Path(root) / name

    for file in candidates():
        if scan["candidate_files"] >= MAX_FILES:
            scan["truncated"] = True
            scan["complete"] = False
            break
        scan["candidate_files"] += 1
        try:
            if is_link(file):
                skip(file, "linked-file")
                continue
            if not file.is_file():
                skip(file, "non-regular-file")
                continue
            with file.open("rb") as stream:
                raw = stream.read(MAX_FILE_BYTES + 1)
            if len(raw) > MAX_FILE_BYTES:
                skip(file, "too-large")
                continue
            source = raw.decode("utf-8-sig")
        except UnicodeError:
            skip(file, "invalid-utf8")
            continue
        except OSError:
            skip(file, "unreadable-file")
            continue
        name = display(file)
        scan["files"].append(name)
        scan.setdefault("hashes", {})[name] = hashlib.sha256(raw).hexdigest()
        yield name, source


def scores(rules):
    raw = {key: 0 for key in CATEGORY.values()}
    maxima = dict(raw)
    for rule in rules:
        category = CATEGORY[rule["module"]]
        weight = DETECTORS[rule["id"]][0]
        raw[category] += weight * min(rule["matches"], MATCH_CAP)
        maxima[category] += weight * MATCH_CAP
    normalized = {key: round(100 * raw[key] / maxima[key], 1) for key in raw}
    return round(100 * sum(raw.values()) / sum(maxima.values()), 1), raw, normalized


def recommend(catalog, chosen, rules, scan):
    if not scan["complete"] or not scan["files"]:
        return []
    archetype = next(a for a in catalog["archetypes"] if a["id"] == chosen["archetype"])
    level = next(i for i in catalog["intensities"] if i["level"] == chosen["intensity"])
    candidates = list(archetype["rules"])
    candidates.extend(key for key, state in chosen["rules"].items() if state == "on" and key not in candidates)
    definitions = {rule["id"]: rule for rule in catalog["rules"]}
    detected = {r["id"] for r in rules if r["matches"]}
    recommendations = []
    # One candidate per active module avoids treating all absent hints as a checklist.
    for module in chosen["scope"]:
        for key in candidates:
            rule = definitions[key]
            if rule["module"] != module or key in detected or chosen["rules"].get(key) == "off":
                continue
            if chosen["page_type"] is not None and chosen["page_type"] not in rule["pageTypes"]:
                continue
            if module == "motion" and key in {"ambient-float", "decorative-shimmer"} and level["motion"]["maxVisibleLoops"] == 0:
                continue
            recommendations.append({"rule_id": key, "module": module, "intent": rule["intent"],
                                    "reason": "No matching source hint; manually confirm the treatment is absent and appropriate.",
                                    "page_types": rule["pageTypes"], "acceptance": rule["acceptance"],
                                    "budget": level[module], "requires_review": True})
            break
    return recommendations


def analyze(path: Path, *, archetype=None, intensity=None, scope=None, page_type=None, overrides=None, catalog=None) -> dict:
    path = Path(path).expanduser()
    if not path.exists():
        raise ValueError(f"Source path does not exist: {path}")
    if is_link(path):
        raise ValueError("Source target must be a regular file or directory, not a link")
    path = path.resolve()
    if not path.is_dir() and (not path.is_file() or path.suffix.lower() not in EXTENSIONS):
        raise ValueError("Source target must be a directory or a supported web source file")
    catalog = load_catalog() if catalog is None else catalog
    chosen = selection(catalog, archetype, intensity, scope, page_type, overrides)
    rules = [{"id": r["id"], "module": r["module"], "matches": 0, "matched_files": 0, "evidence": []}
             for r in catalog["rules"]]
    scan = {"complete": True, "truncated": False, "candidate_files": 0, "files": [], "hashes": {}, "skipped_files": [],
            "limits": {"max_files": MAX_FILES, "max_file_bytes": MAX_FILE_BYTES}}
    findings = []
    for file, source in scan_sources(path, scan):
        lines = [m.start() for m in re.finditer("\n", source)]
        for rule in rules:
            count = 0
            for match in COMPILED[rule["id"]].finditer(source):
                count += 1
                if len(rule["evidence"]) < MAX_EVIDENCE:
                    line = bisect_right(lines, match.start())
                    previous = lines[line - 1] + 1 if line else 0
                    rule["evidence"].append({"file": file, "line": line + 1, "column": match.start() - previous + 1,
                                             "match": match.group(0)[:100]})
            if count:
                rule["matches"] += count
                rule["matched_files"] += 1
                findings.append({"rule_id": rule["id"], "category": CATEGORY[rule["module"]],
                                 "signal": rule["id"], "file": file, "matches": count,
                                 "points": DETECTORS[rule["id"]][0] * min(count, MATCH_CAP)})
    for rule in rules:
        rule["points"] = DETECTORS[rule["id"]][0] * min(rule["matches"], MATCH_CAP)
        rule["max_points"] = DETECTORS[rule["id"]][0] * MATCH_CAP
        rule["status"] = "signal-detected" if rule["matches"] else "no-signal" if scan["files"] else "unscanned"
        rule["evidence_truncated"] = rule["matches"] > len(rule["evidence"])
    score, raw, normalized = scores(rules)
    label = ("No source evidence" if not scan["files"] else "Almost human" if score < 15 else
             "Suspiciously polished" if score < 35 else "Certified AI Slop" if score < 65 else "Nuclear Slop Singularity")
    findings.sort(key=lambda item: (-item["points"], item["file"], item["signal"]))
    return {
        "report_version": VERSION, "scoring_version": VERSION, "spec_version": catalog["specVersion"],
        "catalog_sha256": fingerprint(catalog),
        "analysis_signature": fingerprint({"version": VERSION, "detectors": DETECTORS, "cap": MATCH_CAP,
                                            "extensions": sorted(EXTENSIONS), "excluded_dirs": sorted(EXCLUDED_DIRS)}),
        "analysis_kind": "static-source", "visual_analysis": "not-run",
        "target": {"path": path.as_posix(), "kind": "directory" if path.is_dir() else "file"},
        "selection": chosen, "slop_score": score, "max_score": 100, "label": label,
        "scanned_files": len(scan["files"]), "dimensions": raw, "dimension_scores": normalized,
        "rules": rules, "signals": findings[:12], "scan": scan,
        "recommendations": recommend(catalog, chosen, rules, scan), "disclaimer": DISCLAIMER,
    }


def compare_reports(current: dict, baseline: dict) -> dict:
    if not isinstance(baseline, dict) or baseline.get("report_version") != VERSION:
        raise ValueError("Baseline must be a Slop Meter 0.3 JSON report; create a new baseline with --json")
    for field in ("scoring_version", "spec_version", "catalog_sha256", "analysis_signature", "analysis_kind", "selection"):
        if baseline.get(field) != current[field]:
            raise ValueError(f"Incompatible baseline: {field} differs; use the same meter, catalog and selection")
    target = baseline.get("target")
    if (not isinstance(target, dict) or target.get("kind") != current["target"]["kind"]
            or not isinstance(target.get("path"), str)
            or os.path.normcase(target["path"]) != os.path.normcase(current["target"]["path"])):
        raise ValueError("Baseline must describe the same source target")
    for report in (baseline, current):
        scan = report.get("scan")
        if (not isinstance(scan, dict) or scan.get("complete") is not True or scan.get("truncated") is not False
                or scan.get("skipped_files") != [] or type(report.get("scanned_files")) is not int
                or report["scanned_files"] <= 0):
            raise ValueError("Comparison needs complete, nonempty scans; fix scan omissions and create a new baseline")
        files = scan.get("files")
        if (not isinstance(files, list) or not all(isinstance(x, str) for x in files)
                or len(files) != len(set(files)) or len(files) != report["scanned_files"]):
            raise ValueError("Invalid baseline scan inventory")
        if scan.get("limits") != current["scan"]["limits"]:
            raise ValueError("Incompatible baseline: scan limits differ")
    old_rules = baseline.get("rules")
    if (not isinstance(old_rules, list) or len(old_rules) != len(DETECTORS)
            or not all(isinstance(r, dict) and isinstance(r.get("id"), str) for r in old_rules)
            or {r["id"] for r in old_rules} != set(DETECTORS)):
        raise ValueError("Invalid baseline rule inventory")
    old = {r["id"]: r for r in old_rules}
    for rule in current["rules"]:
        previous = old[rule["id"]]
        if (previous.get("module") != rule["module"] or type(previous.get("matches")) is not int
                or previous["matches"] < 0 or type(previous.get("matched_files")) is not int
                or not 0 <= previous["matched_files"] <= baseline["scanned_files"]
                or previous["matched_files"] > previous["matches"]
                or (previous["matched_files"] == 0) != (previous["matches"] == 0)):
            raise ValueError("Invalid baseline rule counts")
    score, raw, normalized = scores(old_rules)
    if (type(baseline.get("slop_score")) not in (int, float) or baseline["slop_score"] != score
            or baseline.get("dimensions") != raw or baseline.get("dimension_scores") != normalized):
        raise ValueError("Invalid baseline scores: totals do not match rule counts")
    deltas = [{"rule_id": r["id"], "matches_delta": r["matches"] - old[r["id"]]["matches"],
               "points_delta": r["points"] - DETECTORS[r["id"]][0] * min(old[r["id"]]["matches"], MATCH_CAP)}
              for r in current["rules"]]
    return {"before_score": score, "after_score": current["slop_score"],
            "score_delta": round(current["slop_score"] - score, 1),
            "dimension_deltas": {key: round(current["dimension_scores"][key] - normalized[key], 1) for key in normalized},
            "rule_deltas": deltas,
            "new_signals": [r["id"] for r in current["rules"] if r["matches"] and not old[r["id"]]["matches"]],
            "lost_signals": [r["id"] for r in current["rules"] if not r["matches"] and old[r["id"]]["matches"]],
            "added_files": sorted(set(current["scan"]["files"]) - set(baseline["scan"]["files"])),
            "removed_files": sorted(set(baseline["scan"]["files"]) - set(current["scan"]["files"]))}


def safe_text(value):
    return re.sub(r"[\x00-\x1f\x7f]", " ", str(value))


def markdown_text(value):
    text = html.escape(safe_text(value))
    for char in ("\\", "|", "`", "*", "_", "[", "]"):
        text = text.replace(char, "\\" + char)
    return text


def render_report(report, format="text") -> str:
    if format == "json":
        return json.dumps(report, ensure_ascii=True, indent=2) + "\n"
    md = format == "markdown"
    escape = markdown_text if md else safe_text
    chosen = report["selection"]
    lines = ["# Slop Intelligence Report" if md else "Slop Intelligence Report",
             f"Slop Score: {report['slop_score']}/100 - {report['label']}",
             "Static analysis only. Visual analysis: not run.",
             f"Meter {report['scoring_version']} / Specification {report['spec_version']}",
             f"Target: {escape(report['target']['path'])}",
             f"Scanned: {report['scanned_files']} source files; complete: {report['scan']['complete']}",
             f"Recommendations: {chosen['archetype']}, intensity {chosen['intensity']}, scope {', '.join(chosen['scope']) or 'none'}, page {chosen['page_type'] or 'review required'}",
             f"Rule overrides: {escape(json.dumps(chosen['rules'], sort_keys=True))}", "",
             "## Dimensions" if md else "Dimensions (source signals)"]
    for key, score in report["dimension_scores"].items():
        lines.append(f"- {key}: {score}/100 ({report['dimensions'][key]} raw points)")
    lines.extend(["", "## Rule evidence" if md else "Rule evidence"])
    for rule in report["rules"]:
        lines.append(f"- {rule['id']}: {rule['status']}; {rule['matches']} matches in {rule['matched_files']} files; {rule['points']}/{rule['max_points']} points")
        for evidence in rule["evidence"]:
            lines.append(f"  - {escape(evidence['file'])}:{evidence['line']}:{evidence['column']} - {escape(evidence['match'])}")
        if rule["evidence_truncated"]:
            lines.append(f"  - Evidence limited to {MAX_EVIDENCE} locations; all scanned matches counted.")
    if "comparison" in report:
        diff = report["comparison"]
        lines.extend(["", "## Before / after" if md else "Before / after",
                      f"Score: {diff['before_score']} -> {diff['after_score']} ({diff['score_delta']:+g})"])
        for key, delta in diff["dimension_deltas"].items():
            lines.append(f"- {key}: {delta:+g}")
        for rule in diff["rule_deltas"]:
            if rule["matches_delta"]:
                lines.append(f"- {rule['rule_id']}: {rule['matches_delta']:+d} matches, {rule['points_delta']:+d} points")
        for key in ("new_signals", "lost_signals", "added_files", "removed_files"):
            lines.append(f"- {key}: {escape(', '.join(diff[key])) or 'none'}")
    lines.extend(["", "## Candidates for more slop" if md else "Candidates for more slop"])
    for item in report["recommendations"]:
        lines.extend([f"- {item['rule_id']}: {escape(item['intent'])}",
                      f"  - {escape(item['reason'])} Applicable regions: {', '.join(item['page_types'])}.",
                      f"  - Acceptance: {escape(item['acceptance'])}",
                      f"  - Intensity budget: {escape(json.dumps(item['budget'], ensure_ascii=True))}"])
    if not report["recommendations"]:
        lines.append("No candidates: source coverage is incomplete/empty, or no eligible undetected rule remains. This is not certification.")
    lines.extend(["", "## Scan notes" if md else "Scan notes",
                  f"Limits: {report['scan']['limits']['max_files']} candidate files; {report['scan']['limits']['max_file_bytes']} bytes per file.",
                  f"File limit reached: {report['scan']['truncated']}"])
    for skipped in report["scan"]["skipped_files"]:
        lines.append(f"- {escape(skipped['file'])}: {skipped['reason']}")
    lines.extend(["Scores use globally capped source matches, independent of recommendation selection.",
                  "Comments, unused styles, shared classes and minified sources can mislead this heuristic; no signal does not prove absence.",
                  "Suggestions require manual applicability, scope and preservation review before changes.", DISCLAIMER])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Source directory or supported source file (read-only)")
    formats = parser.add_mutually_exclusive_group()
    formats.add_argument("--json", dest="format", action="store_const", const="json", help="Output JSON (compatible shorthand)")
    formats.add_argument("--format", choices=("text", "json", "markdown"))
    parser.set_defaults(format="text")
    parser.add_argument("--baseline", type=Path, help="Compare with a saved v0.3 JSON report for this target")
    parser.add_argument("--output", type=Path, help="Create a new .txt, .json or .md report; never overwrite an existing file")
    parser.add_argument("--archetype", help="Archetype for recommendations (default: generic-ai-saas)")
    parser.add_argument("--intensity", type=int, choices=(1, 2, 3), help="Intensity for recommendations (default: 2)")
    parser.add_argument("--scope", nargs="+", choices=("ui", "visual", "copy", "motion"), help="Recommendation modules (default: all)")
    parser.add_argument("--page-type", choices=("marketing", "dashboard", "settings", "content", "transaction"))
    parser.add_argument("--rule", action="append", default=[], metavar="ID=on|off", help="Recommendation rule override; repeat as needed")
    args = parser.parse_args()
    try:
        overrides = {}
        for item in args.rule:
            key, separator, value = item.partition("=")
            if not separator or (key in overrides and overrides[key] != value):
                raise ValueError(f"Invalid or conflicting rule override: {item}")
            overrides[key] = value
        report = analyze(args.path, archetype=args.archetype, intensity=args.intensity, scope=args.scope,
                         page_type=args.page_type, overrides=overrides)
        if args.baseline:
            with args.baseline.open("rb") as stream:
                raw = stream.read(5_000_001)
            if len(raw) > 5_000_000:
                raise ValueError("Baseline JSON exceeds the 5 MB report limit")
            report["comparison"] = compare_reports(report, json.loads(raw.decode("utf-8-sig")))
        output = render_report(report, args.format)
        if args.output:
            expected = {"text": ".txt", "json": ".json", "markdown": ".md"}[args.format]
            if args.output.suffix.lower() != expected:
                raise ValueError(f"Output for {args.format} must end in {expected}")
            with args.output.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(output)
        else:
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8")
            sys.stdout.write(output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
