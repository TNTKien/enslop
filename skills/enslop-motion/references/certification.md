# Certified Slop 1.0

**Certified AI Slop** is a parody label for a reproducible static source score. It is not independent assurance of quality, accessibility, factual claims or AI authorship. The engine does not render UI or launch project checks. Reports always separate automatic source measurements from reviewer assertions.

```bash
enslop report /path/to/app --plan plan.json --json --output report.json
enslop report /path/to/app --plan plan.json --format markdown --output report.md
enslop report /path/to/app --plan plan.json --format svg --output badge.svg
```

The SVG uses the label `Certified AI Slop | <score>/100 · static`. Its accessible description includes the source snapshot and quality status. Empty/incomplete scans produce an incomplete badge with no certification label. Scores do not have to increase, and no score threshold grants a quality pass. Link README badges to the accompanying report. Rebuild artifacts after source changes; a downloaded SVG cannot monitor a live repository.

## Optional reviewer result

After implementing an authorized plan, run a JSON report and copy `certification.source_snapshot` into a new result JSON. Record one outcome per planned task and all seven checks. Example shape (expand the arrays to cover the actual plan):

```json
{
  "result_version": "1.0",
  "plan_id": "<saved plan ID>",
  "source_snapshot": "<current report snapshot>",
  "reviewer": "<agent or person who performed the checks>",
  "rules": [
    {"rule_id": "maximize-border-radius", "status": "applied", "files": ["style.css"], "note": "Adjusted existing card radius; inspected clipping."}
  ],
  "checks": [
    {"id": "scope", "status": "pass", "evidence": "Compared the diff with the plan's editable inventory."},
    {"id": "functionality", "status": "not-run", "evidence": "Primary journeys have not been exercised."},
    {"id": "claims", "status": "pass", "evidence": "No product claims or operational labels changed."},
    {"id": "accessibility", "status": "not-run", "evidence": "Keyboard and contrast review pending."},
    {"id": "responsive", "status": "not-run", "evidence": "Viewport review pending."},
    {"id": "reduced-motion", "status": "not-applicable", "evidence": "This copy-only pass changed no effects."},
    {"id": "project-checks", "status": "not-run", "evidence": "Project checks pending."}
  ]
}
```

Allowed rule states are `applied` and `skipped`, both with reasons. Applied rules need existing files within the planned edit boundary. Check states are `pass`, `fail`, `not-run` and `not-applicable`, each with evidence or a reason. Scope, functionality and claims always apply. Never infer a pass from a source regex, score increase, successful packaging or the mere existence of a screenshot.

```bash
enslop report /path/to/app --plan plan.json --result result.json --format markdown --output reviewed.md
```

The result must match both plan and current source snapshot. Malformed or stale results fail. The report identifies the reviewer and labels outcomes `reported-pass`, `reported-fail` or `incomplete`; these remain reviewer assertions, not checks executed by the CLI. All-skipped/no-task runs are incomplete as transformations. A report without a result says `not-reviewed`.

Changed, added or removed scanned files outside `editable_files` are reported as scope violations and prevent `reported-pass`. Unsupported file types, hidden paths and excluded build/dependency directories remain outside meter coverage. Semantic behavior preservation and changes to those files require diff review. Snapshot hashes detect changes; they are not signatures authenticating a reviewer.

Keep the original report/scoring version 0.3, plan manifest 0.4 and specification 0.2 contracts. Certification/result version 1.0 adds metadata without changing the score. Existing meter commands and baselines remain usable.
