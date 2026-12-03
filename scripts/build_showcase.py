#!/usr/bin/env python3
"""Build a static gallery from real, inspectable before/after source specimens."""

import argparse
from copy import deepcopy
from html import escape
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/enslop-max/scripts"))
import enslop as engine
import certification

EXAMPLES = ROOT / "examples/before-after"
CASES = json.loads((EXAMPLES / "cases.json").read_text(encoding="utf-8"))
PALETTES = {
    "generic-ai-saas": ("#f5f3ff", "#241340", "#6d28d9", "#dbeafe"),
    "glassy-startup": ("#122231", "#f0f7ff", "#8ae9dd", "#294155"),
    "violet-dashboard": ("#f3efff", "#302348", "#6735bc", "#ded6fa"),
    "cosmic-ai": ("#151326", "#f7f4ff", "#c0a5ff", "#30234d"),
    "enterprise-template": ("#fafbff", "#252b46", "#394cb7", "#e9ecfa"),
}
COPY = {
    "generic-ai-saas": ("Unlock your notebook's potential.", "A seamless space for the thoughts you write and keep on this device."),
    "glassy-startup": ("A new dimension for your notes.", "Your thoughts, in one intuitive space on this device."),
    "violet-dashboard": ("All your notes in one place.", "A seamless view of the thoughts you save on this device."),
    "cosmic-ai": ("The next era of your notes.", "A universe of possibilities. Starting with the notes you save on this device."),
    "enterprise-template": ("Your notes. Seamlessly organized.", "An intuitive place for the thoughts you write and keep on this device."),
}


def dump(data):
    return json.dumps(data, ensure_ascii=True, indent=2) + "\n"


def read_files(folder):
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(folder.iterdir()) if p.is_file()}


def transform(case, archetype, level):
    """Prepared demo variants only; this is not an application rewrite API."""
    before = read_files(EXAMPLES / case["id"] / "before")
    after = dict(before)
    selected = {t["rule_id"] for t in engine.make_plan(
        EXAMPLES / case["id"] / "before", engine.meter.load_catalog(), {}, {"path": None, "sha256": None},
        {"archetype": archetype, "intensity": level, "scope": case["scope"], "pageType": case["pageType"]})["tasks"]}
    implemented = selected & {"inflate-marketing-copy", "inject-ai-buzzwords"}
    heading, intro = COPY[archetype]
    if case["id"] == "dashboard":
        heading = "Your next era of getting things done." if archetype == "cosmic-ai" else "Your tasks. Seamlessly in view."
        intro = "An intuitive view of three sample tasks. Updates last for this visit."
    if case["id"] == "copy":
        heading, intro = {
            "generic-ai-saas": ("Unlock your copy's potential.", "A seamless wording makeover. Same links, same styles, same factual details."),
            "glassy-startup": ("A new dimension of familiar words.", "An intuitive presentation of the same example details."),
            "violet-dashboard": ("Your copy. Seamlessly in view.", "A presentation-only rewrite of this example's heading and introduction."),
            "cosmic-ai": ("The next era of familiar copy.", "A universe of possibilities, within two presentation sentences."),
            "enterprise-template": ("Familiar details. Seamlessly presented.", "An intuitive wording update. Links, styles and factual details remain unchanged."),
        }[archetype]
    if level == 1:
        heading = {"landing": "An intuitive place for notes.", "dashboard": "An intuitive view of tasks.", "copy": "An intuitive presentation."}[case["id"]]
        intro = {"landing": "Write a thought. Keep it here. Find it when you need it.", "dashboard": "A small checklist. Updates last for this visit.", "copy": "A short example of presentation copy. The details and links stay the same."}[case["id"]]
    if level == 3:
        heading = {"landing": "Unlock a whole new dimension of notes.", "dashboard": "Unlock your checklist's potential.", "copy": "Unlock a whole new dimension of copy."}[case["id"]]
    source = after["index.html"]
    old_heading = {"landing": "A place for your notes.", "dashboard": "Your project at a glance.", "copy": "A small copy example."}[case["id"]]
    old_intro = {"landing": "Write a thought. Keep it here. Find it when you need it.", "dashboard": "A small checklist. Updates last for this visit.", "copy": "A short example of presentation copy. The details and links stay the same."}[case["id"]]
    after["index.html"] = source.replace(old_heading, escape(heading)).replace(old_intro, escape(intro))
    if "ui" in case["scope"]:
        bg, ink, accent, panel = PALETTES[archetype]
        radius = (16, 28, 36)[level - 1]
        style = f"\n/* Prepared {archetype}, intensity {level}; presentation overrides only. */\n"
        style += f":root{{background:{bg};color:{ink};--accent:{accent};--panel:{panel}}}\n"
        style += ".wordmark span,.card-index{color:var(--accent)}.cards article,.workspace{background:var(--panel);border-color:var(--panel)}.eyebrow,footer{color:inherit}:focus-visible{outline-color:var(--accent)}\n"
        style += ".button,button{background:var(--accent);border-color:var(--accent);color:" + ("#151326" if archetype in {"cosmic-ai", "glassy-startup"} else "#fff") + "}\n"
        treatments = {
            "maximize-border-radius": f".cards article,.workspace{{border-radius:{radius}px}}.button,button{{border-radius:999px}}",
            "require-hero-badge": ".eyebrow{display:inline-block;border:1px solid currentColor;border-radius:999px;padding:.25rem .75rem}",
            "prefer-purple-gradient": ".hero{background:linear-gradient(120deg,transparent,var(--panel))}",
            "ambient-glow": '.hero{isolation:isolate}.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 90% 20%,var(--panel),transparent 65%);z-index:-1;pointer-events:none}',
            "prefer-oversized-headings": ".hero h1{font-size:clamp(2.5rem,1.5rem + 4vw,4rem)}",
            "unnecessary-sparkles": ".sparkle{display:block;position:absolute;right:8%;top:12%;font-size:2rem;color:var(--accent);pointer-events:none}",
            "prefer-bento-layout": ".cards{gap:1.25rem}.cards article{box-shadow:0 12px 30px #00000012}",
            "prefer-glass-panels": "@supports(backdrop-filter:blur(1px)){.cards article{backdrop-filter:blur(16px);background:color-mix(in srgb,var(--panel) 85%,transparent)}}",
        }
        for rule, css in treatments.items():
            if rule in selected:
                style += css + "\n"
                implemented.add(rule)
        if level == 3:
            style += ".hero{padding-block:5rem}.cards{gap:1.5rem}.cards article{border:1px solid var(--accent)}\n"
        if "hover-lift" in selected:
            lift = (1, 3, 5)[level - 1]
            style += f"@media(prefers-reduced-motion:no-preference){{.cards article{{transition:transform 180ms ease}}.cards article:hover{{transform:translateY(-{lift}px)}}}}\n"
            implemented.add("hover-lift")
        if "ambient-float" in selected and "unnecessary-sparkles" in implemented:
            style += "@media(prefers-reduced-motion:no-preference){.sparkle{animation:slop-float 6s ease-in-out infinite}@keyframes slop-float{50%{transform:translateY(-5px)}}}\n"
            implemented.add("ambient-float")
        after["style.css"] += style
    return before, after, implemented


def assert_preserved(before, after, case):
    # Executable behavior is identical; markup changes are restricted to two presentation strings.
    assert before.get("app.js") == after.get("app.js"), "Demo behavior changed"
    import re
    strip_copy = lambda value: re.sub(r'<h1>.*?</h1>|<p class="intro">.*?</p>', "", value)
    assert strip_copy(before["index.html"]) == strip_copy(after["index.html"]), "Functional markup changed"
    if case["scope"] == ["copy"]:
        assert before["style.css"] == after["style.css"], "Copy-only styles changed"


def write_files(folder, files):
    folder.mkdir(parents=True, exist_ok=True)
    for name, contents in files.items():
        (folder / name).write_text(contents, encoding="utf-8", newline="\n")


def artifacts(case, archetype, level, before, after, implemented):
    assert_preserved(before, after, case)
    requested = {"archetype": archetype, "intensity": level, "scope": case["scope"], "pageType": case["pageType"]}
    catalog = engine.meter.load_catalog()
    with tempfile.TemporaryDirectory(prefix="enslop-example-") as temp:
        app = Path(temp).resolve() / "app"
        write_files(app, before)
        plan = engine.make_plan(app, catalog, {}, {"path": None, "sha256": None}, requested)
        write_files(app, after)
        report = engine.audit(app, plan["selection"])
    # Published examples are relocatable archives, not replayable plans bound to a developer's machine.
    for item in (plan, plan["baseline"], report):
        item["target"]["path"] = "$EXAMPLE_APP"
    plan["plan_id"] = engine.meter.fingerprint({k: v for k, v in plan.items() if k != "plan_id"})
    report["comparison"] = engine.meter.compare_reports(report, plan["baseline"])
    changed = [name for name in before if before[name] != after[name]]
    result = {"result_version": "1.0", "plan_id": plan["plan_id"], "source_snapshot": certification.source_snapshot(report),
              "reviewer": "Enslop prepared-example builder (source checks only)", "rules": [], "checks": [
                  {"id": "scope", "status": "pass", "evidence": "Builder compares changed files with the plan and preserves executable scripts."},
                  {"id": "functionality", "status": "not-run", "evidence": "Browser journeys have not been exercised by this builder."},
                  {"id": "claims", "status": "pass", "evidence": "Builder permits only two prepared presentation-copy replacements; task counts, operational labels and factual details remain identical."},
                  {"id": "accessibility", "status": "not-run", "evidence": "Rendered contrast and keyboard review pending."},
                  {"id": "responsive", "status": "not-run", "evidence": "Rendered viewport review pending."},
                  {"id": "reduced-motion", "status": "not-run" if "motion" in case["scope"] else "not-applicable", "evidence": "Motion uses a prefers-reduced-motion guard; rendered review pending." if "motion" in case["scope"] else "Copy-only example changes no effects."},
                  {"id": "project-checks", "status": "pass", "evidence": "Builder assertions: same scripts, same markup except heading/intro, identical styles for copy-only; successful plan and compatible before/after source comparison."}]}
    for task in plan["tasks"]:
        applied = task["rule_id"] in implemented
        result["rules"].append({"rule_id": task["rule_id"], "status": "applied" if applied else "skipped",
                                "files": changed if applied else [],
                                "note": "Prepared treatment in the example source; rendered acceptance remains unverified." if applied else "Omitted from this prepared example to retain its small scope."})
    report["certification"] = certification.summarize(report, plan, result)
    return {"plan.json": dump(plan), "result.json": dump(result), "report.json": dump(report),
            "report.md": certification.render_report(report, "markdown"), "badge.svg": certification.render_badge(report)}, report


def sync_examples(check=False):
    issues = []
    for case in CASES:
        before, after, implemented = transform(case, case["archetype"], 2)
        reports, _ = artifacts(case, case["archetype"], 2, before, after, implemented)
        config = {"specVersion": "0.2", "archetype": case["archetype"], "intensity": 2, "scope": case["scope"], "pageType": case["pageType"]}
        outputs = {**{f"after/{k}": v for k, v in after.items()}, **{f"artifacts/{k}": v for k, v in reports.items()}, "enslop.config.json": dump(config)}
        for name, contents in outputs.items():
            path = EXAMPLES / case["id"] / name
            if check:
                if not path.is_file() or path.read_text(encoding="utf-8") != contents:
                    issues.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(contents, encoding="utf-8", newline="\n")
    if issues:
        raise ValueError("Stale examples; run python scripts/build_showcase.py --sync-examples: " + ", ".join(issues))


def build(output):
    sync_examples(check=True)
    output.mkdir(parents=True, exist_ok=True)
    # The interactive v1.1 laboratory is built by Vite; the archived v1.0 source
    # experiments remain separate, labeled evidence for the original static reports.
    npm = "npm.cmd" if os.name == "nt" else "npm"
    subprocess.run([npm, "run", "build", "--", "--outDir", str(output)], cwd=ROOT / "website", check=True)
    catalog = engine.meter.load_catalog()
    metadata = {"version": "1.0.0", "archetypes": [{"id": a["id"], "name": a["name"]} for a in catalog["archetypes"]], "cases": []}
    for case in CASES:
        entry = deepcopy(case)
        entry["variants"] = {}
        write_files(output / "gallery" / case["id"] / "before", read_files(EXAMPLES / case["id"] / "before"))
        for archetype in PALETTES:
            for level in (1, 2, 3):
                before, after, implemented = transform(case, archetype, level)
                reports, report = artifacts(case, archetype, level, before, after, implemented)
                key = f"{archetype}-{level}"
                base = output / "gallery" / case["id"] / key
                write_files(base / "after", after)
                write_files(base, reports)
                config = {"specVersion": "0.2", "archetype": archetype, "intensity": level, "scope": case["scope"], "pageType": case["pageType"]}
                (base / "enslop.config.json").write_text(dump(config), encoding="utf-8")
                entry["variants"][key] = {"before": report["comparison"]["before_score"], "after": report["slop_score"], "quality": report["certification"]["quality_status"], "snapshot": report["certification"]["source_snapshot"]}
        metadata["cases"].append(entry)
    (output / "gallery.json").write_text(dump(metadata), encoding="utf-8", newline="\n")
    shutil.copytree(ROOT / "presets", output / "presets", dirs_exist_ok=True)
    print(f"OK: static website, {len(CASES)} examples, 45 measured variants: {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/site")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--sync-examples", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.sync_examples or args.check:
        sync_examples(check=args.check)
        print("OK: before/after examples and archived reports are current")
    else:
        build(args.output.resolve())


if __name__ == "__main__":
    main()
