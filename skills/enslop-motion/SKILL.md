---
name: enslop-motion
description: Add stereotypical AI-generated SaaS microinteractions and excessive-but-safe visual motion to an existing web app. Use when users request enslop the animations, make the UI feel AI-made, add unnecessary microinteractions, floating gradient orbs, hover lift, shimmer, sparkle, or other deliberately cliched motion effects. Preserve usability, reduced-motion preferences, and app logic.
---

# Enslop Motion

Give the interface a lovingly unnecessary layer of AI-template motion while keeping it performant, accessible, and reversible.

## Workflow

1. Inspect the framework, styling setup, and existing animation libraries. Reuse what exists; don't add Framer Motion, GSAP, or another dependency just for simple CSS effects.
2. Find safe targets: decorative hero backgrounds, nonessential badges, card hover affordances, success toast entrances, static buttons, and existing loading states.
3. Choose intensity **1 / 2 / 3**. Default **2** means: one ambient effect, one hover effect, one entrance effect per important screen.
4. Load `references/motion-recipes.md` for lightweight implementation patterns. Favor CSS transforms and opacity. Do not animate layout-affecting `height`, `width`, `top`, or large box shadows continuously.
5. Ensure every continuous or decorative effect stops under `prefers-reduced-motion: reduce`. Preserve keyboard focus styles and make controls fully usable without animation or hover.
6. Avoid scroll-hijacking, fake progress indicators, deceptive activity, flashing/strobing effects, and motion that blocks inputs.
7. Test common breakpoints; run any available build/lint/test commands and state what was actually checked.

## Intensity

- **1 — polite movement:** hover lift + one gentle entrance.
- **2 — hallmark AI site:** hovering cards, floating orb, animated CTA shine or staggered card entrance.
- **3 — maximal flourish:** extra floating chips, shining borders, gradient ambient shift, orchestrated entrances, but cap simultaneous loops to avoid jank.

## Implementation rules

- Isolate all effects under reusable `.slop-*` classes or local components that can be removed easily.
- Do not animate primary reading content or core editing surfaces.
- Use `pointer-events: none` for decorative overlays and place them behind readable content.
- Prefer durations around 150–250ms for hover, 350–700ms for entrances, 6–14s for ambient loops.
- Only show loading skeletons when data really is loading. No fake network activity.

## Output

Deliver actual changes (or a code recipe if the project is unavailable), a list of effects and where they run, and notes on accessibility/performance checks.
