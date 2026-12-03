"""Shareable parody reports. Human/agent assertions remain explicitly attributed."""

from html import escape
import json

if __package__:
    from . import slop_meter as meter
else:
    import slop_meter as meter

CHECK_IDS = {"scope", "functionality", "claims", "accessibility", "responsive", "reduced-motion", "project-checks"}
STATUSES = {"pass", "fail", "not-run", "not-applicable"}


def source_snapshot(report):
    return meter.fingerprint({key: report[key] for key in ("target", "selection", "catalog_sha256")}
                             | {"hashes": report["scan"]["hashes"]})


def validate_result(result, plan, report):
    fields = {"result_version", "plan_id", "source_snapshot", "reviewer", "rules", "checks"}
    if not isinstance(result, dict) or set(result) != fields or result["result_version"] != "1.0":
        raise ValueError("Expected a result_version 1.0 record; see the certification guide")
    if result["plan_id"] != plan["plan_id"] or result["source_snapshot"] != source_snapshot(report):
        raise ValueError("Result belongs to a different plan or source snapshot; review the current source again")
    if not isinstance(result["reviewer"], str) or not result["reviewer"].strip():
        raise ValueError("Result must identify its reviewer")
    tasks = {task["rule_id"] for task in plan["tasks"]}
    rules = result["rules"]
    if (not isinstance(rules, list) or not all(isinstance(r, dict) for r in rules)
            or any(set(r) != {"rule_id", "status", "files", "note"} for r in rules)
            or not all(isinstance(r["rule_id"], str) for r in rules)
            or len(rules) != len(tasks) or {r["rule_id"] for r in rules} != tasks):
        raise ValueError("Result needs exactly one outcome for each planned rule")
    current_files = set(report["scan"]["files"])
    editable = set(plan["editable_files"])
    for rule in rules:
        files = rule["files"]
        if (not isinstance(rule["status"], str) or rule["status"] not in ("applied", "skipped") or not isinstance(rule["note"], str) or not rule["note"].strip()
                or not isinstance(files, list) or not all(isinstance(f, str) for f in files)
                or not set(files) <= (editable & current_files) or (rule["status"] == "applied" and not files)):
            raise ValueError("Rule outcomes require a reason and existing editable files for applied treatments")
    checks = result["checks"]
    if (not isinstance(checks, list) or not all(isinstance(c, dict) for c in checks)
            or any(set(c) != {"id", "status", "evidence"} for c in checks)
            or not all(isinstance(c["id"], str) for c in checks)
            or len(checks) != len(CHECK_IDS) or {c["id"] for c in checks} != CHECK_IDS):
        raise ValueError("Result must record scope, functionality, claims, accessibility, responsive, reduced-motion and project-checks")
    for check in checks:
        if (not isinstance(check["status"], str) or check["status"] not in STATUSES
                or not isinstance(check["evidence"], str) or not check["evidence"].strip()):
            raise ValueError("Each check needs a known status and evidence or a reason it did not run")
        if check["id"] in {"scope", "functionality", "claims"} and check["status"] == "not-applicable":
            raise ValueError("Scope, functionality and claims checks always apply")


def summarize(report, plan=None, result=None):
    complete = report["scan"]["complete"] and report["scanned_files"] > 0
    summary = {"version": "1.0", "kind": "parody", "static_status": "complete" if complete else "incomplete",
               "source_snapshot": source_snapshot(report), "quality_status": "not-reviewed",
               "visual_analysis": "not-run", "reviewer": None, "checks": [], "rule_outcomes": [],
               "scope_violations": [], "notice": "Static source score; no independent quality, accessibility or AI-authorship certification."}
    if plan:
        before = plan["baseline"]["scan"].get("hashes", {})
        after = report["scan"]["hashes"]
        changed = {name for name in before.keys() | after.keys() if before.get(name) != after.get(name)}
        summary["scope_violations"] = sorted(changed - set(plan["editable_files"]))
        summary["plan_id"] = plan["plan_id"]
    if result is not None:
        if plan is None:
            raise ValueError("--result requires --plan")
        validate_result(result, plan, report)
        checks = result["checks"]
        failed = any(c["status"] == "fail" for c in checks) or bool(summary["scope_violations"])
        pending = not complete or any(c["status"] == "not-run" for c in checks)
        applied = any(r["status"] == "applied" for r in result["rules"])
        summary.update(quality_status="reported-fail" if failed else "incomplete" if pending or not applied else "reported-pass",
                       visual_analysis="reviewer-reported" if any(c["id"] in {"accessibility", "responsive"} and c["status"] == "pass" for c in checks) else "not-run",
                       reviewer=result["reviewer"], checks=checks, rule_outcomes=result["rules"])
    elif summary["scope_violations"]:
        summary["quality_status"] = "scope-violation"
    return summary


def render_badge(report):
    certificate = report["certification"]
    complete = certificate["static_status"] == "complete"
    label = "Certified AI Slop" if complete else "Slop scan incomplete"
    value = f"{report['slop_score']:g}/100 · static" if complete else "not certified"
    description = f"{label}: {value}. Quality: {certificate['quality_status']}. {certificate['notice']} Snapshot {certificate['source_snapshot']}."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="32" viewBox="0 0 360 32" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(label + " | " + value)}</title><desc id="desc">{escape(description)}</desc>\n'
            '<rect width="360" height="32" rx="6" fill="#242033"/><path d="M190 0h164a6 6 0 0 1 6 6v20a6 6 0 0 1-6 6H190z" fill="#6d28d9"/>\n'
            f'<g fill="white" font-family="Verdana,sans-serif" font-size="12" text-anchor="middle"><text x="95" y="21">{escape(label)}</text>'
            f'<text x="275" y="21">{escape(value)}</text></g></svg>\n')


def render_report(report, format):
    if format == "svg":
        return render_badge(report)
    if format == "json":
        return json.dumps(report, ensure_ascii=True, indent=2) + "\n"
    summary = report["certification"]
    safe = meter.markdown_text if format == "markdown" else meter.safe_text
    lines = [meter.render_report(report, format).rstrip(), "", "## Certified Slop" if format == "markdown" else "Certified Slop",
             f"Static analysis: {summary['static_status']}. Quality checks: {summary['quality_status']}.",
             f"Source snapshot: {summary['source_snapshot']}", summary["notice"],
             f"Visual assessment: {summary['visual_analysis']}; reviewer: {safe(summary['reviewer'] or 'none')}."]
    if report.get("preset_source"):
        preset = report["preset_source"]
        lines.append(f"Community preset: {safe(preset['id'])}, by {safe(preset['author'])}, format {preset['preset_version']}.")
    for check in summary["checks"]:
        lines.append(f"- {check['id']}: {check['status']} — {safe(check['evidence'])}")
    for rule in summary["rule_outcomes"]:
        lines.append(f"- {rule['rule_id']}: {rule['status']} — {safe(rule['note'])} ({safe(', '.join(rule['files']))})")
    if summary["scope_violations"]:
        lines.append("Files outside the planned edit scope: " + safe(", ".join(summary["scope_violations"])))
    return "\n".join(lines) + "\n"
