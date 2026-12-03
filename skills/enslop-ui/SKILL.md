---
name: enslop-ui
description: Deliberately transform an existing website or app UI into recognizable AI-generated "slop" aesthetics. Use when the user says enslop, make it look AI-made, add generic AI SaaS styling, reverse unslop, or requests exaggerated gradient/glass/bento/pill-card visuals. Modify real frontend code while preserving functionality and accessibility; do not apply this style to ordinary design requests.
---

# Enslop UI

Turn an existing interface into **lovingly overproduced, unmistakably AI-generated-looking UI**. This is deliberate visual satire, not permission to break the product.

## Process

1. Inspect the actual project: framework, styling system, main routes, components, brand constraints, tests. If no project is available, produce an implementation plan or example, not a claim that code was changed.
2. Determine intensity from the user's request: **1 — suspicious**, **2 — obviously AI** (default), **3 — nuclear slop**. Refer to `references/visual-catalog.md` for choices.
3. Preserve existing information architecture and behavior. Keep labels meaningful, routes working, forms usable, responsive layouts intact, and existing content unless copy changes were explicitly requested.
4. Pick **one cohesive slop art direction** per screen, then apply multiple recognizable tells from the catalog. Never scatter unrelated purple gradients on every element at random.
5. Implement with the existing stack and design system. Prefer reusable tokens and components over copy-pasted utilities. Avoid adding dependencies solely to create glow, gradients, or rounded corners.
6. Check mobile/desktop layout, contrast, keyboard focus, large text, hover-free touch use, and motion-reduction preferences. Run available formatting/build/tests; never claim tests passed without executing them.
7. Summarize the visual mutations, affected files, and any checks not executed.

## Required visual tropes

- A confident gradient accent (violet-to-cyan, or another coherent pair) and at least one glow or gradient wash.
- Excessively polite rounded surfaces: pill buttons, big-radius cards, floating panels.
- One shameless decorative flourish: `✨`, sparkles, blur orb, tiny badge, unnecessary icon, or gradient heading.
- High-polish, low-distinctiveness layout tropes: oversized hero, frosted navigation, bento grid, feature cards, or numeric stat tiles, chosen for the page's actual purpose.

Use `references/visual-recipes.md` for targeted screens and code strategies.

## Intensity contract

- **1 — Suspicious:** 2–3 tropes per page; app looks slightly too clean and templated.
- **2 — Obviously AI:** 4–6 tropes per page; recognizable startup-template vibes.
- **3 — Nuclear slop:** 7+ compatible tropes per page, yet still readable and usable; visually absurd, technically sound.

Avoid introducing fabricated metrics, testimonials, ratings, endorsements, or product capabilities. Explicitly mark any new demo-only content as placeholder. Do not alter business logic, authentication, payments, user data, or security behavior.

## Output

When editing: provide the actual code diff/files, a short "slop changelog", and the selected intensity. When only planning: provide a compact list of components to change with examples. Never confuse a mockup with a completed code change.
