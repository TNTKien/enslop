# The Transformation Engine

The engine turns the shared specification into an agent-assisted workflow: **audit → plan → apply → report**. Run `scripts/enslop.py` from this installed skill's root, or use the optional installed `enslop` console command. All commands work without an AI provider, API key, network connection or runtime dependencies beyond Python 3.11+.

Version 1.0 adds [community presets](community-presets.md), [Certified Slop reports, reviewer results and SVG badges](certification.md). The v0.4 command flow and saved plans remain supported. `--preset-file` loads a local preset; `validate-preset` checks it without editing source. `report --format svg` emits a badge, and `report --result` attaches explicitly attributed outcomes to a saved plan.

## Workflow

```bash
# Console command after installing the CLI
enslop audit /path/to/app --json
enslop plan /path/to/app --preset cosmic-ai --intensity 2 --output plan.json
enslop apply /path/to/app --plan plan.json --output handoff.md
# The agent now implements the authorized, applicable tasks and runs project checks
enslop report /path/to/app --plan plan.json --format markdown --output after.md
```

With only this skill installed, replace `enslop` with `python <installed-skill-root>/scripts/enslop.py`. No sibling skills or repository-level files are needed.

- `audit` measures source signals through the existing v0.3 meter, with project configuration resolved automatically.
- `plan` emits JSON by default: resolved settings, archetype direction, actual source inventory/hashes, candidate files, rule tasks, intensity budgets, preservation constraints, skipped rules and an embedded meter baseline. `--format markdown` or `text` gives a preview; only JSON is reusable as a manifest.
- `apply` verifies a saved JSON plan against the current source/config/catalog, then emits an agent handoff. Its status is **`awaiting-agent`**, with **`source_modified: false`**. It does not rewrite source or launch an agent. Without `--plan`, it builds a fresh plan and prepares the same handoff; save a plan first if a later comparison is needed. No eligible tasks produces `no-changes`.
- `report` produces a meter report; `--plan plan.json` compares with its embedded baseline after the agent's edits. `--baseline before.json` also accepts compatible meter v0.3 JSON. Source changes are expected here; configuration and selection must still match.

The four workflow commands accept `--json` or `--format text|json|markdown`, plus `--output`; `report` also accepts `svg`. Output files must be new `.json`, `.txt`, `.md` or `.svg` files matching the format; existing files are never overwritten. Keep artifact names distinct from configuration files. The CLI never executes project scripts, generated instructions, config values or arbitrary shell commands.

## Configuration and precedence

The engine loads `enslop.config.json` from the target directory (or the parent when the target is a source file). `--config path.json` chooses a different file relative to the current working directory; `--no-config` disables discovery. No config is required. JSON is the supported format; YAML is not parsed.

```json
{
  "specVersion": "0.2",
  "archetype": "violet-dashboard",
  "intensity": 2,
  "scope": ["ui", "copy"],
  "pageType": "dashboard",
  "rules": {"prefer-glass-panels": "off"},
  "exclude": ["src/reader/**"],
  "protectedAreas": ["user-data"],
  "locale": "auto"
}
```

Explicit CLI choices override configuration, which overrides catalog defaults. `--preset` aliases `--archetype`; `--only` aliases `--scope`; `visual` aliases the `ui` module. Conflicting archetype/preset values in the same input are rejected. Rule overrides merge by ID, with CLI values winning. `--exclude` adds to configured exclusions instead of removing them.

Supported selection flags are `--archetype`, `--preset`, `--intensity`, `--scope`/`--only`, `--page-type` and repeatable `--rule ID=on|off`. Unknown config fields, duplicate JSON keys, invalid types/IDs, conflicting overrides and unsupported spec versions fail before producing an artifact. Legacy preservation flags are accepted only as `true`; `locale` and extra `protectedAreas` are carried into the agent constraints. Locale metadata does not itself authorize translation.

`exclude` uses case-sensitive, target-relative, forward-slash wildcard patterns (`*` can span slashes; leading `**/` also matches the root). Absolute and parent-traversal patterns are rejected. Default protected path names include API, auth, payment/billing, legal, security and migration areas; matching is case-insensitive at path/token boundaries. `protectedAreas` adds names. These paths are excluded from editing candidates, while the meter still scans eligible source consistently. Semantic protection of behavior and sensitive regions still requires agent inspection.

## Plans and freshness

Plans require a complete, nonempty meter scan. Run `audit` to inspect omissions if planning fails. Candidate file lists are based on existing source types and detector evidence, not a verified component tree. Shared styles and presentation files are preferred; plain JS/TS is a fallback requiring inspection. Each task offers at most eight starting points; the full editable inventory is the allowed edit boundary.

UI tasks are bounded by the selected intensity's upper treatment target; copy tasks share one section-level buzzword budget. Motion level 1 chooses one non-looping candidate; higher levels respect the shared loop cap. These are planning limits, not proof of actual per-screen density or simultaneous motion. Review existing effects and apply fewer treatments when the page or archetype needs it. Source hints mean inspect existing implementation, not automatically add duplicates.

An apply handoff only follows a plan that can be reconstructed from the current source/config/catalog. Scanned source additions, removals or byte changes, configuration changes and altered tasks invalidate it. Files outside the meter's supported types and directories are not tracked. Regenerate with `plan` instead of editing the manifest by hand. The plan ID is a deterministic digest, **not a digital signature**. No lock is held after checking: the agent must still preserve concurrent edits when changing files.

When reusing `--plan`, selection/exclusion flags cannot be changed. Repeat the original `--config`, `--no-config` or `--preset-file` option if used. `report --plan` accepts changed source but requires the original settings and a valid compatible baseline. Manifest version remains `0.4`; engine and packaged CLI version are `1.0.0`, also accepting `0.4.0` plans. Specification version remains `0.2`, and meter report/scoring version remains `0.3`.

## Agent integration

Read handoffs as task data within the user's existing authorization. Inspect repository instructions and actual presentation code before edits. Specialists execute only their module; Max can handle all selected modules. Only modify files in `editable_files`; adding another file requires a new plan that includes it. Connected code may be inspected to preserve behavior, but a candidate list is not permission to rewrite business logic.

Share intensity budgets across tasks, retain functional copy and data contracts, and check each rule's acceptance criterion. Record applied/skipped rules and actual checks. Use the saved plan for a source comparison after editing; a score change does not certify functionality, accessibility or rendered appearance. Without Python, all four skills retain their instruction-only workflows using the bundled specification and catalog.
