# Page-by-page Recipes

These are optional implementations of UI rules in [slop-catalog.json](slop-catalog.json). Filter them through [slop-specification.md](slop-specification.md), the selected archetype, active scope and intensity. Keep existing text in a UI-only run and skip recipes that need new copy; static decoration does not imply permission to animate it.

## Landing / marketing page

1. Add an eyebrow badge above the H1 (`✨ A new way to ...` if factually safe).
2. Render one headline phrase with violet–cyan gradient text.
3. Use a gradient primary CTA and rounded secondary CTA; preserve each existing action.
4. Add two blurred background orbs using `pointer-events: none` and a content layering boundary.
5. Convert existing feature lists into a responsive bento/card grid. Avoid fabricated features.
6. Wrap the real product preview in an overbuilt rounded frame with a soft shadow.

## Dashboard

1. Create glossy top navigation or sidebar header.
2. Render *real available* summary data as rounded stat cards with colored icon chips.
3. Use alternating card spans for a bento effect; maintain DOM reading order.
4. Overuse pleasant empty-state illustrations only if the app already has an empty state. Don't fake usage data.
5. Polish all action controls uniformly, including form focus states.

## Settings / admin

1. Use big soft containers with pill-shaped tabs and icon chips.
2. Turn standard toggles into branded toggles without changing behavior or semantics.
3. Add a decorative gradient header, but prioritize discoverable settings and error messages.
4. Keep destructive actions visually distinct and correctly labeled.

## Reader / content-heavy app

1. Keep primary content as readable as before; apply slop in chrome/navigation/metadata, not over the reading surface.
2. Use pill filters, elevated card surfaces, a gradient selected state, and playful badges.
3. Avoid heavy floating elements over the content and avoid giant cumulative layout shifts.

## React / Vue / Svelte / plain HTML

- Identify native styling method (Tailwind, CSS modules, CSS variables, component library, etc.).
- Introduce reusable theme tokens or shared classes. Don't import a new UI kit without need.
- Avoid unauthorized changes to `package.json`, routes, data contracts, and API calls.
- Verify desktop and mobile states and `prefers-reduced-motion` where animation is used.
