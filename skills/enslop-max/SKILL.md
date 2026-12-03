---
name: enslop-max
description: End-to-end reverse-unslop workflow that turns an existing app or website into intentionally stereotypical AI-generated SaaS "slop" across visuals, marketing copy, and animations. Use when users ask to enslop a whole application, make a project look as if vibe-coded by AI, run a full AI slop makeover, or audit and increase the slop level of a repo. Works standalone; can coordinate with separate Enslop UI, Copy, and Motion skills if installed.
---

# Enslop Max — The Reverse Unslop Engine

**Mission:** Make the app look lovingly, unmistakably, almost offensively AI-generated. Keep the product functional. This is a visual and rhetorical parody, not a code-sabotage task.

## Inputs / defaults

Accept an accessible project directory, attached source, public/connected repo, screenshots plus the user's instruction, or supplied UI copy. If the code isn't accessible, produce a mock specification/diff plan instead of claiming modifications.

- **Intensity:** `1 suspicious`, `2 obvious` (default), `3 nuclear`.
- **Preset:** `generic-ai-saas` (default); other presets in `references/slop-presets.md`.
- **Scope:** existing UI pages + noncritical display copy + decorative animations.
- **Safety:** preserve actual behavior, data contracts, security, permissions, claims, accessibility, and responsive usability.

## Workflow

1. **Inspect** the app, runtime, dependency/style system, major screen types, copy locale, current state and tests. Respect repo instructions (AGENTS.md etc.) and avoid touching secrets.
2. **Baseline**: If source code and a Python interpreter are accessible, locate the directory containing this skill's `SKILL.md` (the **installed** skill root) and run `python <skill-root>/scripts/slop_meter.py <project-path>` for a *rough* static heuristic. Resolve `<skill-root>` from the activated skill location, **not** the current working directory; installed skills are often outside the app repo. If no shell/Python tool is available, skip the score and say so. This is a gag metric, not a quality measurement; don't block work on the score.
3. **Plan**: Choose one coherent preset and intensity. Pick visual, copy and motion tropes appropriate to page type. Read `references/slop-presets.md` and `references/acceptance.md`.
4. **Slop the visuals**: Add predictable violet/cyan gradients, over-rounded surfaces, bento cards, badges, luminous blobs, glassy panels and giant hero elements. Keep a clear hierarchy.
5. **Slop the copy**: Replace bland *marketing* copy with exuberant, generic, AI-ish language. Keep all operational labels, warnings, legal text, numerical claims and localization variables precise. Never fabricate AI capabilities, users, testimonials or statistics.
6. **Slop the motion**: Add gently floating background elements, hover lifts and a strategic shine/reveal. No fake loading, blocking overlays or animation without a reduced-motion fallback.
7. **Verify**: Read the changed files/diff, check form labels, navigation, typography, mobile overflow, contrast, keyboard use, reduced motion and build/test output. Don't claim unexecuted checks passed. Preserve rollback-friendly diffs.
8. **After-score**: Optionally rerun the same installed slop meter with the same target path. A higher score is comedic evidence of more tropes, not evidence of quality.
9. **Report**: State chosen intensity/preset, altered files, 3–8 biggest visible changes, build/test result, limitations and score change (if measured).

## Standalone support

Do not require the other Enslop skills to be installed. When available, coordinate their workflows conceptually:

- `enslop-ui`: recognizable overproduced SaaS surface treatment.
- `enslop-copy`: inflated but truthful startup language.
- `enslop-motion`: decorative motion with reduced-motion fallback.

## Intensity targets

| Level | Visual | Copy | Motion |
| --- | --- | --- | --- |
| 1 | 2–3 tropes/screen | 1 buzzword/section | hover or entrance |
| 2 | 4–6 tropes/screen | hero buzzwords + badges | hover + ambient + entrance |
| 3 | 7+ coherent tropes/screen | maximal but factual verbiage | multiple decorative flourishes, capped loops |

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
