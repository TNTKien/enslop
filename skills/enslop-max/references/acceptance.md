# Slop Acceptance Checklist

The transformation passes when **the joke is visible and the app still works**.

Evaluate only the active modules and relevant regions. Mark inapplicable items as skipped; a copy-only run does not need a visual makeover, and a small surface need not meet a full-screen UI target.

## Visual satire

- [ ] The selected archetype is recognizable in the active modules; out-of-scope modules are untouched.
- [ ] The agreed intensity matches actual trope density.
- [ ] More than a random gradient changed: cards/hero/type/badges/layout work together.
- [ ] Desktop and mobile have no clipping, unusable overlap, or horizontal overflow.

## Functional behavior

- [ ] Primary user journeys and navigation continue to function.
- [ ] Forms keep real labels, validation, submit behavior and error feedback.
- [ ] Copy preserves claims, locale, translation placeholders and button meanings.
- [ ] No fake product capabilities, metrics, endorsements, billing claims or testimonials.
- [ ] Existing authentication, API contracts, routing and data logic remain unchanged.

## Accessibility & performance

- [ ] Text remains readable over gradients/blur.
- [ ] Keyboard focus indicators survive styling.
- [ ] Decorative layers don't catch clicks.
- [ ] `prefers-reduced-motion` disables decorative movement.
- [ ] No fake progress, autoplay audio, flashing/strobing or scroll hijack.
- [ ] New dependencies are justified and build/tests run when available.

## Report contract

Follow [slop-specification.md](slop-specification.md): specification version, archetype, intensity, active scope and rule overrides, applied/skipped rule IDs with files/regions, actual check results and justified intensity shortfalls. Use [slop-catalog.json](slop-catalog.json) for the selected rules' acceptance criteria and numeric limits. Report an optional Slop Meter before/after separately; it does not certify compliance.

If no runnable code is available, mark checks "not run" rather than silently implying completion.

For meter reports, follow [slop-meter.md](slop-meter.md): include scan coverage, distinguish static signals from visual checks, and use a compatible saved JSON baseline for comparisons. Review suggested rules against actual page scope and intensity before applying them.
