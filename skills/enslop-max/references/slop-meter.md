# Slop Intelligence 0.3

The optional `scripts/slop_meter.py` tool scans source without editing the app. It uses Python's standard library and this skill's local `slop-catalog.json`. Resolve the script from the installed skill root, not the current app directory. No sibling skill, repository checkout or network service is required.

The v0.4 [Transformation Engine](transformation-engine.md) wraps this meter with automatic configuration, plans and agent handoffs. The direct meter interface below keeps its v0.3 behavior and scoring; new scan reports additionally carry per-file byte hashes for engine freshness checks.

## Run and export

```bash
# Existing commands still work; stdout defaults to a detailed text report
python <skill-root>/scripts/slop_meter.py <project>
python <skill-root>/scripts/slop_meter.py <project> --json

# Create a JSON baseline, then make the authorized app changes
python <skill-root>/scripts/slop_meter.py <project> --json --output before.json

# Compare the same source target after the changes
python <skill-root>/scripts/slop_meter.py <project> --baseline before.json --format markdown --output after.md
```

`--format text|json|markdown` selects the report format; `--json` is shorthand for `--format json`. `--output` creates a new UTF-8 `.txt`, `.json` or `.md` file matching the chosen format. The parent directory must exist. Existing output files are never overwritten, including a baseline. Without `--output`, only stdout is written. Store reports outside source folders when convenient; these three report extensions are not scanned.

## Recommendations

```bash
python <skill-root>/scripts/slop_meter.py <project> --archetype cosmic-ai --intensity 1 --scope motion --page-type marketing --rule entrance-reveal=off
```

- `--archetype`: any of the five IDs in [slop-catalog.json](slop-catalog.json); default `generic-ai-saas`.
- `--intensity`: `1`, `2`, or `3`; default `2`.
- `--scope`: one or more of `ui`, `copy`, `motion`; legacy `visual` means `ui`. Defaults to all three.
- `--page-type`: `marketing`, `dashboard`, `settings`, `content`, or `transaction`. Omit it for a mixed/unknown target; each recommendation then lists its applicable region types for manual review.
- `--rule ID=on|off`: repeat to enable/disable candidates. Rule IDs and conflicting values are validated.

These options filter **recommendations**, not the measured source. Every run scores all three dimensions with the same denominator. Resolve an optional `enslop.config.json` through [slop-specification.md](slop-specification.md) and pass the chosen settings explicitly; the meter does not load configuration automatically or modify code.

The report suggests at most one undetected candidate per active module, in archetype order. Disabled rules and explicitly inapplicable page types are excluded; intensity 1 cannot suggest ambient loops. Recommendations include the rule's acceptance criterion and the module's intensity budget. A missing regex match does not prove a treatment is absent. Check the actual page, protected regions, existing motion, copy meaning and total intensity budget before acting. Existing matching hints are not proof that a rule has been correctly applied.

Incomplete or empty scans produce no recommendations. A lack of candidates is not a certificate of completeness or quality.

## Scoring and evidence

All fourteen specification rules have explicit source detectors. These are **heuristics**, not AST analysis or rendered visual analysis. A match can come from a comment, unused style, shared class, marketing phrase or animation name. Some valid implementations will not match. Copy detectors currently recognize English phrases; they do not assess other locales or factual meaning.

For each rule, `points = weight * min(total_matches, 3)` across the entire scan. Each module score is its raw points divided by its maximum possible points, normalized to `0–100`. The overall score is the same calculation across all rules, rounded to one decimal. Repeating a trope in more files cannot keep increasing its score after its global cap. This remains a deliberately comedic index of source hints, not a per-screen trope count or a design-quality metric.

Every rule reports total matches, matched-file count, points, and up to five evidence locations with relative file, one-based line/column, and a short matched fragment. `evidence_truncated` distinguishes a bounded evidence sample from total counts. Status is `signal-detected`, `no-signal`, or `unscanned`; none means the rule's acceptance criterion passed.

JSON retains the existing top-level fields `slop_score`, `max_score`, `label`, `scanned_files`, `dimensions`, `signals`, and `disclaimer`. `dimensions` remains raw totals under `visual`, `copy`, and `motion`; `dimension_scores` contains their normalized scores. `rules` carries all rule summaries. `signals` remains a top-12 per-file summary for older consumers; its per-file points are ranking hints and must not be summed to reconstruct the globally capped score.

`report_version` and `scoring_version` are `0.3`; `spec_version` remains `0.2`. Numeric scores from the old meter are **not comparable** with this algorithm. Reports carry a catalog fingerprint and analysis signature so a changed detector/catalog cannot silently produce a misleading baseline comparison.

## Before / after

`--baseline` accepts a saved v0.3 JSON report from the same source path, target kind, selection, catalog, detector version and scan limits. Use the same flags for both runs. A baseline may be up to 5 MB. Malformed reports, old reports, different targets, incomplete scans and empty scans are rejected with an explanation.

Comparison includes overall and dimension deltas, per-rule match/point changes, newly detected or lost rule signals, and added/removed source files. Adding/removing files is allowed and shown explicitly. A higher score means more weighted source hints, not better design or successful preservation checks. Match counts can change while a capped score stays unchanged.

## Coverage and manual checks

The scan is deterministic and bounded to 1,500 candidate files and 2 MB per file. It accepts common HTML/CSS/JS/TS, Vue, Svelte, Astro and MDX extensions. Hidden paths, dependency/build directories and unsupported extensions are excluded. Linked source files/directories (including Windows junctions) are not followed, and special files such as pipes are not opened. Oversized, unreadable, invalid-UTF-8, linked or nonregular sources are reported; a truncated walk or any such omission marks the scan incomplete. Limits and omissions appear in every report.

`visual_analysis` is always `not-run`. Source evidence cannot establish actual layout, contrast, keyboard behavior, reduced-motion handling, simultaneous loop counts, copy claims or per-screen intensity. Inspect these separately using the rule criteria and [acceptance.md](acceptance.md); state any checks not performed.
