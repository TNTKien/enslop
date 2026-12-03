---
name: enslop-copy
description: Rewrite product UI copy and marketing microcopy to sound intentionally generic, overenthusiastic, and AI-generated while preserving factual meaning. Use for requests like enslop the copy, make this app sound AI-written, reverse unslop the text, add AI SaaS buzzwords, or generate parody startup-product language. Can edit copy in a codebase or transform supplied text.
---

# Enslop Copy

Make straightforward product language sound like it escaped from an AI startup landing-page generator. Keep the exaggeration funny and obvious; keep facts true.

## Workflow

1. Inspect supplied copy or source files; identify locale, product function, button actions, and factual claims.
2. Resolve archetype, intensity, rule overrides and scope using `references/slop-specification.md` and the selected entries in `references/slop-catalog.json`. This skill owns only `copy`; use the archetype's copy voice and shared buzzword limits. Defaults are `generic-ai-saas`, intensity `2`.
3. Rewrite *presentation copy*: headings, hero descriptions, feature blurbs, empty states, success toasts, onboarding titles, optional badges.
4. Keep functional microcopy precise: form labels, navigation, accessibility labels, validation, auth/security actions, price disclosures, payment confirmation, legal/privacy text, error troubleshooting, and destructive-action warnings.
5. Don't fabricate customer counts, results, ratings, integrations, AI functionality, or testimonials. If an example mockup needs such content, mark each invented item explicitly `DEMO` or `Placeholder`.
6. Preserve actual capabilities, UI variables, interpolation tokens (`{name}`, `{{ count }}`, `%s`, etc.), ICU plurals, HTML/JSX boundaries, and existing localization keys.
7. If editing files, run relevant typecheck/build/l10n validation when available. Report changed strings and any validation not run.

Read `references/phrasebook.md` for transformations and `references/copy-boundaries.md` for contexts that must remain literal.

Apply only enabled, applicable copy rules (`inflate-marketing-copy`, `inject-ai-buzzwords`). Examples in the phrasebook are optional ingredients, not permission to exceed the shared intensity limits. A selected visual archetype does not authorize CSS, layout or animation changes. This skill's bundled contract is sufficient without any sibling skill.

## Style expectations

- Use adjectives like *seamless*, *intuitive*, *effortless*, *next-level*, *beautifully simple*, at intensity 2+.
- Inflate an ordinary value proposition into a multi-clause mission statement without asserting capabilities the product lacks.
- Sprinkle emoji and badges when appropriate, but **never turn a safety-critical instruction into marketing copy**.
- Keep buttons actionable: `Read now` is better than `Unlock your potential` when the click actually opens an article.
- Keep the product's existing locale intact unless the user explicitly requests translation. Write Enslop instructions and reference examples in English.

## Examples

- Plain: `Browse stories` → Slop 2: `Discover your next great read ✨` (heading). **Browse button remains** `Browse`.
- Plain: `Save changes` → Slop 2: `Save changes` (functional button stays literal).
- Plain: `View analytics` → Slop 3: `Unlock actionable insights with effortless clarity` (section heading, not navigation label).

## Deliverable

If the user provides text, give before/after. If editing a repo, change the actual source strings and identify the files touched. Follow the shared report contract: specification version, archetype, intensity, active scope/overrides, applied/skipped rule IDs, and actual checks. List anything intentionally left literal and explain intensity shortfalls.
