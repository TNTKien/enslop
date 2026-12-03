# Slop Acceptance Checklist

The transformation passes when **the joke is visible and the app still works**.

## Visual satire

- [ ] The selected preset is visibly recognizable on the main screen.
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

Provide: preset, intensity, modified files, key before/after changes, results of commands actually run, known issues, optional slop-meter before/after.

If no runnable code is available, mark checks "not run" rather than silently implying completion.
