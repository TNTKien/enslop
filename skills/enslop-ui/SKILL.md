---
name: enslop-ui
description: Deliberately transform an existing website or app UI into recognizable AI-generated "slop" aesthetics. Use when the user says enslop, make it look AI-made, add generic AI SaaS styling, reverse unslop, or requests exaggerated gradient/glass/bento/pill-card visuals. Modify real frontend code while preserving functionality and accessibility; do not apply this style to ordinary design requests.
---

# Enslop UI

Turn an existing interface into **lovingly overproduced, unmistakably AI-generated-looking UI**. This is deliberate visual satire, not permission to break the product.

## Process

1. Inspect the actual project: framework, styling system, main routes, components, brand constraints, tests. If no project is available, produce an implementation plan or example, not a claim that code was changed.
2. Resolve archetype, intensity, rule overrides and scope using `references/slop-specification.md` and the selected entries in `references/slop-catalog.json`. This skill owns only `ui`; copy and motion rules remain out of scope. Defaults are `generic-ai-saas`, intensity `2`.
3. Preserve existing information architecture and behavior. Keep labels meaningful, routes working, forms usable, responsive layouts intact, and existing content unchanged during this UI pass.
4. Apply the selected archetype's applicable UI rules within the shared intensity targets. Use `references/visual-catalog.md` for implementation ideas. Keep decorations static and preserve wording; an archetype does not authorize copy or motion changes.
5. Implement with the existing stack and design system. Prefer reusable tokens and components over copy-pasted utilities. Avoid adding dependencies solely to create glow, gradients, or rounded corners.
6. Check mobile/desktop layout, contrast, keyboard focus, large text, hover-free touch use, and motion-reduction preferences. Run available formatting/build/tests; never claim tests passed without executing them.
7. Summarize the visual mutations, affected files, and any checks not executed.

## Rule implementation

Translate stable rule IDs into the existing styling system: `maximize-border-radius` can reuse radius tokens, `prefer-bento-layout` can rearrange existing feature cards, and `ambient-glow` can add a static background wash. Check each rule's applicability and acceptance criterion in the bundled catalog. Skip treatments that do not fit the page, selected archetype or user constraints.

Use `references/visual-recipes.md` for targeted screens and code strategies, filtered by the shared specification rather than applied as a mandatory checklist. Everything needed for the contract is bundled here; no sibling skill or repository-root file is required.

Avoid introducing fabricated metrics, testimonials, ratings, endorsements, or product capabilities. Explicitly mark any new demo-only content as placeholder. Do not alter business logic, authentication, payments, user data, or security behavior.

## Output

When editing: provide the actual code diff/files and a short slop changelog following the shared report contract: specification version, archetype, intensity, active scope/overrides, applied/skipped rule IDs, and checks actually run. Explain any intensity shortfall. When only planning: provide components and planned rule treatments, not claims of completed changes.
