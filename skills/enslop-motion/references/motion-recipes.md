# Motion Recipes — CSS-first

Use the project's existing styling conventions. Snippets are opt-in patterns, not global styles to drop in unchanged.

Match recipes 1–4 to `hover-lift`, `ambient-float`, `decorative-shimmer` and `entrance-reveal` in [slop-catalog.json](slop-catalog.json). Follow [slop-specification.md](slop-specification.md) for applicability and intensity: adjust the example lift distance, cap the total simultaneously visible loops, and skip effects without suitable existing targets. An orb recipe does not authorize adding decorative UI in a motion-only run.

## 1. Hover lift + glow

```css
.slop-hover-card {
  transition: transform 200ms ease, box-shadow 200ms ease;
}
.slop-hover-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 14px 35px rgba(99, 102, 241, 0.16);
}
.slop-hover-card:focus-within {
  outline: 2px solid #6366f1;
  outline-offset: 2px;
}
```

## 2. Decorative floating orb

```css
.slop-orb {
  position: absolute;
  pointer-events: none;
  z-index: 0;
  width: min(38vw, 420px);
  aspect-ratio: 1;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(139,92,246,.25), transparent 68%);
  filter: blur(24px);
  animation: slop-float 10s ease-in-out infinite alternate;
}
@keyframes slop-float {
  from { transform: translate3d(-8px, 0, 0); }
  to   { transform: translate3d(16px, -16px, 0); }
}
```

Apply `position: relative` to parent and give real content `position: relative; z-index: 1;` so orb stays behind controls.

## 3. Shimmering highlight (decorative ONLY)

```css
.slop-shimmer {
  position: relative;
  overflow: hidden;
}
.slop-shimmer::after {
  content: '';
  position: absolute;
  pointer-events: none;
  inset: 0;
  background: linear-gradient(110deg, transparent 30%, rgba(255,255,255,.18) 50%, transparent 70%);
  transform: translateX(-120%);
  animation: slop-shine 4s ease-in-out infinite;
}
@keyframes slop-shine {
  0%, 62%, 100% { transform: translateX(-120%); }
  82% { transform: translateX(120%); }
}
```

Ensure the overlay cannot obscure button text; test both light and dark variants.

## 4. Entrance reveal

```css
@keyframes slop-arrive {
  from { opacity: 0; transform: translateY(12px) scale(.99); }
  to   { opacity: 1; transform: translateY(0) scale(1); }
}
.slop-arrive { animation: slop-arrive 500ms ease-out both; }
```

Do not apply to long content pages where initial rendering would delay visibility.

## 5. Motion reduction (mandatory if using any snippet)

```css
@media (prefers-reduced-motion: reduce) {
  .slop-hover-card,
  .slop-orb,
  .slop-shimmer::after,
  .slop-arrive {
    animation: none !important;
    transition: none !important;
    transform: none !important;
  }
}
```

## Review checklist

- [ ] No fake or indefinite progress while idle.
- [ ] Works without hover and keyboard focus remains obvious.
- [ ] Content remains visible when CSS/JS animation is absent.
- [ ] Decorative layers do not intercept pointer events.
- [ ] Continuous effects are halted with reduced motion.
- [ ] Effects don't jitter at mobile breakpoints or under CPU throttling.
