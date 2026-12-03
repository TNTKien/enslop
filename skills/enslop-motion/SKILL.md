---
name: enslop-motion
description: Add stereotypical AI-generated SaaS microinteractions and excessive-but-safe visual motion to an existing web app. Use when users request enslop the animations, make the UI feel AI-made, add unnecessary microinteractions, floating gradient orbs, hover lift, shimmer, sparkle, or other deliberately cliched motion effects. Preserve usability, reduced-motion preferences, and app logic.
---

# Enslop Motion

Give the interface a lovingly unnecessary layer of AI-template motion while keeping it performant, accessible, and reversible.

## Workflow

1. Inspect the framework, styling setup, and existing animation libraries. Reuse what exists; don't add Framer Motion, GSAP, or another dependency just for simple CSS effects.
2. Find safe targets: decorative hero backgrounds, nonessential badges, card hover affordances, success toast entrances, static buttons, and existing loading states.
3. Resolve archetype, intensity, rule overrides and scope using `references/slop-specification.md` and the selected entries in `references/slop-catalog.json`. This skill owns only `motion`; follow the shared visible-loop and hover-displacement caps. Defaults are `generic-ai-saas`, intensity `2`.
4. Load `references/motion-recipes.md` for lightweight implementation patterns. Favor CSS transforms and opacity. Do not animate layout-affecting `height`, `width`, `top`, or large box shadows continuously.
5. Ensure every continuous or decorative effect stops under `prefers-reduced-motion: reduce`. Preserve keyboard focus styles and make controls fully usable without animation or hover.
6. Avoid scroll-hijacking, fake progress indicators, deceptive activity, flashing/strobing effects, and motion that blocks inputs.
7. Test common breakpoints; run any available build/lint/test commands and state what was actually checked.

## Rule implementation

Select applicable enabled rules from `hover-lift`, `entrance-reveal`, `ambient-float` and `decorative-shimmer`, following the archetype's motion direction. Reuse suitable existing targets; skip rules that would require adding a hero, orb or other UI outside this module's scope. Implementation-only wrappers or pseudo-elements for an existing target are fine when they preserve its static appearance and semantics.

The shared contract owns intensity limits. Recipes illustrate individual effects; combining them must still fit the total visible-loop budget. Everything needed is bundled in this skill, without requiring UI or Max to be installed.

## Implementation rules

- Isolate all effects under reusable `.slop-*` classes or local components that can be removed easily.
- Do not animate primary reading content or core editing surfaces.
- Use `pointer-events: none` for decorative overlays and place them behind readable content.
- Prefer durations around 150–250ms for hover, 350–700ms for entrances, 6–14s for ambient loops.
- Only show loading skeletons when data really is loading. No fake network activity.

## Output

Deliver actual changes (or a clearly labeled plan if the project is unavailable), effects and their targets, and the shared report: specification version, archetype, intensity, active scope/overrides, applied/skipped rule IDs, actual checks and any intensity shortfall. Distinguish source checks from observed motion behavior.
