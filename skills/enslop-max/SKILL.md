---
name: enslop-max
description: End-to-end reverse-unslop workflow that turns an existing app or website into intentionally stereotypical AI-generated SaaS "slop" across visuals, marketing copy, and animations. Use when users ask to enslop a whole application, make a project look as if vibe-coded by AI, run a full AI slop makeover, or audit and increase the slop level of a repo. Works standalone; can coordinate with separate Enslop UI, Copy, and Motion skills if installed.
---

# Enslop Max — The Reverse Unslop Engine

**Mission:** Make the app look lovingly, unmistakably, almost offensively AI-generated. Keep the product functional. This is a visual and rhetorical parody, not a code-sabotage task.

## Inputs / defaults

Accept an accessible project directory, attached source, public/connected repo, screenshots plus the user's instruction, or supplied UI copy. If the code isn't accessible, produce a mock specification/diff plan instead of claiming modifications.

- **Shared contract:** `references/slop-specification.md` and `references/slop-catalog.json`, bundled in this skill.
- **Intensity:** `1 suspicious`, `2 obvious` (default), `3 nuclear`; use the contract's module budgets.
- **Archetype:** `generic-ai-saas` (default); all five existing preset IDs remain valid and `preset` is an alias for `archetype`.
- **Scope:** `ui`, `copy`, `motion`, narrowed by the request or optional project configuration.
- **Safety:** preserve actual behavior, data contracts, security, permissions, claims, accessibility, and responsive usability.

## Workflow

1. **Inspect** the app, runtime, dependency/style system, major screen types, copy locale, current state and tests. Respect repo instructions (AGENTS.md etc.) and avoid touching secrets.
2. **Baseline**: If source code and a Python interpreter are accessible, locate the directory containing this skill's `SKILL.md` (the **installed** skill root) and run `python <skill-root>/scripts/slop_meter.py <project-path>` for a *rough* static heuristic. Resolve `<skill-root>` from the activated skill location, **not** the current working directory; installed skills are often outside the app repo. If no shell/Python tool is available, skip the score and say so. This is a gag metric, not a quality measurement; don't block work on the score.
3. **Plan**: Read the shared contract and the selected archetype, intensity and rule entries in the catalog. Resolve scope and overrides once, then select applicable rules by module and page type. Read `references/acceptance.md`; `assets/enslop.config.example.json` is an optional agent-readable example, not a required runtime configuration.
4. **Slop the visuals**, if `ui` is active: implement selected UI rules in the existing stack, guided by their acceptance criteria. Preserve hierarchy and apply the archetype's direction rather than adding every visual trope.
5. **Slop the copy**, if `copy` is active: implement selected copy rules within the shared buzzword limit. Keep operational labels, warnings, legal text, numerical claims and localization variables precise. Never fabricate capabilities or claims.
6. **Slop the motion**, if `motion` is active: implement selected motion rules on safe targets within the shared loop/lift limits. No fake loading, blocking overlays or animation without a reduced-motion fallback. Add new decorative UI only when `ui` is also active.
7. **Verify**: Read the changed files/diff, check form labels, navigation, typography, mobile overflow, contrast, keyboard use, reduced motion and build/test output. Don't claim unexecuted checks passed. Preserve rollback-friendly diffs.
8. **After-score**: Optionally rerun the same installed slop meter with the same target path. A higher score is comedic evidence of more tropes, not evidence of quality.
9. **Report**: Follow the shared report contract: specification version, archetype, intensity, scope/overrides, applied/skipped rule IDs with files/regions, actual checks and justified target shortfalls. Include the optional score change separately; it is not rule compliance.

## Standalone support

Do not require the other Enslop skills to be installed. The bundled contract and catalog define every module's behavior and acceptance criteria. When other skills are available, pass the same resolved selection and let each act only within its own module:

- `enslop-ui`: recognizable overproduced SaaS surface treatment.
- `enslop-copy`: inflated but truthful startup language.
- `enslop-motion`: decorative motion with reduced-motion fallback.

Use this initiating skill's specification version for the workstream; follow the shared contract's version-mismatch handling if an installed sibling differs. There is no required cross-skill import or external specification download.

## Important constraints

- Never degrade production reliability, insert vulnerable code, disable tests, erase data, or weaken authentication to make code look "AI-written".
- Do not add fake integrations, features, financial metrics, customer endorsements, or deceptive UI.
- Keep the work stylistically bad-on-purpose, not technically broken-on-purpose.
- If the request is for a screenshot/visual concept rather than code, produce the requested medium; do not describe visual-only output as deployed functionality.
- Never overwrite an existing design system or brand guidelines without explicit user permission when doing a targeted change.

## Example invocations

- `Enslop this React dashboard at level 2. Keep all features, dark mode, and the existing copy.`
- `Nuclear slop this landing page, but do not add any fake statistics.`
- `Audit this repo's slop score and propose an obvious AI SaaS makeover.`
